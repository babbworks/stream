import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stream_kernel.petri import Net, Transition, check_place_invariant, check_yield

# Cell: raw -> WIP (join raw+fixture), WIP -> good + scrap (split/yield)
JOIN = Transition("load", (("stores", "raw", 2), ("stores", "fixture", 1)),
                  (("wip", "part", 2),), duration=30)
SPLIT = Transition("finish", (("wip", "part", 2),),
                   (("out", "good", 1), ("out", "scrap", 1)))


def cell(marking, wip_cap=4):
    return Net({"stores": None, "wip": wip_cap, "out": None},
               (JOIN, SPLIT), marking)


class TestPetri(unittest.TestCase):
    def test_join_split_legal(self):
        n = cell({("stores", "raw"): 2, ("stores", "fixture"): 1})
        self.assertIsNone(n.fire(JOIN))
        self.assertEqual(n.qty("wip", "part"), 2)
        self.assertIsNone(n.fire(SPLIT))
        self.assertEqual((n.qty("out", "good"), n.qty("out", "scrap")), (1, 1))

    def test_join_missing_input_refused_no_mutation(self):
        n = cell({("stores", "raw"): 2})  # no fixture
        v = n.fire(JOIN)
        self.assertIsNotNone(v)
        self.assertEqual(n.qty("stores", "raw"), 2)

    def test_capacity_refused(self):
        n = cell({("stores", "raw"): 2, ("stores", "fixture"): 1,
                  ("wip", "part"): 3}, wip_cap=4)
        self.assertIsNotNone(n.fire(JOIN))  # 3+2 > 4
        self.assertEqual(n.qty("wip", "part"), 3)

    def test_deadlock_detected_and_reachable(self):
        n = cell({("wip", "part"): 1})  # finish needs 2, load needs stores
        self.assertTrue(n.deadlocked())
        dead, seen, complete = cell({("stores", "raw"): 2,
                                     ("stores", "fixture"): 1}).reachable_deadlocks()
        self.assertTrue(complete)
        self.assertEqual(len(dead), 1)  # terminal marking, nothing enabled

    def test_yield_balance(self):
        self.assertIsNone(check_yield(10, 8, 1, 1))
        self.assertIsNotNone(check_yield(10, 8, 1, 0))       # 1 vanished
        self.assertIsNone(check_yield(10, 8, 1, 0, declared_loss=1))

    def test_place_invariant(self):
        n = cell({("stores", "raw"): 2, ("wip", "part"): 2})
        w = {("stores", "raw"): 1, ("wip", "part"): 1,
             ("out", "good"): 1, ("out", "scrap"): 1}
        self.assertIsNone(check_place_invariant(n, w, 4))
        self.assertIsNotNone(check_place_invariant(n, w, 5))


if __name__ == "__main__":
    unittest.main()
