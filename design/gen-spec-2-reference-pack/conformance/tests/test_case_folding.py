"""Case-folding law (owner cards 2026-12-19, issue #185).

Names fold A-Z before canonicalisation/digest (case twins are the
same act); closed lowercase ASCII core grammar, colon/slash only as
composition; units/digests/ids/text exact; grammar refusals 711.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import second_kernel  # noqa: E402
from stream_kernel.kernel import (  # noqa: E402
    OPEN, Act, Kernel, Phase, Profile, Scope, act_digest, fold_name)
from stream_kernel.category_kernel import CategoryKernel  # noqa: E402


def opening(board="plant", units=None, owner="root", **over):
    d = {"horizon": "standing-with-review", "reason_relation": "serves",
         "purpose": "p", "pace": "slow", "suspension_mode": "holding",
         "owner": owner, "horizon_deadline": OPEN,
         "units": units or {"credit": "unit", "material": "kg"},
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, board, OPEN, OPEN),
                         "placement": OPEN}}
    d.update(over)
    return d


def genesis(kernel=Kernel, **kw):
    k = kernel()
    v = k.apply(Act("genesis", "root", "plant", data=opening(**kw)))
    assert v.accepted, v
    return k


def post(k, frm, to, qty=5, kind="credit", unit="unit", actor="root",
         board="plant", kind_name="post", **data):
    return k.apply(Act(kind_name, actor, board, data={
        "from_boundary": frm, "to_boundary": to, "kind": kind,
        "quantity": qty, "unit": unit, **data}))


class TestSurfacesFold(unittest.TestCase):
    def test_board_and_purpose_kind_and_outside_prefix(self):
        k = genesis()
        v = post(k, "Outside:Src", "Plant", qty=7, board="PLANT",
                 kind_name="POST")
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.balance("PLANT", "plant", "CREDIT"), 7)
        self.assertEqual(k.balance("plant", "OUTSIDE:SRC", "credit"), -7)
        self.assertEqual(list(k.boards), ["plant"])

    def test_boundary_book_stranded_value(self):
        # Census R1: admit Ops, fund Ops, spend from ops.
        k = genesis()
        self.assertTrue(k.apply(Act(
            "admit", "root", "plant",
            data={"member": "Ops", "member_consent": True})).accepted)
        self.assertTrue(post(k, "outside:src", "Ops", qty=10).accepted)
        self.assertTrue(post(k, "Ops", "plant", qty=4).accepted)
        v = post(k, "ops", "plant", qty=3)  # different qty: not a twin
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.boards["plant"].books[("ops", "credit")], 3)
        self.assertEqual(k.boards["plant"].members, {"root", "ops"})

    def test_kind_declared_and_referenced(self):
        k = genesis(units={"Credit": "unit", "Material": "kg"})
        self.assertEqual(set(k.boards["plant"].units),
                         {"credit", "material", "grant", "admit",
                          "category-pair", "close", "clock"})
        self.assertTrue(post(k, "outside:src", "plant", qty=2,
                             kind="CREDIT").accepted)
        self.assertTrue(post(k, "outside:src", "plant", qty=2,
                             kind="Material", unit="kg").accepted)

    def test_principal_grant_action_scope_amount_kind(self):
        k = genesis()
        self.assertTrue(k.apply(Act(
            "admit", "root", "plant",
            data={"member": "Ops", "member_consent": True})).accepted)
        self.assertTrue(post(k, "outside:src", "plant", qty=20).accepted)
        v = k.apply(Act("grant", "root", "plant", roles={"for": "Lead"},
                        data={"holder": "Lead", "actions": {"Post"},
                              "placement": {"Board"},
                              "scope": Scope(
                                  "Ops", "Credit", "Plant", 10, OPEN,
                                  amount_limit=5, amount_unit="unit",
                                  amount_kind="Credit")}))
        self.assertTrue(v.accepted, v)
        v = post(k, "plant", "OPS", qty=1, actor="lead")
        self.assertTrue(v.accepted, v)
        grant = [g for g in k.grants.values() if g.holder == "lead"][0]
        self.assertEqual(grant.actions, frozenset({"post"}))
        self.assertEqual(grant.scope.kind, "credit")
        self.assertEqual(grant.scope.counterparty, "ops")
        self.assertEqual(grant.scope.amount_kind, "credit")

    def test_interval_and_offer_ids(self):
        k = genesis()
        self.assertTrue(k.apply(Act(
            "begin", "root", "plant", verb="OPEN", phase=Phase.BEGIN,
            data={"key": "Shift1"})).accepted)
        self.assertTrue(k.apply(Act(
            "end", "root", "plant", verb="OPEN", phase=Phase.END,
            data={"key": "shift1"})).accepted)
        self.assertEqual(k.boards["plant"].intervals, {})
        self.assertTrue(k.apply(Act(
            "close_offer", "root", "plant",
            data={"offer_id": "Offer-1"})).accepted)
        self.assertIn("offer-1", k.boards["plant"].offers)

    def test_closed_vocab_and_phase_stratum(self):
        k = Kernel()
        v = k.apply(Act("GENESIS", "Root", "Plant", data=opening(
            board="Plant", horizon="Bounded", horizon_deadline=99,
            reason_relation="Serves", suspension_mode="Holding",
            pace="Per-Shift", placement={"Credit": "Main"})))
        self.assertTrue(v.accepted, v)
        b = k.boards["plant"]
        self.assertEqual((b.horizon, b.reason_relation,
                          b.suspension_mode, b.pace),
                         ("bounded", "serves", "holding", "per-shift"))
        self.assertEqual(b.placement, {"credit": "main"})
        v = k.apply(Act("act", "Root", "Plant", verb="note",
                        phase="SAMPLE", stratum="REPORTED",
                        roles={"s": "A", "o": "B", "k": "Credit",
                               "src": "Root",
                               "m": {"type": "TEXT", "value": "Weld OK"}},
                        data={"facet": "Machine-Shop"}))
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.history[-1].data["facet"], "machine-shop")
        self.assertEqual(k.history[-1].roles["s"], "a")

    def test_profile_name_author_schema(self):
        p1 = Profile("Machining", "1", "Sector",
                     schema={"Limit": {"type": "INT", "unit": "kg"}})
        p2 = Profile("machining", "1", "sector",
                     schema={"limit": {"type": "int", "unit": "kg"}})
        self.assertEqual(p1.hash, p2.hash)
        self.assertIsNone(p1.check_params({"LIMIT": 3}))

    def test_category_define_kind_twin(self):
        k = genesis(CategoryKernel)
        v = k.apply(Act("define_kind", "root", "plant", data={
            "name": "Cash", "unit": "USD", "axes": None}))
        self.assertTrue(v.accepted, v)
        v = k.apply(Act("define_kind", "root", "plant", data={
            "name": "cash", "unit": "usd", "axes": None}))
        self.assertEqual(v.code, 712)  # same kind; unit case is exact
        self.assertEqual(k.boards["plant"].units["cash"], "USD")


class TestDuplicateIdentity(unittest.TestCase):
    def test_case_twin_611_and_flagged_retry_noop(self):
        k = genesis()
        self.assertTrue(post(k, "outside:src", "plant", qty=10).accepted)
        v = post(k, "OUTSIDE:SRC", "PLANT", qty=10, kind="Credit",
                 board="Plant", kind_name="POST")
        self.assertEqual(v.code, 611)
        v = post(k, "OUTSIDE:SRC", "PLANT", qty=10, kind="Credit",
                 board="Plant", kind_name="POST", idempotent_retry=True)
        self.assertTrue(v.accepted and v.noop, v)
        self.assertEqual(k.balance("plant", "plant", "credit"), 10)

    def test_digest_twins_and_caller_not_mutated(self):
        a = Act("POST", "Root", "Plant", data={
            "from_boundary": "Outside:Src", "to_boundary": "Ops",
            "kind": "Credit", "quantity": 1, "unit": "unit"})
        b = Act("post", "root", "plant", data={
            "from_boundary": "outside:src", "to_boundary": "ops",
            "kind": "credit", "quantity": 1, "unit": "unit"})
        self.assertEqual(act_digest(a), act_digest(b))
        k = genesis()
        k.apply(Act("admit", "root", "plant",
                    data={"member": "ops", "member_consent": True}))
        self.assertTrue(k.apply(a).accepted)
        self.assertEqual(a.kind, "POST")          # caller untouched
        self.assertEqual(a.data["kind"], "Credit")
        self.assertEqual(k.history[-1].kind, "post")  # history folded


class TestGrammarRefusals(unittest.TestCase):
    def test_non_ascii_and_outside_grammar(self):
        k = genesis()
        cases = [
            Act("admit", "root", "plant", data={"member": "café"}),
            Act("admit", "root", "plant", data={"member": "9lives"}),
            Act("admit", "root", "plant", data={"member": "ops--cell"}),
            Act("admit", "root", "plant", data={"member": "ops:reserve"}),
            Act("admit", "root", "plant", data={"member": "seed:item"}),
            Act("genesis", "root", "plant/cell", data=opening()),
            Act("genesis", "root", "a" * 33, data=opening()),
            Act("act", "root", "plant", verb="CREATE",
                roles={"s": "crate-1", "o": "bay/1",
                       "m": {"type": "void"}}),
        ]
        for act in cases:
            v = k.apply(act)
            self.assertEqual(v.code, 711, (act, v))

    def test_wildcard_and_open_as_name_refuse(self):
        k = genesis()
        v = k.apply(Act("grant", "root", "plant", roles={"for": "lead"},
                        data={"holder": "lead", "actions": {"*"},
                              "placement": OPEN,
                              "scope": Scope(OPEN, OPEN, "plant",
                                             OPEN, OPEN)}))
        self.assertEqual(v.code, 711)
        v = k.apply(Act("grant", "root", "plant", roles={"for": "lead"},
                        data={"holder": "lead", "actions": {"OPEN"},
                              "placement": OPEN,
                              "scope": Scope(OPEN, OPEN, "plant",
                                             OPEN, OPEN)}))
        self.assertEqual(v.code, 711)  # string OPEN is not the sentinel
        v = k.apply(Act("admit", "root", "plant", data={"member": "OPEN"}))
        self.assertEqual(v.code, 711)
        v = Kernel().apply(Act("genesis", "root", "OPEN",
                               data=opening(board="OPEN")))
        self.assertEqual(v.code, 711)
        # open reserved in every case: case never decides legality
        for spelling in ("open", "Open", "OPEN"):
            v = k.apply(Act("admit", "root", "plant",
                            data={"member": spelling}))
            self.assertEqual(v.code, 711, spelling)

    def test_units_exact_kg_refuses_710(self):
        k = genesis()
        v = post(k, "outside:src", "plant", qty=2, kind="Material",
                 unit="KG")
        self.assertEqual(v.code, 710)
        self.assertTrue(post(k, "outside:src", "plant", qty=2,
                             kind="Material", unit="kg").accepted)

    def test_fold_name_forms(self):
        self.assertEqual(fold_name("Ops"), "ops")
        self.assertEqual(fold_name("Outside:Src", "boundary"),
                         "outside:src")
        self.assertEqual(fold_name("Sector_Profile/Babb-Work/1", "path"),
                         "sector_profile/babb-work/1")
        with self.assertRaises(Exception):
            fold_name("outside:src")  # colon in a core name


class TestTextUntouched(unittest.TestCase):
    def test_purpose_and_note_caps_preserved(self):
        k = Kernel()
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(purpose="Run Brackets NOW")))
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.boards["plant"].purpose, "Run Brackets NOW")
        twin = Act("genesis", "root", "plant",
                   data=opening(purpose="run brackets now"))
        self.assertNotEqual(act_digest(k.history[-1]), act_digest(twin))


class TestSecondKernel(unittest.TestCase):
    def test_fold_wildcard_and_twin(self):
        k = second_kernel.K()
        v = k.apply({"kind": "GENESIS", "actor": "Alice", "board": "Root",
                     "data": {"owner": "Alice",
                              "horizon": "Standing-With-Review",
                              "reason": "Serves", "purpose": "P",
                              "pace": "Slow", "suspension_mode": "Holding",
                              "grants": [{"holder": "Alice",
                                          "actions": ["explicit_open"],
                                          "scope": "explicit_open",
                                          "granter": "Alice"}]}})
        self.assertTrue(v[0], v)
        self.assertTrue(k.apply(
            {"kind": "define_kind", "actor": "alice", "board": "root",
             "data": {"kind": "Cash", "unit": "USD"}})[0])
        self.assertTrue(k.apply(
            {"kind": "grant", "actor": "Alice", "board": "Root",
             "data": {"holder": "Bob", "actions": ["Post", "Issue"],
                      "scope": {"kinds": ["Cash"], "uses": 5}}})[0])
        act = {"kind": "POST", "actor": "bob", "board": "ROOT",
               "data": {"legs": [
                   {"boundary": "Outside:Src", "kind": "Cash",
                    "qty": 5, "dir": -1},
                   {"boundary": "Root", "kind": "cash",
                    "qty": 5, "dir": 1}]}}
        self.assertTrue(k.apply(act)[0])
        self.assertEqual(k.books[("root", "cash")], 5)
        twin = {"kind": "post", "actor": "BOB", "board": "root",
                "data": {"legs": [
                    {"boundary": "outside:src", "kind": "cash",
                     "qty": 5, "dir": -1},
                    {"boundary": "root", "kind": "Cash",
                     "qty": 5, "dir": 1}]}}
        v = k.apply(twin)
        self.assertEqual(v[2], 611)
        v = k.apply({"kind": "grant", "actor": "alice", "board": "root",
                     "data": {"holder": "x", "actions": ["*"],
                              "scope": {"uses": 1}}})
        self.assertEqual(v[2], 711)


if __name__ == "__main__":
    unittest.main()
