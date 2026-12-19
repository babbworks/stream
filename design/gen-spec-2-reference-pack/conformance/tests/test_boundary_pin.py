"""Boundary pin + no syntactic join (amendment 2026-12-18, card 1A).
Attack refused + legal accepted. Spec 5.2."""
import itertools, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import Kernel, Act, Scope, OPEN, Grant
import second_kernel

def genesis():
    k = Kernel()
    d = {"horizon": "standing-with-review", "reason_relation": "serves",
         "purpose": "p", "pace": "slow", "suspension_mode": "holding",
         "owner": "root", "horizon_deadline": OPEN, "units": {"cash": "usd", "steel": "kg"},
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
                       data={"holder": holder, "actions": set(actions),
                             "placement": OPEN, "scope": sc or scope()}))

def gid(k, holder):
    return [g.gid for g in k.grants.values() if g.holder == holder][-1]

def delegate(k, actor, holder, actions, sc):
    return k.apply(Act("delegate", actor, "plant", grant_id=gid(k, actor),
                       roles={"for": holder},
                       data={"holder": holder, "actions": set(actions),
                             "placement": OPEN, "scope": sc}))

class BoundaryPin(unittest.TestCase):
    def test_boundary_difference_neither_narrows_nor_widens(self):
        k = genesis()
        assert grant(k, "lead", {"post", "delegate"},
                     sc=scope(kind="cash", boundary="plant")).accepted
        # legal: same compared dims, different boundary mints (PIN-01)
        v = delegate(k, "lead", "mid", {"post", "delegate"},
                     scope(kind="cash", boundary="office", uses=5))
        self.assertTrue(v.accepted, v)
        # attack: chained step widening kind refuses, boundary or not
        v = delegate(k, "mid", "sub", {"post"}, scope(kind="steel", uses=5))
        self.assertEqual(v.code, 702)
        # attack: chained step widening actions refuses
        v = delegate(k, "mid", "sub", {"post", "issue"},
                     scope(kind="cash", uses=5))
        self.assertEqual(v.code, 702)
        # legal: genuine narrowing at another boundary accepts
        v = delegate(k, "mid", "sub", {"post"},
                     scope(kind="cash", boundary="yard", uses=2))
        self.assertTrue(v.accepted, v)

    def test_no_syntactic_join_cross_term_refuses(self):
        k = genesis()
        # A: grant+post over cash; B: grant+declare over steel
        assert grant(k, "lead", {"grant", "post"}, sc=scope(kind="cash")).accepted
        assert grant(k, "lead", {"grant", "declare"}, sc=scope(kind="steel")).accepted
        # cross-term: post+declare over cash -- neither grant alone nests it
        v = grant(k, "sub", {"post", "declare"}, actor="lead", sc=scope(kind="cash"))
        self.assertEqual(v.code, 702)
        # legal: covered by one named grant alone
        v = grant(k, "sub", {"post"}, actor="lead", sc=scope(kind="cash"))
        self.assertTrue(v.accepted, v)

    def test_order_transitive_with_boundary_variants(self):
        def mk(actions, kind, boundary, uses):
            return Grant("g", "plant", "root", "h", frozenset(actions),
                         Scope(OPEN, kind, boundary, uses, OPEN),
                         uses_left=uses, placement=OPEN)
        domain = [mk(a, kd, bd, u)
                  for a in ({"post"}, {"post", "declare"})
                  for kd in ("cash", OPEN)
                  for bd in ("plant", "office", OPEN)
                  for u in (5, 50)]
        def le(child, parent):
            return Kernel._narrows(parent, set(child.actions), child.scope,
                                   OPEN) is None
        violations = [(a, b, c) for a, b, c in itertools.product(domain, repeat=3)
                      if le(a, b) and le(b, c) and not le(a, c)]
        self.assertEqual(violations, [])

    def test_second_implementation_agrees(self):
        k2 = second_kernel.K()
        v = k2.apply({"kind": "genesis", "actor": "alice", "board": "root",
                      "data": {"owner": "alice", "horizon": "standing-with-review",
                               "reason": "serves", "purpose": "p", "pace": "slow",
                               "suspension_mode": "holding", "units": {"cash": "usd"},
                               "grants": [{"holder": "alice", "actions": ["explicit_open"],
                                           "scope": "explicit_open",
                                           "granter": "alice"}]}})
        self.assertTrue(v[0], v)
        v = k2.apply({"kind": "grant", "actor": "alice", "board": "root",
                      "data": {"holder": "lead", "actions": ["grant", "post"],
                               "scope": {"kinds": ["cash"],
                                         "boundaries": ["plant"]}}})
        self.assertTrue(v[0], v)
        # attack: widen actions beyond covering grant
        v = k2.apply({"kind": "grant", "actor": "lead", "board": "root",
                      "cite": "w1",
                      "data": {"holder": "sub", "actions": ["declare"],
                               "scope": {"kinds": ["cash"],
                                         "boundaries": ["plant"]}}})
        self.assertFalse(v[0]); self.assertEqual(v[2], 702)
        # legal: boundary pinned, different boundary, same compared dims
        v = k2.apply({"kind": "grant", "actor": "lead", "board": "root",
                      "cite": "w2",
                      "data": {"holder": "sub", "actions": ["post"],
                               "scope": {"kinds": ["cash"],
                                         "boundaries": ["office"]}}})
        self.assertTrue(v[0], v)

if __name__ == "__main__":
    unittest.main()
