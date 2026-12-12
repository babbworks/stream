"""Regression tests for stage 2 slice 1. Standard library only; they replay logs through the real
v0.1c native kernel (about a minute). Run: python3 -I experiments/laws-first-generator/test_earn_its_bit_kernel.py
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import earn_its_bit_kernel as eb  # noqa: E402

ROWS = None


def rows():
    global ROWS
    if ROWS is None:
        ROWS = eb.measure()
        for r in ROWS:
            r["classification"] = eb.classify(r)
    return ROWS


class Slice1(unittest.TestCase):
    def test_sixteen_positions(self):
        self.assertEqual(len(rows()), 16)

    def test_o_is_earned_only_for_enacted_committed_is_facts(self):
        earned = sorted((r["R"], r["F"], r["S"], r["M"]) for r in rows() if r["classification"].startswith("earned"))
        self.assertEqual(earned, [("is", 0, 0, 0), ("is", 0, 1, 0)])

    def test_is_fact_pattern(self):
        for r in rows():
            if r["R"] != "is":
                continue
            self.assertEqual(r["O0_own"], "accepted")
            if (r["F"], r["M"]) == (0, 0):
                self.assertEqual(r["O1_no_grant"], "refused 705")
                self.assertEqual(r["O1_grant"], "accepted")
            else:
                # pending creation (uncommitted) and reported facts: no authority check, so O twins agree
                self.assertEqual(r["O1_no_grant"], "accepted")

    def test_in_fact_authority_is_over_the_boundary_not_the_subject(self):
        for r in rows():
            if r["R"] != "in":
                continue
            # the O twins always agree: the subject's owner never changes the verdict
            for cond in ("actor_boundary", "root_boundary", "root_boundary_grant"):
                self.assertEqual(r[f"O0_{cond}"], r[f"O1_{cond}"], (r["F"], r["S"], r["M"], cond))
            self.assertEqual(r["O0_actor_boundary"], "accepted")
            self.assertEqual(r["O0_root_boundary_grant"], "accepted")
            # a committed act needs authority over a root-owned boundary; a pending creation does not
            self.assertEqual(r["O0_root_boundary"], "accepted" if r["M"] else "refused 705")


if __name__ == "__main__":
    unittest.main()
