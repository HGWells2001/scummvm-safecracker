"""Regression tests for the VISE extraction helper and optional retail CD."""

import hashlib
import os
from pathlib import Path
import struct
import unittest
import zlib

from prepare_safecracker import FILES, INSTALLER_SHA256, extract


def fixture(payload, *, segment_number=1, offset=16, size=None):
    name = b"fixture.bin"
    marker = b"\xff" * 32 + b"\0" + struct.pack("<H", len(name)) + name
    compressor = zlib.compressobj(wbits=-15)
    compressed = compressor.compress(payload) + compressor.flush()
    packed = bytearray(compressed)
    if len(packed) % 2:
        packed.append(0)
    packed[::2], packed[1::2] = packed[1::2], packed[::2]

    segment = 256
    catalog = marker + b"\0" * 4 + struct.pack(
        "<4I", len(payload) if size is None else size,
        len(packed), segment_number, offset,
    )
    header = b"ESIV" + b"\0" * 12
    footer = struct.pack("<4sI", b"ESIV", segment)
    return catalog.ljust(segment, b"\0") + header + packed + footer, segment


class ExtractTest(unittest.TestCase):
    payload = b"Safecracker VISE test fixture"

    def decode(self, archive, segment, checksum=None):
        if checksum is None:
            checksum = zlib.crc32(self.payload)
        return extract(archive, segment, "dir/fixture.bin", len(self.payload), checksum)

    def test_extracts_bytes(self):
        archive, segment = fixture(self.payload)
        self.assertEqual(self.decode(archive, segment), self.payload)

    def test_rejects_bad_record(self):
        for options in ({"segment_number": 2}, {"size": 1}):
            with self.subTest(options=options):
                archive, segment = fixture(self.payload, **options)
                with self.assertRaisesRegex(ValueError, "Invalid archive record"):
                    self.decode(archive, segment)

    def test_rejects_bad_range(self):
        for offset in (15, 4096):
            with self.subTest(offset=offset):
                archive, segment = fixture(self.payload, offset=offset)
                with self.assertRaisesRegex(ValueError, "Invalid compressed range"):
                    self.decode(archive, segment)

    def test_rejects_crc_mismatch(self):
        archive, segment = fixture(self.payload)
        with self.assertRaisesRegex(ValueError, "Integrity check failed"):
            self.decode(archive, segment, zlib.crc32(self.payload) ^ 1)

    @unittest.skipUnless(os.environ.get("SAFECRACKER_CD"), "SAFECRACKER_CD is unset")
    def test_verified_retail_installer(self):
        installer = Path(os.environ["SAFECRACKER_CD"]) / "sc32inst.exe"
        archive = installer.read_bytes()
        self.assertEqual(hashlib.sha256(archive).hexdigest(), INSTALLER_SHA256)
        magic, segment = struct.unpack_from("<4sI", archive, len(archive) - 8)
        self.assertEqual(magic, b"ESIV")
        self.assertEqual(archive[segment:segment + 4], magic)
        for path, size, crc in FILES:
            with self.subTest(path=path):
                decoded = extract(archive, segment, path, size, crc)
                self.assertEqual(len(decoded), size)
                self.assertEqual(zlib.crc32(decoded), crc)


if __name__ == "__main__":
    unittest.main()
