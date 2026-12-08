"""Conformance of the v0.1c wire vectors against the reference codec.

    python3 -I kernel/v0.1c/tests/test_wire.py
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "wire"))
import stream_wire as w  # noqa: E402

VECTORS = [json.loads(l) for l in (ROOT / "vectors" / "wire-v0.1c.jsonl").read_text(encoding="utf-8").splitlines() if l]


class Wire(unittest.TestCase):
    def test_vectors_exist(self):
        self.assertGreaterEqual(len([v for v in VECTORS if "items" in v]), 9)
        self.assertGreaterEqual(len([v for v in VECTORS if "expect" in v]), 11)

    def test_encode_matches_bytes(self):
        for v in VECTORS:
            if "items" in v:
                with self.subTest(v["id"]):
                    self.assertEqual(w.encode(v["items"]).hex(), v["hex"])

    def test_decode_matches_entries(self):
        for v in VECTORS:
            if "items" in v:
                with self.subTest(v["id"]):
                    items, entries, register = w.read_log(bytes.fromhex(v["hex"]))
                    self.assertEqual(json.loads(json.dumps(entries)), v["entries"])
                    self.assertEqual(len(register), v["register_size"])
                    self.assertEqual(items[-1]["chain"], v["chain"])

    def test_errors(self):
        for v in VECTORS:
            if "expect" in v:
                with self.subTest(v["id"]):
                    with self.assertRaises(w.WireError) as cm:
                        w.read_log(bytes.fromhex(v["hex"]))
                    self.assertEqual(cm.exception.code, v["expect"]["code"])

    def test_varint_round_trip(self):
        for n in (0, 1, 127, 128, 300, 16383, 16384, 2**32, 2**63 - 1):
            r = w.Reader(w.uvarint(n))
            self.assertEqual(r.uvarint(), n)

    def test_settlement_is_small(self):
        v = next(v for v in VECTORS if v["id"] == "W02")
        self.assertLessEqual(v["entries"][-1]["size"], 4)


if __name__ == "__main__":
    unittest.main(verbosity=1)
