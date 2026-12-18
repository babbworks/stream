"""Tests for gen-2, the phase laws, the draft-table comparison and the 64-pair earn-its-bit measurement.
Run from the repository root: python3 -I -m unittest discover -s experiments/generator-phase -p 'test_generator_phase.py'"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen2  # noqa: E402
import phase_laws as pl  # noqa: E402
import settle_vs_draft as sd  # noqa: E402
import earn_o64 as eo  # noqa: E402


class Generator(unittest.TestCase):
    def test_the_laws_select_exactly_the_a1_generators(self):
        self.assertEqual(sorted(gen2.chosen_generators()), [("D", "toggle"), ("M", "clear"), ("O", "toggle")])

    def test_each_needed_law_does_work(self):
        rows = {r["laws active"]: r for r in gen2.necessity_table()}
        self.assertEqual(rows["all but LM1"]["chosen set among them"], False)
        for dropped in ("LM3", "LM4", "LM5"):
            self.assertGreater(rows["all but " + dropped]["sets"], 1)
        self.assertEqual((rows["all but LM6"]["sets"], rows["all but LM6"]["chosen set among them"]), (1, True))

    def test_counts_and_a1_agreement(self):
        out, _, _ = gen2.run()
        self.assertEqual((out["positions"], out["monoid elements"], out["continuations"], out["stems"], out["roots"]), (128, 8, 768, 16, 8))
        self.assertTrue(all(v is True or isinstance(v, list) for v in out["against seed A1"].values()))
        self.assertTrue(out["against seed A1"]["continuations equal (as set of pairs)"])

    def test_axis_order_is_a_label(self):
        self.assertEqual(gen2.axis_order_invariance(gen2.chosen_generators())["orders whose content differs"], [])

    def test_dead_positions_touch_a_fixed_number_of_continuations(self):
        d = gen2.run()[0]["continuations and dead positions"]
        self.assertEqual((d["dead positions (M=1, D=1)"], d["touching a dead position"], d["between positions that can be acts"]), (32, 320, 448))

    def test_the_stipulation_ledger(self):
        led = gen2.ledger()
        self.assertEqual((led["A1 stipulations"], led["gen-2 stipulations in all"]), (9, 7))


class DraftTable(unittest.TestCase):
    def test_generator_output_equals_the_draft_table(self):
        res = sd.compare()
        self.assertTrue(res["exactly equal"], res)
        self.assertEqual((res["rows"], res["stem names in draft"]), (128, 16))


class Phase(unittest.TestCase):
    def test_laws_derive_the_stage_one_automaton(self):
        c = pl.compare_with_stage1()
        self.assertTrue(c["equal"] and c["state names match"], c)
        self.assertEqual((c["states derived"], c["derived minus typed"], c["typed minus derived"]), (8, [], []))

    def test_sample_is_the_identity_of_the_derived_category(self):
        out, _, _ = pl.run()
        self.assertTrue(all(out["sample identity"].values()))
        self.assertEqual(out["category: pairs with two arrows of different effect (non-thin)"], {})


class EarnBit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = eo.measure()

    def test_all_64_pairs_have_a_verdict(self):
        self.assertEqual(len(self.rows), 64)
        self.assertEqual(eo.summary(self.rows), {"no consequence at the act": 28, "earned at the act": 20, "no valid comparison": 16})
        self.assertFalse([r for r in self.rows if r["classification"].startswith("no scaffold")])

    def test_dead_positions_are_predicted_by_the_phase_laws(self):
        d = eo.dead_prediction(self.rows)
        self.assertEqual((d["pairs predicted dead"], d["pairs predicted dead and measured dead"], d["pairs measured dead but not predicted"]), (16, 16, 0))

    def test_s_earns_across_two_acts(self):
        w = eo.s_witness()
        self.assertEqual(w["S=1, an item (a resource)"]["second placement, another boundary"], "refused 702")
        self.assertEqual(w["S=0, a thing (a record)"]["second placement, another boundary"], "accepted")


if __name__ == "__main__":
    unittest.main()
