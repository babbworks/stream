"""v2 defect counterexamples: every deep-analysis defect gets an
attack-refused and a legal-path-accepted test. Q42-Q57, 2026-12-17.
Run: python3 -m unittest discover -s tests -v (from package root)
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel import *  # noqa: F401,F403
from stream_kernel.kernel import (BRIDGE, UNMAPPABLE, Kernel, Act, Scope,
                                  Profile, OPEN, Phase, Stratum, act_digest,
                                  compiled_coordinate, compose_address)


def opening(board="plant", **over):
    d = {"horizon": "standing-review", "reason_relation": "serves",
         "purpose": "run brackets", "pace": "per-shift",
         "suspension_mode": "holding", "owner": "root",
         "horizon_deadline": OPEN, "units": {"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed-item":"item","parcel":"unit"}, 
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, board, OPEN, OPEN),
                         "placement": OPEN}}
    d.update(over)
    return d


def genesis(board="plant", **over):
    if board == "plant":
        # F4: fixture boundary "cell" is a genesis-declared member.
        over["initial_grants"] = list(over.pop("initial_grants", [])) + [
            {"holder": "cell", "actions": {"admit"},
             "scope": Scope("cell", OPEN, "plant", 1, OPEN),
             "placement": OPEN}]
    k = Kernel()
    v = k.apply(Act("genesis", "root", board, data=opening(board, **over)))
    assert v.accepted, v
    return k


def scope(**over):
    s = {"counterparty": OPEN, "kind": OPEN, "boundary": "plant",
         "uses": 10, "expiry": OPEN}
    s.update(over)
    return Scope(**s)


def grant(k, holder="lead", actions=("post", "act"), actor="root", **kw):
    return k.apply(Act("grant", actor, "plant", roles={"for": holder},
                       data={"holder": holder, "actions": set(actions),
                             "placement": kw.pop("placement", {"board"}),
                             "scope": kw.pop("scope", scope()), **kw}))


def post_act(actor="root", **d):
    base = {"from_boundary": "outside:stores", "to_boundary": "plant",
            "kind": "material", "quantity": 10, "unit": "kg"}
    base.update(d)
    return Act("post", actor, "plant", data=base)


VOID = {"type": "void"}


class ProjectedStratumLeak(unittest.TestCase):
    def test_projected_effects_refuse_and_mint_nothing(self):
        k = genesis()
        n_grants, n_boards = len(k.grants), len(k.boards)
        attacks = [
            Act("auto_accept", "root", "plant", stratum=Stratum.PROJECTED,
                data={"scope": scope(counterparty="op")}),
            Act("initiate", "root", "cell", stratum=Stratum.PROJECTED,
                data=opening("cell", parent="plant")),
            Act("grant", "root", "plant", stratum=Stratum.PROJECTED,
                roles={"for": "lead"},
                data={"holder": "lead", "actions": {"act"},
                      "placement": {"board"}, "scope": scope()}),
            Act("post", "root", "plant", stratum=Stratum.PROJECTED,
                data={"from_boundary": "outside:s", "to_boundary": "plant",
                      "kind": "material", "quantity": 1, "unit": "kg"}),
            Act("suspend", "root", "plant", stratum=Stratum.REPORTED),
            Act("close_offer", "root", "plant", stratum=Stratum.PROJECTED),
        ]
        for a in attacks:
            self.assertEqual(k.apply(a).code, 701, a.kind)
        self.assertEqual(len(k.grants), n_grants)
        self.assertEqual(len(k.boards), n_boards)
        self.assertEqual(k.boards["plant"].state, "open")
        self.assertEqual(k.balance("plant", "plant", "material"), 0)

    def test_projection_records_only_fresh_enacted_citing_effects(self):
        k = genesis(); grant(k)
        gid = list(k.grants)[-1]
        before = k.grants[gid].uses_left
        proj = Act("act", "lead", "plant", verb="CREATE",
                   stratum=Stratum.PROJECTED,
                   roles={"s": "a", "o": "b", "m": VOID}, grant_id=gid)
        self.assertTrue(k.apply(proj).accepted)          # record only
        self.assertEqual(k.grants[gid].uses_left, before)  # consumes nothing
        # citation confers no authority: stranger citing it still refuses
        stranger = Act("post", "stranger", "plant",
                       cites=(act_digest(proj),),
                       data={"from_boundary": "outside:s",
                             "to_boundary": "plant", "kind": "material",
                             "quantity": 1, "unit": "kg",
                             "projection_cite": act_digest(proj)})
        self.assertEqual(k.apply(stranger).code, 702)
        # fresh enacted act citing the projection, on its own grant: effects
        fresh = post_act(quantity=4)
        fresh.cites = (act_digest(proj),)
        fresh.data["projection_cite"] = act_digest(proj)
        self.assertTrue(k.apply(fresh).accepted)
        self.assertEqual(k.balance("plant", "plant", "material"), 4)
        # unresolved / wrong-stratum citations refuse 603
        bad = post_act(quantity=1)
        bad.cites = ("0" * 64,); bad.data["projection_cite"] = "0" * 64
        self.assertEqual(k.apply(bad).code, 603)
        bad2 = post_act(quantity=1)
        bad2.cites = (act_digest(fresh),)
        bad2.data["projection_cite"] = act_digest(fresh)  # enacted, not projection
        self.assertEqual(k.apply(bad2).code, 603)


class OwnerUnderGrants(unittest.TestCase):
    def test_owner_no_bypass_after_revoke_narrow_exhaust(self):
        k = genesis()
        self.assertTrue(k.apply(Act(
            "act", "root", "plant", verb="CREATE",
            roles={"s": "a", "o": "b", "m": VOID},
            data={"action": "act"})).accepted)  # legal: under owner grant
        owner_gid = list(k.grants)[0]
        self.assertTrue(k.apply(Act("revoke", "root", "plant",
                                    data={"target_grant": owner_gid})).accepted)
        self.assertEqual(k.apply(Act(
            "act", "root", "plant", verb="CREATE",
            roles={"s": "a", "o": "b", "m": VOID},
            data={"action": "act", "n": 2})).code, 702)  # owner, no grant
        self.assertEqual(k.apply(post_act()).code, 702)

        k2 = genesis()
        gid2 = list(k2.grants)[0]
        self.assertTrue(k2.apply(Act(
            "amend_grant", "root", "plant",
            data={"target_grant": gid2, "actions": {"act"}})).accepted)
        self.assertEqual(k2.apply(post_act()).code, 702)   # narrowed away
        self.assertTrue(k2.apply(Act(
            "act", "root", "plant", verb="CREATE",
            roles={"s": "a", "o": "b", "m": VOID},
            data={"action": "act"})).accepted)              # still covered

        og = {"actions": {OPEN}, "placement": OPEN,
              "scope": Scope(OPEN, OPEN, "plant", 1, OPEN)}
        k3 = genesis(owner_grant=og)
        a = lambda n: Act("act", "root", "plant", verb="CREATE",
                          roles={"s": "a", "o": "b", "m": VOID},
                          data={"action": "act", "n": n})
        self.assertTrue(k3.apply(a(1)).accepted)
        self.assertEqual(k3.apply(a(2)).code, 702)  # owner grant exhausted

    def test_opening_without_owner_grant_refuses(self):
        k = Kernel()
        d = opening(); del d["owner_grant"]
        self.assertEqual(k.apply(Act("genesis", "root", "plant", data=d)).code, 704)
        d = opening()
        d["owner_grant"] = {"actions": {OPEN}, "placement": OPEN,
                            "scope": Scope(OPEN, OPEN, "elsewhere", OPEN, OPEN)}
        self.assertEqual(k.apply(Act("genesis", "root", "plant", data=d)).code, 704)


class StrangerCloseRefuseEnd(unittest.TestCase):
    def test_stranger_close_refuse(self):
        k = genesis()
        self.assertTrue(k.apply(Act("close_offer", "root", "plant")).accepted)
        self.assertEqual(k.apply(Act("close_refuse", "stranger", "plant")).code, 702)
        self.assertEqual(k.boards["plant"].offers["offer-1"]["state"], "live")
        self.assertTrue(k.apply(Act("close_refuse", "root", "plant")).accepted)
        self.assertEqual(k.boards["plant"].state, "open")

    def test_stranger_and_non_opener_end(self):
        k = genesis(); grant(k, actions=("act",))
        self.assertTrue(k.apply(Act("begin", "root", "plant", verb="OPEN",
                                    phase=Phase.BEGIN,
                                    data={"key": "i1"})).accepted)
        end = lambda actor: Act("end", actor, "plant", verb="OPEN",
                                phase=Phase.END, data={"key": "i1"})
        self.assertEqual(k.apply(end("stranger")).code, 702)
        self.assertEqual(k.apply(end("lead")).code, 702)  # act grant, not opener/end
        self.assertIn("i1", k.boards["plant"].intervals)
        self.assertTrue(k.apply(end("root")).accepted)
        # legal: opener with begin/end grant ends own interval
        grant(k, holder="op", actions=("begin", "end"))
        self.assertTrue(k.apply(Act("begin", "op", "plant", verb="OPEN",
                                    phase=Phase.BEGIN,
                                    data={"key": "i2"})).accepted)
        self.assertTrue(k.apply(Act("end", "op", "plant", verb="OPEN",
                                    phase=Phase.END,
                                    data={"key": "i2"})).accepted)


class SeveranceAndProfileChild(unittest.TestCase):
    def test_self_severance_refuses_books_survive(self):
        k = genesis()
        self.assertTrue(k.apply(post_act()).accepted)
        v = k.apply(Act("sever", "root", "plant",
                        data={"successor": "plant", "genealogy": ["plant"]}))
        self.assertEqual(v.code, 706)
        self.assertEqual(k.balance("plant", "plant", "material"), 10)
        self.assertEqual(k.boards["plant"].state, "open")
        # legal severance to a live successor transfers books
        self.assertTrue(k.apply(Act("initiate", "root", "cell",
                                    data=opening("cell", parent="plant"))).accepted)
        self.assertTrue(k.apply(Act("sever", "root", "plant",
                                    data={"successor": "cell",
                                          "genealogy": ["plant"]})).accepted)
        self.assertEqual(k.balance("cell", "plant", "material"), 10)
        self.assertEqual(k.boards["cell"].genealogy, ("plant",))
        a = post_act(); a.data["n"] = 99
        self.assertEqual(k.apply(a).code, 706)  # severed: no resurrection (distinct act; identical would be 611)

    def machining(self):
        return Profile(name="machining", version="1", author="sector",
                       schema={"rate": {"type": "int", "min": 1, "max": 100}},
                       vectors=("v1",))

    def test_no_profile_child_escape_refuses(self):
        p = self.machining()
        k = genesis(profile=p, params={"rate": 10})
        v = k.apply(Act("initiate", "root", "cell",
                        data=opening("cell", parent="plant")))
        self.assertEqual(v.code, 707)  # omission escape closed
        self.assertNotIn("cell", k.boards)
        v = k.apply(Act("initiate", "root", "cell",
                        data=opening("cell", parent="plant", profile=p,
                                      params={"rate": 10})))
        self.assertTrue(v.accepted, v)  # same profile legal

    def test_sever_successor_profile_checked(self):
        p = self.machining()
        k = genesis(profile=p, params={"rate": 10})
        self.assertTrue(k.apply(Act(
            "initiate", "root", "cell",
            data=opening("cell", parent="plant", profile=p,
                         params={"rate": 10}))).accepted)
        # foreign unprofiled board cannot silently inherit via severance
        self.assertTrue(k.apply(Act("genesis", "root", "depot",
                                    data=opening("depot"))).accepted)
        v = k.apply(Act("sever", "root", "plant",
                        data={"successor": "depot", "genealogy": ["plant"]}))
        self.assertEqual(v.code, 707)
        v = k.apply(Act("sever", "root", "plant",
                        data={"successor": "depot", "genealogy": ["plant"],
                              "profile_severance": True}))
        self.assertTrue(v.accepted, v)  # declared severance legal


class MarkerPromotionAbolished(unittest.TestCase):
    def test_promotion_of_nonexistent_and_existent_refuses(self):
        k = genesis()
        self.assertEqual(k.apply(Act("promote_stratum", "root", "plant",
                                     reason="verified",
                                     data={"target": "nope"})).code, 701)
        proj = Act("act", "root", "plant", verb="CREATE",
                   stratum=Stratum.PROJECTED,
                   roles={"s": "a", "o": "b", "m": VOID})
        self.assertTrue(k.apply(proj).accepted)
        self.assertEqual(k.apply(Act("promote_stratum", "root", "plant",
                                     reason="verified",
                                     data={"target": act_digest(proj)})).code, 701)
        self.assertEqual(k.balance("plant", "plant", "material"), 0)


class ExpiryEnforced(unittest.TestCase):
    def test_grant_expiry(self):
        k = genesis()
        grant(k, scope=scope(expiry=0))
        a = lambda n: Act("act", "lead", "plant", verb="CREATE",
                          roles={"s": "a", "o": "b", "m": VOID},
                          data={"action": "act", "n": n})
        self.assertTrue(k.apply(a(1)).accepted)       # clock 0 <= expiry 0
        self.assertTrue(k.apply(Act("anchor", "root", "plant",
                                    data={"jump": 1})).accepted)
        self.assertEqual(k.apply(a(2)).code, 705)      # expired at effect moment

    def test_auto_accept_expiry_and_delegate_expiry_widen(self):
        k = genesis()
        self.assertTrue(k.apply(Act(
            "auto_accept", "root", "plant",
            data={"scope": Scope("op", "delivery", "plant", 3, 0)})).accepted)
        self.assertTrue(k.apply(Act("anchor", "root", "plant",
                                    data={"jump": 1})).accepted)
        v = k.apply(Act("admit", "root", "plant",
                        data={"member": "op", "counterparty": "op",
                              "kind": "delivery"}))
        self.assertEqual(v.code, 702)  # expired consent is not member authority
        self.assertNotIn("op", k.boards["plant"].members)

        k2 = genesis(); grant(k2, scope=scope(expiry=5))
        gid = list(k2.grants)[-1]
        v = k2.apply(Act("delegate", "lead", "plant", grant_id=gid,
                         data={"holder": "op", "actions": {"act"},
                               "placement": {"board"},
                               "scope": scope(uses=5, expiry=OPEN)}))
        self.assertEqual(v.code, 702)  # expiry never widens

    def test_horizon_expiry(self):
        k = Kernel()
        self.assertEqual(k.apply(Act(
            "genesis", "root", "plant",
            data=opening(horizon="bounded", horizon_deadline=OPEN))).code, 704)
        k = genesis(horizon="bounded", horizon_deadline=2)
        self.assertTrue(k.apply(Act("anchor", "root", "plant",
                                    data={"jump": 3})).accepted)
        self.assertEqual(k.apply(Act(
            "act", "root", "plant", verb="CREATE",
            roles={"s": "a", "o": "b", "m": VOID},
            data={"action": "act"})).code, 705)
        # closure still legal after horizon expiry
        self.assertTrue(k.apply(Act("close_carry_out", "root", "plant",
                                    data={"disposition": "settle"})).accepted)


class BridgeCompilation(unittest.TestCase):
    def test_unmappable_and_mismatch_refuse(self):
        k = genesis()
        self.assertEqual(k.apply(Act("teleport", "root", "plant")).code, 600)
        self.assertEqual(k.apply(Act("sample", "root", "plant")).code, 600)
        self.assertEqual(k.apply(Act("act", "root", "plant")).code, 600)
        self.assertEqual(k.apply(Act("begin", "root", "plant",
                                     phase=Phase.BEGIN)).code, 600)
        self.assertEqual(k.apply(Act("act", "root", "plant",
                                     verb="NOPE")).code, 600)
        v = grant(k)  # legal compilation
        self.assertTrue(v.accepted)
        bad = Act("grant", "root", "plant", verb="CREATE",
                  roles={"for": "x"},
                  data={"holder": "x", "actions": {"act"},
                        "placement": {"board"}, "scope": scope()})
        self.assertEqual(k.apply(bad).code, 600)  # verb != bridge GRANT
        bad2 = Act("grant", "root", "plant", phase=Phase.BEGIN,
                   roles={"for": "x"},
                   data={"holder": "x", "actions": {"act"},
                         "placement": {"board"}, "scope": scope()})
        self.assertEqual(k.apply(bad2).code, 600)  # phase != INSTANT

    def test_every_bridge_kind_compiles_reachable(self):
        for kind, bridge in BRIDGE.items():
            if bridge.verb is not None:
                c = compiled_coordinate(Act(kind, "a", "b"))
                self.assertTrue(coord_of(c).reachable, (kind, bridge.verb))
                self.assertTrue(bridge.action)
        self.assertEqual(set(UNMAPPABLE), {"sample", "promote_stratum"})


class ClausePrecedence(unittest.TestCase):
    def test_first_violation_wins(self):
        k = genesis()
        # form (704) before strata (701): projected grant, scope omitted
        v = k.apply(Act("grant", "root", "plant", stratum=Stratum.PROJECTED,
                        roles={"for": "lead"},
                        data={"holder": "lead", "actions": {"act"},
                              "placement": {"board"}}))
        self.assertEqual(v.code, 704)
        # strata (701) before board/state (706)
        v = k.apply(Act("grant", "root", "nowhere", stratum=Stratum.PROJECTED,
                        roles={"for": "lead"},
                        data={"holder": "lead", "actions": {"act"},
                              "placement": {"board"}, "scope": scope()}))
        self.assertEqual(v.code, 701)
        # O derivation is clause 6 after board/state (spec 1.6, holes
        # fix): unknown board refuses 706 before O can be judged
        v = k.apply(Act("act", "root", "nowhere", verb="GRANT", declared_o=1,
                        roles={"s": "a", "o": "b", "k": "x", "for": "root",
                               "m": OPEN}))
        self.assertEqual(v.code, 706)
        # derivation (500) before authority (702)
        v = k.apply(Act("act", "stranger", "plant", verb="GRANT", declared_o=1,
                        roles={"s": "a", "o": "b", "k": "x", "for": "root",
                               "m": OPEN},
                        data={"action": "act"}))
        self.assertEqual(v.code, 500)
        # authority (702) before books (703/710)
        v = k.apply(post_act(actor="stranger", from_boundary="plant",
                             to_boundary="cell", quantity=99, unit="lb"))
        self.assertEqual(v.code, 702)
        # duplicate (611) before authority: exact repeat after revocation
        grant(k)
        gid = list(k.grants)[-1]
        a = Act("act", "lead", "plant", verb="CREATE", grant_id=gid,
                roles={"s": "a", "o": "b", "m": VOID}, data={"action": "act"})
        self.assertTrue(k.apply(a).accepted)
        k.apply(Act("revoke", "root", "plant", data={"target_grant": gid}))
        repeat = Act("act", "lead", "plant", verb="CREATE", grant_id=gid,
                     roles={"s": "a", "o": "b", "m": VOID},
                     data={"action": "act"})
        self.assertEqual(k.apply(repeat).code, 611)
        # deterministic: same violating act, same verdict, twice
        bad = post_act(actor="stranger", quantity=1)
        self.assertEqual(k.apply(bad).code, k.apply(
            post_act(actor="stranger", quantity=2)).code)

    def test_authority_before_profile_before_contact(self):
        p = Profile(name="machining", version="1", author="sector",
                    schema={"rate": {"type": "int", "min": 1, "max": 100}},
                    promotions=({"field": "pace", "bridge": "pace check",
                                 "loss": "x", "vectors": ["v"], "cost": "1",
                                 "bound": 5, "clause": "pace bound"},),
                    added_refusals=("pace",), vectors=("v1",))
        k = genesis(profile=p, params={"rate": 10})
        v = k.apply(Act("act", "stranger", "plant", verb="CREATE",
                        roles={"s": "a", "o": "b", "m": VOID},
                        data={"action": "act", "pace": 9}))
        self.assertEqual(v.code, 702)  # authority before profile
        self.assertTrue(k.apply(Act("genesis", "root", "depot",
                                    data=opening("depot"))).accepted)
        v = k.apply(Act("contact", "root", "plant",
                        data={"sender_board": "depot", "pace": 9}))
        self.assertEqual(v.code, 707)  # profile before contact homomorphism


class IncrementalDigestSnapshot(unittest.TestCase):
    def test_chain_matches_recompute_and_refusal_is_free(self):
        k = genesis()
        for n in range(20):
            self.assertTrue(k.apply(post_act(quantity=1)).accepted
                            if n == 0 else k.apply(Act(
                                "act", "root", "plant", verb="CREATE",
                                roles={"s": "a", "o": "b", "m": VOID},
                                data={"action": "act", "n": n})).accepted)
            self.assertEqual(k.history_digest(), k.recompute_history_digest())
        before = k.history_digest()
        self.assertEqual(k.apply(post_act(actor="stranger")).code, 702)
        self.assertEqual(k.history_digest(), before)  # refusal appends nothing
        seal = Act("seal", "root", "plant")
        self.assertTrue(k.apply(seal).accepted)
        self.assertEqual(k.derived_record(seal)["seal_digest"], before)

    def test_snapshot_tail_equals_full_replay(self):
        acts = [Act("genesis", "root", "plant", data=opening())]
        for n in range(5):
            acts.append(Act("act", "root", "plant", verb="CREATE",
                            roles={"s": "a", "o": "b", "m": VOID},
                            data={"action": "act", "n": n}))
        full = Kernel.replay(acts)
        head = Kernel.replay(acts[:3])
        restored = Kernel.restore(head.snapshot())
        for a in acts[3:]:
            import copy as _copy
            restored.apply(_copy.deepcopy(a))
        self.assertEqual(restored.equivalence_key(), full.equivalence_key())
        snap = head.snapshot(); snap["history_digest"] = "0" * 64
        with self.assertRaises(ValueError):
            Kernel.restore(snap)


class TypedValues(unittest.TestCase):
    def act(self, kern, verb, m, stratum=Stratum.ENACTED, **roles):
        r = {"s": "a", "o": "b", "m": m}; r.update(roles)
        return kern.apply(Act("act", "root", "plant", verb=verb, stratum=stratum,
                           roles=r, data={"action": "act"}))

    def test_is_relation_typed_values(self):
        k = genesis()
        # NOTE (F1 is): text workhorse, recorded stratum
        self.assertTrue(self.act(k, "NOTE", {"type": "text", "value": "weld ok"},
                                 Stratum.REPORTED, src="op",
                                 noted_owner="bob").accepted)  # NOTE O=1: other owner
        self.assertEqual(self.act(k, "NOTE", "weld ok", Stratum.REPORTED,
                                  src="op").code, 710)   # bare scalar
        self.assertEqual(self.act(k, "NOTE", OPEN, Stratum.REPORTED,
                                  src="op").code, 704)    # void is the shape
        self.assertTrue(self.act(k, "GRADE", {"type": "ordinal", "value": 3}).accepted)
        self.assertEqual(self.act(k, "GRADE", {"type": "ordinal", "value": -1}).code, 710)
        self.assertTrue(self.act(k, "CREATE", VOID).accepted)
        self.assertTrue(self.act(k, "CREATE",
                                 {"type": "digest", "value": "sha256:" + "a" * 64}).accepted)
        self.assertEqual(self.act(k, "CREATE",
                                  {"type": "digest", "value": "a" * 64}).code, 710)  # DIGEST-01 bare refuses
        self.assertEqual(self.act(k, "CREATE",
                                  {"type": "digest", "value": "xyz"}).code, 710)
        self.assertTrue(self.act(k, "CREATE",
                                 {"type": "enum", "value": "pass",
                                  "values": ["pass", "fail"]}).accepted)
        self.assertEqual(self.act(k, "CREATE",
                                  {"type": "enum", "value": "maybe",
                                   "values": ["pass", "fail"]}).code, 710)

    def test_to_and_may_and_in_m_shapes(self):
        k = genesis()
        # SEND (F1 to): typed zero quantity legal, bare zero/text/OPEN refuse
        send = lambda m: self.act(k, "SEND", m, Stratum.REPORTED,
                                  src="op", k="parcel")
        self.assertTrue(send({"type": "quantity", "value": 0}).accepted)
        self.assertTrue(send(2).accepted)
        self.assertEqual(send(0).code, 710)
        self.assertEqual(send({"type": "text", "value": "two"}).code, 710)
        self.assertEqual(send(OPEN).code, 704)
        # may: explicit-open limit legal; in: explicit-open m legal
        self.assertTrue(self.act(k, "GRANT", OPEN, k="post",
                                 **{"for": "lead"}).accepted)
        self.assertTrue(self.act(k, "OPEN", OPEN).accepted)


class OutsideIssuance(unittest.TestCase):
    def test_issuance_grant_scoped(self):
        k = genesis()
        grant(k, actions=("post",))  # post only: cannot mint
        self.assertEqual(k.apply(post_act(actor="lead")).code, 702)
        # inside transfer under post-only grant is legal once funded
        self.assertTrue(k.apply(post_act()).accepted)
        self.assertTrue(k.apply(post_act(actor="lead", from_boundary="plant",
                                         to_boundary="cell",
                                         quantity=3)).accepted)
        # post+issue scoped to source/kind mints; wrong kind scope refuses
        grant(k, holder="stores", actions=("post", "issue"),
              scope=scope(counterparty="outside:stores", kind="material"))
        self.assertTrue(k.apply(post_act(actor="stores", quantity=2)).accepted)
        grant(k, holder="other", actions=("post", "issue"),
              scope=scope(counterparty="outside:stores", kind="hours"))
        self.assertEqual(k.apply(post_act(actor="other", quantity=1)).code, 702)

    def test_canonical_unit_declared(self):
        k = genesis()
        v = k.apply(post_act(kind="widgets", unit="each"))
        self.assertEqual(v.code, 712)  # undeclared kind refuses (KIND-01)
        self.assertIn("undeclared", v.clause)
        k2 = genesis(units={"widgets": "each"})
        self.assertTrue(k2.apply(post_act(kind="widgets", unit="each")).accepted)
        self.assertEqual(k2.apply(post_act(kind="widgets", unit="box",
                                           quantity=1)).code, 710)
        self.assertEqual(k.apply(post_act(unit="lb")).code, 710)


class ClosureDispositionAllBooks(unittest.TestCase):
    def funded(self):
        k = genesis()
        self.assertTrue(k.apply(post_act()).accepted)  # outside -10, plant 10
        self.assertTrue(k.apply(Act(
            "reserve", "root", "plant",
            data={"from_boundary": "plant", "to_boundary": "cell",
                  "kind": "material", "quantity": 3, "unit": "kg"})).accepted)
        return k  # books: outside:stores -10, plant 7, cell 0, cell:reserve 3

    def test_disposition_must_cover_every_book(self):
        k = self.funded()
        close = lambda disp: k.apply(Act("close_carry_out", "root", "plant",
                                         data={"disposition": disp}))
        self.assertEqual(close("settle").code, 704)          # label not coverage
        full = {"outside:stores|material": "settle",
                "plant|material": "transfer",
                "cell|material": "settle",
                "cell:reserve|material": "release"}
        missing_zero = {k2: v for k2, v in full.items()
                        if k2 != "cell|material"}
        self.assertEqual(close(missing_zero).code, 704)      # zero book counts
        missing_neg = {k2: v for k2, v in full.items()
                       if not k2.startswith("outside")}
        self.assertEqual(close(missing_neg).code, 704)       # negative counts
        extra = dict(full, **{"ghost|material": "settle"})
        self.assertEqual(close(extra).code, 704)
        self.assertEqual(k.boards["plant"].state, "open")    # no half-close
        self.assertTrue(close(full).accepted)
        self.assertEqual(k.boards["plant"].state, "closed")
        self.assertEqual(k.balance("plant", "cell", "material"), 3)  # released
        self.assertEqual(k.balance("plant", "cell:reserve", "material"), 0)

    def test_reserve_release_kind(self):
        k = self.funded()
        rel = lambda actor, q: k.apply(Act(
            "reserve_release", actor, "plant",
            data={"boundary": "cell", "kind": "material",
                  "quantity": q, "unit": "kg"}))
        self.assertEqual(rel("stranger", 1).code, 702)
        self.assertEqual(rel("root", 99).code, 703)
        self.assertTrue(rel("root", 3).accepted)
        self.assertEqual(k.balance("plant", "cell", "material"), 3)


class ProfileFrozenAddressMonoid(unittest.TestCase):
    def test_profile_frozen_at_opening(self):
        p = Profile(name="machining", version="1", author="sector",
                    schema={"rate": {"type": "int", "min": 1, "max": 100}},
                    promotions=({"field": "pace", "bridge": "pace check",
                                 "loss": "x", "vectors": ["v"], "cost": "1",
                                 "bound": 5, "clause": "pace bound"},),
                    added_refusals=("pace",), vectors=("v1",))
        k = genesis(profile=p, params={"rate": 10})
        h, eff = k.boards["plant"].profile_hash, k.effect_digest()
        p.schema["rate"]["max"] = 99999  # author mutates after opening
        p.promotions[0]["bound"] = 99999
        self.assertEqual(k.boards["plant"].profile_hash, h)
        self.assertEqual(k.effect_digest(), eff)
        # frozen bound still governs legality, not the mutated document
        v = k.apply(Act("act", "root", "plant", verb="CREATE",
                        roles={"s": "a", "o": "b", "m": VOID},
                        data={"action": "act", "pace": 9}))
        self.assertEqual(v.code, 707)

    def test_added_refusals_evaluated_not_decorative(self):
        bad = Profile(name="x", version="1", author="y",
                      added_refusals=("teleport-ban",), vectors=("v",))
        k = Kernel()
        self.assertEqual(k.apply(Act("genesis", "root", "plant",
                                     data=opening(profile=bad,
                                                  params={}))).code, 707)
        bad2 = Profile(name="x", version="1", author="y",
                       added_refusals=("pace",), vectors=("v",))
        self.assertEqual(k.apply(Act("genesis", "root", "plant",
                                     data=opening(profile=bad2,
                                                  params={}))).code, 707)

    def test_address_monoid(self):
        k = genesis()
        self.assertTrue(k.apply(Act("initiate", "root", "cell",
                                    data=opening("cell", parent="plant"))).accepted)
        self.assertEqual(k.boards["plant"].address, ("plant",))
        self.assertEqual(k.boards["cell"].address, ("plant", "cell"))
        self.assertEqual(k.boards["cell"].path, "plant/cell")
        a, b, c = ("a",), ("b", "c"), ("d",)
        self.assertEqual(compose_address(compose_address(a, b), c),
                         compose_address(a, compose_address(b, c)))
        self.assertEqual(compose_address((), a), a)
        self.assertEqual(compose_address(a, ()), a)


if __name__ == "__main__":
    unittest.main()
