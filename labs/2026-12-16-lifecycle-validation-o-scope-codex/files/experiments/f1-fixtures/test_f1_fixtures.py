"""Lab-only tests for f1_run.py. Each test names the claim it checks and the counterexample that would break it. Standard library only.
Run from the lab root: python3 -I -B -m unittest discover -s experiments/f1-fixtures -p test_f1_fixtures.py
"""
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import f1_run as f  # noqa: E402
import gen_digest as gd  # noqa: E402

CORPUS, PRICING, SUMS = f.load_codex()
FORMS = {s: f.fixture_entries(CORPUS, PRICING, s) for s in f.SCENARIOS}


class Fixtures(unittest.TestCase):
    def test_pinned_input_sizes(self):
        # claim: the inputs are the ones Codex reported (54/53/50 centre entries; separate annotation adds 5/8/4)
        got = {s: {k: len(v) for k, v in FORMS[s].items()} for s in FORMS}
        self.assertEqual(got["S1-manufacturing"], {"centre": 54, "alpha-separate": 59, "alpha-inline": 54})
        self.assertEqual(got["S2-research"], {"centre": 53, "alpha-separate": 61, "alpha-inline": 53})
        self.assertEqual(got["S3-settlement"], {"centre": 50, "alpha-separate": 54, "alpha-inline": 50})

    def test_every_op_has_a_stated_reading(self):
        # counterexample: a fixture op with no TRANSLATION entry would be silently dropped
        for s in FORMS:
            for form in FORMS[s]:
                for _, e in FORMS[s][form]:
                    self.assertIn(e.op, f.TRANSLATION)

    def test_translated_rows_are_accepted_except_the_bare_close(self):
        # claim: all translated rows are accepted but the one 'close' finish per scenario, a bare end the prototype does not model
        for s in FORMS:
            t, k, v = f.run_fixture(s, "centre", FORMS[s]["centre"])
            bad = [r["name"] for r in t.rows if r["kind"] == "modelled" and r.get("verdict") != "ok"]
            self.assertEqual(len(bad), 1, (s, bad))
            self.assertTrue(bad[0].startswith("close"), bad)

    def test_renumbered_projection_digests_equal_across_forms(self):
        # claim (by construction, so NOT a discriminator): dropping the opening entries makes the three forms identical
        for s in FORMS:
            d = [f.run_fixture(s, form, FORMS[s][form])[1].digests() for form in f.FORMS]
            self.assertEqual(d[0], d[1])
            self.assertEqual(d[0], d[2])

    def test_kept_positions_digests_differ_only_in_position_keys(self):
        # claim: with fixture positions kept, centre and inline are equal and separate differs in items_identity (and item_state where an item is non-live)
        for s in FORMS:
            secs = {form: gd.split(f.run_fixture(s, form, FORMS[s][form], keep=True)[1]) for form in f.FORMS}
            self.assertEqual(secs["centre"], secs["alpha-inline"])
            diff = [k for k in secs["centre"][0] if secs["centre"][0][k] != secs["alpha-separate"][0][k]]
            self.assertEqual(diff, ["items_identity"])
            ediff = [k for k in secs["centre"][1] if secs["centre"][1][k] != secs["alpha-separate"][1][k]]
            self.assertEqual(ediff, [] if s == "S2-research" else ["item_state"])

    def test_one_unmodelled_entry_taints_everything_after(self):
        # counterexample to 'the fixtures run as written': the first board opening is unmodelled, so every later entry is not modelled
        t, k, v = f.run_fixture("S3-settlement", "centre", FORMS["S3-settlement"]["centre"], stand_in=True)
        self.assertEqual(k.tainted, 3)
        self.assertEqual(sum(1 for x in v.values() if x.modelled and x.accepted), 2)         # genesis and the translator's own initial funding

    def test_probe_verdicts(self):
        r = f.run_probes()
        self.assertEqual(r["P-overspend"]["probe"]["clause"], 6)
        self.assertEqual(r["P-negative"]["probe"]["clause"], 2)
        self.assertEqual(r["P-double-settle"]["probe"]["rule"], "8.3-r5")
        self.assertEqual(r["P-sample-reserve"]["legal reading"]["outcome"], "ok")
        self.assertEqual(r["P-sample-reserve"]["probe"]["rule"], "LAW-COORDINATE")
        self.assertEqual(r["C01"]["probe"]["rule"], "d-110")

    def test_probe_mutations_kill(self):
        # claim: switching strict:pending-sample off accepts the reserve-taking sample; switching in-rule C to variant A accepts C01's admission
        with f.Mutation("strict:pending-sample"):
            self.assertEqual(f.run_probes()["P-sample-reserve"]["probe"]["outcome"], "ok")
        with f.Mutation("in-rule-C"):
            self.assertEqual(f.run_probes()["C01"]["probe"]["outcome"], "ok")


if __name__ == "__main__":
    unittest.main()
