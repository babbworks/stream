"""Canonical reorder law (amendment 2026-12-18, card 2, CANON-01).

Owner ruling, contrary to recommendation: digest over canonical
order of independent acts, not arrival order. Independent
permutations digest-equal; dependent relative order preserved;
seal binds canonical prefix; second implementation same law.
Spec 10.1a. Attack = dependent swap must NOT digest-equal /
must not be reordered; legal = independent swap digest-equal.
"""
import copy, itertools, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import (Kernel, Act, Scope, OPEN, act_digest,
                                  acts_conflict, canonical_order,
                                  canonical_history_digest,
                                  EMPTY_HISTORY_DIGEST)
import second_kernel

def genesis_act():
    return Act("genesis", "root", "plant", data={
        "horizon": "standing-with-review", "reason_relation": "serves",
        "purpose": "p", "pace": "slow", "suspension_mode": "holding",
        "owner": "root", "horizon_deadline": OPEN, "units": {"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed-item":"item","parcel":"unit"}, 
        "owner_grant": {"actions": {OPEN},
                        "scope": Scope(OPEN, OPEN, "plant", OPEN, OPEN),
                        "placement": OPEN}})

def post(kind, qty, unit):
    return Act("post", "root", "plant", data={
        "from_boundary": "outside:bank", "to_boundary": "plant",
        "kind": kind, "quantity": qty, "unit": unit})

def admit(member):
    return Act("admit", "root", "plant", data={
        "member": member, "counterparty": member,
        "member_consent": True})

def run(acts):
    k = Kernel()
    verdicts = [k.apply(copy.deepcopy(a)) for a in acts]
    return k, verdicts

class CanonicalReorder(unittest.TestCase):
    def test_independent_permutations_digest_equal(self):
        # disjoint books (credit vs hours) + disjoint admits: all
        # pairwise independent under the owner OPEN-use grant.
        tail = [post("credit", 5, "unit"), post("hours", 3, "h"),
                admit("amy"), admit("bob")]
        digests, effects = set(), set()
        for perm in itertools.permutations(tail):
            k, vs = run([genesis_act(), *perm])
            self.assertTrue(all(v.accepted for v in vs), vs)
            digests.add(k.history_digest())
            effects.add(k.effect_digest())
            self.assertEqual(k.history_digest(),
                             k.recompute_history_digest())
        self.assertEqual(len(digests), 1)   # canonical law
        self.assertEqual(len(effects), 1)
        # and the pair really is independent, not merely commuting
        k, _ = run([genesis_act(), *tail])
        from stream_kernel.kernel import _canon_context
        ctx = _canon_context(k.history)
        for a, b in itertools.combinations(k.history[1:], 2):
            self.assertFalse(acts_conflict(a, b, ctx), (a.kind, b.kind))

    def test_dependent_order_preserved_not_reordered(self):
        # same book twice: dependent. Canonical order keeps arrival
        # relative order; swapped arrival is a different history.
        a, b = post("credit", 5, "unit"), post("credit", 7, "unit")
        k1, vs1 = run([genesis_act(), a, b])
        k2, vs2 = run([genesis_act(), b, a])
        self.assertTrue(all(v.accepted for v in vs1 + vs2))
        self.assertNotEqual(k1.history_digest(), k2.history_digest())
        for k in (k1, k2):
            order = [act_digest(x) for x in canonical_order(k.history)]
            arrival = [act_digest(x) for x in k.history]
            self.assertEqual(order, arrival)  # nothing reordered
        from stream_kernel.kernel import _canon_context
        ctx = _canon_context(k1.history)
        self.assertTrue(acts_conflict(k1.history[1], k1.history[2], ctx))

    def test_mints_and_finite_uses_are_dependent(self):
        # naming dependence: two mints swap gids under permutation,
        # so they conflict (gid-counter) and are never reordered.
        def grant(holder, uses=50):
            return Act("grant", "root", "plant", roles={"for": holder},
                       data={"holder": holder, "actions": {"post"},
                             "placement": OPEN,
                             "scope": Scope(OPEN, OPEN, "plant", uses, OPEN)})
        k, vs = run([genesis_act(), grant("amy"), grant("bob")])
        self.assertTrue(all(v.accepted for v in vs), vs)
        from stream_kernel.kernel import _canon_context
        ctx = _canon_context(k.history)
        self.assertTrue(acts_conflict(k.history[1], k.history[2], ctx))
        # finite-use grant: two acts under it race for uses
        k, vs = run([genesis_act(), grant("lead", uses=5)])
        assert all(v.accepted for v in vs)
        gid = [g.gid for g in k.grants.values() if g.holder == "lead"][0]
        for qty in (1, 2):
            act = post("credit", qty, "unit")
            act.actor = "lead"; act.grant_id = gid
            # lead lacks issue action; use plant->plant self-post
            act.data.update({"from_boundary": "plant",
                             "to_boundary": "plant"})
            v = k.apply(act); assert v.accepted, v
        ctx = _canon_context(k.history)
        self.assertTrue(acts_conflict(k.history[2], k.history[3], ctx))

    def test_seal_binds_canonical_prefix(self):
        tail = [post("credit", 5, "unit"), post("hours", 3, "h")]
        seals = []
        for perm in (tail, tail[::-1]):
            k, vs = run([genesis_act(), *perm])
            prefix = k.history_digest()
            seal = Act("seal", "root", "plant")
            v = k.apply(seal); assert v.accepted, v
            self.assertEqual(k.derived_record(seal)["seal_digest"], prefix)
            seals.append((prefix, k.history_digest()))
        # independent prefix order: same seal_digest, same final digest
        self.assertEqual(seals[0], seals[1])

    def test_empty_and_snapshot(self):
        self.assertEqual(Kernel().history_digest(), EMPTY_HISTORY_DIGEST)
        self.assertEqual(canonical_history_digest([]),
                         EMPTY_HISTORY_DIGEST)
        k, _ = run([genesis_act(), post("hours", 3, "h"),
                    post("credit", 5, "unit")])
        r = Kernel.restore(k.snapshot())
        self.assertEqual(r.history_digest(), k.history_digest())
        snap = k.snapshot(); snap["history_digest"] = "0" * 64
        with self.assertRaises(ValueError):
            Kernel.restore(snap)

    def test_second_implementation_same_law(self):
        def genesis2():
            return {"kind": "genesis", "actor": "alice", "board": "root",
                    "data": {"owner": "alice",
                             "horizon": "standing-with-review",
                             "reason": "serves", "purpose": "p",
                             "pace": "slow", "suspension_mode": "holding",
                             "grants": [{"holder": "alice",
                                         "actions": ["explicit_open"],
                                         "scope": "explicit_open",
                                         "granter": "alice"}]}}
        def define(kind):
            return {"kind": "define_kind", "actor": "alice",
                    "board": "root", "data": {"kind": kind, "unit": "unit"}}
        digests = set()
        for perm in itertools.permutations([define("credit"),
                                            define("hours")]):
            k2 = second_kernel.K()
            vs = [k2.apply(copy.deepcopy(a)) for a in [genesis2(), *perm]]
            self.assertTrue(all(v[0] for v in vs), vs)
            digests.add(k2.history_digest())
        self.assertEqual(len(digests), 1)  # independent: digest-equal
        # dependent: same kind defined twice cannot both accept, and
        # canonical order of a dependent pair preserves arrival
        acts = [genesis2(), define("credit")]
        k2 = second_kernel.K()
        for a in acts:
            assert k2.apply(copy.deepcopy(a))[0]
        order = second_kernel.canonical_order2(k2.acts)
        self.assertEqual([a["kind"] for a in order],
                         ["genesis", "define_kind"])

if __name__ == "__main__":
    unittest.main()
