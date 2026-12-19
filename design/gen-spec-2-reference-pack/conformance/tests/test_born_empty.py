"""Born-empty grant bottom (amendment 2026-12-18, sub-card 1B).

Empty actions and/or uses=0 mint as recorded bottom, authorise
nothing: every act under one refuses 702 (absence never wildcard).
Omission/null still refuses 704, negative uses 710. Spec 5.2,
declared break EMPTY-01. Attack refused + legal accepted.
"""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import Kernel, Act, Scope, OPEN
import second_kernel

def genesis():
    k = Kernel()
    d = {"horizon": "standing-with-review", "reason_relation": "serves",
         "purpose": "p", "pace": "slow", "suspension_mode": "holding",
         "owner": "root", "horizon_deadline": OPEN, "units": {"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed-item":"item","parcel":"unit"}, 
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, "plant", OPEN, OPEN),
                         "placement": OPEN}}
    v = k.apply(Act("genesis", "root", "plant", data=d)); assert v.accepted, v
    return k

def scope(**over):
    s = {"counterparty": OPEN, "kind": OPEN, "boundary": "plant",
         "uses": 50, "expiry": OPEN}; s.update(over); return Scope(**s)

def grant(k, holder, actions, actor="root", sc=None):
    return k.apply(Act("grant", actor, "plant", roles={"for": holder},
                       data={"holder": holder,
                             "actions": None if actions is None else set(actions),
                             "placement": OPEN, "scope": sc or scope()}))

def gid(k, holder):
    return [g.gid for g in k.grants.values() if g.holder == holder][-1]

def post(actor):
    return Act("post", actor, "plant", data={
        "from_boundary": "outside:bank", "to_boundary": "plant",
        "kind": "credit", "quantity": 1, "unit": "unit"})

class BornEmpty(unittest.TestCase):
    def test_mint_empty_and_uses_zero_legal_omission_refuses(self):
        k = genesis()
        self.assertTrue(grant(k, "empty", set()).accepted)          # legal
        self.assertTrue(grant(k, "zero", {"post"}, sc=scope(uses=0)).accepted)
        self.assertTrue(grant(k, "both", set(), sc=scope(uses=0)).accepted)
        # attack: omission/null is not empty; negative uses is not zero
        self.assertEqual(grant(k, "x", None).code, 704)
        self.assertEqual(grant(k, "x", {"post"}, sc=scope(uses=-1)).code, 710)
        v = k.apply(Act("grant", "root", "plant", roles={"for": "x"},
                        data={"holder": "x", "actions": "post",
                              "placement": OPEN, "scope": scope()}))
        self.assertEqual(v.code, 704)  # bare string is not an action set

    def test_bottom_authorises_nothing(self):
        k = genesis()
        assert grant(k, "empty", set()).accepted
        assert grant(k, "zero", {OPEN}, sc=scope(uses=0)).accepted
        for holder in ("empty", "zero"):
            self.assertEqual(k.apply(post(holder)).code, 702, holder)
            self.assertEqual(grant(k, "sub", {"post"}, actor=holder).code, 702)
            self.assertEqual(grant(k, "sub", set(), actor=holder).code, 702)
            self.assertEqual(k.apply(Act("anchor", holder, "plant",
                                         data={"jump": 1})).code, 702)
            self.assertEqual(k.apply(Act("admit", holder, "plant", data={
                "member": "newbie", "member_consent": True})).code, 702)
            # delegate standing on the bottom itself refuses
            v = k.apply(Act("delegate", holder, "plant",
                            grant_id=gid(k, holder), roles={"for": "sub"},
                            data={"holder": "sub", "actions": set(),
                                  "placement": OPEN, "scope": scope()}))
            self.assertEqual(v.code, 702, holder)
            # holder amend standing on the bottom refuses (no widening back)
            v = k.apply(Act("amend_grant", holder, "plant", data={
                "target_grant": gid(k, holder), "actions": {"post"},
                "uses_left": 5}))
            self.assertEqual(v.code, 702, holder)
        # legal control: a real grant still acts
        assert grant(k, "lead", {"post", "issue"}).accepted
        self.assertTrue(k.apply(post("lead")).accepted)

    def test_bottom_narrower_than_every_grant_and_attenuation(self):
        k = genesis()
        assert grant(k, "lead", {"post", "delegate"}, sc=scope(kind="cash")).accepted
        # legal: attenuate to bottom by delegation (empty, uses 0)
        v = k.apply(Act("delegate", "lead", "plant", grant_id=gid(k, "lead"),
                        roles={"for": "sub"},
                        data={"holder": "sub", "actions": set(),
                              "placement": OPEN,
                              "scope": scope(kind="cash", uses=0)}))
        self.assertTrue(v.accepted, v)
        # legal: holder narrows own live grant to empty by amend
        assert grant(k, "mid", {"post"}).accepted
        v = k.apply(Act("amend_grant", "mid", "plant", data={
            "target_grant": gid(k, "mid"), "actions": set()}))
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.apply(post("mid")).code, 702)
        # attack: amend back up from bottom refuses
        v = k.apply(Act("amend_grant", "mid", "plant", data={
            "target_grant": gid(k, "mid"), "actions": {"post"}}))
        self.assertEqual(v.code, 702)
        # order: bottom narrows inside any parent shape
        parent = k.grants[gid(k, "lead")]
        self.assertIsNone(Kernel._narrows(parent, set(), scope(uses=0), OPEN))

    def test_consent_uses_zero_admits_nobody_and_revoke_cleanup(self):
        k = genesis()
        v = k.apply(Act("auto_accept", "bob", "plant", data={
            "member": "bob", "scope": scope(counterparty="bob", uses=0)}))
        self.assertTrue(v.accepted, v)  # recorded, authorises nothing
        self.assertEqual(k.apply(Act("admit", "root", "plant", data={
            "member": "bob", "counterparty": "bob"})).code, 702)
        # granter/root revoke of a bottom grant is cleanup under
        # granter standing, not authority from the bottom grant
        assert grant(k, "empty", set()).accepted
        v = k.apply(Act("revoke", "root", "plant",
                        data={"target_grant": gid(k, "empty")}))
        self.assertTrue(v.accepted, v)

    def test_second_implementation_agrees(self):
        k2 = second_kernel.K()
        v = k2.apply({"kind": "genesis", "actor": "alice", "board": "root",
                      "data": {"owner": "alice", "horizon": "standing-with-review",
                               "reason": "serves", "purpose": "p", "pace": "slow",
                               "suspension_mode": "holding",
                               "grants": [{"holder": "alice", "actions": ["explicit_open"],
                                           "scope": "explicit_open",
                                           "granter": "alice"}]}})
        self.assertTrue(v[0], v)
        for holder, actions, sc in (("empty", [], {"uses": 5}),
                                    ("zero", ["post"], {"uses": 0})):
            v = k2.apply({"kind": "grant", "actor": "alice", "board": "root",
                          "data": {"holder": holder, "actions": actions,
                                   "scope": sc}})
            self.assertTrue(v[0], (holder, v))  # mint legal
            v = k2.apply({"kind": "grant", "actor": holder, "board": "root",
                          "data": {"holder": "sub", "actions": ["post"],
                                   "scope": {"uses": 1}}})
            self.assertFalse(v[0], holder)  # bottom authorises nothing
            self.assertEqual(v[2], 702, holder)
        v = k2.apply({"kind": "grant", "actor": "alice", "board": "root",
                      "data": {"holder": "x", "actions": ["post"],
                               "scope": {"uses": -1}}})
        self.assertEqual(v[2], 710)

if __name__ == "__main__":
    unittest.main()
