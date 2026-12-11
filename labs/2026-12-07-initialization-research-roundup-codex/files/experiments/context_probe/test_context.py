import itertools
import unittest

from context import (
    Context,
    OperandRole,
    Outcome,
    Target,
    TypedEvidence,
    decode_full_coordinate,
    derive_context,
    encode_full_coordinate,
)


class ContextInferenceTests(unittest.TestCase):
    def test_four_explicit_contexts_are_distinct_and_recoverable(self):
        contexts = [Context(target, role) for target in Target for role in OperandRole]
        self.assertEqual([context.index for context in contexts], [0, 1, 2, 3])
        self.assertEqual(len({context.index for context in contexts}), 4)

    def test_four_typed_witnesses_match_explicit_coordinates(self):
        cases = (
            (Target.FRAME, OperandRole.SIGN),
            (Target.FRAME, OperandRole.SUBSTANCE),
            (Target.WORLD, OperandRole.SIGN),
            (Target.WORLD, OperandRole.SUBSTANCE),
        )
        for target, role in cases:
            with self.subTest(target=target, role=role):
                explicit = derive_context((), Context(target, role))
                inferred = derive_context(
                    (TypedEvidence("value", "types@1", target=target, role=role),),
                    active_type_map_version="types@1",
                )
                self.assertEqual(explicit.outcome, Outcome.DERIVED)
                self.assertEqual(inferred, explicit)

    def test_raw_payload_is_not_a_context_input(self):
        # The public function accepts typed evidence only: equal raw values
        # cannot force either target or operand role.
        result = derive_context(())
        self.assertEqual(result.outcome, Outcome.AMBIGUOUS)
        self.assertIn("no target evidence", result.reason)
        self.assertIn("no operand role evidence", result.reason)

    def test_missing_one_axis_remains_ambiguous(self):
        result = derive_context(
            (TypedEvidence("only-target", "types@1", target=Target.WORLD),),
            active_type_map_version="types@1",
        )
        self.assertEqual(result.outcome, Outcome.AMBIGUOUS)
        self.assertIn("no operand role evidence", result.reason)

    def test_disagreeing_typed_evidence_is_ambiguous(self):
        result = derive_context(
            (
                TypedEvidence("record-reference", "types@1", target=Target.FRAME),
                TypedEvidence("work-reference", "types@1", target=Target.WORLD),
                TypedEvidence("value", "types@1", role=OperandRole.SIGN),
            ),
            active_type_map_version="types@1",
        )
        self.assertEqual(result.outcome, Outcome.AMBIGUOUS)
        self.assertIn("typed evidence disagrees on target", result.reason)

    def test_explicit_coordinate_contradicting_type_is_invalid(self):
        result = derive_context(
            (TypedEvidence("kind-map", "types@1", target=Target.FRAME, role=OperandRole.SIGN),),
            explicit=Context(Target.WORLD, OperandRole.SIGN),
            active_type_map_version="types@1",
        )
        self.assertEqual(result.outcome, Outcome.INVALID)
        self.assertIn("explicit target conflicts", result.reason)

    def test_missing_or_stale_type_map_cannot_silently_infer(self):
        item = TypedEvidence("kind-map", "types@0", Target.WORLD, OperandRole.SIGN)
        missing = derive_context((item,))
        stale = derive_context((item,), active_type_map_version="types@1")
        self.assertEqual(missing.outcome, Outcome.AMBIGUOUS)
        self.assertIn("active type-map version unavailable", missing.reason)
        self.assertEqual(stale.outcome, Outcome.INVALID)
        self.assertIn("not from the active type map", stale.reason)

    def test_malformed_metadata_is_invalid_not_a_crash(self):
        malformed = TypedEvidence("kind-map", "types@1", target="world")
        result = derive_context((malformed,), active_type_map_version="types@1")
        self.assertEqual(result.outcome, Outcome.INVALID)
        self.assertEqual(result.reason, "malformed typed evidence")

    def test_full_candidate_map_is_a_bijection_over_128_cells(self):
        coordinates = []
        for target, role, mode, self_other, relation, direction in itertools.product(
            Target, OperandRole, range(2), range(2), range(4), range(2)
        ):
            code = encode_full_coordinate(
                Context(target, role), mode, self_other, relation, direction
            )
            coordinates.append(code)
            self.assertEqual(
                decode_full_coordinate(code),
                (int(target), int(role), mode, self_other, relation, direction),
            )
        self.assertEqual(sorted(coordinates), list(range(128)))


if __name__ == "__main__":
    unittest.main()
