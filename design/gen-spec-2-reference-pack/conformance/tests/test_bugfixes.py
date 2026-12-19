"""Waiver-solve bug fixes: attack refused + legal accepted per fix."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import Kernel, Act, Scope, OPEN, act_digest

def opening(board="plant", **over):
    d = {"horizon": "standing-with-review", "reason_relation": "serves",
         "purpose": "p", "pace": "per-shift", "suspension_mode": "holding",
         "owner": "root", "horizon_deadline": OPEN, "units": {"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed:item":"item","parcel":"unit"}, 
         "owner_grant": {"actions": {OPEN},
                         "scope": Scope(OPEN, OPEN, board, OPEN, OPEN),
                         "placement": OPEN}}
    d.update(over); return d

def genesis(**over):
    k = Kernel(); v = k.apply(Act("genesis", "root", "plant", data=opening(**over)))
    assert v.accepted, v; return k

class Fixes(unittest.TestCase):
    def test_reason_vocab(self):
        k = Kernel()
        v = k.apply(Act("genesis", "root", "plant",
                        data=opening(reason_relation="zzz-not-a-relation")))
        self.assertEqual(v.code, 706)                      # attack
        k2 = genesis(reason_relation="contests")           # legal
        self.assertEqual(k2.boards["plant"].reason_relation, "contests")
        k3 = Kernel()                                      # opposes not vocab
        self.assertEqual(k3.apply(Act("genesis", "root", "plant",
            data=opening(reason_relation="opposes"))).code, 706)

    def test_horizon_canonical(self):
        k = genesis(horizon="standing-review")             # alias accepted
        self.assertEqual(k.boards["plant"].horizon, "standing-with-review")
        k2 = genesis(horizon="standing-with-review")       # spec spelling
        self.assertEqual(k2.boards["plant"].horizon, "standing-with-review")

    def test_resuspend_refuses(self):
        k = genesis()
        self.assertTrue(k.apply(Act("suspend", "root", "plant",
                                    data={"n": 1})).accepted)
        # identical repeat is duplicate (clause 2, B2); a distinct
        # re-suspend act refuses lifecycle 706
        self.assertEqual(k.apply(Act("suspend", "root", "plant",
                                     data={"n": 1})).code, 611)
        self.assertEqual(k.apply(Act("suspend", "root", "plant",
                                     data={"n": 2})).code, 706)
        self.assertTrue(k.apply(Act("resume", "root", "plant")).accepted)
        self.assertTrue(k.apply(Act("suspend", "root", "plant",
                                    data={"n": 3})).accepted)

    def test_initiate_expired_parent(self):
        k = genesis(horizon="bounded", horizon_deadline=1)
        k.apply(Act("anchor", "root", "plant", data={"jump": 5}))
        v = k.apply(Act("initiate", "root", "child",
                        data={**opening("child"), "parent": "plant"}))
        self.assertEqual(v.code, 705)                      # attack
        k2 = genesis(horizon="bounded", horizon_deadline=10)
        v2 = k2.apply(Act("initiate", "root", "child",
                          data={**opening("child"), "parent": "plant"}))
        self.assertTrue(v2.accepted, v2)                   # legal

    def test_close_offer_closed_and_cleared(self):
        k = genesis()
        self.assertTrue(k.apply(Act("close_offer", "root", "plant")).accepted)
        self.assertEqual(k.apply(Act("close_offer", "root", "plant",
                                     data={"n": 2})).code, 706)
        self.assertTrue(k.apply(Act("close_force", "root", "plant",
                                    reason="done")).accepted)
        self.assertNotEqual(k.boards["plant"].offers["offer-1"]["state"], "live")
        self.assertEqual(k.apply(Act("close_offer", "root", "plant",
                                     data={"n": 3})).code, 706)

    def test_settlement_single_use_and_amount(self):
        k = genesis(units={"cash": "usd"})
        k.apply(Act("post", "root", "plant", data={
            "from_boundary": "outside:bank", "to_boundary": "plant",
            "kind": "cash", "quantity": 100, "unit": "usd"}))
        hold = Act("act", "root", "plant", verb=22,
                   roles={"s": "plant", "o": "plant", "k": "cash",
                          "m": {"type": "quantity", "value": 10}})
        self.assertTrue(k.apply(hold).accepted)
        dg = act_digest(k.history[-1])
        def settle(q, reason=None):
            return k.apply(Act("post", "root", "plant", cites=(dg,),
                reason=reason, data={"from_boundary": "plant",
                    "to_boundary": "plant", "kind": "cash", "quantity": q,
                    "unit": "usd", "settles": dg}))
        self.assertEqual(settle(8).code, 601)              # amount, no reason
        self.assertTrue(settle(10).accepted)               # legal
        self.assertEqual(settle(10).code, 611)             # identical: duplicate
        self.assertEqual(settle(10, reason="again").code, 602)  # distinct: single-use

if __name__ == "__main__":
    unittest.main()
