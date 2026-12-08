"""Exercise empty and named Director script contexts using synthetic movies."""

import argparse
import os
from pathlib import Path
import struct
import subprocess
import tempfile


def chunk(tag, data):
    return struct.pack(">4sI", tag, len(data)) + data


def make_movie(with_name_table):
    # A blank Director 4 stage. ScummVM supplies a blank score if VWSC is absent.
    config = bytearray(80)
    struct.pack_into(">6H", config, 0, len(config), 0x45B, 0, 0, 240, 320)
    struct.pack_into(">H", config, 28, 8)
    struct.pack_into(">HH", config, 36, 0x45B, 8)
    struct.pack_into(">3H", config, 54, 15, 1, 1)
    struct.pack_into(">I", config, 64, 0xCC080546)  # Checksum of the fixed VWCF above.

    # Map the configuration and context to the movie (parent 1024).
    keys = struct.pack(">HHII", 12, 12, 2, 2)
    keys += struct.pack(">II4sII4s", 1, 1024, b"VWCF", 2, 1024, b"Lctx")
    context = b""
    if with_name_table:
        # A regular context with no script entries and a real names resource.
        context = struct.pack(">4IHHIIIiHHh", 0, 0, 0, 0, 42, 12, 0, 0, 0, 3, 0, 0, -1)
    resources = [(b"KEY*", keys), (b"VWCF", config), (b"Lctx", context)]
    if with_name_table:
        resources.append((b"Lnam", struct.pack(">4IHH", 0, 0, 20, 20, 20, 0)))

    imap = chunk(b"imap", struct.pack(">6I", 1, 44, 0x45B, 0, 0, 0))
    count = len(resources)
    directory = bytearray(struct.pack(">HHIIIII", 24, 20, count, count, 0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF))
    offset = 12 + len(imap) + 8 + len(directory) + 20 * len(resources)
    data = bytearray()
    for tag, payload in resources:
        directory += struct.pack(">4sIIHHI", tag, len(payload), offset, 0, 0, 0)
        encoded = chunk(tag, payload)
        data += encoded
        offset += len(encoded)
    return chunk(b"RIFX", b"MV93" + imap + chunk(b"mmap", directory) + data)


def run_director(command, log_file):
    env = dict(os.environ, SDL_AUDIODRIVER="dummy")
    try:
        result = subprocess.run(command, env=env, capture_output=True, timeout=30)
    except subprocess.TimeoutExpired as failure:
        print((failure.stdout or b"").decode(errors="replace")[-4000:])
        print((failure.stderr or b"").decode(errors="replace")[-2000:])
        raise SystemExit("Director did not leave the test movie within 30 seconds.")
    output = (result.stdout + result.stderr).decode(errors="replace")
    # A fatal error can terminate SDL before redirected stdout is flushed.
    if log_file.exists():
        output += log_file.read_text(errors="replace")
    return result.returncode, output


def verify_movie(args, with_name_table, marker):

    with tempfile.TemporaryDirectory(prefix="safecracker-lctx-") as scratch:
        root = Path(scratch)
        game = root / "movie"
        game.mkdir()
        (game / "lingotests-all").touch()
        (game / "context.dir").write_bytes(make_movie(with_name_table))
        log_file = root / "scummvm.log"
        command = [
            str(args.scummvm.resolve(strict=True)), f"--config={root / 'scummvm.ini'}",
            f"--path={game}", f"--savepath={root}", f"--logfile={log_file}", "--debuglevel=2",
            "--debugflags=loading,fewframesonly",
            "--no-fullscreen",
            "director:directortest-all",
        ]
        if args.extrapath:
            command.insert(1, f"--extrapath={args.extrapath.resolve(strict=True)}")
        status, output = run_director(command, log_file)
        if (
            status
            or marker not in output
            or "No VWSC resource, injecting a blank score" not in output
            or "Archive does not contain" in output
        ):
            print(output[-6000:])
            raise SystemExit(f"Director did not reach expected event: {marker}")


def verify_retail_panel(args):
    with tempfile.TemporaryDirectory(prefix="safecracker-panel-") as scratch:
        root = Path(scratch)
        config = root / "scummvm.ini"
        config.write_text("[scummvm]\nenable_unsupported_game_warning=false\n", encoding="ascii")
        # Supply only the two launch parameters needed for the real startup
        # handler to bind its main cast. This exercises loading, not gameplay.
        startup = root / "panel-bind-smoke.lingo"
        startup.write_text(
            'on startUp\n'
            '  global gMainPathName, gLanguage\n'
            '  set gMainPathName to "SC_DATA\\"\n'
            '  set gLanguage to "ENG"\n'
            'end\n',
            encoding="ascii",
        )
        exe = args.scummvm.resolve(strict=True)
        support = args.extrapath.resolve(strict=True) if args.extrapath else exe.parent
        log_file = root / "scummvm.log"
        command = [
            str(exe), f"--config={config}", f"--path={args.cd.resolve(strict=True)}",
            f"--savepath={root}", f"--logfile={log_file}", f"--extrapath={root}",
            f"--themepath={support}", "--no-fullscreen", "--debuglevel=2",
            "--debugflags=loading,fewframesonly",
            f"--start-movie=movie=MEDIA/R00/PANEL.DXR,startup={startup.name}",
            "safecracker:safecracker",
        ]
        status, output = run_director(command, log_file)
        expected = (
            "Loading movie 'PANEL.DXR'",
            "Loading Lnam resource (157)",
            "Loading external cast 'MAIN_ENG.CXT'",
            "Loading CASt resources for libId 3",
        )
        if status or any(marker not in output for marker in expected) or "Archive does not contain" in output:
            print(output[-6000:])
            raise SystemExit("Director did not load the retail panel and bind its main cast.")
    print("The retail PANEL.DXR loaded its scripts and linked MAIN_ENG.CXT.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path)
    parser.add_argument("--extrapath", type=Path)
    parser.add_argument("--cd", type=Path, help="also load PANEL.DXR from the English Windows CD")
    args = parser.parse_args()
    verify_movie(args, False, "Ignoring empty Lctx")
    verify_movie(args, True, "Loading Lnam resource (3)")
    print("Director skipped the empty Lctx and loaded the regular context's name table.")
    if args.cd:
        verify_retail_panel(args)


if __name__ == "__main__":
    main()
