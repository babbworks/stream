"""Phase1 fixes: attack refused + legal accepted per fix (lab, no adoption).
Covers KG/P/KU/KR authority residuals and D01/P02/R01/KB01
expected-refused residuals from vector replay 159/173."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import Kernel, Act, Scope, OPEN, act_digest

def opening(board="plant", **over):
    d = {"horizon": "standing-with-review", "reason_relation": "serves",
         "purpose": "p", "pace": "per-shift", "suspension_mode": "holding",
         "owner": "root", "horizon_deadline": OPEN, "units": {"cash": "usd", "work": "text", "seed-item": "item"},
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, board, OPEN, OPEN),
                         "placement": OPEN}}
    d.update(over); return d

def genesis(**over):
    # F4 (2026-12-18): posting requires admitted boundary; fixture
    # boundary "till" is a genesis-declared initial holder/member.
    ig = list(over.pop("initial_grants", [])) + [
        {"holder": "till", "actions": {"admit"},
         "scope": Scope("till", OPEN, "plant", 1, OPEN), "placement": OPEN}]
    k = Kernel(); v = k.apply(Act("genesis", "root", "plant",
                                  data=opening(initial_grants=ig, **over)))
    assert v.accepted, v; return k

def scope(**over):
    s = {"counterparty": OPEN, "kind": OPEN, "boundary": "plant",
         "uses": OPEN, "expiry": OPEN}
    s.update(over); return Scope(**s)

def grant(k, holder, actions, actor="root", **kw):
    return k.apply(Act("grant", actor, "plant", data={
        "holder": holder, "actions": set(actions), "placement": OPEN,
        "scope": kw.pop("scope", scope()), **kw}))

def post(k, actor, qty, frm="plant", to="till", **kw):
    return k.apply(Act("post", actor, "plant", data={
        "from_boundary": frm, "to_boundary": to, "kind": "cash",
        "quantity": qty, "unit": "usd", **kw}))

def fund(k, qty=1000):
    assert post(k, "root", qty, frm="outside:bank", to="plant").accepted

class AmountLimit(unittest.TestCase):
    def test_limit_bounds_post_and_requires_unit(self):
        k = genesis(); fund(k)
        # KU02 attack: limit naming no unit refuses at grant form
        v = grant(k, "lead", {"post"}, scope=scope(
            counterparty="till", kind="cash", amount_limit=50,
            amount_unit=None, amount_kind="cash"))
        self.assertEqual(v.code, 704)
        # legal grant, KU01: within limit accepts, beyond refuses 702
        self.assertTrue(grant(k, "lead", {"post"}, scope=scope(
            counterparty="till", kind="cash", amount_limit=50,
            amount_unit="usd", amount_kind="cash")).accepted)
        self.assertTrue(post(k, "lead", 40).accepted)
        v = post(k, "lead", 60)
        self.assertEqual(v.code, 702)
        self.assertIn("amount limit", v.clause)
        # per-act semantics pinned: a second distinct within-limit
        # post accepts (identical repeat would be duplicate 611, B2;
        # cumulative allowance is an open spec question, not claimed)
        self.assertTrue(post(k, "lead", 40, n=2).accepted)

class GrantNesting(unittest.TestCase):
    def test_subgrant_nests_or_refuses(self):
        k = genesis(); fund(k)
        grant(k, "lead", {"post", "grant"}, scope=scope(
            counterparty="till", kind="cash", amount_limit=100,
            amount_unit="usd", amount_kind="cash"))
        # KG pos6 legal: sub-grant inside the held limit
        self.assertTrue(grant(k, "op", {"post"}, actor="lead", scope=scope(
            counterparty="till", kind="cash", amount_limit=50,
            amount_unit="usd", amount_kind="cash")).accepted)
        self.assertTrue(post(k, "op", 50).accepted)
        # P03 attack: larger than granter holds
        v = grant(k, "op2", {"post"}, actor="lead", scope=scope(
            counterparty="till", kind="cash", amount_limit=101,
            amount_unit="usd", amount_kind="cash"))
        self.assertEqual(v.code, 702); self.assertIn("narrows", v.clause)
        # attack: bounded holder mints OPEN authority
        v = grant(k, "op3", {OPEN}, actor="lead")
        self.assertEqual(v.code, 702)
        # attack: post-only holder (no grant action) mints a grant
        v = grant(k, "op4", {"post"}, actor="op", scope=scope(
            counterparty="till", kind="cash", amount_limit=10,
            amount_unit="usd", amount_kind="cash"))
        self.assertEqual(v.code, 702)

class AmendStandingClip(unittest.TestCase):
    def setup_grants(self):
        k = genesis(); fund(k)
        grant(k, "lead", {"post", "grant"}, scope=scope(
            counterparty="till", kind="cash", amount_limit=100,
            amount_unit="usd", amount_kind="cash"))
        gid = list(k.grants)[-1]
        grant(k, "op", {"post"}, actor="lead", scope=scope(
            counterparty="till", kind="cash", amount_limit=80,
            amount_unit="usd", amount_kind="cash"))
        return k, gid
    def amend(self, k, actor, gid, amount):
        return k.apply(Act("amend_grant", actor, "plant", data={
            "target_grant": gid, "amount_limit": amount,
            "amount_unit": "usd", "amount_kind": "cash"}))
    def test_granter_narrows_and_clips(self):  # KG01
        k, gid = self.setup_grants()
        self.assertTrue(self.amend(k, "root", gid, 30).accepted)
        self.assertEqual(post(k, "op", 40).code, 702)   # clipped to 30
        self.assertTrue(post(k, "op", 20).accepted)
    def test_holder_narrows_own_widen_refuses(self):  # KG02/KG03
        k, gid = self.setup_grants()
        self.assertTrue(self.amend(k, "lead", gid, 80).accepted)
        self.assertEqual(self.amend(k, "lead", gid, 200).code, 702)
    def test_root_widen_refuses_declared_break(self):  # KG04
        k, gid = self.setup_grants()
        self.assertEqual(self.amend(k, "root", gid, 200).code, 702)
    def test_stranger_no_standing(self):  # KG05
        k, gid = self.setup_grants()
        grant(k, "mallory", {"amend_grant"})
        self.assertEqual(self.amend(k, "mallory", gid, 10).code, 702)

class RequestRecord(unittest.TestCase):
    def request(self, k, actor):
        return k.apply(Act("act", actor, "plant", verb=20, roles={
            "s": actor, "o": "plant", "k": [14],
            "m": {"type": "quantity", "value": 50}}))
    def test_record_holder_may_request_stranger_may_not(self):  # P01
        k = genesis()
        grant(k, "lead", {"record"})
        self.assertTrue(self.request(k, "lead").accepted)
        self.assertEqual(self.request(k, "mallory").code, 702)
        # record is not a universal act grant
        v = k.apply(Act("act", "lead", "plant", verb="CREATE", roles={
            "s": "a", "o": "b", "m": {"type": "void"}}))
        self.assertEqual(v.code, 702)
    def test_grant_answers_request_transfer_cannot_settle_it(self):  # P01/P02
        k = genesis(); fund(k)
        grant(k, "lead", {"record"})
        self.assertTrue(self.request(k, "lead").accepted)
        dg = act_digest(k.history[-1])
        # attack: transfer settling a permission request, even at the
        # requested amount, refuses identity mismatch
        v = k.apply(Act("post", "root", "plant", cites=(dg,), data={
            "from_boundary": "plant", "to_boundary": "till", "kind": "cash",
            "quantity": 50, "unit": "usd", "settles": dg}))
        self.assertEqual(v.code, 601)
        self.assertIn("identity", v.clause)
        # legal: grant answering the request
        v = k.apply(Act("grant", "root", "plant", cites=(dg,),
                        roles={"m": {"type": "quantity", "value": 50}},
                        data={"holder": "lead", "actions": {"post"},
                              "placement": OPEN, "scope": scope(
                                  counterparty="till", kind="cash",
                                  amount_limit=50, amount_unit="usd",
                                  amount_kind="cash"),
                              "settles": dg}))
        self.assertTrue(v.accepted, v)

class MultiRoot(unittest.TestCase):
    def test_second_root_declared_at_genesis_only(self):  # KR01
        ig = [{"holder": "auditor", "actions": {"record", "grant"},
               "scope": scope(), "placement": OPEN}]
        k = genesis(initial_grants=ig)
        self.assertTrue(grant(k, "op", {"record"}, actor="auditor").accepted)
        # attack: second root beyond its declared scope
        self.assertEqual(post(k, "auditor", 1, frm="outside:bank").code, 702)
        # attack: undeclared root has no standing
        self.assertEqual(grant(k, "op", {"record"}, actor="mallory").code, 702)
        # attack: initial grant scoped to another board refuses at genesis
        bad = [{"holder": "auditor", "actions": {"record"},
                "scope": Scope(OPEN, OPEN, "elsewhere", OPEN, OPEN),
                "placement": OPEN}]
        k2 = Kernel()
        v = k2.apply(Act("genesis", "root", "plant",
                         data=opening(initial_grants=bad)))
        self.assertEqual(v.code, 704)

class OnePlace(unittest.TestCase):
    def place(self, k, res, where, actor="root", n=0):
        return k.apply(Act("act", actor, "plant", verb=32, roles={
            "s": res, "o": where, "k": "seed-item",
            "m": {"type": "text", "value": "m1"}}, data={"n": n}))
    def test_second_place_refuses_same_place_ok(self):  # R01
        k = genesis()
        self.assertTrue(self.place(k, "item1", "shelf-a").accepted)
        v = self.place(k, "item1", "shelf-b")
        self.assertEqual(v.code, 703); self.assertIn("one-place", v.clause)
        self.assertTrue(self.place(k, "item1", "shelf-a", n=1).accepted)
        self.assertTrue(self.place(k, "item2", "shelf-b").accepted)

class Batch(unittest.TestCase):
    def batch_acts(self, k, qtys):
        return [Act("post", "root", "plant", data={
            "from_boundary": "plant", "to_boundary": "till", "kind": "cash",
            "quantity": q, "unit": "usd"}) for q in qtys]
    def test_all_or_nothing_rolls_back(self):  # KB01
        k = genesis(); fund(k, 500)
        hist = len(k.history)
        vs = k.apply_batch(self.batch_acts(k, [100, 900]))
        self.assertEqual([v.accepted for v in vs], [False, False])
        self.assertEqual(k.balance("plant", "plant", "cash"), 500)
        self.assertEqual(len(k.history), hist)
        # legal batch commits whole
        vs = k.apply_batch(self.batch_acts(k, [100, 200]))
        self.assertTrue(all(v.accepted for v in vs))
        self.assertEqual(k.balance("plant", "till", "cash"), 300)
    def test_each_mode_stands_alone(self):  # KB02
        k = genesis(); fund(k, 500)
        vs = k.apply_batch(self.batch_acts(k, [100, 900]), mode="each")
        self.assertEqual([v.accepted for v in vs], [True, False])
        self.assertEqual(k.balance("plant", "till", "cash"), 100)
    def test_batch_rollback_restores_grant_uses(self):
        k = genesis(); fund(k, 500)
        grant(k, "lead", {"post"}, scope=scope(counterparty="till",
                                               kind="cash", uses=1))
        acts = [Act("post", "lead", "plant", data={
                    "from_boundary": "plant", "to_boundary": "till",
                    "kind": "cash", "quantity": 10, "unit": "usd"}),
                Act("post", "root", "plant", data={
                    "from_boundary": "plant", "to_boundary": "till",
                    "kind": "cash", "quantity": 900, "unit": "usd"})]
        vs = k.apply_batch(acts)
        self.assertFalse(any(v.accepted for v in vs))
        self.assertTrue(post(k, "lead", 10).accepted)  # use not consumed

class RecordsAndO(unittest.TestCase):
    def test_records_single_use(self):  # E01 mechanism
        k = genesis(); fund(k)
        rep = Act("act", "root", "plant", verb=70, stratum="reported",
                  roles={"s": "a", "o": "b", "k": "cash", "src": "wire",
                         "m": {"type": "quantity", "value": 5}})
        from stream_kernel.kernel import Stratum
        rep.stratum = Stratum.REPORTED
        self.assertTrue(k.apply(rep).accepted)
        dg = act_digest(k.history[-1])
        def record(reason=None):
            return k.apply(Act("post", "root", "plant", cites=(dg,),
                reason=reason, data={
                "from_boundary": "plant", "to_boundary": "till",
                "kind": "cash", "quantity": 5, "unit": "usd",
                "records": dg}))
        self.assertTrue(record().accepted)
        self.assertEqual(record().code, 611)          # identical duplicate
        self.assertEqual(record("again").code, 602)   # distinct: single-use
    def test_declared_o_checked_against_destination_owner(self):  # D01
        k = genesis(); fund(k)
        def post_o(declared, dest_owner):
            a = Act("post", "root", "plant", roles={
                "destination_owner": dest_owner}, data={
                "from_boundary": "plant", "to_boundary": "till",
                "kind": "cash", "quantity": 5, "unit": "usd"})
            a.declared_o = declared
            return k.apply(a)
        self.assertEqual(post_o(1, "root").code, 500)   # stored O lies
        self.assertTrue(post_o(0, "root").accepted)     # legal
        self.assertTrue(post_o(1, "someone-else").accepted)

if __name__ == "__main__":
    unittest.main()
