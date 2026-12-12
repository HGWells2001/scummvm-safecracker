"""Replay the route from the kitchen return to the Safecracker switch safe."""

import argparse
import os
from pathlib import Path
import re
import runpy
import tempfile


STEPS = (
    ("FLOWERS", "R21", "R07", "FLOWERS", "collected reward"),
    ("JUKESAFE", "R07", "R03", "JUKESAFE", "collected final piece"),
    ("PASCAL", "R03", "R02", "PASCAL", "collected reward"),
    ("CRANK", "R02", "R02", "FOURDIAL", "collected reward"),
    ("SWITCHES", "R02", "R27", "BGSWITCH", "collected both bundles"),
)


def save_state(data):
    lines = data.decode("cp1252").splitlines()
    if lines[0] != "Safecracker saved game file":
        raise SystemExit("Expected a retail Safecracker save.")
    puzzles = dict(re.findall(r'"([^"]+)": (\d+)', lines[lines.index("crackList") + 1]))
    bundles = dict(re.findall(rb'#fileName: "(fs|us|kd|cs)([01]+)"', data))
    return lines[1], lines[2], lines[lines.index("%done") + 1], puzzles, bundles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path, help="build with tests/restore-probe.patch")
    parser.add_argument("--cd", required=True, type=Path)
    parser.add_argument("--extrapath", required=True, type=Path)
    parser.add_argument("--save", required=True, type=Path, help="retail save in R21 after BARREL")
    parser.add_argument("--output-save", type=Path, help="retain the final R27 save in a new local file")
    args = parser.parse_args()
    exe, cd, support = (path.resolve(strict=True) for path in (args.scummvm, args.cd, args.extrapath))
    initial = args.save.read_bytes()
    saved = initial
    verify = runpy.run_path(str(Path(__file__).with_name("run-restore-probe.py")))
    run_probe = verify["run_probe"]
    clean_env = {key: value for key, value in os.environ.items() if not key.startswith("SAFECRACKER_")}
    clean_env.update(SDL_AUDIODRIVER="dummy", SDL_VIDEODRIVER="offscreen", SDL_RENDER_DRIVER="software",
                     PATH=str(support) + os.pathsep + os.environ.get("PATH", ""))
    config_text = ("[scummvm]\nenable_unsupported_game_warning=false\n"
                   "vsync=false\naspect_ratio=false\nscale_factor=1\ngui_theme=scummmodern\n")

    with tempfile.TemporaryDirectory(prefix="safecracker-cellar-") as directory:
        root = Path(directory)
        for mode, source_room, destination, puzzle, reward in STEPS:
            room, _, _, puzzles, bundles = save_state(saved)
            if room != source_room or puzzle in puzzles:
                raise SystemExit(f"{mode} needs an unsolved puzzle from a save in {source_room}.")
            stage = root / mode.lower()
            stage.mkdir()
            source = stage / "safecracker-input.txt"
            source.write_bytes(saved)
            config = stage / "scummvm.ini"
            config.write_text(config_text, encoding="ascii")
            log_file = stage / "scummvm.log"
            command = [str(exe), f"--config={config}", f"--path={cd}", f"--savepath={stage}",
                       f"--logfile={log_file}", f"--extrapath={support}", f"--themepath={support}",
                       "--gfx-mode=surfacesdl", "--no-fullscreen", "--debuglevel=3",
                       "--debugflags=events", "safecracker:safecracker"]
            env = dict(clean_env, SAFECRACKER_RESTORE_PROBE="1", SAFECRACKER_RESTORE_ROOM=source_room,
                       SAFECRACKER_SAVE_CHECKPOINT=verify["CHECKPOINT_NAME"])
            env[f"SAFECRACKER_{mode}_PROBE"] = "1"
            if mode == "JUKESAFE":
                env["SAFECRACKER_JUKESAFE_FROM_FLOWERS"] = "1"
            code, log = run_probe(command, env, stage, log_file, timeout=240)
            checkpoint = stage / f'safecracker-{verify["CHECKPOINT_NAME"]}.txt'
            if (code or f"{mode}_PROBE {reward}" not in log or not checkpoint.is_file()
                    or source.read_bytes() != saved):
                raise SystemExit(f"{mode} failed (exit {code}).\n" + "\n".join(log.splitlines()[-8:]))
            saved = checkpoint.read_bytes()
            room, node, percent, now_solved, now_bundled = save_state(saved)
            if room != destination or now_solved != {**puzzles, puzzle: "0"}:
                raise SystemExit(f"{mode} saved an unexpected room or puzzle list.")
            if any(name not in now_bundled or len(bits) != len(now_bundled[name]) or any(
                old == ord("1") and new != ord("1")
                for old, new in zip(bits, now_bundled[name])
            ) for name, bits in bundles.items()):
                raise SystemExit(f"{mode} lost a previously collected bundle piece.")
            print(f"{mode} reached {room} node {node} at {percent.replace(',', '')}%.", flush=True)

        if now_bundled.get(b"fs") != b"101111011111" or now_bundled.get(b"us") != b"1111111110":
            raise SystemExit("The route did not finish with ten code fragments and nine scrolls.")
        verify["verify_checkpoint"](stage, command, env, "R27")

    if args.save.read_bytes() != initial:
        raise SystemExit("The original save changed.")
    if args.output_save:
        with args.output_save.open("xb") as output:
            output.write(saved)


if __name__ == "__main__":
    main()
