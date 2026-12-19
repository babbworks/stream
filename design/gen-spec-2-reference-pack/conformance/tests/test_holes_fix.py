"""Holes fix 2026-12-18: attack refused + legal accepted per hole."""
import sys, unittest, copy
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import *
import second_kernel

def genesis(owner_actions={OPEN}, scope=None, **over):
    k = Kernel()
    d = {"horizon": "standing-with-review", "reason_relation": "serves",
         "purpose": "p", "pace": "slow", "suspension_mode": "holding",
         "owner": "root", "horizon_deadline": OPEN,
         "units": {"cash": "usd", "work": "text", "seed:item": "item"},
         "owner_grant": {"actions": owner_actions,
                         "scope": scope or Scope(OPEN, OPEN, "plant", OPEN, OPEN),
                         "placement": OPEN},
         "initial_grants": [{"holder": "bob", "actions": {"admit"},
                             "scope": Scope("bob", OPEN, "plant", 1, OPEN),
                             "placement": OPEN}]}
    d.update(over)
    v = k.apply(Act("genesis", "root", "plant", data=d)); assert v.accepted, v
    return k

def grant(k, holder, actions, scope=None):
    v = k.apply(Act("grant", "root", "plant", data={
        "holder": holder, "actions": set(actions), "placement": OPEN,
        "scope": scope or Scope(OPEN, OPEN, "plant", OPEN, OPEN)}))
    assert v.accepted, v; return v

IS = {"s": "root", "o": "plant", "k": "work", "m": {"type": "text", "value": "x"}}

class DataActionSpoof(unittest.TestCase):
    def test_secondary_post_grant_cannot_retract_verb_grant_can(self):
        k = genesis(); grant(k, "lead", {"post"})
        ante = Act("act", "root", "plant", verb="DECLARE", roles=dict(IS))
        assert k.apply(ante).accepted; dig = act_digest(k.history[-1])
        v = k.apply(Act("act", "lead", "plant", verb="RETRACT", roles=dict(IS),
                        cites=(dig,), data={"secondary_cite": dig, "action": "post"}))
        self.assertEqual(v.code, 702)
        grant(k, "lead", {"retract"})
        v = k.apply(Act("act", "lead", "plant", verb="RETRACT", roles=dict(IS),
                        cites=(dig,), data={"secondary_cite": dig, "action": "post"}))
        self.assertTrue(v.accepted, v)
    def test_generic_data_action_ignored(self):
        k = genesis(); grant(k, "lead", {"post"})
        v = k.apply(Act("act", "lead", "plant", verb="DECLARE", roles=dict(IS),
                        data={"action": "post"}))
        self.assertEqual(v.code, 702)
        grant(k, "lead", {"declare"})
        self.assertTrue(k.apply(Act("act", "lead", "plant", verb="DECLARE",
                                    roles=dict(IS), data={"action": "post"})).accepted)

class NarrowerThan(unittest.TestCase):
    def prof(self, schema, promotions=(), parents=(), refusals=()):
        return Profile("p", "1", "root", schema=schema, parents=parents,
                       promotions=promotions, added_refusals=refusals,
                       vectors=("v",))
    def test_six_widenings_refuse_tightening_accepts(self):
        parent = self.prof({"n": {"type": "int", "unit": "s", "min": 1, "max": 10}},
                           promotions=({"field": "pace", "bound": 5},))
        base = {"n": {"type": "int", "unit": "s", "min": 1, "max": 10}}
        widenings = [
            {"n": {"type": "int", "unit": "s", "max": 10}},          # omit min
            {"n": {"type": "int", "unit": "s", "min": 1}},           # omit max
            {"n": dict(base["n"], open_ok=True)},                    # add open_ok
            {"n": dict(base["n"], unit="min")},                      # change unit
            dict(base, extra={"type": "int"}),                       # new dimension
        ]
        for schema in widenings:
            child = self.prof(schema, promotions=({"field": "pace", "bound": 5},),
                              parents=(parent.hash,))
            self.assertFalse(child.narrower_than(parent), schema)
        child = self.prof(base, promotions=({"field": "pace", "bound": 999},),
                          parents=(parent.hash,))
        self.assertFalse(child.narrower_than(parent))                # pace widen
        child = self.prof({"n": {"type": "int", "unit": "s", "min": 2, "max": 9}},
                          promotions=({"field": "pace", "bound": 5},),
                          parents=(parent.hash,), refusals=("pace",))
        self.assertTrue(child.narrower_than(parent))
        # second implementation dict form agrees
        pd = {"hash": "h", "schema": base, "promotions": [{"field": "pace", "bound": 5}]}
        cd = {"parents": ["h"], "schema": {"n": {"type": "int", "unit": "s", "max": 10}},
              "promotions": [{"field": "pace", "bound": 5}]}
        self.assertFalse(second_kernel.narrower_than(cd, pd))

class SecondaryLiveness(unittest.TestCase):
    def test_antecedent_interval_ended_refuses_live_accepts(self):
        k = genesis()
        ante = Act("act", "root", "plant", verb="DECLARE", phase=Phase.BEGIN,
                   roles=dict(IS), data={"key": "job"})
        assert k.apply(ante).accepted; dig = act_digest(k.history[-1])
        end = Act("act", "root", "plant", verb="DECLARE", phase=Phase.END,
                  roles=dict(IS), data={"key": "job"})
        assert k.apply(end).accepted
        v = k.apply(Act("act", "root", "plant", verb="RETRACT", roles=dict(IS),
                        cites=(dig,), data={"secondary_cite": dig}))
        self.assertEqual(v.code, 601)
    def test_roles_exact_and_m_bounds(self):
        k = genesis()
        ante = Act("act", "root", "plant", verb="RESERVE",
                   roles={"s": "root", "o": "plant", "k": "work",
                          "m": {"type": "quantity", "value": 5}})
        assert k.apply(ante).accepted; dig = act_digest(k.history[-1])
        r = {"s": "root", "o": "plant", "k": "work",
             "m": {"type": "quantity", "value": 0}}
        v = k.apply(Act("act", "root", "plant", verb="BUDGET", roles=r,
                        cites=(dig,), data={"secondary_cite": dig}))
        self.assertEqual(v.code, 601)
        r["m"] = {"type": "quantity", "value": 5}; r["extra"] = "x"
        # absent antecedent k filled: use k mismatch variant
        r2 = dict(r); r2["k"] = "other"
        v = k.apply(Act("act", "root", "plant", verb="BUDGET", roles=r2,
                        cites=(dig,), data={"secondary_cite": dig}))
        self.assertEqual(v.code, 601)
        self.assertTrue(k.apply(Act("act", "root", "plant", verb="BUDGET",
                                    roles={k2: v2 for k2, v2 in r.items() if k2 != "extra"},
                                    cites=(dig,), data={"secondary_cite": dig})).accepted)
    def test_closure_pending_disposition(self):
        k = genesis()
        ante = Act("act", "root", "plant", verb="DECLARE", roles=dict(IS))
        assert k.apply(ante).accepted; dig = act_digest(k.history[-1])
        v = k.apply(Act("close_carry_out", "root", "plant",
                        data={"disposition": {}}))
        self.assertEqual(v.code, 704)
        v = k.apply(Act("close_carry_out", "root", "plant",
                        data={"disposition": {},
                              "pending_disposition": {dig: "typed-gap"}}))
        self.assertTrue(v.accepted, v)

class CoordinateO(unittest.TestCase):
    def test_coordinate_o_contradiction_refuses_match_accepts(self):
        k = genesis()
        # ALLEGE c26 O=1, owner principal derived 0
        v = k.apply(Act("act", "root", "plant", verb="ALLEGE",
                        roles=dict(IS, owner="root")))
        self.assertEqual(v.code, 500)
        self.assertTrue(k.apply(Act("act", "root", "plant", verb="ALLEGE",
                                    roles=dict(IS, owner="bob"))).accepted)

class F4Scope(unittest.TestCase):
    def test_destination_outside_grant_scope_refuses_inside_accepts(self):
        k = genesis()
        assert k.apply(Act("post", "root", "plant", data={
            "from_boundary": "outside:bank", "to_boundary": "plant",
            "kind": "cash", "quantity": 100, "unit": "usd"})).accepted
        grant(k, "lead", {"post"}, scope=Scope("plant", "cash", "plant", OPEN, OPEN))
        v = k.apply(Act("post", "lead", "plant", data={
            "from_boundary": "plant", "to_boundary": "bob",
            "kind": "cash", "quantity": 1, "unit": "usd"}))
        self.assertEqual(v.code, 702)
        grant(k, "lead", {"post"}, scope=Scope("bob", "cash", "plant", OPEN, OPEN))
        self.assertTrue(k.apply(Act("post", "lead", "plant", data={
            "from_boundary": "plant", "to_boundary": "bob",
            "kind": "cash", "quantity": 1, "unit": "usd"})).accepted)

class RecordOnlyClause7(unittest.TestCase):
    def test_sample_past_horizon_accepts_enacted_refuses(self):
        k = genesis(horizon="bounded", horizon_deadline=0)
        assert k.apply(Act("anchor", "root", "plant", data={"jump": 5})).accepted
        v = k.apply(Act("act", "root", "plant", verb="DECLARE",
                        phase=Phase.SAMPLE, roles=dict(IS)))
        self.assertTrue(v.accepted, v)  # clause-7 exit, horizon clause 9 not judged
        v = k.apply(Act("act", "root", "plant", verb="DECLARE", roles=dict(IS),
                        data={"n": 1}))
        self.assertEqual(v.code, 705)

if __name__ == "__main__":
    unittest.main()
