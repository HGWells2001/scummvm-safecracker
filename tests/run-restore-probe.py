"""Verify the retail Restore path against a local post-Darwin save."""

import argparse
from collections import Counter
import os
from pathlib import Path
import re
import subprocess
import tempfile


EXPECTED_INVENTORY = {
    "25c coin x 7", "Banana", "Key (room 06)", "Key (room 27)",
    "Photo with code", "Pieces of codekey",
}
KEYBOX_INVENTORY = (EXPECTED_INVENTORY - {"Key (room 27)"} | {
    "Key (room 07; no 3)", "Key (room 13; no 1)", "Key (room 52)", "Note from keybox",
})
LIBERTY_INVENTORY = KEYBOX_INVENTORY | {"Diapictures disc", "Key (room 07; no 2)"}
KEYSAFE_INVENTORY = LIBERTY_INVENTORY - {"Key (room 07; no 2)", "Key (room 07; no 3)"} | {
    "Blueprint from keysafe", "Scrolls T-1001",
}
DIASAFE_INVENTORY = KEYSAFE_INVENTORY - {"Diapictures disc"}
BRAILLE_INVENTORY = DIASAFE_INVENTORY | {"Codes to final safe", "Key (room 13; no 3)"}
R13_KEYS = {f"Key (room 13; no {index})" for index in (1, 2, 3)}
VOICE_INVENTORY = BRAILLE_INVENTORY | R13_KEYS | {"Dictaphone", "Note from voice safe"}
KEYSAFE2_INVENTORY = VOICE_INVENTORY - R13_KEYS
HARNESK_INVENTORY = KEYSAFE2_INVENTORY | {"Key (room 24)"}
CLOCK_INVENTORY = KEYSAFE2_INVENTORY | {"Egyptian cypher (2)"}
PIANO_INVENTORY = CLOCK_INVENTORY | {"Egyptian cypher (3)"}
BALANCE_INVENTORY = CLOCK_INVENTORY | {"Key (heavy)"}
STRONGBOX_EXTRAS = {"3d coin x 3", "50p coin x 3", "Note from strongbox"}
KEY_PUZZLES = {
    "STRONGBX": ("Key (room 27)", 10, 172, "STRONGBOX", 41),
    "FILE2": ("Key (room 06)", 6, 166, "FILE2", 15),
}
CHECKPOINT_NAME = "progression-checkpoint"
VOICE_REWARDS = {
    name: 0 for name in (
        "STRONGBX", "KEYBOX", "LIBERTY", "FRIDGE", "BLOCKKEY", "KEYSAFE", "DIASAFE",
        "BRAILLE", "LETRTRAY", "VOICE",
    )
}
KEYSAFE2_REWARDS = {**VOICE_REWARDS, "KEYSAFE2": 0}
HARNESK_REWARDS = {**KEYSAFE2_REWARDS, "HARNESK": 0}
HANDDRY_REWARDS = {**HARNESK_REWARDS, "HANDDRY": 0}
CLOCK_REWARDS = {**HANDDRY_REWARDS, "CLOCK": 0}
RADIO_REWARDS = {**CLOCK_REWARDS, "RADIO": 0}
AMIRAL_REWARDS = {**RADIO_REWARDS, "AMIRAL": 0, "FOURDL2": 0}
PIANO_REWARDS = {**AMIRAL_REWARDS, "PIANO": 0}
PYRAMID_REWARDS = {**PIANO_REWARDS, "PYRAMID": 0}
CHECKPOINT_REWARDS = {
    "R05": {"STRONGBX": 0, "KEYBOX": 0, "LIBERTY": 0},
    "R06": {"STRONGBX": 0, "KEYBOX": 0, "LIBERTY": 0, "FRIDGE": 0, "BLOCKKEY": 0, "KEYSAFE": 0, "DIASAFE": 0},
    "R07": {"STRONGBX": 0, "KEYBOX": 0, "LIBERTY": 0, "FRIDGE": 0, "BLOCKKEY": 0, "KEYSAFE": 0},
    "R09": {"STRONGBX": 0, "KEYBOX": 0},
    "R11": VOICE_REWARDS,
    "R12": {**VOICE_REWARDS, "FOURDL2": 0},
    "R13": KEYSAFE2_REWARDS,
    "R12 with KEYSAFE2": {**KEYSAFE2_REWARDS, "FOURDL2": 0},
    "R18": HARNESK_REWARDS,
    "R18 with FOURDL2": {**HARNESK_REWARDS, "FOURDL2": 0},
    "R24": HANDDRY_REWARDS,
    "R24 with FOURDL2": {**HANDDRY_REWARDS, "FOURDL2": 0},
    "R34": {"FILE2": 0, "CLOCK": 0},
    "R34 with HANDDRY": CLOCK_REWARDS,
    "R34 with HANDDRY and FOURDL2": {**CLOCK_REWARDS, "FOURDL2": 0},
    "R36": RADIO_REWARDS,
    "R36 with FOURDL2": {**RADIO_REWARDS, "FOURDL2": 0},
    "R44": AMIRAL_REWARDS,
    "R46": PIANO_REWARDS,
    "R49": PYRAMID_REWARDS,
    "R59": {**PYRAMID_REWARDS, "BLUEPRNT": 0},
    "R58": {**PYRAMID_REWARDS, "BLUEPRNT": 0, "8KEYSAFE": 0},
    "R55": {**PYRAMID_REWARDS, "BLUEPRNT": 0, "8KEYSAFE": 0, "BARREL": 0},
    "R32": {**PYRAMID_REWARDS, "HEAD": 0},
    "R03": {**HARNESK_REWARDS, "FOURDL2": 0, "JUKESAFE": 0},
}
CHECKPOINT_REWARDS["R27"] = {
    **CHECKPOINT_REWARDS["R55"], "FLOWERS": 0, "JUKESAFE": 0,
    "PASCAL": 0, "FOURDIAL": 0, "BGSWITCH": 0,
}
CHECKPOINT_EXPECTATIONS = {
    "R05": ({"1,2"}, {13, 14, 20, 22, 23, 24}, {4, 41}),
    "R06": ({"2,2", "2,4"}, {2, 11, 19, 22, 23, 24}, {4, 13, 14, 16, 20, 39, 41}),
    "R07": ({"2,0", "2,2"}, {2, 11, 13, 19, 22, 23, 24}, {4, 14, 16, 20, 39, 41}),
    "R09": ({"1,0"}, {20, 22, 23, 24}, {4, 41}),
    "R11": ({"2,9", "3,1"}, {12, 17, 23, 28, 29, 30}, {4, 13, 14, 16, 20, 39, 41}),
    "R12": ({"3,1", "3,3"}, {12, 17, 23, 28, 29, 30}, {4, 13, 14, 16, 20, 39, 41}),
    "R13": ({"3,1", "3,3"}, {12, 28, 29}, {4, 13, 14, 16, 17, 20, 23, 30, 39, 41}),
    "R12 with KEYSAFE2": ({"3,3", "3,5"}, {12, 28, 29}, {4, 13, 14, 16, 17, 20, 23, 30, 39, 41}),
    "R18": ({"3,3", "3,5"}, {11, 12, 28, 29, 34}, {4, 13, 14, 16, 17, 20, 23, 30, 39, 41}),
    "R18 with FOURDL2": ({"3,5", "3,7"}, {11, 12, 28, 29, 34}, {4, 13, 14, 16, 17, 20, 23, 30, 39, 41}),
    "R24": ({"3,5", "3,7"}, {11, 12, 28, 29}, {4, 13, 14, 16, 17, 20, 23, 30, 34, 39, 41}),
    "R24 with FOURDL2": ({"3,7", "3,9"}, {11, 12, 28, 29}, {4, 13, 14, 16, 17, 20, 23, 30, 34, 39, 41}),
    "R34": ({"1,0"}, {12, 15, 45}, {3}),
    "R34 with HANDDRY": ({"3,7", "3,9"}, {11, 12, 28, 29, 45}, {4, 17, 23, 30, 34, 41}),
    "R34 with HANDDRY and FOURDL2": ({"3,9", "4,1"}, {11, 12, 28, 29, 45}, {4, 17, 23, 30, 34, 41}),
    "R36": ({"4,1", "4,3"}, {11, 12, 28, 29, 45}, {4, 17, 23, 30, 34, 41}),
    "R36 with FOURDL2": ({"4,3", "4,5"}, {11, 12, 28, 29, 45}, {4, 17, 23, 30, 34, 41}),
    "R44": ({"4,5", "4,7"}, {11, 12, 28, 29, 45}, {4, 17, 23, 30, 34, 41}),
    "R46": ({"4,9", "5,1"}, {11, 12, 28, 29, 45, 46}, {4, 17, 23, 30, 34, 41}),
    "R49": ({"5,3", "5,5"}, {5, 11, 12, 28, 29, 45}, {4, 17, 23, 30, 34, 41, 46}),
    "R59": ({"5,5", "5,7"}, {5, 11, 12, 28, 29, 45}, {4, 17, 23, 30, 34, 41, 46}),
    "R58": ({"5,7", "5,9"}, {5, 11, 12, 28, 29, 45, 47}, {4, 17, 23, 30, 34, 41, 46}),
    "R55": ({"5,9", "6,1"}, {5, 11, 12, 28, 29, 45, 49, 50}, {4, 17, 23, 30, 34, 41, 46, 47}),
    "R32": ({"5,5", "5,7"}, {5, 11, 12, 28, 29, 40, 42, 43, 45}, {4, 17, 23, 30, 34, 41, 46}),
    "R03": ({"3,7", "3,9"}, {5, 11, 12, 28, 29, 34, 40, 42, 43}, {4, 13, 14, 16, 17, 20, 23, 30, 39, 41}),
    "R27": ({"7,1", "7,3"}, {5, 10, 11, 12, 28, 29, 40, 42, 43, 45, 49, 50}, {4, 17, 23, 30, 34, 41, 46, 47}),
}


def inventory_names(log, marker):
    line = next((line for line in log.splitlines() if marker in line), "")
    return set(re.findall(r'"([^"]+)": \[#objName:', line))


def run_probe(command, env, root, log_file, timeout):
    driver = env["SDL_VIDEODRIVER"]
    for video_driver in (driver, driver, "dummy"):
        try:
            result = subprocess.run(
                command, env=dict(env, SDL_VIDEODRIVER=video_driver), cwd=root,
                capture_output=True, timeout=timeout,
            )
        except subprocess.TimeoutExpired as failure:
            raise SystemExit("Restore probe timed out.") from failure
        log = log_file.read_text(errors="replace") if log_file.exists() else ""
        if result.returncode:
            stderr = result.stderr.decode(errors="replace").strip()
            if stderr and stderr not in log:
                log = f"{log}\n{stderr}"
        if not (result.returncode and "SDL_BlitSurface failed" in log and "RESTORE_PROBE" not in log):
            break
    return result.returncode, log


def object_codes(line):
    return Counter(map(int, re.findall(r"#objName: (\d+),", line)))


def coin_quantities(inventory):
    return {int(code): int(quantity) for code, quantity in re.findall(
        r"#objName: (42|43), [^\]]*?#pickList: (\d+)\]", inventory,
    )}


def verify_checkpoint(root, command, env, room, prior_puzzle=None):
    expectation = f"{room} with {prior_puzzle}" if prior_puzzle else room
    original = root / f"safecracker-{CHECKPOINT_NAME}.txt"
    saved = original.read_bytes()
    lines = saved.decode("cp1252").splitlines()
    if lines[:2] != ["Safecracker saved game file", room]:
        raise SystemExit(f"Unexpected checkpoint header or room {lines[:2]}.")
    _, node, pan, tilt = lines[1:5]
    count = int(lines[5].split()[1])
    saved_inventory = "\n".join(lines[6:6 + count])
    objects = object_codes(saved_inventory)
    percent = lines[lines.index("%done") + 1]
    cracked = lines[lines.index("crackList") + 1]
    allowed_percent, required, consumed = CHECKPOINT_EXPECTATIONS[expectation]
    puzzles = {"BLUESAFE": 0, "DARWIN": 0, **CHECKPOINT_REWARDS[expectation]}
    actual_puzzles = {name: int(value) for name, value in re.findall(r'"([^"]+)": (\d+)', cracked)}
    if (percent not in allowed_percent or actual_puzzles != puzzles
            or sum(objects.values()) != count or required - objects.keys() or consumed & objects.keys()):
        raise SystemExit(f"Unexpected checkpoint progress or inventory in {room}.")
    expected_coins = None
    if room in ("R32", "R03", "R27"):
        spent = 43 if room == "R32" else 42
        coins = coin_quantities(saved_inventory)
        expected_coins = {42: 3, 43: 3}
        expected_coins[spent] -= 1
        if coins != expected_coins:
            raise SystemExit(f"Unexpected coin quantities in {room}: {coins}.")

    reload = root / "reload"
    reload.mkdir()
    copy = reload / original.name
    copy.write_bytes(saved)
    config = reload / "scummvm.ini"
    config.write_bytes((root / "scummvm.ini").read_bytes())
    log_file = reload / "scummvm.log"
    overrides = {"--config": config, "--savepath": reload, "--logfile": log_file}
    restore_command = [
        f"{name}={overrides[name]}" if (name := arg.partition("=")[0]) in overrides else arg
        for arg in command
    ]
    restore_env = {
        name: value for name, value in env.items()
        if not name.startswith("SAFECRACKER_")
    }
    restore_env.update(SAFECRACKER_RESTORE_PROBE="1", SAFECRACKER_RESTORE_ROOM=room)
    exit_code, log = run_probe(restore_command, restore_env, reload, log_file, timeout=125)
    markers = (
        "RESTORE_PROBE menu input", "RESTORE_PROBE file chooser keyboard input",
        f"RESTORE_PROBE live panorama node={node} pan={float(pan):.3f} tilt={float(tilt):.3f}",
        f'RESTORE_PROBE gGoToRoomList=["{room}", "{node}", "{pan}", "{tilt}"]',
        f"RESTORE_PROBE gPercentDone={percent}", f"RESTORE_PROBE gCrackedList={cracked}",
    )
    missing = [marker for marker in markers if marker not in log]
    inventory = next((line for line in log.splitlines() if "RESTORE_PROBE gInventoryList=" in line), "")
    if (exit_code or missing or object_codes(inventory) != objects or copy.read_bytes() != saved
            or (expected_coins is not None and coin_quantities(inventory) != expected_coins)):
        details = "\n".join(log.splitlines()[-4:]) if exit_code else ""
        raise SystemExit(
            f"Checkpoint Restore failed (exit {exit_code}, missing {missing}, inventory {object_codes(inventory)}).\n{details}"
        )
    display_percent = percent.replace(",", "")
    print(f"Save and Restore retained {room} node {node}, its orientation, {display_percent}% and all {count} inventory entries.")
    if (len(re.findall(r'"BLOCKKEY": 0', cracked)) == 2):
        print("BLOCKKEY credited the opening twice before the save.")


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
    followup.add_argument("--check-clock", action="store_true", help="reach CLOCK via the elevator from the post-Darwin or R24 HANDDRY checkpoint")
    followup.add_argument("--check-keybox", action="store_true", help="also collect the key to room 09 and open KEYBOX")
    followup.add_argument("--check-keysafe", action="store_true", help="load the R09 KEYBOX checkpoint and use its key in KEYSAFE")
    followup.add_argument("--check-liberty", action="store_true", help="load the R09 KEYBOX checkpoint and collect the rewards in LIBERTY")
    followup.add_argument("--check-fridge", action="store_true", help="load the R09 KEYBOX checkpoint and open the kitchen refrigerator")
    followup.add_argument("--check-keychain", action="store_true", help="load the R05 LIBERTY checkpoint and open KEYSAFE with all three keys")
    followup.add_argument("--check-diasafe", action="store_true", help="load the R05 LIBERTY or R07 KEYSAFE checkpoint and use its disc in DIASAFE")
    followup.add_argument("--check-braille", action="store_true", help="load the R06 DIASAFE checkpoint and open BRAILLE in R07")
    followup.add_argument("--check-voice", action="store_true", help="load the R07 BRAILLE checkpoint and use the dictaphone in VOICE")
    followup.add_argument("--check-keysafe2", action="store_true", help="load the R11 VOICE checkpoint and open KEYSAFE2 with all three keys")
    followup.add_argument("--check-fourdl2", action="store_true", help="load the R11 VOICE or R13 KEYSAFE2 checkpoint and solve FOURDL2")
    followup.add_argument("--check-harnesk", action="store_true", help="load R12 after FOURDL2 or R13 after KEYSAFE2 and open HARNESK")
    followup.add_argument("--check-handdry", action="store_true", help="load R18 after HARNESK and use the key before HANDDRY stops")
    followup.add_argument("--check-locker", action="store_true", help="load R13 after KEYSAFE2 and show the elevator code in the R14 cabinet")
    followup.add_argument("--check-radio", action="store_true", help="load R34 after CLOCK and tune the radio using the note from VOICE")
    followup.add_argument("--check-amiral", action="store_true", help="load R36 after RADIO and solve the ship safe in R44")
    followup.add_argument("--check-piano", action="store_true", help="load R44 after AMIRAL, play the tape and solve the piano in R46")
    followup.add_argument("--check-pyramid", action="store_true", help="load R46 after PIANO and use its cipher in the pyramid")
    followup.add_argument("--check-blueprint", action="store_true", help="load R55 after PYRAMID and collect the scroll in R59")
    followup.add_argument("--check-balance", action="store_true", help="load R59 after BLUEPRNT and weigh the keys in R58")
    followup.add_argument("--check-barrel", action="store_true", help="load R58 after the balance and use its key in the barrel")
    followup.add_argument("--check-head", action="store_true", help="load R49 with both STRONGBX coin types and spend a 3d coin in R32")
    followup.add_argument("--check-jukesafe", action="store_true", help="load R18 with both STRONGBX coin types and spend a 50p coin in R03")
    parser.add_argument("--check-persistence", action="store_true", help="save and reload the rewards after the selected progression check")
    args = parser.parse_args()
    exe = args.scummvm.resolve(strict=True)
    cd = args.cd.resolve(strict=True)
    support = args.extrapath.resolve(strict=True)
    saved_bytes = args.save.read_bytes()
    saved_room = saved_bytes.splitlines()[1:2]
    from_keysafe = args.check_diasafe and saved_room == [b"R07"]
    from_keysafe2 = args.check_fourdl2 and saved_room == [b"R13"]
    from_voice = args.check_keysafe2 or (args.check_fourdl2 and not from_keysafe2)
    from_fourdl2 = args.check_harnesk and saved_room == [b"R12"]
    from_handdry = args.check_clock and saved_room == [b"R24"]
    with_fourdl2 = from_fourdl2 or (b'"FOURDL2": 0' in saved_bytes and
                                    (args.check_handdry or from_handdry or args.check_radio))
    if args.check_persistence and not (args.check_clock or args.check_keybox or args.check_liberty
                                       or args.check_keychain or from_keysafe or args.check_voice
                                       or args.check_keysafe2 or args.check_fourdl2 or args.check_harnesk or args.check_handdry or args.check_radio or args.check_amiral or args.check_piano or args.check_pyramid or args.check_blueprint or args.check_balance or args.check_barrel or args.check_head or args.check_jukesafe):
        parser.error("--check-persistence requires a progression check that collects rewards")
    from_keybox = args.check_keysafe or args.check_liberty or args.check_fridge
    from_liberty = args.check_keychain or (args.check_diasafe and not from_keysafe)
    if args.check_head:
        expected_inventory = CLOCK_INVENTORY | STRONGBOX_EXTRAS
    elif args.check_jukesafe:
        expected_inventory = HARNESK_INVENTORY | STRONGBOX_EXTRAS
    elif args.check_barrel:
        expected_inventory = BALANCE_INVENTORY
    elif args.check_pyramid:
        expected_inventory = PIANO_INVENTORY
    elif args.check_radio or args.check_amiral or args.check_piano or args.check_blueprint or args.check_balance:
        expected_inventory = CLOCK_INVENTORY
    elif from_handdry:
        expected_inventory = KEYSAFE2_INVENTORY
    elif args.check_handdry:
        expected_inventory = HARNESK_INVENTORY
    elif from_keysafe2 or args.check_harnesk or args.check_locker:
        expected_inventory = KEYSAFE2_INVENTORY
    elif from_voice:
        expected_inventory = VOICE_INVENTORY
    elif args.check_voice:
        expected_inventory = BRAILLE_INVENTORY
    elif args.check_braille:
        expected_inventory = DIASAFE_INVENTORY
    elif from_keysafe:
        expected_inventory = KEYSAFE_INVENTORY
    elif from_liberty:
        expected_inventory = LIBERTY_INVENTORY
    else:
        expected_inventory = KEYBOX_INVENTORY if from_keybox else EXPECTED_INVENTORY
    key_movie = "FILE2" if args.check_clock and not from_handdry else args.check_key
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
        env.pop("SAFECRACKER_SAVE_CHECKPOINT", None)
        env.pop("SAFECRACKER_RESTORE_ROOM", None)
        env.pop("SAFECRACKER_KEYSAFE_PROBE", None)
        env.pop("SAFECRACKER_LIBERTY_PROBE", None)
        env.pop("SAFECRACKER_FRIDGE_PROBE", None)
        env.pop("SAFECRACKER_KEYCHAIN_PROBE", None)
        env.pop("SAFECRACKER_DIASAFE_PROBE", None)
        env.pop("SAFECRACKER_DIASAFE_FROM_KEYSAFE", None)
        env.pop("SAFECRACKER_BRAILLE_PROBE", None)
        env.pop("SAFECRACKER_VOICE_PROBE", None)
        env.pop("SAFECRACKER_KEYSAFE2_PROBE", None)
        env.pop("SAFECRACKER_FOURDL2_PROBE", None)
        env.pop("SAFECRACKER_FOURDL2_FROM_KEYSAFE2", None)
        env.pop("SAFECRACKER_HARNESK_PROBE", None)
        env.pop("SAFECRACKER_HARNESK_FROM_FOURDL2", None)
        env.pop("SAFECRACKER_HANDDRY_PROBE", None)
        env.pop("SAFECRACKER_LOCKER_PROBE", None)
        env.pop("SAFECRACKER_CLOCK_FROM_HANDDRY", None)
        env.pop("SAFECRACKER_RADIO_PROBE", None)
        env.pop("SAFECRACKER_AMIRAL_PROBE", None)
        env.pop("SAFECRACKER_PIANO_PROBE", None)
        env.pop("SAFECRACKER_PYRAMID_PROBE", None)
        env.pop("SAFECRACKER_BLUEPRINT_PROBE", None)
        env.pop("SAFECRACKER_BALANCE_PROBE", None)
        env.pop("SAFECRACKER_BARREL_PROBE", None)
        env.pop("SAFECRACKER_HEAD_PROBE", None)
        env.pop("SAFECRACKER_JUKESAFE_PROBE", None)
        if args.check_panorama:
            env["SAFECRACKER_PANORAMA_PROBE"] = "1"
        if args.check_sweeper:
            env["SAFECRACKER_SWEEPER_PROBE"] = "1"
        if key_puzzle:
            env[f"SAFECRACKER_{key_puzzle[3]}_PROBE"] = "1"
        if args.check_clock:
            env["SAFECRACKER_CLOCK_PROBE"] = "1"
            if from_handdry:
                env.update(SAFECRACKER_RESTORE_ROOM="R24", SAFECRACKER_CLOCK_FROM_HANDDRY="1")
        if args.check_keybox:
            env["SAFECRACKER_KEYBOX_PROBE"] = "1"
        if args.check_persistence:
            env["SAFECRACKER_SAVE_CHECKPOINT"] = CHECKPOINT_NAME
        if from_keybox:
            env["SAFECRACKER_RESTORE_ROOM"] = "R09"
            for name in ("keysafe", "liberty", "fridge"):
                if getattr(args, f"check_{name}"):
                    env[f"SAFECRACKER_{name.upper()}_PROBE"] = "1"
        if from_liberty:
            env["SAFECRACKER_RESTORE_ROOM"] = "R05"
            env["SAFECRACKER_DIASAFE_PROBE" if args.check_diasafe else "SAFECRACKER_KEYCHAIN_PROBE"] = "1"
        if from_keysafe:
            env.update(SAFECRACKER_RESTORE_ROOM="R07", SAFECRACKER_DIASAFE_PROBE="1", SAFECRACKER_DIASAFE_FROM_KEYSAFE="1")
        if args.check_braille:
            env.update(SAFECRACKER_RESTORE_ROOM="R06", SAFECRACKER_BRAILLE_PROBE="1")
        if args.check_voice:
            env.update(SAFECRACKER_RESTORE_ROOM="R07", SAFECRACKER_VOICE_PROBE="1")
        if args.check_keysafe2:
            env.update(SAFECRACKER_RESTORE_ROOM="R11", SAFECRACKER_KEYSAFE2_PROBE="1")
        if args.check_fourdl2:
            env.update(SAFECRACKER_RESTORE_ROOM="R13" if from_keysafe2 else "R11", SAFECRACKER_FOURDL2_PROBE="1")
            if from_keysafe2:
                env["SAFECRACKER_FOURDL2_FROM_KEYSAFE2"] = "1"
        if args.check_harnesk:
            env.update(SAFECRACKER_RESTORE_ROOM="R12" if from_fourdl2 else "R13", SAFECRACKER_HARNESK_PROBE="1")
            if from_fourdl2:
                env["SAFECRACKER_HARNESK_FROM_FOURDL2"] = "1"
        if args.check_locker:
            (root / "dumps" / "MEDIA-R14").mkdir(parents=True)
            env.update(SAFECRACKER_RESTORE_ROOM="R13", SAFECRACKER_LOCKER_PROBE="1")
        if args.check_handdry:
            env.update(SAFECRACKER_RESTORE_ROOM="R18", SAFECRACKER_HANDDRY_PROBE="1")
        if args.check_radio:
            env.update(SAFECRACKER_RESTORE_ROOM="R34", SAFECRACKER_RADIO_PROBE="1")
        if args.check_amiral:
            env.update(SAFECRACKER_RESTORE_ROOM="R36", SAFECRACKER_AMIRAL_PROBE="1")
        if args.check_piano:
            env.update(SAFECRACKER_RESTORE_ROOM="R44", SAFECRACKER_PIANO_PROBE="1")
        if args.check_pyramid:
            env.update(SAFECRACKER_RESTORE_ROOM="R46", SAFECRACKER_PYRAMID_PROBE="1")
        if args.check_blueprint:
            env.update(SAFECRACKER_RESTORE_ROOM="R55", SAFECRACKER_BLUEPRINT_PROBE="1")
        if args.check_balance:
            env.update(SAFECRACKER_RESTORE_ROOM="R59", SAFECRACKER_BALANCE_PROBE="1")
        if args.check_barrel:
            env.update(SAFECRACKER_RESTORE_ROOM="R58", SAFECRACKER_BARREL_PROBE="1")
        if args.check_head:
            env.update(SAFECRACKER_RESTORE_ROOM="R49", SAFECRACKER_HEAD_PROBE="1")
        if args.check_jukesafe:
            env.update(SAFECRACKER_RESTORE_ROOM="R18", SAFECRACKER_JUKESAFE_PROBE="1")
        timeout = 230 if any((args.check_keychain, args.check_voice, args.check_keysafe2,
                              args.check_harnesk, args.check_handdry, args.check_piano, args.check_pyramid, args.check_balance)) else 210 if args.check_clock else 180
        exit_code, log = run_probe(command, env, root, log_file, timeout=timeout)
        markers = ("RESTORE_PROBE menu input", "RESTORE_PROBE file chooser keyboard input")
        if args.check_head:
            markers += (
                "RESTORE_PROBE live panorama node=5", 'RESTORE_PROBE gGoToRoomList=["R49", "5",',
                '"PYRAMID": 0',
            )
        elif args.check_jukesafe:
            markers += (
                "RESTORE_PROBE live panorama node=15", 'RESTORE_PROBE gGoToRoomList=["R18", "15",',
                '"HARNESK": 0',
            )
        elif args.check_barrel:
            markers += (
                "RESTORE_PROBE live panorama node=65",
                'RESTORE_PROBE gGoToRoomList=["R58", "65",',
                '"8KEYSAFE": 0',
            )
        elif args.check_balance:
            markers += (
                "RESTORE_PROBE live panorama node=24",
                'RESTORE_PROBE gGoToRoomList=["R59", "24",',
                '"BLUEPRNT": 0',
            )
        elif args.check_blueprint:
            markers += (
                "RESTORE_PROBE live panorama node=35",
                'RESTORE_PROBE gGoToRoomList=["R55", "35",',
                '"PYRAMID": 0',
            )
        elif args.check_pyramid:
            markers += (
                "RESTORE_PROBE live panorama node=3",
                'RESTORE_PROBE gGoToRoomList=["R46", "3",',
                '"PIANO": 0',
            )
        elif args.check_piano:
            markers += (
                "RESTORE_PROBE live panorama node=6",
                'RESTORE_PROBE gGoToRoomList=["R44", "6",',
                '"AMIRAL": 0',
            )
        elif args.check_amiral:
            markers += (
                "RESTORE_PROBE live panorama node=4",
                'RESTORE_PROBE gGoToRoomList=["R36", "4",',
                '"RADIO": 0',
            )
        elif from_handdry:
            markers += (
                "RESTORE_PROBE live panorama node=5",
                'RESTORE_PROBE gGoToRoomList=["R24", "5",',
                '"HANDDRY": 0',
            )
        elif args.check_radio:
            markers += (
                "RESTORE_PROBE live panorama node=3",
                'RESTORE_PROBE gGoToRoomList=["R34", "3",',
                '"CLOCK": 0',
            )
        elif args.check_handdry:
            markers += (
                "RESTORE_PROBE live panorama node=15",
                'RESTORE_PROBE gGoToRoomList=["R18", "15",',
                '"HARNESK": 0',
            )
        elif from_fourdl2:
            markers += (
                "RESTORE_PROBE live panorama node=3",
                'RESTORE_PROBE gGoToRoomList=["R12", "3",',
                '"FOURDL2": 0',
            )
        elif from_keysafe2 or args.check_harnesk or args.check_locker:
            markers += (
                "RESTORE_PROBE live panorama node=1",
                'RESTORE_PROBE gGoToRoomList=["R13", "1",',
                '"KEYSAFE2": 0',
            )
        elif from_voice:
            markers += (
                "RESTORE_PROBE live panorama node=8",
                'RESTORE_PROBE gGoToRoomList=["R11", "8",',
                '"VOICE": 0',
            )
        elif args.check_voice:
            markers += (
                "RESTORE_PROBE live panorama node=4",
                'RESTORE_PROBE gGoToRoomList=["R07", "4",',
                '"BRAILLE": 0',
            )
        elif args.check_braille:
            markers += (
                "RESTORE_PROBE live panorama node=4",
                'RESTORE_PROBE gGoToRoomList=["R06", "4",',
                "RESTORE_PROBE gPercentDone=2,",
                '"DIASAFE": 0',
            )
        elif from_keysafe:
            markers += (
                "RESTORE_PROBE live panorama node=13",
                'RESTORE_PROBE gGoToRoomList=["R07", "13",',
                "RESTORE_PROBE gPercentDone=2,",
                '"KEYSAFE": 0',
            )
        elif from_liberty:
            markers += (
                "RESTORE_PROBE live panorama node=9",
                'RESTORE_PROBE gGoToRoomList=["R05", "9",',
                "RESTORE_PROBE gPercentDone=1,2",
                'RESTORE_PROBE gCrackedList=["BLUESAFE": 0, "DARWIN": 0, "KEYBOX": 0, "LIBERTY": 0, "STRONGBX": 0]',
            )
        elif from_keybox:
            markers += (
                "RESTORE_PROBE live panorama node=10",
                'RESTORE_PROBE gGoToRoomList=["R09", "10",',
                "RESTORE_PROBE gPercentDone=1,0",
                'RESTORE_PROBE gCrackedList=["BLUESAFE": 0, "DARWIN": 0, "KEYBOX": 0, "STRONGBX": 0]',
            )
        else:
            markers += (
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
        if args.check_radio:
            markers += ("Loading movie 'RADIO.DXR'", "RADIO_PROBE collected scroll and final piece progress=")
        if from_handdry:
            markers += (
                "Loading movie 'PANELFL1.DXR'", "CLOCK_HANDDRY_PROBE click node=37 hotspot=172",
                "CLOCK_HANDDRY_PROBE observes node=40", "Loading movie 'CLOCK.DXR'",
                "KEYS_PROBE CLOCK collected gInventoryList=",
            )
        if args.check_clock and not from_handdry:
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
        if args.check_persistence:
            markers += ("CHECKPOINT_PROBE native Save shortcut", "CHECKPOINT_PROBE save chooser accepted")
        if args.check_keysafe:
            markers += (
                "KEYSAFE_PROBE click node=13 hotspot=159",
                "Loading movie 'KEYSAFE.DXR'",
                "KEYSAFE_PROBE action=1 selected=Key (room 07; no 3)",
                'KEYSAFE_PROBE after key code20Present=0 progress=1,0 puzzles=["BLUESAFE": 0, "DARWIN": 0, "KEYBOX": 0, "STRONGBX": 0]',
            )
        if args.check_liberty:
            markers += (
                "LIBERTY_PROBE click node=9 hotspot=159",
                "Loading movie 'LIBERTY.DXR'",
                "LIBERTY_PROBE collected key and disc progress=1,2",
            )
        if args.check_fridge:
            markers += (
                "FRIDGE_PROBE click node=3 hotspot=158",
                "Loading movie 'FRIDGE.DXR'",
                "FRIDGE_PROBE release gauge=2 height=68",
                "FRIDGE_PROBE release gauge=3 height=76",
                "FRIDGE_PROBE release gauge=4 height=52",
                "FRIDGE_PROBE collected block and scroll progress=1,4",
            )
        if args.check_keychain:
            markers += (
                "Loading movie 'FRIDGE.DXR'", "FRIDGE_PROBE collected block and scroll progress=1,6",
                "Loading movie 'BLOCKKEY.DXR'", "KEYCHAIN_PROBE collected key 16 progress=",
                "KEYCHAIN_PROBE click node=13 hotspot=159", "Loading movie 'KEYSAFE.DXR'",
                "KEYCHAIN_PROBE KEYSAFE collected rewards progress=",
            )
        if args.check_diasafe:
            markers += (
                "DIASAFE_PROBE click node=4 hotspot=160",
                "Loading movie 'DIASAFE.DXR'",
                "DIASAFE_PROBE collected code piece progress=" if from_keysafe else "DIASAFE_PROBE collected code piece progress=1,4",
            )
        if args.check_braille:
            markers += (
                "BRAILLE_PROBE click node=4 hotspot=163",
                "Loading movie 'BRAILLE.DXR'",
                "BRAILLE_PROBE action=13 frame=4",
                "BRAILLE_PROBE collected key and final piece progress=",
            )
        if args.check_voice:
            markers += (
                "Loading movie 'LETRTRAY.DXR'",
                "VOICE_PROBE collected dictaphone from LETRTRAY",
                "Loading movie 'VOICE.DXR'",
                "VOICE_PROBE collected key, radio note and final piece progress=",
            )
        if args.check_keysafe2:
            markers += (
                "Loading movie 'KEYSAFE2.DXR'",
                "KEYSAFE2_PROBE slots=21,23,25",
                "KEYSAFE2_PROBE collected final piece progress=",
            )
        if args.check_fourdl2:
            markers += (
                "Loading movie 'FOURDL2.DXR'",
                "FOURDL2_PROBE collected final piece progress=",
            )
        if args.check_harnesk:
            markers += ("Loading movie 'HARNESK.DXR'", "HARNESK_PROBE collected key and scroll progress=")
        if args.check_handdry:
            markers += ("Loading movie 'HANDDRY.DXR'", "HANDDRY_PROBE collected scroll progress=")
        if args.check_locker:
            markers += (
                "Loading movie 'LOCKER.DXR'",
                "LOCKER_PROBE selected item=Pieces of codekey and clicked Use",
            )
        if args.check_amiral:
            markers += ("Loading movie 'AMIRAL.DXR'", "AMIRAL_PROBE collected scroll progress=")
        if args.check_piano:
            markers += (
                "Loading movie 'TAPEREC.DXR'", "PIANO_PROBE tape completed the forward sequence",
                "Loading movie 'PIANO.DXR'", "PIANO_PROBE collected cipher and final piece progress=",
            )
        if args.check_pyramid:
            markers += (
                "Loading movie 'PYRAMID.DXR'",
                "PYRAMID_PROBE collected photograph and final piece progress=",
            )
        if args.check_blueprint:
            markers += (
                "Loading movie 'BLUEPRNT.DXR'",
                "BLUEPRINT_PROBE collected cellar scroll progress=",
            )
        if args.check_balance:
            markers += (
                "Loading movie '8KEYSAFE.DXR'", "BALANCE_PROBE first weighing beam=",
                "BALANCE_PROBE second weighing beam=", "BALANCE_PROBE collected heavy key progress=",
            )
        if args.check_barrel:
            markers += (
                "Loading movie 'BARREL.DXR'",
                "BARREL_PROBE collected photograph, bottle and coins progress=",
            )
        if args.check_head:
            markers += ("Loading movie 'HEAD.DXR'", "HEAD_PROBE collected final piece")
        if args.check_jukesafe:
            markers += ("Loading movie 'JUKESAFE.DXR'", "JUKESAFE_PROBE collected final piece")
        items = inventory_names(log, "RESTORE_PROBE gInventoryList=")
        missing = [marker for marker in markers if marker not in log]
        if exit_code or missing or items != expected_inventory:
            raise SystemExit(f"Restore probe failed (exit {exit_code}, missing {missing}, inventory {sorted(items)}).")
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
        if args.check_locker:
            snapshot = root / "dumps" / "MEDIA-R14" / "LOCKER.DXR-MovieScript-0.png"
            if not snapshot.is_file() or not snapshot.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
                raise SystemExit("The test did not capture the cabinet and code pieces.")
        if args.check_persistence:
            room = next(room for active, room in (
                (args.check_head, "R32"), (args.check_jukesafe, "R03"), (args.check_barrel, "R55"), (args.check_balance, "R58"), (args.check_blueprint, "R59"), (args.check_pyramid, "R49"), (args.check_piano, "R46"), (args.check_amiral, "R44"), (args.check_radio, "R36"), (args.check_handdry, "R24"), (args.check_harnesk, "R18"), (args.check_fourdl2, "R12"), (args.check_keysafe2, "R13"), (args.check_voice, "R11"),
                (from_keysafe, "R06"), (args.check_keychain, "R07"), (args.check_clock, "R34"),
                (args.check_liberty, "R05"), (args.check_keybox, "R09"),
            ) if active)
            prior_puzzle = "KEYSAFE2" if from_keysafe2 else "FOURDL2" if with_fourdl2 else None
            if from_handdry:
                prior_puzzle = "HANDDRY and FOURDL2" if with_fourdl2 else "HANDDRY"
            verify_checkpoint(root, command, env, room, prior_puzzle)
    if args.check_braille:
        print("Restore loaded R06 node 4 with all ten items after DIASAFE.")
        print("The game played the dial both ways, opened BRAILLE and collected the key and final-safe piece.")
    if args.check_voice:
        print("The game played the dictaphone, opened VOICE and collected its key, radio note and final-safe piece.")
    if from_keysafe:
        print("Restore loaded R07 node 13 with all eleven items after KEYSAFE.")
    elif from_liberty:
        print("Restore loaded R05 node 9 at 12%, with eleven items and five completed puzzles.")
    if args.check_keychain:
        print("The game retrieved the third key through FRIDGE and BLOCKKEY, opened KEYSAFE and collected its rewards.")
    if args.check_diasafe:
        print("The game used the disc in DIASAFE, played the opening animation and collected the code piece.")
    if from_keybox:
        print("Restore loaded R09 node 10, all nine items and four completed puzzles.")
    if not (from_keybox or from_liberty or from_keysafe or args.check_braille or args.check_voice or from_voice or from_keysafe2 or args.check_harnesk or args.check_handdry or args.check_locker or from_handdry or args.check_radio or args.check_amiral or args.check_piano or args.check_pyramid or args.check_blueprint or args.check_balance or args.check_barrel or args.check_head or args.check_jukesafe):
        print("Restore loaded R01 node 9, the saved orientation, all six items and both completed puzzles.")
    if args.check_keysafe2:
        print("The game inserted and turned the three keys, opened KEYSAFE2 and collected its final-safe piece.")
    if args.check_fourdl2:
        print("The game set the four dials, opened FOURDL2 and collected its final-safe piece.")
    if args.check_harnesk:
        print("The game opened HARNESK on the landing and collected its key and T-1001 scroll.")
    if args.check_handdry:
        print("The game used the R24 key before the dryer stopped and collected the T-1001 scroll.")
    if args.check_locker:
        print("The game displayed the overlapping code pieces inside the R14 medicine cabinet.")
    if args.check_radio:
        print("The game tuned the radio, opened its compartment and collected the scroll and final-safe piece.")
    if args.check_amiral:
        print("The game played the ship dial in both directions and collected the T-1001 scroll.")
    if args.check_piano:
        print("The game played the tape and the melody on the piano, and collected the cipher and final-safe piece.")
    if args.check_pyramid:
        print("The game used the cipher, aligned the pyramid and collected the photograph and final-safe piece.")
    if args.check_blueprint:
        print("The game followed the cellar passage and added the R59 scroll to the T-1001 bundle.")
    if args.check_balance:
        print("The game weighed the keys twice, selected the heavier key and collected it.")
    if args.check_barrel:
        print("The game used the heavy key and collected the photograph, chess clue, bottle and coins.")
    if args.check_head:
        print("The game spent a 3d coin, aligned the face and collected the final-safe piece.")
    if args.check_jukesafe:
        print("The game spent a 50p coin, matched twelve artists to their songs and collected the final-safe piece.")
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
    if args.check_keysafe:
        print("The game reached KEYSAFE in R07 and inserted the key from KEYBOX.")
    if args.check_liberty:
        print("The game opened LIBERTY in R05, reached 12% and collected its key and disc.")
    if args.check_fridge:
        print("The game opened FRIDGE in R21, reached 14% and collected the block and the scroll.")


if __name__ == "__main__":
    main()
