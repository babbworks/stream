"""The Reader's view renders every stored log, as text and JSON; label packs hash canonically.

    python3 -I kernel/v0.1c/tests/test_view.py
"""
import json
import sys
import unittest
from unittest.mock import patch
from types import SimpleNamespace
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

    def test_precision_is_exact_and_requires_accepted_step(self):
        amount = 10**50 + 1
        unit = {"id": "1.0.k", "reg": 20, "kind": 6}
        first = {"c": 6, "phase": "instant", "path": "1.0", "slots": {"k": unit, "m": {"steps": amount}}, "extras": {"step": 2}}
        second = {"c": 6, "phase": "instant", "path": "2.0", "slots": {"k": unit, "m": {"steps": amount}}, "extras": {}}
        decoded = ([{"entry": 1}, {"entry": 2}], [{"pos": 1, "facts": [first]}, {"pos": 2, "facts": [second]}], [])
        with patch.object(view.w, "read_log", return_value=decoded):
            reader = view.View(b"")
        records = reader.records({1: SimpleNamespace(accepted=False, code=412, warnings=[]),
                                  2: SimpleNamespace(accepted=True, warnings=[])})
        self.assertIn("precision unavailable", records[0]["m"])
        self.assertIn("precision unavailable", records[1]["m"])
        self.assertIsNone(records[1]["quantity"]["decimal_places"])
        records = reader.records({1: SimpleNamespace(accepted=True, warnings=[]),
                                  2: SimpleNamespace(accepted=True, warnings=[])})
        self.assertEqual(records[1]["m"], "1" + "0" * 48 + ".01")
        self.assertEqual(records[1]["quantity"]["steps"], str(amount))
        self.assertEqual(records[1]["quantity"]["step_source_position"], 1)
        self.assertIn("precision unavailable", reader.records()[1]["m"])

    def test_pack_hash_is_canonical(self):
        a = view.make_pack({"2.0.o": "book:ops", "1.0.s": "log:test"})[1]
        b = view.make_pack({"1.0.s": "log:test", "2.0.o": "book:ops"})[1]
        self.assertEqual(a, b)
        self.assertEqual(len(a), 64)


if __name__ == "__main__":
    unittest.main(verbosity=1)
