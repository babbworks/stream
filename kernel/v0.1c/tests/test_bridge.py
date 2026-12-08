"""The v0.1b kernel vectors, re-encoded in the v0.1c wire, give the same verdicts and end states
(apart from the declared divergences), and the stored bytes are reproduced exactly.

    python3 -I kernel/v0.1c/tests/test_bridge.py
"""
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "bridge"))
import v01b_bridge as b  # noqa: E402

STORED = {json.loads(l)["id"]: json.loads(l) for l in b.OUT.read_text(encoding="utf-8").splitlines() if l}


class Bridge(unittest.TestCase):
    def test_every_vector_carried(self):
        n = 0
        for src in b.SOURCES:
            for line in src.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                vec = json.loads(line)
                key = f"{src.stem}#{vec['id']}"
                with self.subTest(key):
                    data, wr, verdicts, reader = b.bridge(vec)
                    problems, diverged = b.compare(vec, verdicts, reader, key)
                    self.assertEqual(problems, [])
                    self.assertEqual(len(diverged), 1 if key in b.DIVERGENCES else 0)
                    vid = ("K-" if src.stem == "core-v0.1b" else "KX-") + vec["id"]
                    self.assertEqual(STORED[vid]["hex"], data.hex())
                    n += 1
        self.assertEqual(n, len(STORED))


    def test_v01c_kernel(self):
        """The same vectors through the v0.1c kernel step (stream01c): X01 now accepted (d-061)."""
        for src in b.SOURCES:
            for line in src.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                vec = json.loads(line)
                key = f"{src.stem}#{vec['id']}"
                with self.subTest(key):
                    data, wr, verdicts, reader = b.bridge(vec, "v0.1c")
                    problems, _ = b.compare(vec, verdicts, reader, key, "v0.1c")
                    self.assertEqual(problems, [])

    def test_anchor_vectors(self):
        self._run("kernel-v0.1c-anchors.jsonl")

    def test_step2_vectors(self):
        """Amendments, deference, contexts and batch modes (KG, KD, KC, KB)."""
        self._run("kernel-v0.1c-step2.jsonl")

    def test_identity_mode(self):
        """Every vector through the v0.1c kernel with no labels: identities are kind and Register index only."""
        files = [(s, s.stem) for s in b.SOURCES] + [(HERE / "vectors" / n, n) for n in
                                                    ("kernel-v0.1c-anchors.jsonl", "kernel-v0.1c-step2.jsonl")]
        for src, stem in files:
            for line in src.read_text(encoding="utf-8").splitlines():
                vec = json.loads(line)
                key = f"{stem}#{vec['id']}"
                with self.subTest(key):
                    data, wr, verdicts, reader = b.bridge(vec, "v0.1c", identity=True)
                    problems, _ = b.compare(vec, verdicts, reader, key, "v0.1c", wr.tokens)
                    self.assertEqual(problems, [])

    def _run(self, name):
        for line in (HERE / "vectors" / name).read_text(encoding="utf-8").splitlines():
            vec = json.loads(line)
            with self.subTest(vec["id"]):
                data, wr, verdicts, reader = b.bridge(vec, "v0.1c")
                problems, _ = b.compare(vec, verdicts, reader, name + "#" + vec["id"], "v0.1c")
                self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main(verbosity=1)
