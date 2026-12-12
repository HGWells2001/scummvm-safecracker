import os
import struct
import tempfile
import unittest
from pathlib import Path

from tools.inspect_panorama import lingo_hotspots, read_node, room_rows


def make_atom(tag, payload):
    return struct.pack(">I4s", len(payload) + 8, tag) + payload


class PanoramaTest(unittest.TestCase):
    def test_hotspot_references_link_record_by_identifier(self):
        link = struct.pack(">H10xI40x", 501, 42)
        hotspot = struct.pack(">H2x4sI44x", 73, b"link", 501)
        sample = (
            make_atom(b"pHdr", struct.pack(">I", 17))
            + make_atom(b"pLnk", b"\0\0\0\1" + link)
            + make_atom(b"pHot", b"\0\0\0\1" + hotspot)
        )
        self.assertEqual(read_node(sample), (17, {501: 42}, [(73, "link", 501)]))

    def test_scripted_hotspot_uses_english_main_movie_declarations(self):
        source = 'on initSceneR99\n  set hotSpot71 to [#fileName: "R98", #node: 12, #script: EMPTY]\nend\n'
        with tempfile.TemporaryDirectory() as directory:
            directory = Path(directory)
            (directory / "OTHER.DXR-MovieScript-1.lingo").write_text(source.replace("R98", "R97"), encoding="utf-8")
            (directory / "MAIN_ENG.DXR-MovieScript-1.lingo").write_text(source, encoding="utf-8")
            self.assertEqual(lingo_hotspots(directory), {("R99", 71): {"filename": "R98", "node": "12", "script": ""}})

    @unittest.skipUnless(os.environ.get("SAFECRACKER_CD"), "SAFECRACKER_CD is unset")
    def test_retail_panorama_tracks(self):
        rooms = Path(os.environ["SAFECRACKER_CD"]) / "MEDIA"
        movies = sorted(rooms.glob("R[0-9][0-9]/R[0-9][0-9].MOV"))
        metadata = {("R55", 151): {"filename": "CLOCKMTR"}}
        rows = [row for movie in movies for row in room_rows(movie, metadata)]
        self.assertEqual(len(movies), 34)
        self.assertEqual(len({(room, node) for room, node, *_ in rows}), 497)
        self.assertEqual(sum(row[3] == "link" and bool(row[4]) for row in rows), 1840)
        self.assertIn(("R01", 9, 180, "anim", "", "", "", ""), rows)
        self.assertIn(("R55", 9, 151, "ANIM", "", "", "CLOCKMTR", ""), rows)
