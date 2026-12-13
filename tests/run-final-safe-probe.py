"""Exercise the final safe, chessboard and key dispenser using a retail save."""

import argparse
import os
from pathlib import Path
import runpy
import tempfile


STEPS = (
    ("FINALSAFE", "R52", "22", "R52", "23", "entered the open safe", b'"FINAL": 0'),
    ("CHESS", "R52", "23", "R10", "8", "reached R10", b"#objName: 51,"),
    ("KEYDISP", "R10", "8", "R10", "7", "collected key", b"#objName: 25,"),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path, help="build with tests/restore-probe.patch")
    parser.add_argument("--cd", required=True, type=Path)
    parser.add_argument("--extrapath", required=True, type=Path)
    parser.add_argument("--save", required=True, type=Path, help="retail save in R52 node 22 with all 12 fragments")
    parser.add_argument("--output-save", type=Path, help="retain the final R10 save in a new local file")
    args = parser.parse_args()
    exe, cd, support = (path.resolve(strict=True) for path in (args.scummvm, args.cd, args.extrapath))
    initial = args.save.read_bytes()
    fragments = b'#fileName: "fs111111111111"'
    if fragments not in initial or b'"FINAL": 0' in initial:
        raise SystemExit("The input save needs all twelve fragments and an unopened final safe.")
    saved = initial
    helpers = runpy.run_path(str(Path(__file__).with_name("run-restore-probe.py")))
    checkpoint_name = helpers["CHECKPOINT_NAME"]
    clean_env = {key: value for key, value in os.environ.items() if not key.startswith("SAFECRACKER_")}
    clean_env.update(SDL_AUDIODRIVER="dummy", SDL_VIDEODRIVER="offscreen", SDL_RENDER_DRIVER="software",
                     PATH=str(support) + os.pathsep + os.environ.get("PATH", ""))

    with tempfile.TemporaryDirectory(prefix="safecracker-final-") as directory:
        root = Path(directory)
        for mode, room, node, destination, arrival, reward, item in STEPS:
            if saved.splitlines()[:3] != [b"Safecracker saved game file", room.encode(), node.encode()]:
                raise SystemExit(f"{mode} needs a retail save in {room} node {node}.")
            stage = root / mode.lower()
            stage.mkdir()
            source = stage / "safecracker-input.txt"
            source.write_bytes(saved)
            config = stage / "scummvm.ini"
            config.write_text("[scummvm]\nenable_unsupported_game_warning=false\nvsync=false\n"
                              "aspect_ratio=false\nscale_factor=1\ngui_theme=scummmodern\n", encoding="ascii")
            log_file = stage / "scummvm.log"
            command = [str(exe), f"--config={config}", f"--path={cd}", f"--savepath={stage}",
                       f"--logfile={log_file}", f"--extrapath={support}", f"--themepath={support}",
                       "--gfx-mode=surfacesdl", "--no-fullscreen", "--debuglevel=3", "--debugflags=events",
                       "safecracker:safecracker"]
            env = dict(clean_env, SAFECRACKER_RESTORE_PROBE="1", SAFECRACKER_RESTORE_ROOM=room,
                       SAFECRACKER_SAVE_CHECKPOINT=checkpoint_name)
            env[f"SAFECRACKER_{mode}_PROBE"] = "1"
            code, log = helpers["run_probe"](command, env, stage, log_file, timeout=240)
            checkpoint = stage / f"safecracker-{checkpoint_name}.txt"
            if (code or f"{mode}_PROBE {reward}" not in log or not checkpoint.is_file()
                    or source.read_bytes() != saved):
                raise SystemExit(f"{mode} failed (exit {code}).\n" + "\n".join(log.splitlines()[-8:]))
            saved = checkpoint.read_bytes()
            if (saved.splitlines()[1:3] != [destination.encode(), arrival.encode()]
                    or fragments not in saved or item not in saved):
                raise SystemExit(f"{mode} saved an unexpected room, node or inventory.")
            print(f"{mode} reached {destination} node {arrival}.", flush=True)

    if args.save.read_bytes() != initial:
        raise SystemExit("The original save changed.")
    if args.output_save:
        with args.output_save.open("xb") as output:
            output.write(saved)


if __name__ == "__main__":
    main()
