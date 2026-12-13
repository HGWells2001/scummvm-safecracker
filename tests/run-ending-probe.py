"""Play the retail ending from a save made after collecting the cassette."""

import argparse
import os
from pathlib import Path
import re
import runpy
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path, help="build with tests/restore-probe.patch")
    parser.add_argument("--cd", required=True, type=Path)
    parser.add_argument("--extrapath", required=True, type=Path)
    parser.add_argument("--save", required=True, type=Path, help="retail save in R10 node 4 after ULTIM")
    args = parser.parse_args()
    exe, cd, support = (path.resolve(strict=True) for path in (args.scummvm, args.cd, args.extrapath))
    original = args.save.read_bytes()
    if (original.splitlines()[:3] != [b"Safecracker saved game file", b"R10", b"4"]
            or b'"ULTIM": 0' not in original or b'#fileName: "VIDEOCAS.MOV"' not in original):
        raise SystemExit("The input save needs the open ULTIM safe and cassette in R10 node 4.")
    helpers = runpy.run_path(str(Path(__file__).with_name("run-restore-probe.py")))
    env = {key: value for key, value in os.environ.items() if not key.startswith("SAFECRACKER_")}
    env.update(SDL_AUDIODRIVER="dummy", SDL_VIDEODRIVER="offscreen", SDL_RENDER_DRIVER="software",
               PATH=str(support) + os.pathsep + os.environ.get("PATH", ""),
               SAFECRACKER_RESTORE_PROBE="1", SAFECRACKER_RESTORE_ROOM="R10", SAFECRACKER_ENDING_PROBE="1")

    with tempfile.TemporaryDirectory(prefix="safecracker-ending-") as directory:
        stage = Path(directory)
        source = stage / "safecracker-input.txt"
        source.write_bytes(original)
        config = stage / "scummvm.ini"
        config.write_text("[scummvm]\nenable_unsupported_game_warning=false\nvsync=false\n"
                          "aspect_ratio=false\nscale_factor=1\ngui_theme=scummmodern\n", encoding="ascii")
        log_file = stage / "scummvm.log"
        command = [str(exe), f"--config={config}", f"--path={cd}", f"--savepath={stage}",
                   f"--logfile={log_file}", f"--extrapath={support}", f"--themepath={support}",
                   "--gfx-mode=surfacesdl", "--no-fullscreen", "--debuglevel=3", "--debugflags=events,sound",
                   "safecracker:safecracker"]
        try:
            code, log = helpers["run_probe"](command, env, stage, log_file, timeout=420)
        except SystemExit as failure:
            log = log_file.read_text(errors="replace") if log_file.exists() else ""
            raise SystemExit(f"{failure}\n{ending_trace(log)}") from failure
        markers = ("ENDING_PROBE original ending state reached", "ENDING_PROBE original quit sequence reached",
                   "ENDING_PROBE clicked in the original quit sequence")
        playback = [int(value) for value in re.findall(r"ENDING_PROBE playback position=(\d+)", log)]
        if (code or any(marker not in log for marker in markers) or max(playback, default=0) < 6900
                or source.read_bytes() != original):
            raise SystemExit(f"Ending failed (exit {code}).\n{ending_trace(log)}")

    if args.save.read_bytes() != original:
        raise SystemExit("The original save changed.")
    print("The retail ending played through the end of the video and closed via its original quit sequence.")


def ending_trace(log):
    lines = log.splitlines()
    markers = [line for line in lines if "ENDING_PROBE" in line]
    return "\n".join(markers[-16:] + lines[-8:])


if __name__ == "__main__":
    main()
