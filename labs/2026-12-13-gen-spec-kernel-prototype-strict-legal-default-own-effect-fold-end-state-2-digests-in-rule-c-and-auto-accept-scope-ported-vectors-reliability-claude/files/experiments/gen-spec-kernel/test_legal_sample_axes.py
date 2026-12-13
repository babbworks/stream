"""Tests for the Legal() terminal-sample fix, the effect audit, the end-state candidate, the one-by-one coordinate check, the refusal map, the axes
analysis and the deferred consequences. Run from the repository root:
python3 -I -m unittest discover -s experiments/legal-sample-axes -p 'test_legal_sample_axes.py'"""
import collections
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402
import end_state as es  # noqa: E402
import end_state_v2 as e2  # noqa: E402
import coords_one_by_one as co  # noqa: E402
import refusal_map as rm  # noqa: E402
import sample_fix as sf  # noqa: E402
import axes_minimal as am  # noqa: E402
import deferred as df  # noqa: E402


def probe_buckets(fix, propose=False, strict=False):
    lc.SAMPLE_ON_TERMINAL, lc.PROPOSE_R5B, lc.STRICT_COORDINATES = fix, propose, strict
    try:
        return collections.Counter(r["bucket"] for r in cp.run())
    finally:
        lc.SAMPLE_ON_TERMINAL, lc.PROPOSE_R5B, lc.STRICT_COORDINATES = True, False, False


class SampleFix(unittest.TestCase):
    def test_declared_breaks_822_to_774_and_32_undeclared(self):
        off, on = probe_buckets(False), probe_buckets(True)
        self.assertEqual((off["declared break"], off["undeclared divergence"]), (822, 0))
        self.assertEqual((on["declared break"], on["undeclared divergence"], on["same"]), (774, 32, 2000))

    def test_the_proposed_row_would_declare_the_32(self):
        p = probe_buckets(True, propose=True)
        self.assertEqual((p["undeclared divergence"], p["proposed declared relaxation (register row not adopted)"]), (0, 32))

    def test_effect_level_audit(self):
        cls, detail = sf.classify_audit(sf.effect_audit())
        self.assertEqual(sum(cls.values()), 472)
        self.assertEqual(cls["effect unchanged"], 218)
        self.assertEqual(cls["changed; v0.1c bug candidate (Legal() allows the reading, v0.1c changes state)"], 50)
        self.assertEqual(sum(v for k, v in cls.items() if k.startswith("changed; declared")), 174)
        self.assertEqual(sum(detail.values()), 50)


class EndStateCandidate(unittest.TestCase):
    def test_the_two_sections_partition_the_state_on_all_52_vector_kernels(self):
        n = 0
        for _name, _data, k in es.vector_kernels():
            c = e2.check(k)
            self.assertTrue(all(c.values()), c)
            n += 1
        self.assertEqual(n, 52)


class OneByOne(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = co.run()

    def test_37_of_48_and_table_b(self):
        r = self.res
        self.assertEqual((r["unadmitted combinations"], r["unadmitted combinations used by at least one probe"]), (37, 29))
        self.assertEqual(r["table B: disagreements total"], 0)
        self.assertEqual(r["probes with an observed candidate"], 3048)

    def test_legal_was_looser_than_the_laws_in_five_coordinates_and_strict_closes_them(self):
        r = self.res
        self.assertEqual(sum(r["the probes Legal() allows on unadmitted combinations, by coordinate (as Legal() was)"].values()), 124)
        self.assertEqual(r["with the laws as a Legal() check (strict coordinates)"]["probes on unadmitted combinations Legal() allows"], [])


class RefusalMap(unittest.TestCase):
    def test_status_counts(self):
        rows = rm.build()
        self.assertEqual(dict(collections.Counter(r["status"] for r in rows)), {"MAPPED": 16, "UNOBSERVED": 11, "UNCOVERED": 9, "SPLIT": 4})
        self.assertEqual({r["code"]: r["status"] for r in rows}[500], "MAPPED")


class SketchCodes(unittest.TestCase):
    def test_init_sketch_one_code_per_clause_holds_for_four_codes_and_fails_for_three(self):
        al = {r["code"]: r["share"] for r in rm.sketch_alignment(rm.build())}
        for code in (500, 704, 705, 707):
            self.assertEqual(al[code], 1.0, code)
        self.assertEqual((al[601], al[603], al[703]), (0.47, 0.77, 0.39))


class Axes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sigs = am.all_signatures()

    def test_behaviour_needs_fewer_bits_than_the_six_axes_state(self):
        single, battery = am.analyse(self.sigs, "single act"), am.analyse(self.sigs, "act and follow-up")
        self.assertEqual((single["dead (M=1, D=1)"], single["live"]), (32, 96))
        self.assertEqual(single["distinct signatures among the live positions (C)"], 17)
        self.assertEqual(battery["distinct signatures among the live positions (C)"], 30)
        self.assertLessEqual(battery["bits needed to separate C classes"], 5)           # the minimality proof is NOT achieved at this resolution

    def test_s_is_distinguished_only_across_two_acts(self):
        single = am.analyse(self.sigs, "single act")["ablation"]["S"]["behaviours that merge if the axis is forgotten"]
        battery = am.analyse(self.sigs, "act and follow-up")["ablation"]["S"]["behaviours that merge if the axis is forgotten"]
        self.assertEqual((single, battery), (0, 2))

    def test_axis_order_is_a_label(self):
        self.assertEqual(am.gen2.axis_order_invariance(am.gen2.chosen_generators())["orders whose content differs"], [])


class Deferred(unittest.TestCase):
    def test_o_earns_at_settlement_for_is_and_to(self):
        rows = df.settlement_table()
        earned = [(r["relation"], r["F"], r["S"]) for r in rows if r["classification"].startswith("earned")]
        self.assertEqual(len(earned), 6)
        self.assertEqual({e[0] for e in earned}, {"is", "to"})

    def test_in_rule_c_evidence(self):
        t = df.inrule_c()
        self.assertEqual((t["t2_o_twins"]["A"]["verdict_differs"], t["t2_o_twins"]["C"]["verdict_differs"], t["t2_o_twins"]["C"]["twin_pairs"]), (0, 8, 12))

    def test_auto_accept_with_ordinary_grants(self):
        a = df.auto_accept()
        self.assertEqual(a["1 no consent held: A (v0.1c) / C"], ["accepted", "refused 705"])
        self.assertEqual(a["2 grant with uses=1: first admission / second admission (C)"], ["accepted", "refused 705"])
        self.assertTrue(a["3 completed admission, then revoke, then another admission"]["completed admission stands"])
        p = a["4 pending admission and its settlement"]
        self.assertEqual(p["grant names the pending cell only, no revoke"]["settlement (C)"], "refused 705")
        self.assertEqual(p["grant names pending and settling cells, no revoke"]["settlement (C)"], "accepted")
        self.assertEqual(p["grant names both, revoked between request and settlement"]["settlement (C)"], "refused 705")


if __name__ == "__main__":
    unittest.main()
