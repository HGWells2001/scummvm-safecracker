"""Read the navigation and interactive hotspots of the retail Safecracker CD."""

import argparse
import csv
import re
import struct
import sys
from pathlib import Path


def atoms(data):
    """Yield the tag and payload of each atom in one QuickTime container."""
    offset = 0
    while offset < len(data):
        if len(data) - offset < 8:
            raise ValueError("Truncated QuickTime atom header")
        size, tag = struct.unpack_from(">I4s", data, offset)
        header_size = 8
        if size == 1:
            if len(data) - offset < 16:
                raise ValueError("Truncated QuickTime extended atom header")
            size = struct.unpack_from(">Q", data, offset + 8)[0]
            header_size = 16
        elif size == 0:
            size = len(data) - offset
        if size < header_size or offset + size > len(data):
            raise ValueError(f"Invalid size for QuickTime atom {tag!r}")
        yield tag, data[offset + header_size:offset + size]
        offset += size


def atom(data, tag):
    for kind, payload in atoms(data):
        if kind == tag:
            return payload
    raise ValueError(f"Missing QuickTime atom {tag!r}")


def pano_samples(data):
    movie = atom(data, b"moov")
    for tag, track in atoms(movie):
        if tag != b"trak":
            continue
        media = atom(track, b"mdia")
        if atom(media, b"hdlr")[8:12].tobytes().lower() == b"stpn":
            table = atom(atom(media, b"minf"), b"stbl")
            break
    else:
        raise ValueError("No QuickTime panorama track")

    chunk_table = atom(table, b"stco")
    size_table = atom(table, b"stsz")
    chunks = struct.unpack_from(">I", chunk_table, 4)[0]
    size, sample_count = struct.unpack_from(">II", size_table, 4)
    if chunks != sample_count:
        raise ValueError("Expected one panorama sample per chunk")
    offsets = struct.unpack_from(f">{chunks}I", chunk_table, 8)
    sizes = [size] * chunks if size else struct.unpack_from(f">{chunks}I", size_table, 12)
    for offset, size in zip(offsets, sizes):
        if not size or offset + size > len(data):
            raise ValueError("Panorama sample outside the movie")
        yield data[offset:offset + size]


def records(payload, size):
    count = struct.unpack_from(">H", payload, 2)[0]
    if len(payload) != 4 + count * size:
        raise ValueError("Unexpected panorama table size")
    return range(4, len(payload), size)


def read_node(sample):
    entries = dict(atoms(sample))
    node = struct.unpack_from(">I", entries[b"pHdr"])[0]
    links = {}
    if b"pLnk" in entries:
        table = entries[b"pLnk"]
        for offset in records(table, 56):
            link, destination = struct.unpack_from(">H10xI", table, offset)
            links[link] = destination
    hotspots = []
    if b"pHot" in entries:
        table = entries[b"pHot"]
        for offset in records(table, 56):
            hotspot, kind, reference = struct.unpack_from(">H2x4sI", table, offset)
            hotspots.append((hotspot, kind.decode("ascii"), reference))
    return node, links, hotspots


SCENE = re.compile(r"^on initScene(R\d{2})\b", re.IGNORECASE | re.MULTILINE)
HOTSPOT = re.compile(r"^\s*set hotSpot(\d+) to \[(.*)\]$", re.IGNORECASE | re.MULTILINE)
PROPERTY = re.compile(r'#(fileName|node|script): (?:"([^"]*)"|(\d+|EMPTY))', re.IGNORECASE)


def lingo_hotspots(directory):
    scenes = {}
    if directory is None:
        return scenes
    for path in sorted(directory.glob("MAIN_ENG.DXR-MovieScript-*.lingo")):
        source = path.read_text(encoding="utf-8", errors="replace")
        scene = SCENE.search(source)
        if not scene:
            continue
        for identifier, declaration in HOTSPOT.findall(source):
            properties = {}
            for name, quoted, literal in PROPERTY.findall(declaration):
                properties[name.lower()] = quoted or (literal if literal.upper() != "EMPTY" else "")
            key = scene[1].upper(), int(identifier)
            if key in scenes and scenes[key] != properties:
                raise ValueError(f"Conflicting Lingo declarations for {key}")
            scenes[key] = properties
    return scenes


def room_rows(path, metadata):
    room = path.stem.upper()
    seen = set()
    for sample in pano_samples(memoryview(path.read_bytes())):
        node, links, hotspots = read_node(sample)
        if node in seen:
            raise ValueError(f"Duplicate panorama node {room}:{node}")
        seen.add(node)
        if not hotspots:
            yield room, node, "", "", "", "", "", ""
        for hotspot, kind, reference in hotspots:
            destination_room = destination_node = media = handler = ""
            action = kind.lower()
            if action == "link" and reference in links:
                destination_room, destination_node = room, links[reference]
            elif action in {"anim", "cmov", "cnod", "navg", "soun", "stil"}:
                properties = metadata.get((room, hotspot), {})
                target = properties.get("filename", "")
                handler = properties.get("script", "")
                if action == "cmov" and re.fullmatch(r"R\d{2}", target, re.IGNORECASE):
                    destination_room = target.upper()
                    destination_node = properties.get("node", "")
                elif action == "cnod" and properties.get("node"):
                    destination_room, destination_node = room, properties["node"]
                else:
                    media = target
            yield room, node, hotspot, kind, destination_room, destination_node, media, handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cd", type=Path, help="directory containing MEDIA from the Windows CD")
    parser.add_argument("--lingo", type=Path, help="optional directory with local MAIN_ENG.DXR Lingo dumps")
    parser.add_argument("--room", type=str.upper, help="restrict to one room, such as R01")
    args = parser.parse_args()
    media = args.cd / "MEDIA"
    if not media.is_dir():
        parser.error(f"MEDIA directory not found under {args.cd}")
    if args.lingo and not args.lingo.is_dir():
        parser.error(f"Lingo dump directory not found: {args.lingo}")
    rooms = [p for p in sorted(media.iterdir()) if p.is_dir() and re.fullmatch(r"R\d{2}", p.name, re.IGNORECASE)]
    if args.room:
        rooms = [p for p in rooms if p.name.upper() == args.room]
    if not rooms:
        parser.error("No matching room directories found")

    writer = csv.writer(sys.stdout, dialect="excel-tab", lineterminator="\n")
    metadata = lingo_hotspots(args.lingo)
    writer.writerow(["room", "node", "hotspot", "kind", "destination_room", "destination_node", "media", "handler"])
    for room in rooms:
        path = next((p for p in room.iterdir() if p.name.upper() == room.name.upper() + ".MOV"), room / f"{room.name}.MOV")
        try:
            writer.writerows(room_rows(path, metadata))
        except (OSError, ValueError, KeyError, struct.error) as error:
            parser.exit(1, f"{path}: {error}\n")


if __name__ == "__main__":
    main()
