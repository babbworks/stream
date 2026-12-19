"""Statement-traced tests. Each names counterexample it kills.
Run: python3 -m unittest discover -s tests -v  (from package root)
"""
import itertools
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel import *  # noqa: F401,F403
from stream_kernel.kernel import Kernel, Act, Scope, Profile, OPEN, Phase, Stratum


def opening(board="plant", **over):
    # v2: purpose at INITIATE (Q42), explicit deadline, explicit owner
    # grant declaration (Q47) minted at opening; owner then acts under it.
    d = {"horizon": "standing-review", "reason_relation": "serves",
         "purpose": "run brackets", "pace": "per-shift",
         "suspension_mode": "holding", "owner": "root",
         "horizon_deadline": OPEN, "units": {"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed:item":"item","parcel":"unit"}, 
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, board, OPEN, OPEN),
                         "placement": OPEN}}
    d.update(over)
    return d


def genesis(profile=None, params=None, **over):
    k = Kernel()
    d = opening(**over)
    if profile:
        d["profile"] = profile
        d["params"] = params or {}
    # F4: fixture boundary "cell" is a genesis-declared member.
    d["initial_grants"] = list(d.pop("initial_grants", [])) + [
        {"holder": "cell", "actions": {"admit"},
         "scope": Scope("cell", OPEN, "plant", 1, OPEN), "placement": OPEN}]
    v = k.apply(Act("genesis", "root", "plant", data=d))
    assert v.accepted, v
    return k


def scope(**over):
    s = {"counterparty": OPEN, "kind": OPEN, "boundary": "plant",
         "uses": 10, "expiry": OPEN}
    s.update(over)
    return Scope(**s)


def grant(k, holder="lead", actions=("post", "act"), actor="root", **kw):
    v = k.apply(Act("grant", actor, "plant",
                    roles={"for": holder},
                    data={"holder": holder, "actions": set(actions),
                          "placement": {"board"},
                          "scope": kw.pop("scope", scope()), **kw}))
    return v


class Geometry(unittest.TestCase):
    def test_coordinate_formula_and_names(self):
        # counterexample: hand-copied coordinate drift
        for c in range(128):
            co = coord_of(c)
            self.assertEqual(co.c, c)
            self.assertEqual(lookup_verb(verb_at(c).lower()), c)  # Q16 fold
        self.assertEqual(verb_at(12), "GRANT")
        self.assertEqual(verb_at(117), "UNPETITION")
        self.assertEqual(verb_at(125), "UNASSIGN")
        self.assertEqual(sum(1 for c in range(128) if coord_of(c).initiable), 96)
        self.assertEqual(sum(1 for c in range(128) if coord_of(c).secondary), 32)

    def test_unreachable_refuses(self):
        k = genesis()
        v = k.apply(Act("act", "root", "plant", verb="QUESTION",
                        roles={"s": "a", "o": "b", "src": "x", "m": {"type": "void"}},
                        stratum=Stratum.REPORTED))
        self.assertFalse(v.accepted); self.assertEqual(v.code, 600)

    def test_missing_role_all_phases(self):
        k = genesis()
        for ph in Phase:
            v = k.apply(Act("act", "root", "plant", verb="GRANT", phase=ph,
                            roles={"s": "a"}))
            self.assertEqual(v.code, 704, ph)

    def test_sample_purity_no_use_consumed(self):
        k = genesis(); grant(k)
        gid = list(k.grants)[-1]  # [0] is owner grant (Q47)
        before = k.grants[gid].uses_left
        v = k.apply(Act("act", "lead", "plant", verb="CREATE",
                        phase=Phase.SAMPLE, roles={"s": "a", "o": "b", "m": {"type": "void"}},
                        grant_id=gid, data={"action": "act"}))
        self.assertTrue(v.accepted)
        self.assertEqual(k.grants[gid].uses_left, before)

    def test_begin_end_pairing(self):
        k = genesis()
        self.assertEqual(k.apply(Act("end", "root", "plant", verb="OPEN",
                                     phase=Phase.END,
                                     data={"key": "i1"})).code, 603)
        self.assertTrue(k.apply(Act("begin", "root", "plant", verb="OPEN",
                                    phase=Phase.BEGIN,
                                    data={"key": "i1"})).accepted)
        self.assertTrue(k.apply(Act("end", "root", "plant", verb="OPEN",
                                    phase=Phase.END,
                                    data={"key": "i1"})).accepted)


class AuthorityFND157(unittest.TestCase):
    """Seven authority attacks (reconstructed families; spec names three:
    stranger grant, act without grant, closure accept without offer)."""

    def test_1_stranger_grant(self):
        k = genesis()
        self.assertEqual(grant(k, actor="stranger").code, 702)

    def test_2_act_without_grant(self):
        k = genesis()
        v = k.apply(Act("act", "stranger", "plant", verb="CREATE",
                        roles={"s": "a", "o": "b", "m": {"type": "void"}}, data={"action": "act"}))
        self.assertEqual(v.code, 702)

    def test_3_closure_accept_without_offer(self):
        k = genesis()
        v = k.apply(Act("close_accept", "root", "plant",
                        data={"disposition": "settle"}))
        self.assertEqual(v.code, 706)

    def test_4_amend_widen(self):
        k = genesis(); grant(k)
        gid = list(k.grants)[-1]  # [0] is owner grant (Q47)
        v = k.apply(Act("amend_grant", "root", "plant",
                        data={"target_grant": gid, "uses_left": 999}))
        self.assertEqual(v.code, 702)

    def test_5_revoked_grant_act(self):
        k = genesis(); grant(k)
        gid = list(k.grants)[-1]  # [0] is owner grant (Q47)
        k.apply(Act("revoke", "root", "plant", data={"target_grant": gid}))
        v = k.apply(Act("act", "lead", "plant", verb="CREATE",
                        roles={"s": "a", "o": "b", "m": {"type": "void"}}, grant_id=gid,
                        data={"action": "act"}))
        self.assertEqual(v.code, 702)

    def test_6_exhausted_grant_act(self):
        k = genesis(); grant(k, scope=scope(uses=1))
        gid = list(k.grants)[-1]  # [0] is owner grant (Q47)
        a = lambda n: Act("act", "lead", "plant", verb="CREATE",
                          roles={"s": "a", "o": "b", "m": {"type": "void"}}, grant_id=gid,
                          data={"action": "act", "n": n})
        self.assertTrue(k.apply(a(1)).accepted)
        self.assertEqual(k.apply(a(2)).code, 702)

    def test_7_force_close_without_authority(self):
        k = genesis()
        v = k.apply(Act("close_force", "stranger", "plant", reason="fire",
                        data={"disposition": "settle"}))
        self.assertEqual(v.code, 702)

    def test_delegate_narrows_only(self):
        k = genesis(); grant(k, actions=("post",))
        gid = list(k.grants)[-1]  # [0] is owner grant (Q47)
        v = k.apply(Act("delegate", "lead", "plant", grant_id=gid,
                        data={"holder": "op", "actions": {"post", "close"},
                              "placement": {"board"}, "scope": scope(uses=5)}))
        self.assertEqual(v.code, 702)
        v = k.apply(Act("delegate", "lead", "plant", grant_id=gid,
                        data={"holder": "op", "actions": {"post"},
                              "placement": {"board"}, "scope": scope(uses=5)}))
        self.assertTrue(v.accepted, v)


class ScopeAbsence(unittest.TestCase):
    def test_omission_refuses_explicit_open_ok(self):
        k = genesis()
        bad = Scope(counterparty=None, kind=OPEN, boundary="plant",
                    uses=1, expiry=OPEN)
        self.assertEqual(grant(k, scope=bad).code, 704)
        self.assertTrue(grant(k, scope=scope(counterparty=OPEN)).accepted)

    def test_a07_27_combinations(self):
        # A07 shape: scope names counterparty/kind/boundary; of 27 combos
        # (match/mismatch/open per field in admission check) only fully
        # matching passes when scope is fully named.
        s = Scope(counterparty="stores", kind="delivery", boundary="plant",
                  uses=10, expiry=OPEN)
        passes = 0
        for cp, kd, bd in itertools.product(
                ("stores", "other", None), ("delivery", "other", None),
                ("plant", "other", None)):
            if s.matches(cp, kd, bd):
                passes += 1
        self.assertEqual(passes, 1)

    def test_auto_accept_and_in_rule_c(self):
        k = genesis()
        # boundary authority alone insufficient (member side missing)
        v = k.apply(Act("admit", "root", "plant", data={"member": "op"}))
        self.assertEqual(v.code, 702)
        # member consent alone insufficient (stranger boundary side)
        v = k.apply(Act("admit", "stranger", "plant",
                        data={"member": "op", "member_consent": True}))
        self.assertEqual(v.code, 702)
        # auto-accept standing consent + boundary authority admits, labelled
        v = k.apply(Act("auto_accept", "root", "plant",
                        data={"scope": Scope(counterparty="op", kind="delivery",
                                             boundary="plant", uses=3,
                                             expiry=OPEN)}))
        self.assertTrue(v.accepted, v)
        act = Act("admit", "root", "plant",
                  data={"member": "op", "counterparty": "op", "kind": "delivery"})
        self.assertTrue(k.apply(act).accepted)
        self.assertTrue(k.derived_record(act)["admission_provenance"].startswith("auto:"))


class Lifecycle(unittest.TestCase):
    def test_offer_accept_refuse_force(self):
        k = genesis()
        self.assertTrue(k.apply(Act("close_offer", "root", "plant")).accepted)
        self.assertEqual(k.boards["plant"].state, "open")  # offer alone no close
        self.assertTrue(k.apply(Act("close_refuse", "root", "plant")).accepted)
        self.assertEqual(k.boards["plant"].state, "open")
        k.apply(Act("close_offer", "root", "plant", data={"offer_id": "o2"}))
        v = k.apply(Act("close_accept", "root", "plant",
                        data={"offer_id": "o2", "disposition": "settle"}))
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.boards["plant"].state, "closed")
        # no resurrection
        v = k.apply(Act("act", "root", "plant", verb="CREATE",
                        roles={"s": "a", "o": "b", "m": {"type": "void"}}, data={"action": "act"}))
        self.assertEqual(v.code, 706)

    def test_force_needs_typed_reason_and_marks(self):
        k = genesis()
        self.assertEqual(k.apply(Act("close_force", "root", "plant",
                                     data={"disposition": "settle"})).code, 704)
        v = k.apply(Act("close_force", "root", "plant", reason="safety",
                        data={"disposition": "typed-gap"}))
        self.assertTrue(v.accepted)
        self.assertTrue(k.boards["plant"].forced_close)
        self.assertEqual(len(k.boards["plant"].gaps), 1)

    def test_suspension_modes(self):
        k = genesis(suspension_mode="consuming", horizon_deadline=5)
        k.apply(Act("suspend", "root", "plant"))
        k.apply(Act("anchor", "root", "plant", data={"jump": 10}))
        self.assertEqual(k.apply(Act("resume", "root", "plant")).code, 706)
        k2 = genesis(suspension_mode="holding", horizon_deadline=5)
        k2.apply(Act("suspend", "root", "plant"))
        self.assertTrue(k2.apply(Act("resume", "root", "plant")).accepted)


class BooksStrata(unittest.TestCase):
    def post(self, k, actor="root", **d):
        base = {"from_boundary": "outside:stores", "to_boundary": "plant",
                "kind": "material", "quantity": 10, "unit": "kg"}
        base.update(d)
        return k.apply(Act("post", actor, "plant", data=base))

    def test_conservation_and_outside(self):
        k = genesis()
        self.assertTrue(self.post(k).accepted)
        self.assertEqual(k.balance("plant", "plant", "material"), 10)
        self.assertEqual(k.balance("plant", "outside:stores", "material"), -10)
        self.assertEqual(self.post(k, to_boundary="outside").code, 704)
        self.assertEqual(self.post(k, unit="lb").code, 710)
        v = self.post(k, from_boundary="plant", to_boundary="cell", quantity=99)
        self.assertEqual(v.code, 703)

    def test_placement_above_authority(self):
        k = genesis(placement={"material": "ancestor"})
        grant(k)
        gid = list(k.grants)[-1]  # [0] is owner grant (Q47)
        act = Act("post", "lead", "plant", grant_id=gid,
                  data={"from_boundary": "outside:stores",
                        "to_boundary": "plant", "kind": "material",
                        "quantity": 1, "unit": "kg"})
        self.assertEqual(k.apply(act).code, 702)

    def test_strata_never_leak_promotion_once(self):
        k = genesis()
        v = k.apply(Act("post", "root", "plant", stratum=Stratum.REPORTED,
                        data={"from_boundary": "outside:s", "to_boundary": "plant",
                              "kind": "material", "quantity": 1, "unit": "kg"}))
        self.assertEqual(v.code, 701)
        # marker-only promotion abolished (Q44), even for a real target
        proj = Act("act", "root", "plant", verb="CREATE",
                   stratum=Stratum.PROJECTED,
                   roles={"s": "a", "o": "b", "m": {"type": "void"}})
        self.assertTrue(k.apply(proj).accepted)
        self.assertEqual(k.apply(Act("promote_stratum", "root", "plant",
                                     reason="verified",
                                     data={"target": "report-1"})).code, 701)
        # fresh enacted act citing the projection, standing on its own grant
        from stream_kernel.kernel import act_digest
        fresh = Act("act", "root", "plant", verb="CREATE",
                    roles={"s": "a", "o": "b", "m": {"type": "void"}},
                    cites=(act_digest(proj),),
                    data={"action": "act", "projection_cite": act_digest(proj)})
        self.assertTrue(k.apply(fresh).accepted)


class Profiles(unittest.TestCase):
    def machining(self, **over):
        d = {"name": "machining", "version": "1", "author": "sector",
             "schema": {"rate": {"type": "int", "min": 1, "max": 100},
                        "fresh": {"type": "int", "min": 0, "max": 60,
                                  "open_ok": True}},
             "vectors": ("v1",)}
        d.update(over)
        return Profile(**d)

    def test_params_explicit_no_defaults(self):
        p = self.machining()
        k = Kernel()
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(profile=p, params={"rate": 10})))
        self.assertEqual(v.code, 704)  # fresh omitted, no default fills it
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(profile=p, params={"rate": 999, "fresh": OPEN})))
        self.assertEqual(v.code, 707)  # out of range
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(profile=p, params={"rate": 10, "fresh": OPEN})))
        self.assertTrue(v.accepted, v)

    def test_one_per_board_and_hash(self):
        p = self.machining()
        k = Kernel()
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(profiles=[p, p], params={"rate": 1, "fresh": 1})))
        self.assertEqual(v.code, 707)
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(profile=p, profile_hash="deadbeef",
                                     params={"rate": 1, "fresh": 1})))
        self.assertEqual(v.code, 707)

    def test_promotion_discipline_and_pace(self):
        bad = self.machining(promotions=({"field": "pace"},))
        self.assertIsNotNone(bad.validate())  # declaration alone promotes nothing
        p = self.machining(
            promotions=({"field": "pace", "bridge": "pace check on posting",
                         "loss": "no pace declaration, no open",
                         "vectors": ["fast-refuses"], "cost": "1 check",
                         "bound": 5, "clause": "pace bound"},),
            added_refusals=("pace",))
        k = genesis(profile=p, params={"rate": 10, "fresh": 5})
        v = k.apply(Act("act", "root", "plant", verb="CREATE",
                        roles={"s": "a", "o": "b", "m": {"type": "void"}},
                        data={"action": "act", "pace": 9}))
        self.assertEqual(v.code, 707)
        v = k.apply(Act("act", "root", "plant", verb="CREATE",
                        roles={"s": "a", "o": "b", "m": {"type": "void"}},
                        data={"action": "act", "pace": 3, "n": 1}))
        self.assertTrue(v.accepted)

    def test_child_same_or_narrower_and_severance(self):
        parent = self.machining()
        k = genesis(profile=parent, params={"rate": 10, "fresh": 5})
        lax = Profile(name="lax", version="1", author="x")
        v = k.apply(Act("initiate", "root", "cell",
                        data=opening("cell", profile=lax, params={}, parent="plant")))
        self.assertEqual(v.code, 707)
        narrow = self.machining(name="machining-rework", parents=(parent.hash,),
                                schema={"rate": {"type": "int", "min": 5, "max": 50},
                                        "fresh": {"type": "int", "min": 0,
                                                  "max": 60, "open_ok": True}})
        v = k.apply(Act("initiate", "root", "cell",
                        data=opening("cell", profile=narrow, parent="plant",
                                     params={"rate": 10, "fresh": 5})))
        self.assertTrue(v.accepted, v)

    def test_contact_homomorphism_or_refuse(self):
        p = self.machining()
        k = genesis(profile=p, params={"rate": 10, "fresh": 5})
        other = Profile(name="logistics", version="1", author="y")
        v = k.apply(Act("initiate", "root", "depot",
                        data=opening("depot", profile=p, parent="plant",
                                     params={"rate": 10, "fresh": 5})))
        self.assertTrue(v.accepted, v)
        # same profile contact admits; different-profile sender without map refuses
        k.boards["depot"].profile = other  # simulate foreign board fold
        k.boards["depot"].profile_hash = other.hash
        v = k.apply(Act("contact", "root", "plant",
                        data={"sender_board": "depot"}))
        self.assertEqual(v.code, 708)
        v = k.apply(Act("contact", "root", "plant",
                        data={"sender_board": "depot",
                              "homomorphism": {"map": "logistics->machining",
                                               "loss": "pace annotation"}}))
        self.assertTrue(v.accepted, v)


class CanonicalReplayO(unittest.TestCase):
    def test_canonical_or_refused(self):
        data = canonical_bytes({"b": 1, "a": [OPEN]})
        self.assertEqual(parse_canonical(data), {"a": [{"$open": True}], "b": 1})
        with self.assertRaises(ValueError):
            parse_canonical(b'{ "a": 1 }')

    def test_replay_equivalence_split_digests(self):
        acts = [Act("genesis", "root", "plant", data=opening()),
                Act("grant", "root", "plant", roles={"for": "lead"},
                    data={"holder": "lead", "actions": {"act"}, "placement": {"board"}, "scope": scope()}),
                Act("act", "stranger", "plant", verb="CREATE",
                    roles={"s": "a", "o": "b", "m": {"type": "void"}}, data={"action": "act"})]
        k1, k2 = Kernel.replay(acts), Kernel.replay(acts)
        self.assertEqual(k1.equivalence_key(), k2.equivalence_key())
        self.assertNotEqual(k1.history_digest(), k1.effect_digest())

    def test_o_rule_and_fnd159_expected_break(self):
        # d-113 beneficiary derivation: grant for self over own book => O=0.
        # FND-159: v0.1c/PR128 refuse O=0 accept O=1 here. This kernel
        # follows d-113; the divergence is a declared/expected break,
        # pinned visibly, not hidden.
        k = genesis()
        act = Act("grant", "root", "plant", verb="GRANT", declared_o=0,
                  roles={"s": "root", "o": "book", "k": "post", "for": "root"},
                  data={"holder": "root", "actions": {"post"}, "placement": {"board"}, "scope": scope()})
        self.assertTrue(k.apply(act).accepted)
        k2 = genesis()
        act2 = Act("grant", "root", "plant", verb="GRANT", declared_o=1,
                   roles={"s": "root", "o": "book", "k": "post", "for": "root"},
                   data={"holder": "root", "actions": {"post"}, "placement": {"board"}, "scope": scope()})
        self.assertEqual(k2.apply(act2).code, 500)  # legacy O=1 refuses here
        # grant for other => O=1
        self.assertEqual(derive_o(Act("grant", "root", "plant",
                                      roles={"for": "lead"}), "root"), 1)

    def test_seal_irreversible_and_duplicate(self):
        k = genesis()
        self.assertTrue(k.apply(Act("seal", "root", "plant")).accepted)
        self.assertEqual(k.apply(Act("seal", "root", "plant",
                                     data={"reverse": True})).code, 601)
        a = Act("act", "root", "plant", verb="CREATE", phase=Phase.SAMPLE,
                roles={"s": "a", "o": "b", "m": {"type": "void"}},
                data={"n": 1})
        self.assertTrue(k.apply(a).accepted)
        self.assertEqual(k.apply(Act("act", "root", "plant", verb="CREATE",
                                     phase=Phase.SAMPLE,
                                     roles={"s": "a", "o": "b",
                                            "m": {"type": "void"}},
                                     data={"n": 1})).code, 611)
        self.assertEqual(k.apply(Act("sample", "root", "plant")).code, 600)


if __name__ == "__main__":
    unittest.main()
