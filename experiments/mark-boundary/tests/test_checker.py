import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from checker import MAX_OCCURRENCES, Rejected, State, run, step


def oracle_ancestors(state):
    """Independent traversal from roots, carrying ancestor sets downward."""
    result = set()
    stack = [(root, ()) for root in reversed(state.roots)]
    visited = set()
    while stack:
        item, ancestors = stack.pop()
        if item in visited:
            raise AssertionError("occurrence visited twice")
        visited.add(item)
        result.update((item, ancestor) for ancestor in ancestors)
        for child in state.nodes[item - 1].children:
            stack.append((child, ancestors + (item,)))
    if visited != set(range(1, len(state.nodes) + 1)):
        raise AssertionError("orphan occurrence")
    return result


class ConstructionTests(unittest.TestCase):
    def test_empty_start_has_no_containers(self):
        self.assertEqual(State().snapshot()["occurrences"], [])
        self.assertEqual(State().snapshot()["roots"], [])

    def test_equal_shape_is_not_occurrence_identity(self):
        state = step(step(State(), {"op": "mark"}), {"op": "mark"})
        self.assertEqual(state.shape(1), state.shape(2))
        self.assertEqual(state.roots, (1, 2))

    def test_fixture_and_replay(self):
        document = json.loads((ROOT / "examples/construction.json").read_text())
        first = run(document)
        self.assertTrue(first["accepted"])
        self.assertEqual(first, run(document))
        self.assertEqual(first["trace"][-1]["after"]["spelling"], "(((*)*)(*()))")

    def test_prebirth_membership_is_undefined(self):
        before = step(State(), {"op": "mark"})
        after = step(before, {"op": "enclose", "children": [1]})
        self.assertEqual(before.inside(1, 2)["value"], "undefined")
        self.assertIs(after.inside(1, 2)["value"], True)
        self.assertIs(after.inside(2, 2)["value"], False)

    def test_containment_witness_and_preserved_identity(self):
        a = step(State(), {"op": "mark"})
        b = step(a, {"op": "enclose", "children": [1]})
        c = step(b, {"op": "enclose", "children": [2]})
        self.assertEqual(c.inside(1, 3), {"value": True, "path": [1, 2, 3]})
        self.assertIs(c.nodes[0], a.nodes[0])
        self.assertEqual(a.roots, (1,))

    def test_nonboundary_query_is_undefined(self):
        state = step(State(), {"op": "mark"})
        self.assertEqual(state.inside(1, 1)["reason"], "target_is_not_a_boundary")

    def test_injected_meaning_rejected_without_state_change(self):
        doc = json.loads((ROOT / "examples/reject-supplied-meaning.json").read_text())
        report = run(doc)
        self.assertFalse(report["accepted"])
        last = report["trace"][-1]
        self.assertEqual(last["reason"], "unsupported_constructor")
        self.assertEqual(last["before"], last["after"])

    def test_invalid_constructions(self):
        state = State()
        for _ in range(3):
            state = step(state, {"op": "mark"})
        cases = [
            ({"op": "enclose", "children": [4]}, "unknown_or_forward_reference"),
            ({"op": "enclose", "children": [1, 1]}, "duplicate_child"),
            ({"op": "enclose", "children": [1, 3]}, "children_must_be_contiguous_and_ordered"),
            ({"op": "enclose", "children": [2, 1]}, "children_must_be_contiguous_and_ordered"),
            ({"op": "enclose", "children": [True]}, "children_must_be_integer_references"),
            ({"op": "mark", "id": 500}, "unexpected_or_missing_fields"),
            ({"op": "enclose"}, "unexpected_or_missing_fields"),
        ]
        snapshot = state.snapshot()
        for expression, reason in cases:
            with self.subTest(expression=expression):
                with self.assertRaisesRegex(Rejected, reason):
                    step(state, expression)
                self.assertEqual(state.snapshot(), snapshot)

    def test_shared_child_and_self_cycle_cannot_be_constructed(self):
        state = step(step(State(), {"op": "mark"}), {"op": "enclose", "children": [1]})
        with self.assertRaisesRegex(Rejected, "child_is_not_a_root"):
            step(state, {"op": "enclose", "children": [1]})
        with self.assertRaisesRegex(Rejected, "unknown_or_forward_reference"):
            step(state, {"op": "enclose", "children": [3]})

    def test_occurrence_limit(self):
        state = State()
        for _ in range(MAX_OCCURRENCES):
            state = step(state, {"op": "enclose", "children": []})
        with self.assertRaisesRegex(Rejected, "occurrence_limit"):
            step(state, {"op": "mark"})

    def test_document_cannot_supply_rules_or_facts(self):
        with self.assertRaisesRegex(Rejected, "document_requires_only_steps"):
            run({"steps": [], "facts": [["in", 1, 2]]})

    def test_all_constructions_through_four_steps(self):
        frontier = [State()]
        checked = 0
        for _ in range(4):
            following = []
            for before in frontier:
                choices = [{"op": "mark"}, {"op": "enclose", "children": []}]
                for i in range(len(before.roots)):
                    for j in range(i + 1, len(before.roots) + 1):
                        choices.append({"op": "enclose", "children": list(before.roots[i:j])})
                for expression in choices:
                    after = step(before, expression)
                    expected = oracle_ancestors(after)
                    actual = {(x["item"], x["boundary"])
                              for x in after.snapshot()["strict_containment"]}
                    self.assertEqual(actual, expected)
                    for child, parent in after.parents().items():
                        self.assertLess(child, parent)
                    for x, y in actual:
                        self.assertNotEqual(x, y)
                        for y2, z in actual:
                            if y == y2:
                                self.assertIn((x, z), actual)
                    following.append(after)
                    checked += 1
            frontier = following
        print(f"Exhaustive constructor prefixes checked: {checked}")


if __name__ == "__main__":
    unittest.main()
