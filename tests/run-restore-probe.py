"""Verify the retail Restore path against a local post-Darwin save."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile


EXPECTED_INVENTORY = {
    "25c coin x 7", "Banana", "Key (room 06)", "Key (room 27)",
    "Photo with code", "Pieces of codekey",
}
KEY_PUZZLES = {
    "STRONGBX": ("Key (room 27)", 10, 172, "STRONGBOX", 41),
    "FILE2": ("Key (room 06)", 6, 166, "FILE2", 15),
}


def inventory_names(log, marker):
    line = next((line for line in log.splitlines() if marker in line), "")
    return set(re.findall(r'"([^"]+)": \[#objName:', line))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scummvm", type=Path, help="build with tests/restore-probe.patch")
    parser.add_argument("--cd", required=True, type=Path)
    parser.add_argument("--extrapath", required=True, type=Path)
    parser.add_argument("--save", required=True, type=Path)
    followup = parser.add_mutually_exclusive_group()
    followup.add_argument("--check-panorama", action="store_true", help="also drag the view and click Darwin")
    followup.add_argument("--check-sweeper", action="store_true", help="also walk to the computer and start Sweeper")
    followup.add_argument("--check-key", choices=KEY_PUZZLES, help="also reach the puzzle and use its original key")
    followup.add_argument("--check-clock", action="store_true", help="also collect the FILE2 clue and reach the clock via the elevator")
    followup.add_argument("--check-keybox", action="store_true", help="also collect the key to room 09 and open KEYBOX")
    args = parser.parse_args()
    exe = args.scummvm.resolve(strict=True)
    cd = args.cd.resolve(strict=True)
    support = args.extrapath.resolve(strict=True)
    saved_bytes = args.save.read_bytes()
    key_movie = "FILE2" if args.check_clock else args.check_key
    if args.check_keybox:
        key_movie = "STRONGBX"
    key_puzzle = KEY_PUZZLES.get(key_movie)

    with tempfile.TemporaryDirectory(prefix="safecracker-restore-") as directory:
        root = Path(directory)
        config = root / "scummvm.ini"
        config.write_text(
            "[scummvm]\nenable_unsupported_game_warning=false\n"
            "vsync=false\naspect_ratio=false\nscale_factor=1\ngui_theme=scummmodern\n",
            encoding="ascii",
        )
        save = root / "safecracker-restore-probe.txt"
        save.write_bytes(saved_bytes)
        log_file = root / "scummvm.log"
        command = [
            str(exe), f"--config={config}", f"--path={cd}", f"--savepath={root}",
            f"--logfile={log_file}", f"--extrapath={support}", f"--themepath={support}",
            "--gfx-mode=surfacesdl", "--no-fullscreen",
            "--debuglevel=5" if args.check_sweeper else "--debuglevel=3",
            "--debugflags=events,sound" if args.check_sweeper else "--debugflags=events",
            "safecracker:safecracker",
        ]
        env = dict(os.environ, SAFECRACKER_RESTORE_PROBE="1", SDL_AUDIODRIVER="dummy",
                   SDL_VIDEODRIVER="offscreen", SDL_RENDER_DRIVER="software",
                   PATH=str(support) + os.pathsep + os.environ.get("PATH", ""))
        env.pop("SAFECRACKER_PANORAMA_PROBE", None)
        env.pop("SAFECRACKER_SWEEPER_PROBE", None)
        env.pop("SAFECRACKER_STRONGBOX_PROBE", None)
        env.pop("SAFECRACKER_FILE2_PROBE", None)
        env.pop("SAFECRACKER_CLOCK_PROBE", None)
        env.pop("SAFECRACKER_KEYBOX_PROBE", None)
        if args.check_panorama:
            env["SAFECRACKER_PANORAMA_PROBE"] = "1"
        if args.check_sweeper:
            env["SAFECRACKER_SWEEPER_PROBE"] = "1"
        if key_puzzle:
            env[f"SAFECRACKER_{key_puzzle[3]}_PROBE"] = "1"
        if args.check_clock:
            env["SAFECRACKER_CLOCK_PROBE"] = "1"
        if args.check_keybox:
            env["SAFECRACKER_KEYBOX_PROBE"] = "1"
        for _ in range(3):
            try:
                result = subprocess.run(command, env=env, cwd=root, capture_output=True, timeout=210 if args.check_clock else 180)
            except subprocess.TimeoutExpired as failure:
                raise SystemExit("Restore probe timed out.") from failure
            log = log_file.read_text(errors="replace") if log_file.exists() else ""
            if not (result.returncode and "SDL_BlitSurface failed" in log and "RESTORE_PROBE" not in log):
                break
        markers = (
            "RESTORE_PROBE menu input", "RESTORE_PROBE file chooser keyboard input",
            "RESTORE_PROBE live panorama node=9 pan=264.900 tilt=0.000",
            'RESTORE_PROBE gGoToRoomList=["R01", "9", "264.899994", "0.000000"]',
            "RESTORE_PROBE gGameTime=20,03", "RESTORE_PROBE gPercentDone=0,6",
            'RESTORE_PROBE gCrackedList=["BLUESAFE": 0, "DARWIN": 0]',
        )
        if args.check_panorama:
            markers += (
                "PANORAMA_PROBE live drag node=9",
                "PANORAMA_PROBE hotspot 180 found=1",
                "PANORAMA_PROBE rendered crackedSign on channel 32",
                "PANORAMA_PROBE found visible glyphs on colored background",
            )
        if args.check_sweeper:
            markers += (
                "SWEEPER_PROBE observes node=8 step=1",
                "SWEEPER_PROBE observes node=7 step=2",
                "SWEEPER_PROBE observes node=5 step=3",
                "SWEEPER_PROBE observes node=6 step=4",
                "SWEEPER_PROBE click node=6 hotspot=177",
                "SWEEPER_PROBE computer input",
                "SWEEPER_PROBE new game button",
                "DirectorSound::playCastMember(): playing cast ID member 24 of castLib 1",
                "SWEEPER_PROBE board target active=2 mouse=0",
                "SWEEPER_PROBE flag marker=! locks=1",
                "SWEEPER_PROBE flag marker=? locks=1",
                "SWEEPER_PROBE flag marker=9 locks=0",
                "SWEEPER_PROBE first reveal state mines=10 gameOver=0",
                "SWEEPER_PROBE timer advanced",
            )
        if key_puzzle:
            key, node, hotspot, _, reward_code = key_puzzle
            markers += (
                f"KEYS_PROBE click node={node} hotspot={hotspot}",
                f"Loading movie '{key_movie}.DXR'",
                f"KEYS_PROBE selected original inventory entry {key}",
                f'KEYS_PROBE opened gCrackedList=["BLUESAFE": 0, "DARWIN": 0, "{key_movie}": 0]',
                "KEYS_PROBE opened gPercentDone=0,8",
            )
        if args.check_clock:
            markers += (
                "Loading movie 'PANELFL1.DXR'",
                "KEYS_PROBE click node=37 hotspot=172",
                "KEYS_PROBE observes node=40",
                "Loading movie 'CLOCK.DXR'",
                "KEYS_PROBE CLOCK solved 1,0",
                "KEYS_PROBE CLOCK collected gInventoryList=",
            )
        if args.check_keybox:
            markers += (
                "KEYS_PROBE click node=10 hotspot=159",
                "Loading movie 'KEYBOX.DXR'",
                'KEYS_PROBE KEYBOX opened gCrackedList=["BLUESAFE": 0, "DARWIN": 0, "KEYBOX": 0, "STRONGBX": 0]',
                "KEYS_PROBE KEYBOX opened gPercentDone=1,0",
                "KEYS_PROBE KEYBOX collected gInventoryList=",
            )
        items = inventory_names(log, "RESTORE_PROBE gInventoryList=")
        missing = [marker for marker in markers if marker not in log]
        if result.returncode or missing or items != EXPECTED_INVENTORY:
            raise SystemExit(f"Restore probe failed (exit {result.returncode}, missing {missing}, inventory {sorted(items)}).")
        if key_puzzle:
            opened_items = inventory_names(log, "KEYS_PROBE opened gInventoryList=")
            if opened_items != EXPECTED_INVENTORY - {key}:
                raise SystemExit(f"Key-use probe did not consume {key} (inventory {sorted(opened_items)}).")
            collected = next((line for line in log.splitlines() if "KEYS_PROBE collected gInventoryList=" in line), "")
            if f"#objName: {reward_code}," not in collected:
                raise SystemExit(f"Key-use probe did not collect the reward from {key_movie}.")
        if args.check_keybox:
            final_items = inventory_names(log, "KEYS_PROBE KEYBOX opened gInventoryList=")
            if final_items != EXPECTED_INVENTORY - {"Key (room 27)"}:
                raise SystemExit(f"KEYBOX did not consume the key to room 09 (inventory {sorted(final_items)}).")
        if save.read_bytes() != saved_bytes:
            raise SystemExit("Restore changed the copy of the input save.")
        if args.check_panorama:
            snapshot = root / "darwin-cracked.png"
            if not snapshot.is_file() or not snapshot.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
                raise SystemExit("The test did not capture the already-cracked sign.")
    print("Restore loaded R01 node 9, the saved orientation, all six items and both completed puzzles.")
    if args.check_panorama:
        print("The restored view moved and Darwin rendered the already-cracked sign.")
    if args.check_sweeper:
        print("The game reached Sweeper through the reception, played Click, cycled tile markers and revealed the first tile with a running timer.")
    if key_puzzle:
        print(f"The game reached {key_movie}, used {key_puzzle[0]}, raised completion to 8% and collected its reward.")
    if args.check_clock:
        print("The game unlocked and rode the elevator, solved the clock in R34 and collected its cipher and final-safe code.")
    if args.check_keybox:
        print("The game opened KEYBOX with the key from STRONGBX, reached 10% and collected its keys and clue.")


if __name__ == "__main__":
    main()
