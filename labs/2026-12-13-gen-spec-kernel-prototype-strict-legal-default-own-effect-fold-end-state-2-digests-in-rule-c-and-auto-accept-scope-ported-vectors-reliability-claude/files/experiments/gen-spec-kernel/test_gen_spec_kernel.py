"""Tests for the gen-spec kernel prototype lab. Run from the repository root:
python3 -I -m unittest discover -s experiments/gen-spec-kernel -p 'test_gen_spec_kernel.py'"""
import collections
import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_kernel as gk  # noqa: E402
import run_vectors as rv  # noqa: E402
import vectors_new as vn  # noqa: E402
import vectors_port as vp  # noqa: E402
import strict_report as sr  # noqa: E402
import reliability as rel  # noqa: E402
import refusal_families as rf  # noqa: E402


class Independence(unittest.TestCase):
    def test_the_prototype_sources_never_mention_the_v01c_kernel(self):
        for name in ("gen_kernel.py", "gen_legal.py", "gen_digest.py", "gen_model.py"):
            text = (HERE / name).read_text(encoding="utf-8")
            code = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith(("#", '"""')))
            self.assertNotIn("import kernel01c", code, name)
            self.assertNotIn("v01b_bridge", code, name)

    def test_importing_and_replaying_never_loads_the_v01c_kernel(self):
        code = ("import sys; sys.path.insert(0, %r); import run_vectors as r; res, ind = r.main(r.FILES); "
                "assert ind, 'v0.1c kernel imported'; assert all(not p for _i, p in res), 'a vector failed'; print(len(res))" % str(HERE))
        out = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, cwd=str(HERE))
        self.assertEqual(out.returncode, 0, out.stderr[-400:])
        self.assertEqual(out.stdout.strip(), "74")


class Vectors(unittest.TestCase):
    def test_all_74_vectors_replay_with_their_frozen_verdicts_and_digests(self):
        results, _independent = rv.main(rv.FILES)          # independence is checked in a clean subprocess below, not in this shared interpreter
        self.assertEqual([i for i, p in results if p], [])
        self.assertEqual(len(results), 74)

    def test_ported_52_vectors(self):
        s = vp.summarise(vp.port_all())
        self.assertEqual((s["vectors"], s["entries"]), (52, 213))
        self.assertEqual(s["buckets"], {"same": 166, "same verdict, other clause": 3, "not modelled": 44})

    def test_new_vectors_meet_their_hand_written_intent_and_every_difference_is_classified(self):
        built = vn.build()
        rows = [r for v in built for r in v["expect"]]
        self.assertEqual((len(built), len(rows)), (22, 216))
        self.assertTrue(all(r["intent met"] for r in rows))
        classes = collections.Counter(r["class"] for r in rows)
        self.assertEqual(classes["agrees"], 180)
        self.assertEqual(classes["undeclared"], 0)
        self.assertEqual(sum(v for k, v in classes.items() if k != "agrees"), 36)


class StrictDefault(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sets, cls.log = sr.run_mode(True)
        cls.sum = sr.summarise(cls.sets, cls.log)

    def test_probe_and_corpus_buckets_with_no_undeclared(self):
        b = self.sum["buckets"]
        self.assertEqual(b["probes"]["same"], 1696)
        self.assertEqual(b["probes"]["declared break"], 582)
        self.assertEqual(b["probes"]["proposed declared break (strict phase law; row not adopted)"], 80)
        self.assertEqual(self.sum["undeclared divergences"], 0)
        self.assertEqual(sum(b["probes"].values()), 3192)
        self.assertEqual(b["vectors"], {"same": 165, "not modelled": 46, "same verdict, other clause": 2})

    def test_effect_audit_is_fully_attributed(self):
        a = self.sum["effect audit (both accept, prototype modelled)"]
        self.assertEqual(a["effect agrees"], 931)
        self.assertEqual(a["differs: a sample changed an item's state in v0.1c (proposed row 8.3-r4b)"], 32)
        self.assertFalse([k for k in a if "not yet attributed" in k])


class Reliability(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.vecs = rel.load()

    def test_a_fault_at_every_operation_leaves_no_trace(self):
        r = rel.r1_crash(self.vecs)
        self.assertEqual(r["(entry, fault point) pairs, including before the swap"], 1900)
        self.assertEqual((r["pairs where a fault left any visible change or did not raise"], r["pairs where the retry differed from a clean run"]), (0, 0))

    def test_replay_is_deterministic(self):
        r = rel.r2_determinism(self.vecs)
        self.assertEqual((r["replayed twice, equal"], r["key order shuffled, equal"]), (74, 74))
        self.assertTrue(all(r["separate processes, equal digest under hash seeds"].values()))

    def test_prefix_integrity(self):
        r = rel.r3_prefix(self.vecs)
        self.assertEqual((r["prefix mismatches"], r["mutations where the digest chain did not split exactly at the mutated entry"]), (0, 0))
        self.assertGreater(r["entries mutated (an accepted amount changed)"], 50)

    def test_checks_per_act_are_bounded_in_calls_and_linear_in_grants(self):
        r = rel.r4_checks(self.vecs)
        self.assertLessEqual(r["maximum over all acts"]["g_holds_calls"], 3)
        self.assertLessEqual(r["maximum over all acts"]["ops"], 8)
        g = {x["unrelated grants"]: x for x in r["growth with the number of grants"]}
        self.assertEqual({x["authority check calls for the admission"] for x in g.values()}, {2})
        self.assertEqual(g[200]["grants examined"] - g[10]["grants examined"], 2 * (200 - 10))      # exactly two scans of each added grant


class Families(unittest.TestCase):
    def test_603_is_a_catch_all_across_clauses_and_601_stratum_is_one_reason(self):
        tab = rf.table(rf.collect())
        p = rf.proposal(tab)
        self.assertIn("an end cites an open begin with the same position", p[603]["reason texts that land on more than one clause"])
        self.assertGreaterEqual(p[601]["prototype families"]["clause 5: stratum/frame-crossing"], 290)


if __name__ == "__main__":
    unittest.main()
