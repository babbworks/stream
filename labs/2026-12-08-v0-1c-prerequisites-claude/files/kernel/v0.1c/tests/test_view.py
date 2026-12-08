"""The Reader's view renders every stored log, as text and JSON; label packs hash canonically.

    python3 -I kernel/v0.1c/tests/test_view.py
"""
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "reader"))
import view  # noqa: E402


class Views(unittest.TestCase):
    def test_every_stored_log_renders(self):
        for line in view.STORED.read_text(encoding="utf-8").splitlines():
            vec = json.loads(line)
            with self.subTest(vec["id"]):
                v = view.View(bytes.fromhex(vec["hex"]), vec["labels"])
                text = v.text()
                self.assertIn("preamble", text)
                for r in v.records():
                    json.dumps(r)
                bare = view.View(bytes.fromhex(vec["hex"])).text()     # no labels: kinds and Register indexes
                for label in vec["labels"].values():
                    if ":" in label:
                        self.assertNotIn(label + " ", bare)

    def test_pack_hash_is_canonical(self):
        a = view.make_pack({"2.0.o": "book:ops", "1.0.s": "log:test"})[1]
        b = view.make_pack({"1.0.s": "log:test", "2.0.o": "book:ops"})[1]
        self.assertEqual(a, b)
        self.assertEqual(len(a), 64)


if __name__ == "__main__":
    unittest.main(verbosity=1)
