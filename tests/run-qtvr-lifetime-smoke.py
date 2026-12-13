"""Verify QuickTime VR Xtra lifetime and correction with the English Windows CD."""

import argparse
import os
from pathlib import Path
import subprocess
import tempfile


STARTUP = r'''
on startUp
  global gMainPathName, gLanguage
  set gMainPathName to "SC_DATA\"
  set gLanguage to "ENG"
  set factory to xtra("QTVRXtra")
  set pano to new(factory)
  set nav to new(factory)
  put QTVROpen(pano, "MEDIA/R00/R00.MOV", "0,0,320,240", "visible")
  put QTVROpen(nav, "MEDIA/R01/R01.MOV", "330,0,480,120", "invisible")
  put "VR_STATE" && IsQTVRMovie(pano) && QTVRGetVisible(pano) && IsQTVRMovie(nav) && QTVRGetVisible(nav)
  QTVRSetWarpMode(nav, "2")
  QTVRSetWarpMode(pano, "2")
  put "VR_FULL" && QTVRGetWarpMode(pano)
  QTVRSetWarpMode(pano, "1")
  put "VR_PARTIAL" && QTVRGetWarpMode(pano) && QTVRGetWarpMode(nav)
  QTVRSetWarpMode(pano, "2")
  put "VR_FULL_AGAIN" && QTVRGetWarpMode(pano)
  set emptyInstance to new(pano)
  put "VR_NEW" && IsQTVRMovie(emptyInstance) && QTVRGetVisible(emptyInstance)
  put QTVROpen(pano, "MEDIA/R01/R01.MOV", "0,0,320,240", "visible")
  put "VR_REOPEN" && IsQTVRMovie(pano) && QTVRGetVisible(pano) && IsQTVRMovie(nav) && QTVRGetVisible(nav)
  put QTVROpen(pano, "MISSING-QTVR.MOV", "0,0,320,240", "invisible")
  put "VR_FAILED" && IsQTVRMovie(pano) && QTVRGetVisible(pano) && IsQTVRMovie(nav) && QTVRGetVisible(nav)
  put QTVROpen(pano, "BROKEN-QTVR.MOV", "0,0,320,240", "invisible")
  put "VR_BROKEN" && IsQTVRMovie(pano) && QTVRGetVisible(pano)
  QTVRClose(nav)
  QTVRClose(nav)
  put "VR_CLOSE" && IsQTVRMovie(pano) && QTVRGetVisible(pano) && IsQTVRMovie(nav) && QTVRGetVisible(nav)
  forget(pano)
  put "VR_FORGET" && IsQTVRMovie(pano) && QTVRGetVisible(pano)
end
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path)
    parser.add_argument("--cd", required=True, type=Path)
    parser.add_argument("--extrapath", required=True, type=Path)
    args = parser.parse_args()
    exe = args.scummvm.resolve(strict=True)
    cd = args.cd.resolve(strict=True)
    support = args.extrapath.resolve(strict=True)
    with tempfile.TemporaryDirectory(prefix="safecracker-qtvr-") as directory:
        root = Path(directory)
        config = root / "scummvm.ini"
        config.write_text(
            "[scummvm]\ndisable_display=true\nenable_unsupported_game_warning=false\n"
            "vsync=false\naspect_ratio=false\nscale_factor=1\ngui_theme=builtin\n",
            encoding="ascii",
        )
        startup = root / "qtvr-smoke.lingo"
        startup.write_text(STARTUP, encoding="ascii")
        (root / "BROKEN-QTVR.MOV").write_bytes(b"\x00\x00\x00\x08free")
        log_file = root / "scummvm.log"
        command = [
            str(exe), f"--config={config}", f"--path={cd}", f"--savepath={root}",
            f"--logfile={log_file}", f"--extrapath={root}", f"--themepath={support}",
            "--gfx-mode=surfacesdl", "--no-fullscreen", "--debuglevel=2",
            "--debugflags=loading,fewframesonly",
            f"--start-movie=movie=MEDIA/R00/PANEL.DXR,startup={startup.name}",
            "safecracker:safecracker",
        ]
        env = dict(os.environ, SDL_AUDIODRIVER="dummy", SDL_VIDEODRIVER="dummy",
                   SDL_RENDER_DRIVER="software", PATH=str(support) + os.pathsep + os.environ.get("PATH", ""))
        result = subprocess.run(command, env=env, capture_output=True, timeout=30)
        output = (result.stdout + result.stderr).decode(errors="replace")
        if log_file.exists():
            output += log_file.read_text(errors="replace")
        expected = (
            '-- "VR_STATE 1 1 1 0"', '-- "VR_NEW 0 0"', '-- "VR_REOPEN 1 1 1 0"',
            '-- "VR_FULL 2"', '-- "VR_PARTIAL 1 2"', '-- "VR_FULL_AGAIN 2"',
            "Movie file ('MISSING-QTVR.MOV') not found", '-- "VR_FAILED 1 1 1 0"',
            "Failed to load movie file ('BROKEN-QTVR.MOV')", '-- "VR_BROKEN 1 1"',
            '-- "VR_CLOSE 1 1 0 0"', '-- "VR_FORGET 0 0"',
        )
        missing = [marker for marker in expected if marker not in output]
        if result.returncode or missing:
            markers = ("VR_", "WARNING:", "Error:", "failed")
            print("\n".join(line for line in output.splitlines() if any(marker in line for marker in markers))[-4000:])
            raise SystemExit(f"QTVR smoke failed (exit {result.returncode}, missing {missing}).")
    print("QTVR switched Full / Partial / Full, preserved a failed reopen and safely closed independent panoramas.")


if __name__ == "__main__":
    main()
