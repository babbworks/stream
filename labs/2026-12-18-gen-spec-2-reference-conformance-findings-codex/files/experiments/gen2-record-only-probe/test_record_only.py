"""Discriminating gen-spec-2 §1.6 clause-7 exit vectors.

These tests target the pinned reference-pack kernel; they do not certify it.
"""
import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KERNEL = ROOT / "design/gen-spec-2-reference-pack/kernel/kernel.py"
spec = importlib.util.spec_from_file_location("record_only_reference_kernel", KERNEL)
kmod = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = kmod
spec.loader.exec_module(kmod)


def expired_board():
    k = kmod.Kernel()
    opening = {"horizon": "bounded", "reason_relation": "serves",
               "purpose": "record-only probe", "pace": "slow",
               "suspension_mode": "consuming", "owner": "root", "horizon_deadline": 5,
               "owner_grant": {"actions": {kmod.OPEN},
                               "scope": kmod.Scope(kmod.OPEN, kmod.OPEN, "plant", 5, kmod.OPEN),
                               "placement": kmod.OPEN}}
    assert k.apply(kmod.Act("genesis", "root", "plant", data=opening)).accepted
    assert k.apply(kmod.Act("anchor", "root", "plant", data={"jump": 10})).accepted
    return k


def record(*, reported=True, phase=None):
    return kmod.Act("act", "root", "plant", verb="JOURNAL" if reported else "CREATE",
                    stratum=kmod.Stratum.REPORTED if reported else kmod.Stratum.ENACTED,
                    phase=phase or kmod.Phase.INSTANT, declared_o=0,
                    roles={"s": "root", "o": "test", "src": "source", "owner": "root",
                           "m": {"type": "text", "value": "observation"}})


class RecordOnlyExit(unittest.TestCase):
    def test_reported_instant_skips_expired_horizon(self):
        # §1.6 clause 7: record-only accepts before time at clause 9.
        k = expired_board()
        effect = k.effect_digest()
        before = len(k.history)
        v = k.apply(record())
        self.assertTrue(v.accepted, v)
        self.assertEqual(len(k.history), before + 1)
        self.assertEqual(k.effect_digest(), effect)

    def test_enacted_sample_skips_expired_horizon(self):
        # A sample never posts or consumes a grant, even after horizon expiry.
        k = expired_board()
        effect = k.effect_digest()
        v = k.apply(record(reported=False, phase=kmod.Phase.SAMPLE))
        self.assertTrue(v.accepted, v)
        self.assertEqual(k.effect_digest(), effect)

    def test_enacted_instant_still_refuses_expired_horizon(self):
        k = expired_board()
        v = k.apply(record(reported=False))
        self.assertFalse(v.accepted)
        self.assertEqual(v.code, 705)

    def test_reported_end_still_requires_begin_before_exit(self):
        k = expired_board()
        v = k.apply(record(phase=kmod.Phase.END))
        self.assertFalse(v.accepted)
        self.assertEqual(v.code, 603)

    def test_reported_record_still_requires_valid_source(self):
        k = expired_board()
        act = record()
        del act.roles["src"]
        v = k.apply(act)
        self.assertFalse(v.accepted)
        self.assertEqual(v.code, 704)


if __name__ == "__main__":
    unittest.main()
