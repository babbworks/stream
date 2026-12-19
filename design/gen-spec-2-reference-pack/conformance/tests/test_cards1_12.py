"""Cards 1-12 application 2026-12-19 (staged, no push).

Card 1 DIGEST-01 vectors + salvaged Codex clause-7 probes.
Salvage note: Codex lab 77ffb97's 5 probes are not in this staged
tree; these five reconstruct the clause-7 probe family from
HOLE-06 (record-only exit after clause 7) and are labelled
salvage-reconstructed, renumbered FND-171. Cards 2-12 bind
schema/bridge/service layer; their executable evidence lives in
the conflation-prep suite, not kernel clauses.
"""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import *
import second_kernel

def genesis(**over):
    k = Kernel()
    d = {"horizon": "standing-with-review", "reason_relation": "serves",
         "purpose": "p", "pace": "slow", "suspension_mode": "holding",
         "owner": "root", "horizon_deadline": OPEN,
         "units": {"cash": "usd", "work": "text", "seed:item": "item"},
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, "plant", OPEN, OPEN),
                         "placement": OPEN},
         "initial_grants": [{"holder": "bob", "actions": {"admit"},
                             "scope": Scope("bob", OPEN, "plant", 1, OPEN),
                             "placement": OPEN}]}
    d.update(over)
    v = k.apply(Act("genesis", "root", "plant", data=d)); assert v.accepted, v
    return k

IS = {"s": "root", "o": "plant", "k": "work",
      "m": {"type": "text", "value": "x"}}

class TaggedDigestCard1(unittest.TestCase):
    def create(self, k, value):
        roles = dict(IS); roles["m"] = {"type": "digest", "value": value}
        return k.apply(Act("act", "root", "plant", verb="CREATE", roles=roles))
    def test_tagged_accepts(self):
        self.assertTrue(self.create(genesis(), "sha256:" + "a" * 64).accepted)
    def test_bare_refuses_710(self):
        self.assertEqual(self.create(genesis(), "a" * 64).code, 710)
    def test_uppercase_and_wrong_algo_refuse(self):
        self.assertEqual(self.create(genesis(), "sha256:" + "A" * 64).code, 710)
        self.assertEqual(self.create(genesis(), "sha512:" + "a" * 64).code, 710)
        self.assertEqual(self.create(genesis(), "sha256:" + "a" * 63).code, 710)
    def test_validate_typed_value_direct(self):
        self.assertIsNone(validate_typed_value(
            {"type": "digest", "value": "sha256:" + "0" * 64}))
        self.assertEqual(validate_typed_value(
            {"type": "digest", "value": "0" * 64}).code, 710)

class SalvagedClause7Probes(unittest.TestCase):
    """5 probes, salvage-reconstructed (FND-171)."""
    def past_horizon(self):
        k = genesis(horizon="bounded", horizon_deadline=0)
        assert k.apply(Act("anchor", "root", "plant",
                           data={"jump": 5})).accepted
        return k
    def test_p1_sample_past_horizon_record_only(self):
        v = self.past_horizon().apply(Act(
            "act", "root", "plant", verb="DECLARE",
            phase=Phase.SAMPLE, roles=dict(IS)))
        self.assertTrue(v.accepted, v)
    def test_p2_enacted_past_horizon_refuses_705(self):
        v = self.past_horizon().apply(Act(
            "act", "root", "plant", verb="DECLARE", roles=dict(IS),
            data={"n": 2}))
        self.assertEqual(v.code, 705)
    def test_p3_reported_past_horizon_record_only(self):
        v = self.past_horizon().apply(Act(
            "act", "root", "plant", verb="NOTE",
            stratum=Stratum.REPORTED,
            roles={**IS, "src": "op", "noted_owner": "bob"}))
        self.assertTrue(v.accepted, v)
    def test_p4_projected_past_horizon_record_only(self):
        v = self.past_horizon().apply(Act(
            "act", "root", "plant", verb="DECLARE",
            stratum=Stratum.PROJECTED, roles=dict(IS)))
        self.assertTrue(v.accepted, v)
    def test_p5_sample_posts_nothing_effect_unchanged(self):
        k = self.past_horizon(); before = k.effect_digest()
        v = k.apply(Act("act", "root", "plant", verb="DECLARE",
                        phase=Phase.SAMPLE, roles=dict(IS)))
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.effect_digest(), before)

if __name__ == "__main__":
    unittest.main()
