"""The native v0.1c kernel (kernel01c): every vector, bytes in, verdicts and end states out.
No names, no text: identities are Register indexes, quantities are whole steps.

    python3 -I kernel/v0.1c/tests/test_kernel_native.py
"""
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "bridge"))
import v01b_bridge as b  # noqa: E402

FILES = [(s, s.stem) for s in b.SOURCES] + [(HERE / "vectors" / n, n) for n in
                                            ("kernel-v0.1c-anchors.jsonl", "kernel-v0.1c-step2.jsonl",
                                             "kernel-v0.1c-step3.jsonl", "kernel-v0.1c-coverage.jsonl", "kernel-v0.1c-moves.jsonl")]


class Native(unittest.TestCase):
    def test_every_vector(self):
        n = 0
        for src, stem in FILES:
            for line in src.read_text(encoding="utf-8").splitlines():
                vec = json.loads(line)
                key = f"{stem}#{vec['id']}"
                with self.subTest(key):
                    data, wr, verdicts, k = b.native(vec)
                    problems, _ = b.compare(vec, verdicts, None, key, "v0.1c")
                    if not (b.KERNEL_DIVERGENCES.get(key) or b.DIVERGENCES.get(key)):
                        problems += b.native_state_problems(vec, wr, k)
                    self.assertEqual(problems, [])
                    n += 1
        self.assertEqual(n, 52)


if __name__ == "__main__":
    unittest.main(verbosity=1)
