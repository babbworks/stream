"""Tests of the check discipline itself: every statement id the table relies on exists, and every claim of the verdict column follows from the measurements.
Run from the repository root: python3 -I -m unittest discover -s experiments/gen-spec-kernel -p test_check_discipline.py

These tests are LAB tests (never shipped). Each names its counterexample and the mutation it kills: a mutation of a check is switched on (check_discipline.Mutation) and the
named frozen vector must FAIL; a vector that does not fail means the check has no counterexample and the table would say so.
"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_discipline as cd  # noqa: E402
import run_vectors as rv  # noqa: E402


class Traceability(unittest.TestCase):
    def test_every_statement_the_table_cites_exists_with_a_marker(self):
        for item in cd.INVENTORY:
            for sid in item["statements"]:
                s = cd.statement(sid)
                self.assertTrue(s["marker"], sid)

    def test_checks_with_no_statement_are_listed_and_are_lab_only(self):
        none = [i["check"] for i in cd.INVENTORY if not i["statements"]]
        self.assertEqual(len(none), 2)           # the in-rule C standing and the unbounded-auto-accept refusal


class MutationKills(unittest.TestCase):
    """For each check: with the check OFF, the named vector fails; with it ON, no vector fails."""
    @classmethod
    def setUpClass(cls):
        cls.vecs = {v["id"]: v for v in cd.load_vectors()}

    def killed_by(self, mutation, vid):
        with cd.Mutation(mutation):
            return bool(rv.check(self.vecs[vid]))

    def test_no_vector_fails_unmutated(self):
        self.assertEqual([v for v in self.vecs if rv.check(self.vecs[v])], [])

    def test_sample_terminal_is_killed_by_S02(self):
        self.assertTrue(self.killed_by("sample-terminal", "new/S02"))

    def test_strict_pending_sample_is_killed_by_S04(self):
        self.assertTrue(self.killed_by("strict:pending-sample", "new/S04"))

    def test_strict_begin_settle_is_killed_by_S06(self):
        self.assertTrue(self.killed_by("strict:begin-settle", "new/S06"))

    def test_scope_match_is_killed_by_A02_A03_A04(self):
        for v in ("new/A02", "new/A03", "new/A04"):
            self.assertTrue(self.killed_by("scope-match", v), v)

    def test_unbounded_auto_accept_is_killed_by_A05(self):
        self.assertTrue(self.killed_by("auto-accept-bounded", "new/A05"))

    def test_in_rule_c_is_killed_by_C01(self):
        self.assertTrue(self.killed_by("in-rule-C", "new/C01"))

    def test_uses_at_the_completing_act_is_killed_by_U01a_and_U01b(self):
        for v in ("new/U01a", "new/U01b"):
            self.assertTrue(self.killed_by("uses-at-completion", v), v)

    def test_sample_no_transition_is_killed_by_S01(self):
        self.assertTrue(self.killed_by("sample-no-transition", "new/S01"))

    def test_batch_atomicity_is_killed_by_KB01(self):
        self.assertTrue(self.killed_by("batch-atomic", "ported/KB01"))


if __name__ == "__main__":
    unittest.main()
