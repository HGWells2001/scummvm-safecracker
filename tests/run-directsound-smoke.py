"""Verify DirectSound loop control against SDL's timed dummy audio backend."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import wave


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path)
    parser.add_argument("--extrapath", type=Path)
    args = parser.parse_args()

    with tempfile.TemporaryDirectory(prefix="safecracker-directsound-") as scratch:
        root = Path(scratch)
        (root / "lingotests").touch()
        shutil.copyfile(Path(__file__).with_name("directsound-smoke.lingo"), root / "directsound-smoke.lingo")
        # A 200 ms silent PCM sample. The Lingo test waits 45 ticks (750 ms).
        with wave.open(str(root / "pulse.wav"), "wb") as sample:
            sample.setparams((1, 1, 22050, 0, "NONE", "not compressed"))
            sample.writeframes(bytes([128]) * 4410)
        command = [
            str(args.scummvm.resolve(strict=True)), f"--config={root / 'scummvm.ini'}",
            f"--path={root}", f"--savepath={root}", f"--logfile={root / 'scummvm.log'}",
            "--no-fullscreen",
        ]
        if args.extrapath:
            command.append(f"--extrapath={args.extrapath.resolve(strict=True)}")
        command.append("director:directortest")
        result = subprocess.run(
            command, env=dict(os.environ, SDL_AUDIODRIVER="dummy"),
            capture_output=True, timeout=30,
        )
        output = (result.stdout + result.stderr).decode(errors="replace")
        if (
            result.returncode
            or '-- "SAFECRACKER_DIRECTSOUND_SMOKE_DONE"' not in output
            or any(marker in output for marker in ("BUILDBOT", "ASSERTION FAILED", "Failed to open pulse.wav"))
        ):
            print(output[-8000:])
            raise SystemExit("Director DirectSound smoke test failed.")

    print("Director DirectSound smoke test passed.")


if __name__ == "__main__":
    main()
