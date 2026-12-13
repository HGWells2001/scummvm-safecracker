"""Verify the incoming call in a new game from the English Windows CD."""

import argparse
import os
from pathlib import Path
import re
import runpy
import tempfile
import wave


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path, help="build with tests/restore-probe.patch")
    parser.add_argument("--cd", required=True, type=Path)
    parser.add_argument("--extrapath", required=True, type=Path)
    args = parser.parse_args()
    exe, cd, support = (path.resolve(strict=True) for path in (args.scummvm, args.cd, args.extrapath))
    with wave.open(str(cd / "MEDIA/SOUNDS/VOIC_ENG.AIF"), "rb") as voice:
        expected_ms = 1000 * voice.getnframes() / voice.getframerate()
    helpers = runpy.run_path(str(Path(__file__).with_name("run-restore-probe.py")))
    env = {key: value for key, value in os.environ.items() if not key.startswith("SAFECRACKER_")}
    env.update(SDL_AUDIODRIVER="dummy", SDL_VIDEODRIVER="offscreen", SDL_RENDER_DRIVER="software",
               PATH=str(support) + os.pathsep + os.environ.get("PATH", ""), SAFECRACKER_PHONE_PROBE="1")

    with tempfile.TemporaryDirectory(prefix="safecracker-phone-") as directory:
        root = Path(directory)
        config = root / "scummvm.ini"
        config.write_text("[scummvm]\nenable_unsupported_game_warning=false\nvsync=false\n"
                          "aspect_ratio=false\nscale_factor=1\ngui_theme=scummmodern\n", encoding="ascii")
        log_file = root / "scummvm.log"
        command = [str(exe), f"--config={config}", f"--path={cd}", f"--savepath={root}",
                   f"--logfile={log_file}", f"--extrapath={support}", f"--themepath={support}",
                   "--gfx-mode=surfacesdl", "--no-fullscreen", "--debuglevel=3", "--debugflags=events,sound",
                   "safecracker:safecracker"]
        try:
            code, log = helpers["run_probe"](command, env, root, log_file, timeout=220)
        except SystemExit as failure:
            log = log_file.read_text(errors="replace") if log_file.exists() else ""
            raise SystemExit(f"Phone probe timed out.\n{phone_trace(log)}") from failure

    markers = ("PHONE_PROBE clicked New", "PHONE_PROBE click node=1 hotspot=151",
               "PHONE_PROBE received the call", "PHONE_PROBE the voice sample is active in the mixer")
    elapsed = re.search(r"PHONE_PROBE voice finished after (\d+) ms", log)
    if (code or any(marker not in log for marker in markers) or not elapsed
            or abs(int(elapsed[1]) - expected_ms) > 4000):
        raise SystemExit(f"Phone probe failed (exit {code}).\n{phone_trace(log)}")
    print(f"The incoming call reached the mixer in a new game and finished after {int(elapsed[1]) / 1000:.1f} s.")


def phone_trace(log):
    lines = log.splitlines()
    markers = [line for line in lines if "PHONE_PROBE" in line]
    return "\n".join(markers[-8:] + lines[-6:])


if __name__ == "__main__":
    main()
