"""Tests for the F-bit variants, the attack cases, the monotonicity probe and the invariance audit. Run from the repo root:
python3 -I -m unittest discover -s experiments/fbit-variants -p 'test_fbit.py'"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import fbit_attacks as fa  # noqa: E402
import invariance_audit as ia  # noqa: E402
import monotone_probe as mp  # noqa: E402


def vector_buckets(var):
    lc.F_VARIANT = var
    try:
        _, vec = lc.run()
    finally:
        lc.F_VARIANT = "a"
    import collections
    return collections.Counter(r["bucket"] for r in vec)


class FVariants(unittest.TestCase):
    def test_a_reproduces_the_earlier_lab(self):
        b = vector_buckets("a")
        self.assertEqual((b["same"], b["same verdict, other clause"], b["not modelled"], b["open (decision pending)"]), (138, 3, 72, 0))

    def test_b_and_c_differ_on_exactly_the_forged_vector(self):
        for v in ("b", "c"):
            b = vector_buckets(v)
            self.assertEqual((b["same"], b["open (decision pending)"], b["undeclared divergence"]), (137, 1, 0))

    def test_default_variant_is_a(self):
        self.assertEqual(lc.F_VARIANT, "a")


class Attacks(unittest.TestCase):
    def test_lost_src_becomes_enacted_authority_under_b_and_c_only(self):
        rows = {r["scenario"]: r for r in fa.run_all()[0]}
        r = rows["reported grant used enacted: reported label, src lost (forged)"]
        self.assertEqual(r["a"]["grant"], "refused 701")
        for v in ("b", "c"):
            self.assertEqual((r[v]["grant"], r[v]["live grants"]), ("accepted", 1))

    def test_stratum_clause_refuses_every_crossing_continuation_in_all_variants(self):
        rows = {r["scenario"]: r for r in fa.run_all()[0]}
        r = rows["enacted settlement of a reported pending, no crossing link"]
        for v in ("a", "b", "c"):
            self.assertEqual(r[v]["enacted settlement citing it"], "refused 601")

    def test_board_attacks_are_refused_in_every_variant_except_a_harmless_label_forgery(self):
        for r in fa.run_all()[1]:
            if "control" in r["case"]:
                self.assertEqual([r[v] for v in "abc"], ["legal"] * 3)
            elif r["case"] == "enacted label but src present, on a REPORTED board":
                self.assertTrue(r["a"].startswith("illegal") and r["b"] == "legal" and r["c"] == "legal")
            else:
                for v in "abc":
                    self.assertTrue(r[v].startswith("illegal"), (r["case"], v, r[v]))


class Invariance(unittest.TestCase):
    def test_independent_tracks_commute(self):
        res = ia.audit()
        self.assertEqual((res["interleavings run"], res["interleavings equal to baseline"], res["failures"]), (30, 30, []))

    def test_connected_payments_do_not(self):
        res = ia.audit()
        self.assertTrue(all(c["changed"] for c in res["controls"]))


class Monotone(unittest.TestCase):
    def test_chain_state_automaton_is_acyclic(self):
        a = mp.automaton_check()
        self.assertEqual(a["states on a cycle"], [])
        self.assertEqual(a["terminal states"], ["Rt", "U"])


if __name__ == "__main__":
    unittest.main()
