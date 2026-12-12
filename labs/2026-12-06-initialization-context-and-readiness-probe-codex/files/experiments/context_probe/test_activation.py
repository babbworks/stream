import unittest

from activation import TypeMapActivation, active_type_map
from context import Outcome, OperandRole, Target, TypedEvidence, derive_context


class TypeMapActivationTests(unittest.TestCase):
    def test_activation_applies_only_after_its_address(self):
        activations = (TypeMapActivation(3, "types@1"),)
        before = active_type_map("types@0", activations, 3)
        after = active_type_map("types@0", activations, 4)
        self.assertEqual((before.outcome, before.version), (Outcome.DERIVED, "types@0"))
        self.assertEqual((after.outcome, after.version), (Outcome.DERIVED, "types@1"))

    def test_later_activation_does_not_reinterpret_earlier_prefix(self):
        activations = (TypeMapActivation(3, "types@1"), TypeMapActivation(7, "types@2"))
        self.assertEqual(active_type_map("types@0", activations, 6).version, "types@1")
        self.assertEqual(active_type_map("types@0", activations, 8).version, "types@2")

    def test_context_inference_uses_the_map_active_at_each_prefix(self):
        activations = (TypeMapActivation(3, "types@1"),)
        before_version = active_type_map("types@0", activations, 3).version
        after_version = active_type_map("types@0", activations, 4).version
        before = derive_context(
            (TypedEvidence("kind", "types@0", Target.FRAME, OperandRole.SIGN),),
            active_type_map_version=before_version,
        )
        after = derive_context(
            (TypedEvidence("kind", "types@1", Target.FRAME, OperandRole.SUBSTANCE),),
            active_type_map_version=after_version,
        )
        reinterpret_old = derive_context(
            (TypedEvidence("kind", "types@0", Target.FRAME, OperandRole.SIGN),),
            active_type_map_version=after_version,
        )
        self.assertEqual(before.outcome, Outcome.DERIVED)
        self.assertEqual(before.context.role, OperandRole.SIGN)
        self.assertEqual(after.outcome, Outcome.DERIVED)
        self.assertEqual(after.context.role, OperandRole.SUBSTANCE)
        self.assertEqual(reinterpret_old.outcome, Outcome.INVALID)

    def test_missing_bootstrap_knowledge_is_ambiguous_before_first_activation(self):
        result = active_type_map(None, (TypeMapActivation(3, "types@1"),), 3)
        self.assertEqual(result.outcome, Outcome.AMBIGUOUS)
        self.assertIn("no type map active", result.reason)

    def test_duplicate_activation_addresses_are_invalid(self):
        result = active_type_map(
            "types@0",
            (TypeMapActivation(3, "types@1"), TypeMapActivation(3, "types@2")),
            5,
        )
        self.assertEqual(result.outcome, Outcome.INVALID)
        self.assertIn("multiple type-map activations", result.reason)

    def test_invalid_addresses_are_invalid(self):
        self.assertEqual(active_type_map("types@0", (), 0).outcome, Outcome.INVALID)


if __name__ == "__main__":
    unittest.main()
