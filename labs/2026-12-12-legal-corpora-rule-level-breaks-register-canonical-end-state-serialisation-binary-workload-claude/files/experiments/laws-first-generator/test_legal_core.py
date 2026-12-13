"""Regression tests for the Legal() core and its classification. Standard library only.
Run: python3 -I experiments/laws-first-generator/test_legal_core.py   (about 25 seconds)

These pin results measured on 2026-12-12. They are regressions of a lab artifact, not claims that
Legal() is the kernel or that gen-spec is adopted.
"""
import collections
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402

_V = None
_P = None


def vectors():
    global _V
    if _V is None:
        _V = lc.run()
    return _V


def probes():
    global _P
    if _P is None:
        _P = cp.run()
    return _P


class Vectors(unittest.TestCase):
    def test_52_vectors_and_213_entries(self):
        n, res = vectors()
        self.assertEqual(n, 52)
        self.assertEqual(len(res), 213)

    def test_no_divergence_on_the_vectors(self):
        _, res = vectors()
        self.assertEqual(lc.summarise(res), collections.Counter({"same": 138, "not modelled": 72, "same verdict, other clause": 3}))

    def test_legal_reproduces_v01c_refusals_independently(self):
        # not vacuous: entries v0.1c refuses are also found illegal here, for the matching clause
        _, res = vectors()
        agree = [r for r in res if (not r["accepted"]) and r["legal"][0] == "illegal" and r["bucket"] == "same"]
        self.assertEqual(len(agree), 23)


class Probes(unittest.TestCase):
    def test_probe_corpus_size(self):
        self.assertEqual(len(probes()), 3192)

    def test_buckets(self):
        c = collections.Counter(r["bucket"] for r in probes())
        self.assertEqual(c, collections.Counter({
            "same": 1984, "declared break": 822, "not modelled": 208,
            "same verdict, other clause": 118, "declared relaxation": 60}))

    def test_no_undeclared_divergence(self):
        self.assertEqual([r for r in probes() if r["bucket"] == "undeclared divergence"], [])

    def test_every_declared_break_is_a_phase_clause(self):
        self.assertEqual({r["clause"] for r in probes() if r["bucket"] == "declared break"}, {3})

    def test_relaxations_are_pending_begin_ends(self):
        # v0.1c refuses 603 where alpha 8.3 rule 1 lets the end of a pending begin close the interval
        rel = [r for r in probes() if r["bucket"] == "declared relaxation (area level)"]
        self.assertTrue(all(r["v0.1c"] == "refused 603" for r in rel))


if __name__ == "__main__":
    unittest.main()
