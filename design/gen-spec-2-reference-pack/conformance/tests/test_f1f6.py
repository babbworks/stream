"""F1-F6 owner-card compliance (2026-12-18, local, no adoption).

Attack refused + legal accepted per decision:
F1 verb table + signature census normative (128 names/coords/shapes,
   M=1,D=1 not initiable); F2 refusal-code table + s1.6 clause order;
F3 duplicate 611, flagged idempotent retry no-op; F4 posting requires
admitted boundary + grant; F5 closed centre vocabularies, deadline
rule, genesis field list; F6 self-consent scoped, anchor grant-scoped,
uses=0 born-empty bottom (amendment 2026-12-18 1B, supersedes
F6 uses=0 refusal), revoke granter/root.
Run: python3 -m unittest tests.test_f1f6
"""
import copy
import csv
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import (  # noqa: E402
    CODES, OPEN, PRECEDENCE, RELATIONS, VERBS, Act, Kernel, Phase, Scope,
    Stratum, coord_of, lookup_verb, verb_at)
from stream_kernel.category import Axes, Persistence as P, Sign as S, Claim as C  # noqa: E402
from stream_kernel.category_kernel import CategoryKernel  # noqa: E402

_CANDIDATES = [Path(__file__).resolve().parents[1] / "staged/design/gen-spec-2-reference-pack/reference/signature-census-128.csv",
               Path(__file__).resolve().parents[3] / "design/gen-spec-2-reference-pack/reference/signature-census-128.csv",
               Path(__file__).resolve().parents[2] / "reference/signature-census-128.csv"]
CENSUS = next((p for p in _CANDIDATES if p.exists()), _CANDIDATES[0])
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


def genesis(K=Kernel, **over):
    k = K()
    v = k.apply(Act("genesis", "root", "plant", data=opening(**over)))
    assert v.accepted, v
    return k


def scope(**over):
    s = {"counterparty": OPEN, "kind": OPEN, "boundary": "plant",
         "uses": 50, "expiry": OPEN}
    s.update(over)
    return Scope(**s)


def grant(k, holder, actions, actor="root", **kw):
    v = k.apply(Act("grant", actor, "plant", roles={"for": holder},
                    data={"holder": holder, "actions": set(actions),
                          "placement": kw.pop("placement", OPEN),
                          "scope": kw.pop("scope", scope()), **kw}))
    return v


def post(actor="root", frm="outside:bank", to="plant", qty=1, **kw):
    return Act("post", actor, "plant", data={
        "from_boundary": frm, "to_boundary": to, "kind": "credit",
        "quantity": qty, "unit": "unit", **kw})


def admit(k, member):
    v = k.apply(Act("admit", "root", "plant",
                    data={"member": member, "member_consent": True}))
    assert v.accepted, v
    return v


class F1VerbTableSignature(unittest.TestCase):
    def test_kernel_matches_census_128(self):
        with CENSUS.open() as fh:
            rows = list(csv.DictReader(fh))
        self.assertEqual(len(rows), 128)
        for r in rows:
            c = int(r["c"])
            co = coord_of(c)
            self.assertEqual(VERBS[c], r["verb"], c)
            self.assertEqual(lookup_verb(r["verb"].lower()), c)  # Q16 fold
            self.assertEqual((co.f, co.s, co.m, co.o, co.d),
                             (int(r["F"]), int(r["S"]), int(r["M"]),
                              int(r["O"]), int(r["D"])), c)
            self.assertEqual(RELATIONS[co.r], r["R"], c)
            self.assertEqual(co.initiable, r["reachable"] == "yes", c)
            self.assertEqual(co.secondary, r["reachable"].startswith("secondary"), c)
            # census shapes are relation-level: s/o always required,
            # k required iff may/to, m shape by relation
            self.assertEqual((r["s"], r["o"]), ("required", "required"))
            self.assertEqual(r["k"], "required" if r["R"] in ("may", "to")
                             else "optional", c)
        self.assertEqual(len(set(VERBS)), 128)
        self.assertEqual(sum(coord_of(c).initiable for c in range(128)), 96)

    def test_every_reachable_verb_legal_shape_accepts(self):
        k = genesis()
        for c in range(128):
            co = coord_of(c)
            if not co.initiable:
                continue
            rel = RELATIONS[co.r]
            roles = {"s": "a", "o": "b"}
            if rel in ("may", "to"):
                roles["k"] = "credit"
            roles["m"] = {"in": OPEN, "is": VOID, "may": OPEN,
                          "to": {"type": "quantity", "value": 1}}[rel]
            if co.f == 1:
                roles["src"] = "reporter"
            v = k.apply(Act("act", "root", "plant", verb=c, roles=roles,
                            stratum=(Stratum.REPORTED if co.f else
                                     Stratum.ENACTED),
                            data={"n": c}))
            self.assertTrue(v.accepted, (c, verb_at(c), v))

    def test_m1d1_not_initiable_all_32(self):
        k = genesis()
        n = 0
        for c in range(128):
            co = coord_of(c)
            if co.m == 1 and co.d == 1:
                n += 1
                v = k.apply(Act("act", "root", "plant", verb=c,
                                roles={"s": "a", "o": "b", "k": "x",
                                       "m": OPEN, "src": "r"},
                                stratum=(Stratum.REPORTED if co.f else
                                         Stratum.ENACTED),
                                data={"n": c}))
                self.assertEqual(v.code, 600, (c, verb_at(c), v))
        self.assertEqual(n, 32)

    def test_shape_attacks_refuse_legal_counterparts_accept(self):
        k = genesis()
        attacks = [
            # in m bare int/str: typed if present (F1 fix)
            Act("act", "root", "plant", verb="OPEN",
                roles={"s": "a", "o": "b", "m": 5}),
            Act("act", "root", "plant", verb="OPEN",
                roles={"s": "a", "o": "b", "m": "x"}),
            # is m explicit-open / omitted
            Act("act", "root", "plant", verb="CREATE",
                roles={"s": "a", "o": "b", "m": OPEN}),
            Act("act", "root", "plant", verb="CREATE",
                roles={"s": "a", "o": "b"}),
            # to m explicit-open / bare zero / wrong typed kind
            Act("act", "root", "plant", verb="CREDIT",
                roles={"s": "a", "o": "b", "k": "credit", "m": OPEN}),
            Act("act", "root", "plant", verb="CREDIT",
                roles={"s": "a", "o": "b", "k": "credit", "m": 0}),
            Act("act", "root", "plant", verb="CREDIT",
                roles={"s": "a", "o": "b", "k": "credit", "m": VOID}),
            # may m omitted (B5 stricter than census optional-limit)
            Act("act", "root", "plant", verb="GRANT",
                roles={"s": "a", "o": "b", "k": "x", "for": "root"}),
            # k missing on may/to, s/o missing, unknown verb
            Act("act", "root", "plant", verb="GRANT",
                roles={"s": "a", "o": "b", "m": OPEN}),
            Act("act", "root", "plant", verb="CREATE",
                roles={"o": "b", "m": VOID}),
            Act("act", "root", "plant", verb="BOGUS",
                roles={"s": "a", "o": "b"}),
        ]
        for a in attacks:
            self.assertFalse(k.apply(a).accepted, a)
        legal = [
            Act("act", "root", "plant", verb="OPEN",
                roles={"s": "a", "o": "b"}),
            Act("act", "root", "plant", verb="CREATE",
                roles={"s": "a", "o": "b", "m": VOID}),
            Act("act", "root", "plant", verb="CREDIT",
                roles={"s": "a", "o": "b", "k": "credit",
                       "m": {"type": "quantity", "value": 0}}),
            Act("act", "root", "plant", verb="grant",  # case-insensitive
                roles={"s": "a", "o": "b", "k": "x", "for": "bob",
                       "m": OPEN}),  # GRANT O=1
        ]
        for a in legal:
            self.assertTrue(k.apply(a).accepted, a)


class F2CodesAndClauseOrder(unittest.TestCase):
    def test_code_table_complete_for_emitted_codes(self):
        src = (Path(__file__).resolve().parents[1] /
               "stream_kernel" / "kernel.py").read_text()
        src += (Path(__file__).resolve().parents[1] /
                "stream_kernel" / "category_kernel.py").read_text()
        emitted = {int(x) for x in re.findall(r"refuse\((\d{3})", src)}
        self.assertLessEqual(emitted, set(CODES))
        self.assertIn(602, CODES)  # F2 fix: was emitted, unlisted
        self.assertEqual(len(PRECEDENCE), 13)

    def test_clause_order_first_violation_wins(self):
        k = genesis()
        # form (1) before board/state (6)
        self.assertEqual(k.apply(Act(
            "act", "root", "nowhere", verb="BOGUS",
            roles={"s": "a", "o": "b"})).code, 600)
        # coordinate (3) before roles (4)/board (6)
        self.assertEqual(k.apply(Act(
            "act", "root", "nowhere", verb="UNNEST",
            roles={"s": "a"})).code, 600)
        # roles (4) before board (6)
        self.assertEqual(k.apply(Act(
            "act", "root", "nowhere", verb="CREATE",
            roles={"s": "a"})).code, 704)
        # board (6) before authority (10)
        self.assertEqual(k.apply(post("stranger")).accepted, False)
        self.assertEqual(k.apply(Act(
            "post", "stranger", "nowhere",
            data={"from_boundary": "outside:bank", "to_boundary": "plant",
                  "kind": "credit", "quantity": 1,
                  "unit": "unit"})).code, 706)
        # authority (10) before books (11): stranger + insufficient
        self.assertEqual(k.apply(post(
            "stranger", frm="plant", to="plant", qty=99)).code, 702)
        # legal counterpart
        self.assertTrue(k.apply(post()).accepted)


class F3DuplicateClasses(unittest.TestCase):
    def test_unflagged_611_flagged_noop_distinguishing_accepts(self):
        k = genesis()
        a = post()
        self.assertTrue(k.apply(a).accepted)
        hist, dig = len(k.history), k.history_digest()
        v = k.apply(copy.deepcopy(a))            # attack: exact repeat
        self.assertEqual(v.code, 611)
        b = copy.deepcopy(a)
        b.data["idempotent_retry"] = True        # legal: flagged retry
        v = k.apply(b)
        self.assertTrue(v.accepted and v.noop, v)
        self.assertEqual(len(k.history), hist)   # nothing recorded
        self.assertEqual(k.history_digest(), dig)
        self.assertEqual(k.balance("plant", "plant", "credit"), 1)
        # legitimate repeat carries a distinguishing field
        self.assertTrue(k.apply(post(n=2)).accepted)
        self.assertEqual(k.balance("plant", "plant", "credit"), 2)
        # flagged fresh act (not a duplicate) is a normal act
        self.assertTrue(k.apply(post(n=3, idempotent_retry=True)).accepted)

    def test_duplicate_genesis_and_refused_not_seen(self):
        k = genesis()
        v = k.apply(Act("genesis", "root", "plant", data=opening()))
        self.assertEqual(v.code, 611)  # duplicate clause before board-exists
        d = opening()
        d["idempotent_retry"] = True
        v = k.apply(Act("genesis", "root", "plant", data=d))
        self.assertTrue(v.accepted and v.noop, v)
        # a refused act is not recorded: resubmission refuses on its
        # own clause, not 611
        bad = post("stranger", n=9)
        self.assertEqual(k.apply(copy.deepcopy(bad)).code, 702)
        self.assertEqual(k.apply(copy.deepcopy(bad)).code, 702)


class F4AdmittedBoundaryPosting(unittest.TestCase):
    def test_post_to_unadmitted_refuses_admit_then_legal(self):
        k = genesis()
        v = k.apply(post(to="bob"))              # attack: never admitted
        self.assertEqual(v.code, 702)
        self.assertIn("admitted boundary", v.clause)
        self.assertEqual(k.balance("plant", "bob", "credit"), 0)
        admit(k, "bob")
        self.assertTrue(k.apply(post(to="bob")).accepted)   # legal
        self.assertEqual(k.balance("plant", "bob", "credit"), 1)
        # source side too: bob admitted, carol not
        self.assertEqual(k.apply(post(frm="bob", to="carol")).code, 702)
        self.assertTrue(k.apply(post(frm="bob", to="plant")).accepted)

    def test_board_owner_outside_exempt_grant_still_required(self):
        k = genesis()
        self.assertTrue(k.apply(post(to="plant")).accepted)  # board itself
        self.assertTrue(k.apply(post(to="root", n=1)).accepted)  # owner
        # outside: destination is external, grant-scoped, not admitted
        self.assertTrue(k.apply(post(frm="plant", to="outside:bank",
                                     n=2)).accepted)
        # admission without grant still refuses (admitted + grant)
        admit(k, "bob")
        self.assertEqual(k.apply(post("stranger", to="bob")).code, 702)
        # grant without admission still refuses
        assert grant(k, "lead", {"post", "issue"}).accepted
        self.assertEqual(k.apply(post("lead", to="carol")).code, 702)
        self.assertTrue(k.apply(post("lead", to="bob", n=3)).accepted)

    def test_reserve_and_release_need_admission(self):
        k = genesis()
        assert k.apply(post(qty=10)).accepted
        res = lambda to, n=0: Act("reserve", "root", "plant", data={  # noqa: E731
            "from_boundary": "plant", "to_boundary": to, "kind": "credit",
            "quantity": 3, "unit": "unit", "n": n})
        self.assertEqual(k.apply(res("cell")).code, 702)     # attack
        admit(k, "cell")
        self.assertTrue(k.apply(res("cell", 1)).accepted)    # legal
        rel = Act("reserve_release", "root", "plant", data={
            "boundary": "cell", "kind": "credit", "quantity": 3,
            "unit": "unit"})
        self.assertTrue(k.apply(rel).accepted)

    def test_post_pair_boundary_admission(self):
        k = genesis(K=CategoryKernel)
        cash = Axes(P.STOCK, S.DEBIT, C.HELD)
        sales = Axes(P.FLOW, S.CREDIT, C.IN, operating=True)
        assert k.define_kind("plant", "cash", "EUR", cash).accepted
        assert k.define_kind("plant", "sales", "EUR", sales).accepted
        pair = lambda bnd, n=0: Act("post_pair", "root", "plant", data={  # noqa: E731
            "boundary": bnd, "legs": [["cash", 5], ["sales", -5]], "n": n})
        self.assertEqual(k.apply(pair("bob")).code, 702)     # attack
        self.assertTrue(k.apply(pair("plant")).accepted)     # legal
        admit(k, "bob")
        self.assertTrue(k.apply(pair("bob", 1)).accepted)


class F5CentreVocabDeadlineGenesis(unittest.TestCase):
    def try_genesis(self, **over):
        d = opening(**over)
        for key in [k for k, v in over.items() if v == "DELETE"]:
            del d[key]
        return Kernel().apply(Act("genesis", "root", "plant", data=d))

    def test_closed_vocabularies(self):
        for over in ({"horizon": "forever"},
                     {"reason_relation": "opposes"},
                     {"suspension_mode": "frozen"}):
            self.assertEqual(self.try_genesis(**over).code, 706, over)
        for horizon in ("instant", "bounded", "standing-with-review",
                        "generational", "parked"):
            over = {"horizon": horizon}
            if horizon in ("instant", "bounded"):
                over["horizon_deadline"] = 10
            self.assertTrue(self.try_genesis(**over).accepted, horizon)
        for reason in ("serves", "refines", "replaces", "contests",
                       "watches"):
            self.assertTrue(self.try_genesis(
                reason_relation=reason).accepted, reason)
        for mode in ("consuming", "holding"):
            self.assertTrue(self.try_genesis(
                suspension_mode=mode).accepted, mode)
        # legacy alias canonicalised, declared
        k = Kernel()
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(horizon="standing-review")))
        self.assertTrue(v.accepted)
        self.assertEqual(k.boards["plant"].horizon, "standing-with-review")

    def test_deadline_rule(self):
        self.assertEqual(self.try_genesis(horizon="bounded").code, 704)
        self.assertEqual(self.try_genesis(horizon="instant").code, 704)
        self.assertTrue(self.try_genesis(
            horizon="bounded", horizon_deadline=0).accepted)
        for bad in (-1, True, "soon"):
            self.assertEqual(self.try_genesis(
                horizon_deadline=bad).code, 704, bad)
        self.assertTrue(self.try_genesis(
            horizon="parked", horizon_deadline=OPEN).accepted)

    def test_genesis_field_list_required(self):
        for field in ("horizon", "reason_relation", "purpose", "pace",
                      "suspension_mode", "horizon_deadline", "owner_grant"):
            self.assertEqual(self.try_genesis(
                **{field: "DELETE"}).code, 704, field)
        self.assertEqual(self.try_genesis(owner=OPEN).code, 704)
        self.assertTrue(self.try_genesis().accepted)  # legal counterpart


class F6AuthorityScope(unittest.TestCase):
    def test_self_consent_scoped_admit_only_never_unbounded(self):
        k = genesis()
        # attack: unbounded all-OPEN standing consent
        v = k.apply(Act("auto_accept", "bob", "plant", data={
            "member": "bob", "scope": Scope(OPEN, OPEN, "plant", OPEN, OPEN)}))
        self.assertEqual(v.code, 704)
        # attack: consent grant carrying post/issue (self-minted authority)
        v = k.apply(Act("auto_accept", "bob", "plant", data={
            "member": "bob", "actions": {"post", "issue", "admit"},
            "scope": scope(uses=5)}))
        self.assertEqual(v.code, 704)
        v = k.apply(Act("auto_accept", "bob", "plant", data={
            "member": "bob", "actions": {OPEN}, "scope": scope(uses=5)}))
        self.assertEqual(v.code, 704)
        # attack: scope counterparty naming someone else
        v = k.apply(Act("auto_accept", "bob", "plant", data={
            "member": "bob", "scope": scope(counterparty="alice", uses=5)}))
        self.assertEqual(v.code, 704)
        # legal: scoped self-consent, then boundary admit uses it;
        # bob still cannot post (consent is not a post grant)
        v = k.apply(Act("auto_accept", "bob", "plant", data={
            "member": "bob", "scope": scope(counterparty="bob", uses=5)}))
        self.assertTrue(v.accepted, v)
        self.assertTrue(k.apply(Act(
            "admit", "root", "plant",
            data={"member": "bob", "counterparty": "bob"})).accepted)
        self.assertEqual(k.apply(post("bob", to="bob")).code, 702)

    def test_anchor_grant_scoped(self):
        k = genesis()
        self.assertEqual(k.apply(Act("anchor", "bob", "plant",
                                     data={"jump": 1})).code, 702)
        assert grant(k, "lead", {"anchor"}, scope=scope(uses=1)).accepted
        self.assertTrue(k.apply(Act("anchor", "lead", "plant",
                                    data={"jump": 3})).accepted)  # legal
        self.assertEqual(k.boards["plant"].clock, 3)
        # exhausted anchor grant refuses; clock never runs backwards
        self.assertEqual(k.apply(Act("anchor", "lead", "plant",
                                     data={"jump": 1})).code, 702)
        self.assertEqual(k.apply(Act("anchor", "root", "plant",
                                     data={"jump": -1})).code, 705)
        self.assertEqual(k.boards["plant"].clock, 3)

    def test_uses_zero_born_empty_bottom(self):
        # Amendment 2026-12-18 sub-card 1B supersedes F6 uses=0
        # refusal: uses=0 mints recorded bottom, authorises nothing
        # (full attack suite tests/test_born_empty.py, EMPTY-01).
        k = genesis()
        self.assertTrue(grant(k, "x", {"post"},
                              scope=scope(uses=0)).accepted)
        self.assertEqual(k.apply(post("x")).code, 702)
        self.assertTrue(k.apply(Act("auto_accept", "y", "plant", data={
            "member": "y", "scope": scope(counterparty="y",
                                          uses=0)})).accepted)
        og = {"actions": {OPEN}, "placement": OPEN,
              "scope": Scope(OPEN, OPEN, "plant", 0, OPEN)}
        self.assertTrue(Kernel().apply(Act(
            "genesis", "root", "plant", data=opening(owner_grant=og))).accepted)
        self.assertTrue(grant(k, "x", {"post"},
                              scope=scope(uses=1)).accepted)  # legal

    def test_revoke_granter_or_root_only(self):
        k = genesis()
        assert grant(k, "lead", {"revoke", "grant"}).accepted
        lead_gid = k.derived_record(k.history[-1])["grant_created"]
        assert grant(k, "other", {"post"}).accepted
        other_gid = k.derived_record(k.history[-1])["grant_created"]
        owner_gid = list(k.grants)[0]
        # attack: revoke-action holder, neither granter nor root
        v = k.apply(Act("revoke", "lead", "plant",
                        data={"target_grant": other_gid}))
        self.assertEqual(v.code, 702)
        self.assertIn("granter or root", v.clause)
        v = k.apply(Act("revoke", "lead", "plant",
                        data={"target_grant": owner_gid}))
        self.assertEqual(v.code, 702)
        self.assertFalse(k.grants[other_gid].revoked)
        # attack: holder alone cannot revoke a grant minted by root
        self.assertEqual(k.apply(Act(
            "revoke", "other", "plant",
            data={"target_grant": other_gid})).code, 702)
        # legal: granter (root) revokes; completed acts stand
        self.assertTrue(k.apply(Act("revoke", "root", "plant",
                                    data={"target_grant": other_gid})).accepted)
        # legal: granter lead revokes own mint under revoke grant
        v = k.apply(Act("grant", "lead", "plant", data={
            "holder": "delegatee", "actions": {"revoke"},
            "placement": OPEN, "scope": scope(uses=5)}))
        self.assertTrue(v.accepted, v)
        del_gid = k.derived_record(k.history[-1])["grant_created"]
        self.assertTrue(k.apply(Act("revoke", "lead", "plant",
                                    data={"target_grant": del_gid})).accepted)
        # legal: root revokes a grant minted by lead (root standing)
        v = k.apply(Act("grant", "lead", "plant", data={
            "holder": "delegatee2", "actions": {"revoke"},
            "placement": OPEN, "scope": scope(uses=5), "n": 1}))
        self.assertTrue(v.accepted, v)
        del2_gid = k.derived_record(k.history[-1])["grant_created"]
        self.assertTrue(k.apply(Act("revoke", "root", "plant",
                                    data={"target_grant": del2_gid})).accepted)
        self.assertFalse(k.grants[lead_gid].revoked)

    def test_self_consent_revocable_by_holder_granter(self):
        k = genesis()
        v = k.apply(Act("auto_accept", "bob", "plant", data={
            "member": "bob", "scope": scope(counterparty="bob", uses=5)}))
        self.assertTrue(v.accepted, v)
        gid = k.derived_record(k.history[-1])["grant_created"]
        # bob holds no revoke grant; consent is revocable by its maker
        self.assertTrue(k.apply(Act("revoke", "bob", "plant",
                                    data={"target_grant": gid})).accepted)
        # revoked consent no longer admits
        self.assertEqual(k.apply(Act(
            "admit", "root", "plant",
            data={"member": "bob", "counterparty": "bob"})).code, 702)


if __name__ == "__main__":
    unittest.main()
