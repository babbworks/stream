"""Tests for the canonical end-state serialisation. Standard library only.
Run: python3 -I experiments/laws-first-generator/test_end_state.py   (about 10 seconds)
"""
import copy
import csv
import importlib.util
import io
import os
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import end_state as es  # noqa: E402

spec = importlib.util.spec_from_file_location("export_native", ROOT / "kernel/v0.1c/bridge/export_native.py")
export_native = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export_native)

_K = None


def kernels():
    global _K
    if _K is None:
        _K = list(es.vector_kernels())
    return _K


def richest():
    """A kernel with a non-empty value in every component the vectors reach."""
    best = max(kernels(), key=lambda t: sum(bool(x) for x in (t[2].grants, t[2].books["auth"], t[2].members["auth"],
                                                               t[2].reg["auth"], t[2].reserved, t[2].used)))
    return best[2]


class Canon(unittest.TestCase):
    def test_52_vectors(self):
        self.assertEqual(len(kernels()), 52)

    def test_canonical_form_loses_nothing_the_fixture_holds(self):
        for vid, data, k in kernels():
            legacy = export_native.state(k)
            proj = es.legacy_projection(es.canonical_state(k))
            for key, want in proj.items():
                self.assertEqual(legacy[key], want, (vid, key))

    def test_stable_across_hash_seeds(self):
        outs = []
        for seed in ("0", "1", "4242"):
            env = dict(os.environ, PYTHONHASHSEED=seed)
            r = subprocess.run([sys.executable, "-I", str(HERE / "end_state.py"), "--digests"], capture_output=True,
                               text=True, env=env, check=True)
            outs.append(r.stdout)
        self.assertEqual(outs[0], outs[1])
        self.assertEqual(outs[0], outs[2])

    def test_golden_digests_match_the_saved_file(self):
        saved = list(csv.DictReader((HERE / "end-state-digests.csv").open()))
        fresh = {vid: (es.state_digest(k), es.verdict_digest(k), es.conformance_digest(k)) for vid, _, k in kernels()}
        self.assertEqual(len(saved), 52)
        for row in saved:
            self.assertEqual((row["state_digest"], row["verdict_digest"], row["conformance_digest"]), fresh[row["vector"]])

    def test_digest_is_a_function_of_the_canonical_object(self):
        by_digest = {}
        for vid, _, k in kernels():
            obj = es.cj(es.canonical_state(k))
            by_digest.setdefault(es.state_digest(k), set()).add(obj)
        self.assertTrue(all(len(objs) == 1 for objs in by_digest.values()))
        # measured on 2026-12-12: 39 distinct end states among the 52 vectors (vectors that mostly refuse end alike)
        self.assertEqual(len(by_digest), 39)

    def test_zero_balances_and_zero_reserves_do_not_change_the_digest(self):
        k = copy.deepcopy(richest())
        before = es.state_digest(k)
        k.books["auth"][(9998, 9999)] = 0
        k.reserved[(9998, 9999)] = 0
        self.assertEqual(es.state_digest(k), before)

    def test_insertion_order_does_not_change_the_digest(self):
        k = copy.deepcopy(richest())
        before = es.state_digest(k)
        for p in ("auth", "obs"):
            k.books[p] = dict(reversed(list(k.books[p].items())))
            k.members[p] = dict(reversed(list(k.members[p].items())))
            k.reg[p] = dict(reversed(list(k.reg[p].items())))
        k.sym = dict(reversed(list(k.sym.items())))
        k.items = dict(reversed(list(k.items.items())))
        self.assertEqual(es.state_digest(k), before)

    def test_every_component_is_covered(self):
        base = richest()
        d0 = es.state_digest(base)

        def changed(fn):
            k = copy.deepcopy(base)
            fn(k)
            return es.state_digest(k) != d0

        some_grant = lambda k: k.grants[0] if k.grants else None
        mutations = {
            "roots": lambda k: setattr(k, "roots", k.roots + (9999,)),
            "log": lambda k: setattr(k, "log", 9999),
            "clock": lambda k: setattr(k, "time", (k.time or 0) + 1),
            "policy": lambda k: k.policy.update({"zz.test": "x"}),
            "identity owner": lambda k: setattr(k.sym[next(iter(k.sym))], "owner", 9999),
            "unit places": lambda k: k.steps.update({9999: 2}),
            "issuers": lambda k: k.issuers.add(9999),
            "books auth": lambda k: k.books["auth"].update({(9998, 9999): 5}),
            "books obs": lambda k: k.books["obs"].update({(9998, 9999): 5}),
            "reserved": lambda k: k.reserved.update({(9998, 9999): 5}),
            "members": lambda k: k.members["auth"].setdefault(9998, {}).update({9999: 1}),
            "registry value": lambda k: k.reg["auth"].update({(9998, 9999): {"str": "v"}}),
            "registry withdrawn": lambda k: k.reg["auth"].update({(9998, 9999): None}),
            "item phase": lambda k: setattr(next(iter(k.items.values())), "phase", "zz"),
            "item state": lambda k: setattr(next(iter(k.items.values())), "state", "zz"),
            "evidence used": lambda k: k.used.add(("records", 9999, 9999)),
            "packs": lambda k: k.packs.append({"hash": b"\x01"}),
            "peers": lambda k: k.peers.append({"hash": b"\x02"}),
        }
        if base.grants:
            mutations["grant uses"] = lambda k: k.grants[0].update({"uses": (k.grants[0]["uses"] or 0) + 1})
            mutations["grant live"] = lambda k: k.grants[0].update({"live": not k.grants[0]["live"]})
            mutations["grant valid"] = lambda k: k.grants[0].update({"valid": {"from": 1, "until": 2}})
            mutations["grant limit"] = lambda k: k.grants[0].update({"limit": ("zz", 7)})
        for name, fn in mutations.items():
            with self.subTest(name):
                self.assertTrue(changed(fn), name)

    def test_withdrawn_is_distinct_from_never_set(self):
        k1 = copy.deepcopy(richest())
        k2 = copy.deepcopy(richest())
        k1.reg["auth"][(9998, 9999)] = None
        self.assertNotEqual(es.state_digest(k1), es.state_digest(k2))

    def test_verdict_digest_is_separate_from_state_digest(self):
        k = copy.deepcopy(richest())
        s, v = es.state_digest(k), es.verdict_digest(k)
        pos = next(iter(k.verdicts))
        k.verdicts[pos].warnings = list(k.verdicts[pos].warnings) + ["x"]
        self.assertEqual(es.state_digest(k), s)
        self.assertNotEqual(es.verdict_digest(k), v)


if __name__ == "__main__":
    unittest.main()
