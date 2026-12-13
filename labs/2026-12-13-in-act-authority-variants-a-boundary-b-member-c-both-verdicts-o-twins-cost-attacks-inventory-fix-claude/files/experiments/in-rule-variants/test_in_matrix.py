"""Regression tests for the in-act variant measurements (measured 2026-12-13). Standard library only.
Run: python3 -I -m unittest discover -s experiments/in-rule-variants -p test_in_matrix.py

They pin results of a lab artifact. Nothing here adopts a rule: the in-act authority decision is the owner's.
"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report as rp  # noqa: E402
import earn_slice2 as s2  # noqa: E402
import variant_kernel as vk  # noqa: E402

_T = None


def T():
    global _T
    if _T is None:
        _T = rp.tables()
    return _T


class Variants(unittest.TestCase):
    def test_situations_and_agreement_with_patched_kernel(self):
        t = T()["t1_vs_v01c"]
        self.assertEqual(t["situations"], 36)
        for v in "ABC":
            self.assertEqual(t[v]["Legal() agrees with its patched kernel"], 36, v)

    def test_variant_a_is_v01c(self):
        # A is v0.1c itself: the patched kernel of A equals the unchanged one, and Legal(A) matches it everywhere
        self.assertEqual(T()["t1_vs_v01c"]["A"], {"same": 36, "Legal() agrees with its patched kernel": 36})

    def test_b_and_c_divergences_from_v01c(self):
        t = T()["t1_vs_v01c"]
        self.assertEqual(t["B"]["same"], 20)
        self.assertEqual(t["B"]["looser: v0.1c refuses, variant accepts"], 8)
        self.assertEqual(t["B"]["tighter: v0.1c accepts, variant refuses"], 8)
        self.assertEqual(t["C"]["same"], 28)
        self.assertEqual(t["C"]["tighter: v0.1c accepts, variant refuses"], 8)
        self.assertNotIn("looser: v0.1c refuses, variant accepts", t["C"])      # C is never looser than v0.1c

    def test_c1_is_c_with_no_new_check(self):
        # the minimal patch (retarget the kernel's own O=1 branch for in acts from the boundary to the member) is rule C
        t = T()
        self.assertEqual(t["t1_vs_v01c"]["C1 verdicts equal C (the no-new-check patch)"], 36)
        a, c1 = t["t3_cost"]["A"], t["t3_cost"]["C1"]
        self.assertEqual(c1["O0"]["kernel_owns_calls_mean"], a["O0"]["kernel_owns_calls_mean"])
        self.assertEqual(c1["O1"]["kernel_owns_calls_mean"], a["O1"]["kernel_owns_calls_mean"])
        self.assertGreater(t["t3_cost"]["C"]["O0"]["kernel_owns_calls_mean"], c1["O0"]["kernel_owns_calls_mean"])

    def test_o_twins(self):
        t = T()["t2_o_twins"]
        self.assertEqual([t[v]["verdict_differs"] for v in "ABC"], [0, 12, 8])
        self.assertTrue(all(t[v]["twin_pairs"] == 12 for v in "ABC"))

    def test_attacks(self):
        a = T()["t4_attacks"]
        k = "admit foreign member to own boundary (P places Q's member in P's boundary, no grant)"
        self.assertEqual(a[k], {"A": "accepted", "B": "refused 705", "C": "refused 705"})
        k = "place own member in foreign boundary (P's member into Q's boundary, no grant)"
        self.assertEqual(a[k], {"A": "refused 705", "B": "accepted", "C": "refused 705"})
        k = "grant over member only: foreign member, foreign boundary"
        self.assertEqual(a[k], {"A": "refused 705", "B": "accepted", "C": "refused 705"})
        k = "grant over both: foreign member, foreign boundary"
        self.assertEqual(set(a[k].values()), {"accepted"})

    def test_pending_is_unchecked_and_settlement_decides(self):
        t = T()["t4_pending_settlement"]
        self.assertEqual(t["scenarios"], 27)
        for v in "ABC":
            self.assertTrue(all(key.startswith("pend accepted") for key in t[v]), v)   # the pending act is never refused

    def test_withdrawal_is_variant_independent(self):
        for r in T()["t4_withdraw_D1"]:
            self.assertEqual({r["withdraw_A"], r["withdraw_B"], r["withdraw_C"]}.__len__(), 1, r)

    def test_cost_min_grants(self):
        t = T()["t3_cost"]
        self.assertEqual([t[v]["grants_total"] for v in "ABC"], [6, 6, 12])
        self.assertEqual(t["A"]["min_grants_to_accept"]["B:P M:Q"], 0)      # A admits a foreign member to an own boundary free
        self.assertEqual(t["B"]["min_grants_to_accept"]["B:Q M:P"], 0)      # B lets an own member into a foreign boundary free


class KernelPatch(unittest.TestCase):
    def test_patch_refuses_a_drifted_source(self):
        text = vk.SRC.read_text(encoding="utf-8")
        self.assertEqual(text.count(vk.BOUNDARY), 1)
        self.assertEqual(text.count(vk.O_IN), 1)

    def test_the_repository_kernel_is_untouched(self):
        import subprocess
        out = subprocess.run(["git", "-C", str(vk.ROOT), "status", "--porcelain", "kernel/"], capture_output=True, text=True).stdout
        self.assertEqual(out.strip(), "")


class Slice2(unittest.TestCase):
    def test_positions_and_classification(self):
        rows = s2.measure()
        for r in rows:
            r["classification"] = s2.classify(r)
        self.assertEqual(len(rows), 12)
        self.assertTrue(all(r["O0_own"] == "accepted" for r in rows))
        earned = {(r["relation"], r["D"], r["F"], r["M"]) for r in rows if r["classification"].startswith("earned")}
        self.assertEqual(earned, {("to", 0, 0, 0), ("to", 0, 1, 0), ("in", 1, 0, 0), ("is", 1, 0, 0), ("may", 1, 0, 0), ("to", 1, 0, 0)})
        none = {(r["relation"], r["D"], r["F"], r["M"]) for r in rows if r["classification"].startswith("no consequence")}
        self.assertEqual(none, {("may", 0, 0, 0), ("may", 0, 0, 1), ("may", 0, 1, 0), ("may", 0, 1, 1), ("to", 0, 0, 1), ("to", 0, 1, 1)})


if __name__ == "__main__":
    unittest.main()
