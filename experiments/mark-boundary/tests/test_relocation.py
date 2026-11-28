import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from checker import MAX_OCCURRENCES, MAX_STEPS, Rejected, State, membership_effects, run, step
from test_checker import oracle_ancestors

PROFILE = "mark-boundary-v1"


def move(state, item, source, target, index=0):
    return step(state, {"op": "relocate", "item": item, "source": source,
                        "target": target, "index": index}, PROFILE)


def initial_pair():
    return step(step(State(), {"op": "mark"}), {"op": "enclose", "children": []})


class RelocationTests(unittest.TestCase):
    def test_entry_exit_restores_exact_state_not_history(self):
        document = json.loads((ROOT / "examples/entry-exit.json").read_text())
        report = run(document)
        self.assertTrue(report["accepted"])
        trace = report["trace"]
        self.assertEqual([row["after"]["spelling"] for row in trace], ["*", "*()", "(*)", "*()"])
        self.assertEqual(trace[1]["after"], trace[3]["after"])
        self.assertEqual(len(trace), 4)
        for row, sign in [(trace[2], 1), (trace[3], -1)]:
            self.assertIsNone(row["new_reference"])
            self.assertEqual(row["membership_effects"]["changes"], [
                {"item": 1, "boundary": 2, "before": sign == -1,
                 "after": sign == 1, "delta": sign}])
        self.assertEqual(report, run(document))

    def test_new_boundary_is_not_scored_as_entry(self):
        before = step(State(), {"op": "mark"})
        after = step(before, {"op": "enclose", "children": [1]})
        effects = membership_effects(before, after)
        self.assertEqual(effects["changes"], [])
        self.assertIn({"item": 1, "boundary": 2, "before": "undefined", "after": True,
                       "delta": None}, effects["newly_defined"])

    def test_v0_cannot_silently_gain_relocation(self):
        request = {"op": "relocate", "item": 1, "source": None, "target": 2, "index": 0}
        with self.assertRaisesRegex(Rejected, "unsupported_constructor"):
            step(initial_pair(), request)
        with self.assertRaisesRegex(Rejected, "unsupported_profile"):
            run({"profile": "invented", "steps": []})

    def test_unrelated_structure_and_old_snapshots_preserved(self):
        before = step(initial_pair(), {"op": "mark"})
        snapshot = before.snapshot()
        after = move(before, 1, None, 2)
        self.assertIs(after.nodes[0], before.nodes[0])
        self.assertIs(after.nodes[2], before.nodes[2])
        self.assertEqual(before.snapshot(), snapshot)
        self.assertEqual(after.roots, (2, 3))
        self.assertEqual(after.nodes[1].kind, before.nodes[1].kind)

    def test_subtree_move_changes_descendant_membership(self):
        state = step(State(), {"op": "mark"})
        state = step(state, {"op": "enclose", "children": [1]})
        state = step(state, {"op": "enclose", "children": []})
        after = move(state, 2, None, 3)
        effects = membership_effects(state, after)
        self.assertEqual({(x["item"], x["boundary"], x["delta"]) for x in effects["changes"]},
                         {(1, 3, 1), (2, 3, 1)})
        self.assertEqual(after.inside(1, 2)["value"], True)

    def test_inside_outer_boundary_stays_unchanged(self):
        state = initial_pair()
        state = step(state, {"op": "enclose", "children": [1, 2]})
        after = move(state, 1, 3, 2)
        self.assertIs(state.inside(1, 3)["value"], True)
        self.assertIs(after.inside(1, 3)["value"], True)
        self.assertEqual([(x["item"], x["boundary"], x["delta"])
                          for x in membership_effects(state, after)["changes"]], [(1, 2, 1)])

    def test_expected_rejection_fixtures(self):
        for filename, reason in [("reject-cycle.json", "cycle"),
                                 ("reject-stale-source.json", "source_mismatch")]:
            with self.subTest(filename=filename):
                report = run(json.loads((ROOT / "examples" / filename).read_text()))
                last = report["trace"][-1]
                self.assertFalse(report["accepted"])
                self.assertEqual(last["reason"], reason)
                self.assertEqual(last["before"], last["after"])
                self.assertEqual(last["membership_effects"]["changes"], [])

    def test_invalid_operands_and_atomic_rejection(self):
        state = initial_pair()
        base = {"op": "relocate", "item": 1, "source": None, "target": 2, "index": 0}
        cases = [
            ({"item": True}, "invalid_item_reference"),
            ({"item": 999}, "invalid_item_reference"),
            ({"source": True}, "invalid_source_reference"),
            ({"source": 1}, "source_is_not_a_boundary"),
            ({"source": 2}, "source_mismatch"),
            ({"target": True}, "invalid_target_reference"),
            ({"target": 999}, "invalid_target_reference"),
            ({"target": 1}, "target_is_not_a_boundary"),
            ({"target": None}, "same_container_relocation_not_supported"),
            ({"index": -1}, "invalid_insertion_index"),
            ({"index": 1}, "invalid_insertion_index"),
            ({"index": True}, "invalid_insertion_index"),
            ({"delta": 1}, "unexpected_or_missing_fields"),
        ]
        old = state.snapshot()
        for changes, reason in cases:
            with self.subTest(changes=changes):
                with self.assertRaisesRegex(Rejected, reason):
                    step(state, {**base, **changes}, PROFILE)
                self.assertEqual(state.snapshot(), old)
        with self.assertRaisesRegex(Rejected, "cycle"):
            move(state, 2, None, 2)

    def test_event_order_does_not_allocate_phantom_referents(self):
        before = initial_pair()
        after = move(before, 1, None, 2)
        self.assertEqual(len(after.nodes), 2)
        extended = step(after, {"op": "mark"}, PROFILE)
        self.assertEqual(len(extended.nodes), 3)
        self.assertEqual(extended.roots, (2, 3))

    def test_limits_distinguish_occurrences_and_events(self):
        state = step(State(), {"op": "enclose", "children": []})
        for _ in range(MAX_OCCURRENCES - 1):
            state = step(state, {"op": "mark"})
        self.assertEqual(len(move(state, MAX_OCCURRENCES, None, 1).nodes), MAX_OCCURRENCES)
        steps = [{"op": "mark"}, {"op": "enclose", "children": []}]
        for n in range(70):
            steps.append({"op": "relocate", "item": 1, "source": None if n % 2 == 0 else 2,
                          "target": 2 if n % 2 == 0 else None, "index": 0})
        self.assertTrue(run({"profile": PROFILE, "steps": steps})["accepted"])
        with self.assertRaisesRegex(Rejected, "trace_limit"):
            run({"steps": [{"op": "mark"}] * (MAX_STEPS + 1)})

    def test_all_one_step_relocations_over_four_step_constructions(self):
        frontier, states = [State()], []
        for _ in range(4):
            following = []
            for before in frontier:
                choices = [{"op": "mark"}, {"op": "enclose", "children": []}]
                for i in range(len(before.roots)):
                    for j in range(i + 1, len(before.roots) + 1):
                        choices.append({"op": "enclose", "children": list(before.roots[i:j])})
                following.extend(step(before, choice) for choice in choices)
            states.extend(following)
            frontier = following
        accepted = refused = 0
        for before in states:
            before_pairs = oracle_ancestors(before)
            parents = before.parents()
            boundaries = [i for i, n in enumerate(before.nodes, 1) if n.kind == "boundary"]
            for item in range(1, len(before.nodes) + 1):
                source = parents.get(item)
                siblings = before.roots if source is None else before.nodes[source - 1].children
                for target in [None, *boundaries]:
                    destination = before.roots if target is None else before.nodes[target - 1].children
                    for index in range(len(destination) + 1):
                        invalid = source == target or item == target or (target, item) in before_pairs
                        if invalid:
                            with self.assertRaises(Rejected):
                                move(before, item, source, target, index)
                            refused += 1
                            continue
                        after = move(before, item, source, target, index)
                        after_pairs = oracle_ancestors(after)
                        self.assertEqual(len(after.nodes), len(before.nodes))
                        self.assertEqual([n.kind for n in after.nodes], [n.kind for n in before.nodes])
                        actual = {(x["item"], x["boundary"])
                                  for x in after.snapshot()["strict_containment"]}
                        self.assertEqual(actual, after_pairs)
                        expected_delta = {(x, b, 1) for x, b in after_pairs - before_pairs}
                        expected_delta |= {(x, b, -1) for x, b in before_pairs - after_pairs}
                        effects = membership_effects(before, after)
                        self.assertEqual({(x["item"], x["boundary"], x["delta"])
                                          for x in effects["changes"]}, expected_delta)
                        self.assertEqual(effects["newly_defined"], [])
                        restored = move(after, item, target, source, siblings.index(item))
                        self.assertEqual(restored, before)
                        accepted += 1
        print(f"Exhaustive relocations over {len(states)} constructor prefixes: "
              f"{accepted} accepted/inverted, {refused} rejected")


if __name__ == "__main__":
    unittest.main()
