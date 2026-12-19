"""B1-B4/B7 fixes (Phase2 rerun): attack refused + legal accepted
per fix. Lab, no adoption. Run: python3 -m unittest tests.test_bfixes"""
import copy
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import Kernel, Act, Scope, OPEN, Phase, Stratum

VOID = {"type": "void"}


def opening(board="plant", **over):
    d = {"horizon": "standing-with-review", "reason_relation": "serves",
         "purpose": "p", "pace": "per-shift", "suspension_mode": "holding",
         "owner": "root", "horizon_deadline": OPEN, "units": {"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed:item":"item","parcel":"unit"}, 
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, board, OPEN, OPEN),
                         "placement": OPEN}}
    d.update(over)
    return d


def genesis(**over):
    k = Kernel()
    v = k.apply(Act("genesis", "root", "plant", data=opening(**over)))
    assert v.accepted, v
    return k


def scope(**over):
    s = {"counterparty": OPEN, "kind": OPEN, "boundary": "plant",
         "uses": 50, "expiry": OPEN}
    s.update(over)
    return Scope(**s)


def grant(k, holder, actions, actor="root", **kw):
    return k.apply(Act("grant", actor, "plant", roles={"for": holder},
                       data={"holder": holder, "actions": set(actions),
                             "placement": kw.pop("placement", OPEN),
                             "scope": kw.pop("scope", scope()), **kw}))


def post(actor="root", qty=1, **kw):
    return Act("post", actor, "plant", data={
        "from_boundary": "outside:src", "to_boundary": "plant",
        "kind": "credit", "quantity": qty, "unit": "unit", **kw})


def delegated(k):
    """lead holds enumerated grant; delegatee posts under it."""
    assert grant(k, "lead", {"post", "issue", "delegate", "grant"}).accepted
    gid = {g.holder: g.gid for g in k.grants.values()}
    v = k.apply(Act("delegate", "lead", "plant", grant_id=gid["lead"],
                    roles={"for": "delegatee"},
                    data={"holder": "delegatee",
                          "actions": {"post", "issue"},
                          "placement": OPEN, "scope": scope(uses=5)}))
    assert v.accepted, v
    return {g.holder: g.gid for g in k.grants.values()}


class B1NestedValidity(unittest.TestCase):
    def test_parent_revoke_kills_delegatee_legal_before(self):
        k = genesis(); gid = delegated(k)
        self.assertTrue(k.apply(post("delegatee")).accepted)      # legal
        self.assertTrue(k.apply(Act("revoke", "root", "plant",
                            data={"target_grant": gid["lead"]})).accepted)
        v = k.apply(post("delegatee", n=2))                        # attack
        self.assertEqual(v.code, 702)
        self.assertIn("ancestor", v.clause)
        # completed act stands
        self.assertEqual(k.balance("plant", "plant", "credit"), 1)

    def test_parent_amend_uses_zero_kills_delegatee(self):
        k = genesis(); gid = delegated(k)
        self.assertTrue(k.apply(Act("amend_grant", "root", "plant",
                            data={"target_grant": gid["lead"],
                                  "uses_left": 0})).accepted)
        self.assertEqual(k.apply(post("delegatee")).code, 702)
        self.assertEqual(k.grants[gid["delegatee"]].uses_left, 0)  # clipped

    def test_parent_amend_actions_narrowing_kills_child_action(self):
        k = genesis(); gid = delegated(k)
        self.assertTrue(k.apply(Act("amend_grant", "root", "plant",
                            data={"target_grant": gid["lead"],
                                  "actions": {"delegate"}})).accepted)
        self.assertEqual(k.apply(post("delegatee")).code, 702)

    def test_grantee_cannot_mint_open_authority(self):
        k = genesis()
        assert grant(k, "lead", {"post", "issue", "grant"}).accepted
        v = grant(k, "newbie", {OPEN}, actor="lead",
                  scope=scope(uses=OPEN, expiry=OPEN))
        self.assertEqual(v.code, 702)                              # attack
        self.assertEqual(k.apply(post("newbie")).code, 702)
        # legal: nested sub-grant inside held authority
        self.assertTrue(grant(k, "newbie", {"post", "issue"},
                              actor="lead", scope=scope(uses=5)).accepted)
        self.assertTrue(k.apply(post("newbie")).accepted)

    def test_delegate_placement_widening_refuses(self):
        k = genesis(placement={"credit": "main"})
        assert grant(k, "lead", {"post", "issue", "delegate"},
                     placement={"board"}).accepted
        gid = {g.holder: g.gid for g in k.grants.values()}
        v = k.apply(Act("delegate", "lead", "plant", grant_id=gid["lead"],
                        roles={"for": "delegatee"},
                        data={"holder": "delegatee",
                              "actions": {"post", "issue"},
                              "placement": OPEN, "scope": scope(uses=5)}))
        self.assertEqual(v.code, 702)                              # attack
        v = k.apply(Act("delegate", "lead", "plant", grant_id=gid["lead"],
                        roles={"for": "delegatee"},
                        data={"holder": "delegatee",
                              "actions": {"post", "issue"},
                              "placement": {"board"},
                              "scope": scope(uses=5)}))
        self.assertTrue(v.accepted, v)                             # legal


class B2Duplicate(unittest.TestCase):
    def test_fresh_identical_post_refuses_611(self):
        k = genesis()
        self.assertTrue(k.apply(post("root", 3)).accepted)
        v = k.apply(post("root", 3))                               # attack
        self.assertEqual(v.code, 611)
        self.assertEqual(k.balance("plant", "plant", "credit"), 3)
        self.assertTrue(k.apply(post("root", 3, n=2)).accepted)    # distinct
        self.assertEqual(k.balance("plant", "plant", "credit"), 6)

    def test_idempotent_retry_noop_never_double_produces(self):
        k = genesis()
        self.assertTrue(k.apply(post("root", 3)).accepted)
        hist = len(k.history)
        v = k.apply(post("root", 3, idempotent_retry=True))
        self.assertTrue(v.accepted); self.assertTrue(v.noop)
        self.assertEqual(k.balance("plant", "plant", "credit"), 3)
        self.assertEqual(len(k.history), hist)

    def test_identical_grant_mints_once(self):
        k = genesis()
        self.assertTrue(grant(k, "lead", {"post"}).accepted)
        n = len(k.grants)
        self.assertEqual(grant(k, "lead", {"post"}).code, 611)
        self.assertEqual(len(k.grants), n)

    def test_same_object_resubmission_refuses(self):
        k = genesis()
        a = post("root", 1)
        self.assertTrue(k.apply(a).accepted)
        self.assertEqual(k.apply(a).code, 611)
        self.assertEqual(k.balance("plant", "plant", "credit"), 1)


class B3Totality(unittest.TestCase):
    def test_malformed_refuses_never_raises(self):
        k = genesis()
        cases = [
            None, "act", 42,
            Act("post", "root", "plant", phase=None, data={}),
            Act("post", "root", "plant", phase=OPEN, data={}),
            Act("post", "root", "plant", phase="instant", data={}),
            Act("post", "root", "plant", stratum=None, data={}),
            Act("post", "root", "plant", stratum=OPEN, data={}),
            Act("post", "root", "plant", data=None),
            Act("post", "root", "plant", data=OPEN),
            Act("post", "root", "plant", roles=None, data={}),
            Act(["post"], "root", "plant", data={}),
            Act("post", ["root"], "plant", data={}),
            Act("reserve_release", "root", "plant",
                data={"boundary": OPEN, "kind": "credit",
                      "quantity": 1, "unit": "unit"}),
            Act("begin", "root", "plant", verb="CREATE", phase=Phase.BEGIN,
                roles={"m": VOID}, data={"key": "k", "action": None}),
            Act("begin", "root", "plant", verb="CREATE", phase=Phase.BEGIN,
                roles={"m": VOID}, data={"key": "k", "action": OPEN}),
            Act("post", "root", "plant",
                data={"from_boundary": "outside:src",
                      "to_boundary": "plant", "kind": "credit",
                      "quantity": 1, "unit": "unit",
                      "bad": object()}),
        ]
        for a in cases:
            v = k.apply(a)                     # must not raise
            self.assertFalse(v.accepted, a)
            self.assertIsNotNone(v.code, a)
        # legal act still works after malformed barrage
        self.assertTrue(k.apply(post("root", 1)).accepted)


class B4ExplicitOpenIdentity(unittest.TestCase):
    def test_open_identity_positions_refuse(self):
        k = genesis()
        assert k.apply(Act("genesis", "root", "peer",
                           data=opening("peer"))).accepted
        attacks = [
            Act("post", OPEN, "plant",
                data={"from_boundary": "outside:src", "to_boundary": "plant",
                      "kind": "credit", "quantity": 1, "unit": "unit"}),
            Act("post", None, "plant",
                data={"from_boundary": "outside:src", "to_boundary": "plant",
                      "kind": "credit", "quantity": 1, "unit": "unit",
                      "n": 7}),
            Act("post", "root", OPEN,
                data={"from_boundary": "outside:src", "to_boundary": "plant",
                      "kind": "credit", "quantity": 1, "unit": "unit",
                      "n": 8}),
            Act("post", "root", "plant",
                data={"from_boundary": "outside:src", "to_boundary": OPEN,
                      "kind": "credit", "quantity": 1, "unit": "unit"}),
            Act("grant", "root", "plant", roles={"for": "newbie"},
                data={"holder": OPEN, "actions": {"post"},
                      "placement": OPEN, "scope": scope()}),
            Act("admit", "root", "plant",
                data={"member": OPEN, "member_consent": True}),
            Act("sever", "root", "plant",
                data={"successor": "peer", "genealogy": OPEN}),
            Act("close_offer", "root", "plant", data={"offer_id": OPEN}),
            Act("close_offer", "root", "plant", data={"offer_id": None}),
            Act("begin", "root", "plant", verb="CREATE", phase=Phase.BEGIN,
                roles={"m": VOID}, data={"key": OPEN, "action": "begin"}),
            Act("act", "root", "plant", verb="CREATE",
                roles={"s": OPEN, "o": "b", "m": VOID},
                data={"action": "act"}),
            Act("act", "root", "plant", verb="CREDIT",
                roles={"s": "a", "o": "b", "k": OPEN, "m": 1},
                data={"action": "act"}),
        ]
        for a in attacks:
            v = k.apply(a)
            self.assertFalse(v.accepted, (a.kind, v))
        v = k.apply(Act("post", OPEN, "plant",
                        data={"from_boundary": "outside:src",
                              "to_boundary": "plant", "kind": "credit",
                              "quantity": 1, "unit": "unit", "n": 99}))
        self.assertEqual(v.code, 702)
        self.assertIn("actor identity", v.clause)
        # no book born at boundary OPEN, no grant holder OPEN
        self.assertNotIn((OPEN, "credit"), k.boards["plant"].books)
        self.assertTrue(all(isinstance(g.holder, str)
                            for g in k.grants.values()))
        # legal counterparts accept
        self.assertTrue(k.apply(post("root", 1)).accepted)
        self.assertTrue(grant(k, "lead", {"post"}).accepted)

    def test_genesis_owner_open_refuses(self):
        k = Kernel()
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(owner=OPEN)))
        self.assertFalse(v.accepted)
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(owner=None)))
        self.assertFalse(v.accepted)


class B7Precedence(unittest.TestCase):
    def test_stratum_before_bridge_phase(self):
        # reported post at sample phase: stratum clause 5 (701)
        # before bridge phase clause 7 (600)
        k = genesis()
        v = k.apply(Act("post", "root", "plant", phase=Phase.SAMPLE,
                        stratum=Stratum.REPORTED,
                        data={"from_boundary": "outside:src",
                              "to_boundary": "plant", "kind": "credit",
                              "quantity": 1, "unit": "unit"}))
        self.assertEqual(v.code, 701)

    def test_board_before_bridge_phase(self):
        # enacted post at sample phase on closed board: board
        # clause 6 (706) before bridge phase clause 7 (600)
        k = genesis()
        assert k.apply(Act("close_carry_out", "root", "plant",
                           data={"disposition": "settle"})).accepted
        v = k.apply(Act("post", "root", "plant", phase=Phase.SAMPLE,
                        data={"from_boundary": "outside:src",
                              "to_boundary": "plant", "kind": "credit",
                              "quantity": 1, "unit": "unit"}))
        self.assertEqual(v.code, 706)

    def test_duplicate_before_board_state(self):
        k = genesis()
        self.assertTrue(k.apply(post("root", 1)).accepted)
        assert k.apply(Act("close_carry_out", "root", "plant",
                           data={"disposition": {
                               "outside:src|credit": "settle",
                               "plant|credit": "settle"}})).accepted
        self.assertEqual(k.apply(post("root", 1)).code, 611)

    def test_horizon_time_before_authority(self):
        k = genesis(horizon="bounded", horizon_deadline=1)
        k.apply(Act("anchor", "root", "plant", data={"jump": 5}))
        # stranger post past horizon: time clause 9 (705) before
        # authority clause 10 (702)
        self.assertEqual(k.apply(post("stranger", 1)).code, 705)


class ExtrasB5B6B8(unittest.TestCase):
    def test_b5_may_m_omission_refuses_open_accepts(self):
        k = genesis()
        v = k.apply(Act("act", "root", "plant", verb="GRANT",
                        roles={"s": "a", "o": "b", "k": "post"},
                        data={"action": "act"}))
        self.assertEqual(v.code, 704)
        v = k.apply(Act("act", "root", "plant", verb="GRANT",
                        roles={"s": "a", "o": "b", "k": "post", "m": OPEN},
                        data={"action": "act"}))
        self.assertTrue(v.accepted, v)

    def test_b6_admit_expired_boundary_grant_705(self):
        k = genesis()
        assert grant(k, "lead", {"admit"}, scope=scope(expiry=0)).accepted
        k.apply(Act("anchor", "root", "plant", data={"jump": 5}))
        v = k.apply(Act("admit", "lead", "plant",
                        data={"member": "newbie", "member_consent": True}))
        self.assertEqual(v.code, 705)

    def test_b8_projected_f1_verb_refuses(self):
        k = genesis()
        v = k.apply(Act("act", "root", "plant", verb="NOTE",
                        stratum=Stratum.PROJECTED,
                        roles={"s": "a", "o": "b", "src": "x",
                               "m": {"type": "text", "value": "hi"}},
                        data={"action": "act"}))
        self.assertEqual(v.code, 500)


    def test_p8_act_begin_end_interval_discipline(self):
        k = genesis()
        v = k.apply(Act("act", "root", "plant", verb="CREATE",
                        phase=Phase.END,
                        roles={"s": "a", "o": "b", "m": VOID},
                        data={"action": "act"}))
        self.assertEqual(v.code, 603)
        self.assertTrue(k.apply(Act("act", "root", "plant", verb="CREATE",
                        phase=Phase.BEGIN,
                        roles={"s": "a", "o": "b", "m": VOID},
                        data={"action": "act"})).accepted)
        self.assertTrue(k.apply(Act("act", "root", "plant", verb="CREATE",
                        phase=Phase.END,
                        roles={"s": "a", "o": "b", "m": VOID},
                        data={"action": "act", "n": 1})).accepted)

    def test_p9_rerevoke_refuses(self):
        k = genesis()
        assert grant(k, "lead", {"post"}).accepted
        gid = list(k.grants)[-1]
        self.assertTrue(k.apply(Act("revoke", "root", "plant",
                            data={"target_grant": gid})).accepted)
        self.assertEqual(k.apply(Act("revoke", "root", "plant",
                            data={"target_grant": gid, "n": 1})).code, 706)

    def test_p10_consent_grant_dies_on_close(self):
        k = genesis()
        assert k.apply(Act("auto_accept", "newbie", "plant",
                       data={"member": "newbie",
                             "scope": scope(counterparty="newbie",
                                            uses=5)})).accepted
        ag = k.derived_record(k.history[-1])["grant_created"]
        assert k.apply(Act("close_carry_out", "root", "plant",
                           data={"disposition": "settle"})).accepted
        self.assertFalse(k.grants[ag].live)

    def test_c10_history_immutable_vs_caller(self):
        k = genesis()
        a = post("root", 1)
        assert k.apply(a).accepted
        a.data["quantity"] = 999
        self.assertEqual(k.recompute_history_digest(),
                         k.history_digest())


if __name__ == "__main__":
    unittest.main()
