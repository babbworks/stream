"""Tests for the Reader A/B discriminator (Stage D prep, local only).

Run: python3 test_discriminator.py  (stdlib unittest, no network, no
repo writes). Run alongside test_readers.py — the 15 existing tests
must still pass untouched.

Every test runs the same input through BOTH readers and asserts the
same observable outcome, EXCEPT the two documented separations:
  - D2 branching delegation: A admits the second delegator and the
    move; B refuses the second delegation [multi_parent_delegation]
    and then the move [target_outside_scope].
  - D5 over-depth harness-seeded edge: A derives can(P) (its rules do
    not re-check depth at query time); B's walk re-checks depth and
    returns False.
"""

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from discriminator import (  # noqa: E402
    DiscReaderA, DiscReaderB, do_rewrite_in, do_rewrite_is,
    do_rewrite_may, do_rewrite_to, run_rewrite_probes, scenario_d1,
    scenario_d2, scenario_d3, scenario_d4_depth, scenario_d5_overdepth_seed,
    setup,
)
from reader_a import Refusal as ARefusal  # noqa: E402
from reader_b import Refusal as BRefusal  # noqa: E402

READERS = [("A", DiscReaderA), ("B", DiscReaderB)]
REFUSALS = (ARefusal, BRefusal)


class AdmissionTest(unittest.TestCase):
    def test_rw_and_dl_admit_in_both(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                r.genesis()
                r.propose("RW", by="C0")
                r.activate("RW", by="C0")
                r.propose("DL", by="C0")
                r.activate("DL", by="C0")
                self.assertEqual(r.state_report()["Kn"]["active"],
                                 ["DL", "RW"])
                # DL is active but nothing is delegated yet: no can.
                self.assertFalse(r.can(9, "move", 1))

    def test_b_records_can_translation(self):
        r = DiscReaderB()
        r.genesis()
        r.propose("DL", by="C0")
        r.activate("DL", by="C0")
        notes = r.state_report().get("notes", [])
        self.assertTrue(any("can-deleg" in n and "translated" in n
                            for n in notes),
                        f"expected a can-deleg translation note, got {notes}")


class DelegationTest(unittest.TestCase):
    def test_d1_linear_delegation_agrees(self):
        log = []
        for label, cls in READERS:
            with self.subTest(reader=label):
                out = scenario_d1(cls, log)
                self.assertEqual(out["delegate"][0], "accepted")
                self.assertTrue(out["can_before"])
                self.assertEqual(out["move"][0], "accepted")
                # one-use delegated capability: consumed by the move
                self.assertEqual(out["delegate_live_after"], {})
                self.assertFalse(out["can_after"])
                # the root grant is NOT consumed by a delegated use
                self.assertTrue(out["q1_grant_live_after"])
                self.assertEqual(sorted(out["parents_after"]),
                                 [(3, 1), (5, 7), (7, 3)])

    def test_d1_explain_differs_by_design(self):
        log = []
        r_a, names, receipts, _g = setup(DiscReaderA)
        do_rewrite_may(r_a, "delegate", "CQ1", "w-del",
                       delegator=names["Q1"], delegatee=names["P"],
                       action="move", scope=names["R"], depth=2)
        w_a = r_a.explain_can(names["P"], "move", names["R"])
        self.assertEqual(w_a["rule"], "can-deleg")
        r_b, names_b, _, _ = setup(DiscReaderB)
        do_rewrite_may(r_b, "delegate", "CQ1", "w-del",
                       delegator=names_b["Q1"], delegatee=names_b["P"],
                       action="move", scope=names_b["R"], depth=2)
        w_b = r_b.explain_can(names_b["P"], "move", names_b["R"])
        self.assertEqual(w_b["witness_chain"],
                         [names_b["P"], names_b["Q1"]])

    def test_d2_branching_delegation_separates(self):
        """THE discriminator: two delegators for one delegatee+action.
        A admits both and the move; B refuses the second delegation and
        then the move. Same input, different outcome, named mechanism."""
        log = []
        out_a = scenario_d2(DiscReaderA, log)
        out_b = scenario_d2(DiscReaderB, log)
        self.assertEqual(out_a["delegate_q2"][0], "accepted")
        self.assertEqual(out_b["delegate_q2"],
                         ("refused", "multi_parent_delegation"))
        self.assertTrue(out_a["can_R"])
        self.assertFalse(out_b["can_R"])
        self.assertTrue(out_b["can_B"])  # B keeps the Q1 chain (scope B)
        self.assertEqual(out_a["move"][0], "accepted")
        self.assertEqual(out_b["move"], ("refused", "target_outside_scope"))
        self.assertEqual(sorted(out_a["parents_after"]),
                         [(3, 1), (5, 3), (7, 1)])  # C moved B->R
        self.assertEqual(sorted(out_b["parents_after"]),
                         [(3, 1), (5, 3), (7, 3)])  # unchanged

    def test_d3_delegation_cycle_is_harmless_in_both(self):
        log = []
        for label, cls in READERS:
            with self.subTest(reader=label):
                out = scenario_d3(cls, log)
                self.assertEqual(out["delegate_back"][0], "accepted")
                self.assertTrue(out["can_P"])
                self.assertTrue(out["can_Q1"])
                self.assertEqual(out["move"][0], "accepted")

    def test_d4_depth_enforced_at_issuance_in_both(self):
        log = []
        for label, cls in READERS:
            with self.subTest(reader=label):
                out = scenario_d4_depth(cls, log)
                self.assertEqual(out["depth_equal"],
                                 ("refused", "bad_depth"))
                self.assertEqual(out["depth_smaller"][0], "accepted")

    def test_d5_overdepth_seed_separates_query_time_revalidation(self):
        """HARNESS-SEEDED edge (bypasses the delegate guard): depth 99.
        A's rules do not re-check depth at query time, so can holds;
        B's walk re-checks depth, so can fails."""
        log = []
        out_a = scenario_d5_overdepth_seed(DiscReaderA, log)
        out_b = scenario_d5_overdepth_seed(DiscReaderB, log)
        self.assertTrue(out_a["can"])
        self.assertFalse(out_b["can"])

    def test_unauthorized_delegator_refused_in_both(self):
        # Q1 has a root grant only for scope R; delegating scope C's
        # parent R is fine, but a stranger with no grant cannot delegate.
        for label, cls in READERS:
            with self.subTest(reader=label):
                r, names, _, _ = setup(cls)
                with self.assertRaises(REFUSALS) as ctx:
                    do_rewrite_may(r, "delegate", "CP", "u-del",
                                   delegator=names["P"],
                                   delegatee=names["Q1"], action="move",
                                   scope=names["R"], depth=2)
                self.assertEqual(ctx.exception.code,
                                 "delegator_not_authorized")


class RewriteProbeTest(unittest.TestCase):
    def test_all_probes_agree(self):
        """All 19 IN/IS/MAY/TO probes return the same (outcome, code)
        in both readers. The table is the evidence; the per-probe
        assertions below pin the interesting codes."""
        log = []
        rows_a = dict((p, (o, c)) for p, o, c in run_rewrite_probes(DiscReaderA, log))
        rows_b = dict((p, (o, c)) for p, o, c in run_rewrite_probes(DiscReaderB, log))
        self.assertEqual(set(rows_a), set(rows_b))
        for probe in sorted(rows_a):
            with self.subTest(probe=probe):
                self.assertEqual(rows_a[probe], rows_b[probe],
                                 f"probe {probe} differs: "
                                 f"A={rows_a[probe]} B={rows_b[probe]}")

    def test_in_probes(self):
        log = []
        rows = dict((p, (o, c)) for p, o, c in
                    run_rewrite_probes(DiscReaderA, log))
        self.assertEqual(rows["IN into X->C"], ("accepted", ""))
        self.assertEqual(rows["IN out X->C"], ("accepted", ""))
        self.assertEqual(rows["IN into A->C (second parent)"],
                         ("refused", "already_parented"))
        self.assertEqual(rows["IN out A->R (unmatched)"],
                         ("refused", "unmatched_close"))

    def test_is_probes(self):
        log = []
        rows = dict((p, (o, c)) for p, o, c in
                    run_rewrite_probes(DiscReaderA, log))
        self.assertEqual(rows["IS assert height(P)=180"], ("accepted", ""))
        self.assertEqual(rows["IS assert height(P)=190 (conflict)"],
                         ("refused", "conflicting_claim"))
        self.assertEqual(rows["IS assert note(P) x2 (multi)"],
                         ("accepted", ""))
        self.assertEqual(rows["IS supersede height 180->181"],
                         ("accepted", ""))
        self.assertEqual(rows["IS withdraw note"], ("accepted", ""))
        self.assertEqual(rows["IS assert unknown kind"],
                         ("refused", "unknown_kind"))

    def test_may_probes(self):
        log = []
        rows = dict((p, (o, c)) for p, o, c in
                    run_rewrite_probes(DiscReaderA, log))
        self.assertEqual(rows["MAY grant P move scope C"], ("accepted", ""))
        self.assertEqual(rows["MAY revoke by stranger CQ1"],
                         ("refused", "caller_not_bound"))
        self.assertEqual(rows["MAY revoke by holder CP"], ("accepted", ""))
        self.assertEqual(rows["MAY revoke again (spent)"],
                         ("refused", "unknown_occurrence"))

    def test_to_probes(self):
        log = []
        rows = dict((p, (o, c)) for p, o, c in
                    run_rewrite_probes(DiscReaderA, log))
        self.assertEqual(rows["TO transfer 400 (conserves)"],
                         ("accepted", ""))
        self.assertEqual(rows["TO transfer 2000 (insufficient)"],
                         ("refused", "insufficient_funds"))
        self.assertEqual(rows["TO transfer 2^62 (overflow)"],
                         ("refused", "overflow"))
        self.assertEqual(rows["TO transfer cross-unit"],
                         ("refused", "unit_mismatch"))
        self.assertEqual(rows["TO transfer qty 0 (bad operand)"],
                         ("refused", "bad_quantity"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
