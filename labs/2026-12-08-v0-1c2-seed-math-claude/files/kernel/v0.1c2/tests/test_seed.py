"""Attempt A1: the computed tables, their agreement with v0.1c, the other languages,
the label pack and the creation log.

    python3 -I kernel/v0.1c2/tests/test_seed.py
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

A1 = Path(__file__).resolve().parents[1] / "seed" / "a1"
sys.path.insert(0, str(A1))
import seed as s  # noqa: E402

SEED = "0698d3dbb07386f4149b9fc7cf2198180d0a8caf4a756b9301e2f8924650e268"


class Tables(unittest.TestCase):
    def test_seed_hash(self):
        self.assertEqual(s.SEED, SEED)
        self.assertEqual(len(s.CANON), 3517)

    def test_matches_v0_1c(self):
        self.assertEqual(len(s.POSITIONS), 128)
        self.assertEqual(s.WEIGHTS, [64, 32, 16, 8, 2, 1])
        self.assertEqual([m for m in s.MOVES], [(c, c ^ 1, c ^ 8, c & ~16) for c in range(128)])
        self.assertEqual(len(s.ELEMENTS), 8)
        self.assertEqual(len(s.CONTINUATIONS), 768)
        self.assertEqual(sorted({m[0] & 0x66 for _, m in s.STEMS}), sorted({c & 0x66 for c in range(128)}))
        self.assertTrue(all(len(m) == 8 for _, m in s.STEMS))
        self.assertEqual(s.ENTRY_TYPES, 512)

    def test_every_step_traced(self):
        self.assertEqual([r["step"] for r in s.TRACE], [f"S{i}" for i in range(10)])


class Languages(unittest.TestCase):
    def run_bin(self, cmd):
        return subprocess.run(cmd, check=True, capture_output=True).stdout

    @unittest.skipUnless(shutil.which("cc"), "no C compiler")
    def test_c_same_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            exe = Path(d) / "seed_c"
            subprocess.run(["cc", "-O2", "-std=c99", "-o", str(exe), str(A1 / "seed.c")], check=True)
            self.assertEqual(hashlib.sha256(self.run_bin([str(exe)])).hexdigest(), SEED)

    @unittest.skipUnless(shutil.which("nasm") and shutil.which("ld"), "no nasm or ld")
    def test_assembly_same_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            obj, exe = Path(d) / "seed.o", Path(d) / "seed_asm"
            subprocess.run(["nasm", "-f", "elf64", str(A1 / "seed.asm"), "-o", str(obj)], check=True)
            subprocess.run(["ld", "-o", str(exe), str(obj)], check=True)
            self.assertEqual(hashlib.sha256(self.run_bin([str(exe)])).hexdigest(), SEED)


class Names(unittest.TestCase):
    def test_label_pack(self):
        import labels
        report = "\n".join(labels.report())
        self.assertIn("duplicate cell names: none", report)
        self.assertIn("stem or root names reused as verbs: none", report)
        self.assertEqual(len(labels.levels["N7 stems"]), 16)
        self.assertEqual(len(labels.levels["N6 roots"]), 8)
        self.assertNotIn(SEED, json.dumps(labels.levels))      # names never feed the seed


class Creation(unittest.TestCase):
    def test_creation_log_decodes(self):
        import creation_log as cl
        self.assertEqual(len(cl.ENTRIES), 11)
        self.assertEqual(cl.ITEMS[0]["kernel"], SEED)
        genesis = cl.ENTRIES[0]["facts"][0]["extras"]["genesis"]
        self.assertEqual(genesis["seed"], SEED)


if __name__ == "__main__":
    unittest.main(verbosity=1)
