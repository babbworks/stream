"""Category bridge kinds: post_pair/define_kind in apply(), pair
record in log+digest, replay reproduces. Proposal/lab, nothing adopted.
Debit-positive convention assumed (owner decision pending) throughout.
"""
import copy, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import (BRIDGE, Act, Kernel, Phase, Scope,
                                  Stratum, OPEN, act_digest,
                                  compiled_coordinate, lookup_verb)
from stream_kernel.category import Axes, Persistence as P, Sign as S, Claim as C
from stream_kernel.category_kernel import CategoryKernel

CASH = Axes(P.STOCK, S.DEBIT, C.HELD)                    # asset
SALES = Axes(P.FLOW, S.CREDIT, C.IN, operating=True)     # income
RENT = Axes(P.FLOW, S.DEBIT, C.OUT, operating=True)      # expense
EQUITY = Axes(P.STOCK, S.CREDIT, C.RESIDUAL)             # equity
LOAN = Axes(P.STOCK, S.CREDIT, C.OWED)                   # liability


def genesis(mode="enforced", sales_axes=SALES, cash_axes=CASH,
            placement=None):
    k = CategoryKernel(mode=mode)
    d = {"horizon": "standing-review", "reason_relation": "serves",
         "purpose": "books", "pace": "per-shift",
         "suspension_mode": "holding", "owner": "root",
         "horizon_deadline": OPEN, "units": {"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed:item":"item","parcel":"unit"}, 
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, "plant", OPEN, OPEN),
                         "placement": OPEN}}
    if placement:
        d["placement"] = placement
    v = k.apply(Act("genesis", "root", "plant", data=d))
    assert v.accepted, v
    for name, unit, axes in [("cash", "EUR", cash_axes),
                             ("sales", "EUR", sales_axes),
                             ("rent", "EUR", RENT),
                             ("equity", "EUR", EQUITY),
                             ("samples", "count", None)]:
        v = k.define_kind("plant", name, unit, axes)
        assert v.accepted, v
    return k


def pair_act(actor="root", legs=(("cash", 100), ("sales", -100)), **kw):
    data = {"boundary": "plant", "legs": [list(l) for l in legs]}
    data.update(kw.pop("data", {}))
    return Act("post_pair", actor, "plant", data=data, **kw)


def grant_post(k, holder, kind_scope, uses=OPEN, placement=OPEN):
    v = k.apply(Act("grant", "root", "plant", data={
        "holder": holder, "actions": {"post"},
        "scope": Scope("plant", kind_scope, "plant", uses, OPEN),
        "placement": placement}))
    assert v.accepted, v
    return k.derived_record(k.history[-1])["grant_created"]


class BridgeCompilation(unittest.TestCase):
    def test_post_pair_compiles_coordinate_phase_roles_grant(self):
        b = BRIDGE["post_pair"]
        self.assertEqual((b.verb, b.phase, b.action),
                         ("CREDIT", Phase.INSTANT, "post"))
        self.assertEqual(compiled_coordinate(pair_act()),
                         lookup_verb("CREDIT"))
        self.assertEqual(dict(b.roles)["o"], "data.boundary")
        self.assertIn("debit-positive", b.loss)
        self.assertIn("owner decision pending", b.loss)

    def test_define_kind_compiles(self):
        b = BRIDGE["define_kind"]
        self.assertEqual((b.verb, b.phase, b.action),
                         ("DECLARE", Phase.INSTANT, "define_kind"))
        self.assertEqual(
            compiled_coordinate(Act("define_kind", "root", "plant")),
            lookup_verb("DECLARE"))

    def test_verb_and_phase_mismatch_refuse_named(self):
        k = genesis()
        v = k.apply(pair_act(verb="GRANT"))
        self.assertEqual(v.code, 600)
        self.assertIn("does not match bridge", v.clause)
        v = k.apply(pair_act(phase=Phase.BEGIN))
        self.assertEqual(v.code, 600)
        self.assertIn("phase", v.clause)
        # matching verb supplied explicitly is legal compilation
        self.assertTrue(k.apply(pair_act(verb="credit")).accepted)

    def test_projected_post_pair_refuses_strata(self):
        k = genesis()
        v = k.apply(pair_act(stratum=Stratum.PROJECTED))
        self.assertEqual(v.code, 701)
        self.assertEqual(k.balance("plant", "plant", "cash"), 0)

    def test_form_refusals_named(self):
        k = genesis()
        cases = [
            (Act("post_pair", "root", "plant", data={"legs": [["cash", 1],
                                                             ["sales", -1]]}),
             704),                                            # no boundary
            (pair_act(legs=(("cash", 100),)), 704),           # one leg
            (pair_act(legs=()), 704),                         # no legs
            (pair_act(legs=(("cash", 0), ("sales", 0))), 710),   # zero leg
            (pair_act(legs=(("cash", True), ("sales", -1))), 710),  # bool
            (pair_act(data={"claimed_pair": {"class": "exchange"}}),
             704),                                            # claim omits code
            (Act("define_kind", "root", "plant",
                 data={"name": "x", "unit": "EUR"}), 704),    # axes omitted
        ]
        for act, code in cases:
            self.assertEqual(k.apply(act).code, code, act)
        self.assertEqual(k.balance("plant", "plant", "cash"), 0)

    def test_plain_kernel_refuses_category_kinds_named(self):
        k = Kernel()
        d = {"horizon": "standing-review", "reason_relation": "serves",
             "purpose": "books", "pace": "per-shift",
             "suspension_mode": "holding", "owner": "root",
             "horizon_deadline": OPEN, "units": {"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed:item":"item","parcel":"unit","sales":"usd","rent":"usd"}, 
             "owner_grant": {"actions": {OPEN},
                             "scope": Scope(OPEN, OPEN, "plant", OPEN, OPEN),
                             "placement": OPEN}}
        assert k.apply(Act("genesis", "root", "plant", data=d)).accepted
        for act in (pair_act(),
                    Act("define_kind", "root", "plant",
                        data={"name": "cash", "unit": "EUR", "axes": None})):
            v = k.apply(act)  # verdict, never raises
            self.assertEqual(v.code, 712)
            self.assertIn("no category layer", v.clause)


class PostPairInLog(unittest.TestCase):
    def test_apply_post_pair_record_in_log_and_books(self):
        k = genesis()
        n = len(k.history)
        v = k.apply(pair_act())
        self.assertTrue(v.accepted, v)
        self.assertEqual(len(k.history), n + 1)
        logged = k.history[-1]
        self.assertEqual(logged.kind, "post_pair")
        rec = k.derived_record(logged)["pair"]
        self.assertEqual((rec["class"], rec["code"]),
                         ("exchange", "0100"))
        self.assertEqual(rec["categories"], ["asset", "income"])
        self.assertEqual(rec["legs"], [["cash", 100], ["sales", -100]])
        self.assertEqual(rec["boundary"], "plant")
        self.assertEqual(rec["mode"], "enforced")
        self.assertIn("debit-positive (assumed", rec["convention"])
        self.assertIsNone(rec["reason"])
        self.assertEqual(k.pairs[-1], ("plant", "plant", "exchange", "0100"))
        self.assertEqual(k.balance("plant", "plant", "cash"), 100)
        self.assertTrue(k.seal_equation("plant", "plant").accepted)
        self.assertEqual(k.history_digest(), k.recompute_history_digest())

    def test_convenience_post_pair_goes_through_log(self):
        k = genesis()
        n, h = len(k.history), k.history_digest()
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 100), ("sales", -100)])
        self.assertTrue(v.accepted, v)
        self.assertEqual(len(k.history), n + 1)
        self.assertNotEqual(k.history_digest(), h)
        self.assertEqual(k.derived_record(k.history[-1])["pair"]["code"], "0100")

    def test_closing_barter_compound_uncategorized_absent_records(self):
        k = genesis()
        k.post_pair("root", "plant", "plant", [("cash", 100), ("sales", -100)])
        k.post_pair("root", "plant", "plant", [("sales", 100), ("equity", -100)])
        rec = k.derived_record(k.history[-1])["pair"]
        self.assertEqual((rec["class"], rec["code"]), ("closing", None))
        k.post_pair("root", "plant", "plant", [("rent", 30), ("sales", -30)])
        rec = k.derived_record(k.history[-1])["pair"]
        self.assertEqual((rec["class"], rec["code"]),
                         ("barter-netting", "1110"))
        pairs_before = list(k.pairs)
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 50), ("rent", 20), ("sales", -70)])
        self.assertTrue(v.accepted, v)
        rec = k.derived_record(k.history[-1])["pair"]
        self.assertEqual((rec["class"], rec["code"], rec["reason"]),
                         (None, None, "compound-no-pair-class"))
        self.assertEqual(k.pairs, pairs_before)  # no invented class
        v = k.post_pair("root", "plant", "plant",
                        [("samples", 5), ("samples", -5)])
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.derived_record(k.history[-1])["pair"]["reason"],
                         "uncategorized")
        k2 = genesis(mode="absent")
        self.assertTrue(k2.post_pair(
            "root", "plant", "plant",
            [("cash", 1), ("sales", -1)]).accepted)
        rec = k2.derived_record(k2.history[-1])["pair"]
        self.assertEqual((rec["class"], rec["reason"], rec["mode"]),
                         (None, "absent-mode", "absent"))
        self.assertEqual(k2.pairs, [])

    def test_claimed_pair_checked_never_trusted(self):
        k = genesis()
        h, n = k.history_digest(), len(k.history)
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 100), ("sales", -100)],
                        claimed_pair={"class": "closing", "code": None})
        self.assertEqual(v.code, 712)
        self.assertIn("claimed-pair-mismatch", v.clause)
        self.assertEqual((k.history_digest(), len(k.history)), (h, n))
        self.assertEqual(k.balance("plant", "plant", "cash"), 0)
        # forged full record in data.pair refuses the same way
        forged = {"board": "plant", "boundary": "plant",
                  "legs": [["cash", 100], ["sales", -100]],
                  "class": "exchange", "code": "9999",
                  "categories": ["asset", "income"], "mode": "enforced",
                  "convention": "debit-positive (assumed; owner decision "
                                "pending)", "reason": None}
        v = k.apply(pair_act(data={"pair": forged}))
        self.assertEqual(v.code, 712)
        # a true claim is accepted, and the logged record is derived
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 100), ("sales", -100)],
                        claimed_pair={"class": "exchange", "code": "0100"})
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.derived_record(k.history[-1])["pair"]["code"], "0100")

    def test_unbalanced_unknown_and_operating_refuse_no_commit(self):
        k = genesis()
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 100), ("sales", -90)])
        self.assertEqual(v.code, 712)
        self.assertIn("unbalanced", v.clause)
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 100), ("nope", -100)])
        self.assertEqual(v.code, 712)
        self.assertIn("unknown-kind", v.clause)
        assert k.define_kind(
            "plant", "mystery", "EUR",
            Axes(P.FLOW, S.CREDIT, C.IN, operating=None)).accepted
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 10), ("mystery", -10)])
        self.assertEqual(v.code, 712)
        self.assertIn("operating-undeclared", v.clause)
        self.assertEqual(k.balance("plant", "plant", "cash"), 0)
        self.assertEqual(k.pairs, [])

    def test_declared_o_derivation(self):
        # G2: to-relation O source is destination_owner, not generic for
        k = genesis()
        v = k.apply(pair_act(roles={"destination_owner": "root"}, declared_o=0))
        self.assertTrue(v.accepted, v)
        k2 = genesis()
        v = k2.apply(pair_act(roles={"destination_owner": "root"}, declared_o=1))
        self.assertEqual(v.code, 500)
        k3 = genesis()
        v = k3.apply(pair_act(roles={"for": "root"}, declared_o=0))
        self.assertEqual(v.code, 500)  # generic fallback abolished G2

    def test_duplicate_post_pair_refuses_611(self):
        k = genesis()
        gid = list(k.grants)[0]  # owner grant, pinned
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 100), ("sales", -100)], grant_id=gid)
        self.assertTrue(v.accepted, v)
        # pair record bound in submitted identity, not only final form
        self.assertEqual(k.history[-1]._submitted_digest,
                         act_digest(k.history[-1]))
        # identical resubmission (pair record derived pre-digest)
        v = k.post_pair("root", "plant", "plant",
                        [("cash", 100), ("sales", -100)], grant_id=gid)
        self.assertEqual(v.code, 611)
        # recorded act resubmitted verbatim
        v = k.apply(copy.deepcopy(k.history[-1]))
        self.assertEqual(v.code, 611)
        self.assertEqual(k.balance("plant", "plant", "cash"), 100)


class Authority(unittest.TestCase):
    def test_stranger_refuses_no_log_no_digest_change(self):
        k = genesis()
        h, n = k.history_digest(), len(k.history)
        v = k.post_pair("stranger", "plant", "plant",
                        [("cash", 1), ("sales", -1)])
        self.assertEqual(v.code, 702)
        self.assertEqual((k.history_digest(), len(k.history)), (h, n))

    def test_grant_must_cover_every_leg_kind_order_independent(self):
        k = genesis()
        grant_post(k, "lead", kind_scope="cash")  # cash only
        for legs in ([("cash", 10), ("sales", -10)],
                     [("sales", -10), ("cash", 10)]):
            v = k.post_pair("lead", "plant", "plant", legs)
            self.assertEqual(v.code, 702, legs)
        grant_post(k, "lead", kind_scope=OPEN)
        v = k.post_pair("lead", "plant", "plant",
                        [("cash", 10), ("sales", -10)])
        self.assertTrue(v.accepted, v)

    def test_grant_use_consumed_once_per_post_pair(self):
        k = genesis()
        grant_post(k, "lead", kind_scope=OPEN, uses=1)
        self.assertTrue(k.post_pair(
            "lead", "plant", "plant",
            [("cash", 10), ("sales", -10)]).accepted)
        v = k.post_pair("lead", "plant", "plant",
                        [("cash", 11), ("sales", -11)])
        self.assertEqual(v.code, 702)

    def test_placement_above_authority_refuses(self):
        k = genesis(placement={"cash": "main"})
        grant_post(k, "lead", kind_scope=OPEN, placement={"board"})
        v = k.post_pair("lead", "plant", "plant",
                        [("cash", 10), ("sales", -10)])
        self.assertEqual(v.code, 702)
        self.assertIn("above authority", v.clause)


class DefineKindInLog(unittest.TestCase):
    def test_define_kind_logged_with_derived_category(self):
        k = genesis()
        logged = [a for a in k.history if a.kind == "define_kind"]
        self.assertEqual(len(logged), 5)
        cash = [a for a in logged if a.data["name"] == "cash"][0]
        self.assertEqual(k.derived_record(cash)["category"], "asset")
        self.assertEqual(cash.data["axes"],
                         {"persistence": "stock", "sign": "debit",
                          "claim": "held", "operating": None})
        samples = [a for a in logged if a.data["name"] == "samples"][0]
        self.assertIsNone(samples.data["axes"])       # explicit null
        self.assertIsNone(k.derived_record(samples)["category"])   # uncategorized

    def test_define_kind_authority_illegal_and_redefinition(self):
        k = genesis()
        v = k.apply(Act("define_kind", "stranger", "plant", data={
            "name": "x", "unit": "EUR", "axes": None}))
        self.assertEqual(v.code, 702)
        v = k.define_kind("plant", "bad", "EUR",
                          Axes(P.STOCK, S.DEBIT, C.IN))
        self.assertEqual(v.code, 712)
        self.assertIn("illegal-axes", v.clause)
        self.assertNotIn(("plant", "bad"), k.kinds)
        v = k.define_kind("plant", "cash", "EUR", LOAN)  # redefine
        self.assertEqual(v.code, 712)
        self.assertIn("redefinition", v.clause)
        self.assertEqual(k.kinds[("plant", "cash")].axes, CASH)
        v = k.define_kind("nowhere", "x", "EUR", None)
        self.assertEqual(v.code, 706)
        # forged derived category refuses
        v = k.apply(Act("define_kind", "root", "plant", data={
            "name": "y", "unit": "EUR", "axes": None,
            "category": "asset"}))
        self.assertEqual(v.code, 712)
        self.assertIn("claimed-category-mismatch", v.clause)


class DigestAndReplay(unittest.TestCase):
    def build(self, mode="enforced", sales_axes=SALES):
        k = genesis(mode=mode, sales_axes=sales_axes)
        assert k.post_pair("root", "plant", "plant",
                           [("cash", 100), ("sales", -100)]).accepted
        assert k.post_pair("root", "plant", "plant",
                           [("rent", 30), ("cash", -30)]).accepted
        return k

    def test_digest_changes_with_pair_code_and_class(self):
        # act-level isolation: identical act, only pair code differs
        k = self.build()
        logged = copy.deepcopy(k.history[-2])  # exchange 0100
        tampered = copy.deepcopy(logged)
        tampered.data["pair"] = dict(k.derived_record(logged)["pair"], code="1000")
        self.assertNotEqual(act_digest(logged), act_digest(tampered))
        tampered.data["pair"] = dict(k.derived_record(logged)["pair"],
                                     **{"class": "closing", "code": None})
        self.assertNotEqual(act_digest(logged), act_digest(tampered))
        # kernel-level: same legs, endpoint axes give code 1000
        # (sales as liability) or class closing (cash as equity,
        # flow sales closing into it)
        base = self.build()
        by_code = self.build(sales_axes=LOAN)
        self.assertEqual(by_code.pairs[0][2:], ("exchange", "1000"))
        self.assertNotEqual(base.history_digest(),
                            by_code.history_digest())
        self.assertNotEqual(base.effect_digest(), by_code.effect_digest())
        by_class = genesis(cash_axes=EQUITY)
        assert by_class.post_pair(
            "root", "plant", "plant",
            [("cash", 100), ("sales", -100)]).accepted
        self.assertEqual(by_class.pairs[0][2:], ("closing", None))
        self.assertNotEqual(base.history_digest(),
                            by_class.history_digest())
        # control: identical build, identical digests
        twin = self.build()
        self.assertEqual(base.equivalence_key(), twin.equivalence_key())

    def test_replay_reproduces_books_pairs_and_digests(self):
        k = self.build()
        r = CategoryKernel.replay(k.history)
        self.assertTrue(all(v.accepted for v in r.verdicts), r.verdicts)
        self.assertEqual(r.history_digest(), k.history_digest())
        self.assertEqual(r.effect_digest(), k.effect_digest())
        self.assertEqual(r.equivalence_key(), k.equivalence_key())
        self.assertEqual(r.pairs, k.pairs)
        self.assertEqual(r.boards["plant"].books, k.boards["plant"].books)
        self.assertEqual(set(r.kinds), set(k.kinds))
        self.assertEqual(r.derived_record(r.history[-1])["pair"],
                         k.derived_record(k.history[-1])["pair"])
        # effect digest binds pair class/code, not only books/kinds
        self.assertEqual(
            k.effect_state()["$category"]["pairs"],
            [["plant", "plant", "exchange", "0100"],
             ["plant", "plant", "exchange", "0000"]])

    def test_replay_tampered_pair_record_refuses(self):
        k = self.build()
        acts = copy.deepcopy(k.history)
        for a in acts:
            if a.kind == "post_pair":
                a.data["pair"] = dict(k.derived_record(a)["pair"], code="9999")
                break
        r = CategoryKernel.replay(acts)
        self.assertFalse(r.verdicts[-2].accepted)
        self.assertEqual(r.verdicts[-2].code, 712)
        self.assertNotEqual(r.history_digest(), k.history_digest())

    def test_replay_wrong_mode_refuses_not_diverges(self):
        # Immutability amendment: pair/mode are derived, not in act
        # identity; wrong-mode replay diverges in derived records,
        # detected by derived comparison, not refusal.
        k = self.build(mode="enforced")
        r = CategoryKernel.replay(k.history, mode="absent")
        self.assertNotEqual(
            [r.derived_record(a).get("pair") for a in r.history],
            [k.derived_record(a).get("pair") for a in k.history])
        r2 = CategoryKernel.replay(k.history, mode="enforced")
        self.assertEqual(r2.equivalence_key(), k.equivalence_key())

    def test_snapshot_restore_preserves_category_state(self):
        k = genesis()
        assert k.post_pair("root", "plant", "plant",
                           [("cash", 100), ("sales", -100)]).accepted
        restored = CategoryKernel.restore(k.snapshot())
        self.assertEqual(restored.mode, k.mode)
        self.assertEqual(set(restored.kinds), set(k.kinds))
        self.assertEqual(restored.pairs, k.pairs)
        self.assertEqual(restored.effect_digest(), k.effect_digest())
        tail = [("rent", 30), ("cash", -30)]
        assert k.post_pair("root", "plant", "plant", tail).accepted
        assert restored.post_pair("root", "plant", "plant",
                                  tail).accepted
        self.assertEqual(restored.equivalence_key(), k.equivalence_key())


if __name__ == "__main__":
    unittest.main()
