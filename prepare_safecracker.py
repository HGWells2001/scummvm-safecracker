"""Prepare the English Safecracker (1997) Windows CD for ScummVM Director."""

import argparse
import hashlib
from pathlib import Path
import shutil
import struct
import sys
import tempfile
import zlib


INSTALLER_SHA256 = "05a1d10cfa8899d49c22ff7e481718f49e7e39559c04f41849887a0ee8d38bdd"
# Destination, decoded size and CRC-32 for the verified English CD.
FILES = (
    ("sc_eng.exe", 1415977, 0xb4fb3209),
    ("SC_DATA/Main_eng.cxt", 4837770, 0x8662b408),
    ("SC_DATA/Main_eng.dxr", 6491010, 0x60b14d2c),
    ("Xtras/DSOUND_R.X32", 52224, 0xcf272f38),
    ("Xtras/FILEIO.X32", 72192, 0x7b22e5c5),
    ("Xtras/KEYPOLL.X32", 85504, 0x6b712ce7),
    ("Xtras/POMLITE.X32", 212480, 0x9d585be5),
    ("Xtras/QTVRW32.X32", 116224, 0x72fae92c),
    ("Xtras/svcoi.x32", 97280, 0xf19ef09a),
    ("Xtras/Timextra.x32", 67584, 0x76ba5e88),
)


def extract(archive, segment, relative_path, size, checksum):
    name = Path(relative_path).name.encode("ascii")
    marker = b"\xff" * 32 + b"\0" + struct.pack("<H", len(name)) + name
    record = archive.index(marker) + len(marker)
    decoded_size, packed_size, segment_number, offset = struct.unpack_from("<4I", archive, record + 4)
    if segment_number != 1 or decoded_size != size:
        raise ValueError(f"Invalid archive record for {relative_path}")

    start = segment + offset
    end = start + packed_size
    if start < segment + 16 or end > len(archive) - 8 or not packed_size:
        raise ValueError(f"Invalid compressed range for {relative_path}")

    # VISE stores a raw DEFLATE stream in byte-swapped 16-bit words.
    packed = bytearray(archive[start:end])
    if packed_size % 2:
        packed.append(0)
    packed[::2], packed[1::2] = packed[1::2], packed[::2]
    decoder = zlib.decompressobj(-15)
    decoded = decoder.decompress(packed, size + 1)
    if not decoder.eof or len(decoded) != size or zlib.crc32(decoded) != checksum:
        raise ValueError(f"Integrity check failed for {relative_path}")
    return decoded


def prepare(source, destination):
    source = source.resolve()
    destination = destination.resolve()
    if destination == source or destination.is_relative_to(source):
        raise ValueError("Choose an output directory outside the CD directory.")
    if destination.exists():
        raise FileExistsError(f"Output directory already exists: {destination}")

    media = source / "MEDIA"
    for relative_path in ("INTRO.MOV", "SHARED.CXT", "R00/R00.MOV"):
        if not (media / relative_path).is_file():
            raise FileNotFoundError(f"Missing CD file: {media / relative_path}")

    installer = source / "sc32inst.exe"
    if installer.stat().st_size != 8542183:
        raise ValueError("Unsupported sc32inst.exe. Expected the verified English retail CD.")
    archive = installer.read_bytes()
    if hashlib.sha256(archive).hexdigest() != INSTALLER_SHA256:
        raise ValueError("Unsupported sc32inst.exe. Expected the verified English retail CD.")

    signature, segment = struct.unpack_from("<4sI", archive, len(archive) - 8)
    if signature != b"ESIV" or archive[segment:segment + 4] != signature:
        raise ValueError("Invalid VISE archive header.")

    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".safecracker-") as temporary:
        ready = Path(temporary) / "game"
        ready.mkdir()
        for relative_path, size, checksum in FILES:
            output = ready / relative_path
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(extract(archive, segment, relative_path, size, checksum))
        shutil.copytree(media, ready / "MEDIA")
        ready.rename(destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="CD folder containing MEDIA and sc32inst.exe")
    parser.add_argument("destination", type=Path, help="New folder for the ScummVM game")
    args = parser.parse_args()
    try:
        prepare(args.source, args.destination)
    except (OSError, ValueError, struct.error, zlib.error) as error:
        print(error, file=sys.stderr)
        return 1
    print(f"ScummVM game directory: {args.destination.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

