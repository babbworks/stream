"""KIND-02 owner-decision vectors (2026-12-19).

Grant scope.kind must name a declared kind (712 otherwise);
kernel built-ins grant/admit/category-pair/close/clock are
auto-declared in the genesis opening table; service kinds are
opt-in only. Stream not deployed: declared break, no migration.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import Act, BUILTIN_KINDS, OPEN, Scope  # noqa: E402
from stream_kernel.category_kernel import CategoryKernel  # noqa: E402
import second_kernel  # noqa: E402


def genesis(units=None, owner_scope_kind=OPEN):
    k = CategoryKernel()
    d = {"horizon": "standing-review", "reason_relation": "serves",
         "purpose": "p", "pace": "slow", "suspension_mode": "holding",
         "owner": "root", "horizon_deadline": OPEN,
         "units": units or {},
         "owner_grant": {"actions": {OPEN}, "placement": OPEN,
                         "scope": Scope(OPEN, owner_scope_kind, "plant",
                                        OPEN, OPEN)}}
    return k, k.apply(Act("genesis", "root", "plant", data=d))


class KindDecisions(unittest.TestCase):
    def test_builtins_auto_declared_plain_board(self):
        k, v = genesis()
        self.assertTrue(v.accepted, v)
        for kind in ("grant", "admit", "category-pair", "close", "clock"):
            self.assertIn(kind, k.boards["plant"].units)
        self.assertEqual(set(BUILTIN_KINDS),
                         {"grant", "admit", "category-pair", "close",
                          "clock"})
        # Service kinds are not populated by default.
        for kind in ("capture", "dispatch", "publication"):
            self.assertNotIn(kind, k.boards["plant"].units)

    def test_redefine_builtin_refuses(self):
        k, v = genesis()
        assert v.accepted, v
        v = k.apply(Act("define_kind", "root", "plant",
                        data={"name": "grant", "unit": "eur",
                              "axes": None}))
        self.assertEqual(v.code, 712, v)

    def test_grant_scope_ghost_refuses_declared_accepts(self):
        k, v = genesis({"cash": "usd"})
        assert v.accepted, v
        ghost = Act("grant", "root", "plant",
                    data={"holder": "lead", "actions": {"post"},
                          "placement": OPEN,
                          "scope": Scope(OPEN, "ghost", "plant",
                                         OPEN, OPEN)},
                    roles={"for": "lead"})
        self.assertEqual(k.apply(ghost).code, 712)
        ok = Act("grant", "root", "plant",
                 data={"holder": "lead", "actions": {"post"},
                       "placement": OPEN,
                       "scope": Scope(OPEN, "cash", "plant",
                                      OPEN, OPEN)},
                 roles={"for": "lead"})
        self.assertTrue(k.apply(ok).accepted)

    def test_opening_grant_scope_ghost_refuses(self):
        _k, v = genesis(owner_scope_kind="ghost")
        self.assertEqual(v.code, 712, v)
        _k, v = genesis({"cash": "usd"}, owner_scope_kind="cash")
        self.assertTrue(v.accepted, v)
        # Built-in scope kind is declared by auto-declaration.
        _k, v = genesis(owner_scope_kind="grant")
        self.assertTrue(v.accepted, v)

    def test_second_kernel_scope_and_builtins(self):
        k = second_kernel.K()
        ok, *_ = k.apply({"kind": "genesis", "actor": "alice",
                          "board": "root",
                          "data": {"owner": "alice", "units": {}, "horizon": "standing-with-review", "reason": "serves", "purpose": "p", "pace": "slow", "suspension_mode": "holding",
                                   "grants": [{"holder": "alice",
                                               "actions": ["explicit_open"],
                                               "scope": "explicit_open"}]}})
        self.assertTrue(ok)
        for kind in ("grant", "admit", "category-pair", "close",
                     "clock"):
            self.assertIn(("root", kind), k.declared_kinds)
        v = k.apply({"kind": "grant", "actor": "alice",
                     "board": "root",
                     "data": {"holder": "bob", "actions": ["post"],
                              "scope": {"kinds": ["ghost"],
                                        "uses": 5}}})
        self.assertEqual(v[2], 712, v)


if __name__ == "__main__":
    unittest.main()
