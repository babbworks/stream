"""Tests for stage 1. Standard library only. Run: python3 -I experiments/laws-first-generator/test_phase_relation.py

These pin the computed results of phase_relation.py as regression, and check that the module's
structure matches seed A1's carrier. They do not claim the model is the kernel: it is alpha
section 8 read as written (stipulations P1 to P4 in the module docstring).
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import phase_relation as pr  # noqa: E402


class PhaseRelation(unittest.TestCase):
    def test_phase_bits_are_a1s_carrier_and_names_come_after(self):
        self.assertEqual(sorted(pr.PHASE_BITS), [(0, 0), (0, 1), (1, 0), (1, 1)])
        self.assertEqual([pr.name(p) for p in sorted(pr.PHASE_BITS)], ["sample", "end", "begin", "instant"])

    def test_klein_four_under_xor_with_sample_identity(self):
        for p in pr.PHASE_BITS:
            self.assertEqual(pr.xor(pr.SAMPLE, p), p)
            self.assertEqual(pr.xor(p, p), pr.SAMPLE)
        self.assertEqual(pr.xor(pr.BEGIN, pr.END), pr.INSTANT)

    def test_sample_is_the_identity_of_the_transition_monoid(self):
        self.assertEqual(pr.as_map(("s",)), pr.as_map(()))
        for ev in pr.ALPHABET:
            self.assertEqual(pr.as_map(("s", ev)), pr.as_map((ev,)))
            self.assertEqual(pr.as_map((ev, "s")), pr.as_map((ev,)))

    def test_monoid_size_and_zero(self):
        elems = pr.closure()
        self.assertEqual(len(elems), 19)
        zero = tuple(None for _ in pr.STATES)
        self.assertIn(zero, elems)

    def test_collapse_relations(self):
        self.assertEqual(pr.as_map(("b0", "e0")), pr.as_map(("i0",)))
        self.assertEqual(pr.as_map(("b1", "e1", "st")), pr.as_map(("i1", "st")))
        # an ended pending interval is not the pending instant until behaviourally equal states merge
        self.assertNotEqual(pr.as_map(("b1", "e1")), pr.as_map(("i1",)))

    def test_behavioural_classes(self):
        self.assertEqual(pr.equivalence_classes(),
                         [["B"], ["E"], ["N"], ["P", "PI"], ["PB"], ["Rt", "U"]])

    def test_no_resurrection(self):
        # retired and undone items accept only readings, in either order and at any length
        for st in ("Rt", "U"):
            for ev in pr.ALPHABET:
                if ev != "s":
                    self.assertIsNone(pr.step(st, ev))

    def test_xor_is_a_homomorphism_on_the_interval_fragments(self):
        for evs in (["s", "b0", "e0", "i0"], ["s", "b1", "e1", "i1"]):
            for q in (None, {s: s for s in pr.STATES}):
                n, conf = pr.xor_conflicts(evs, 5, q)
                self.assertGreater(n, 0)
                self.assertEqual(conf, [], evs)

    def test_xor_breaks_exactly_where_modality_changes(self):
        n, conf = pr.xor_conflicts(pr.ALPHABET, 4)
        self.assertEqual(n, 18)
        self.assertEqual(len(conf), 3)
        pairs = []
        for m, v in conf:
            pairs.append(tuple(sorted(" ".join(w) for w in v.values())))
        self.assertIn(("i0", "i1 st"), pairs)
        for _, v in conf:
            words = [w for w in v.values()]
            # every conflict has a word that settles or retires a pending item
            self.assertTrue(any(("st" in w or "rt" in w) for w in words))

    def test_report_is_deterministic(self):
        a = pr.canonical(pr.report())
        b = pr.canonical(pr.report())
        self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()
