import unittest

from replay import (
    CHECKER,
    Activate,
    Affirm,
    BindingRuleDefinition,
    Check,
    ContextTypeBinding,
    FactAtPrefix,
    Propose,
    replay,
)
from context import Context, OperandRole, Outcome, Target
from role_binding import BindingStatus


STEWARD = "principal:bootstrap-steward"
RULE = BindingRuleDefinition(
    definition_id="bind-attached-is-subject-v1",
    relation="is",
    fact_kind="attached",
    attachment_markers=("key", "set"),
    inherited_role="subject",
    source="entry.target",
)
CONTEXT_RULE = BindingRuleDefinition(
    definition_id="context-bundle-v1",
    relation="is",
    fact_kind="attached",
    attachment_markers=("key", "set"),
    inherited_role="subject",
    source="entry.target",
    type_map_version="types@1",
    type_bindings=(
        ContextTypeBinding("kind:artifact", Target.WORLD, OperandRole.SUBSTANCE),
    ),
)
BOOTSTRAP_TYPES = (
    ContextTypeBinding("kind:artifact", Target.FRAME, OperandRole.SIGN),
)


def proposal_lifecycle():
    digest = RULE.digest()
    return (
        Propose(1, RULE),
        Check(2, RULE.definition_id, digest, CHECKER),
        Affirm(3, RULE.definition_id, digest, STEWARD),
    )


def context_bundle_lifecycle():
    digest = CONTEXT_RULE.digest()
    return (
        Propose(1, CONTEXT_RULE),
        Check(2, CONTEXT_RULE.definition_id, digest, CHECKER),
        Affirm(3, CONTEXT_RULE.definition_id, digest, STEWARD),
    )


class PrefixReplayTests(unittest.TestCase):
    def test_rule_is_inert_before_activation_and_effective_after_next_address(self):
        lifecycle = proposal_lifecycle()
        facts = (
            FactAtPrefix(4, "is", "attached", "key", "record:target"),
            Activate(5, RULE.definition_id, RULE.digest(), STEWARD),
            FactAtPrefix(6, "is", "attached", "key", "record:target"),
        )
        result = replay(lifecycle + facts, steward=STEWARD)
        self.assertEqual(result.errors, ())
        before, after = (binding for _, binding in result.outcomes)
        self.assertEqual(before.status, BindingStatus.MISSING)
        self.assertEqual(after.status, BindingStatus.INHERITED)
        self.assertEqual(after.value, "record:target")
        self.assertEqual(after.sources, ("bind-attached-is-subject-v1:entry.target",))

    def test_final_replay_does_not_reinterpret_historical_fact(self):
        events = proposal_lifecycle() + (
            FactAtPrefix(4, "is", "attached", "key", "record:target"),
            Activate(5, RULE.definition_id, RULE.digest(), STEWARD),
            FactAtPrefix(6, "is", "attached", "key", "record:target"),
        )
        result = replay(events, steward=STEWARD)
        by_address = dict(result.outcomes)
        self.assertEqual(by_address[4].status, BindingStatus.MISSING)
        self.assertEqual(by_address[6].status, BindingStatus.INHERITED)

    def test_type_map_changes_at_same_next_address_and_old_context_is_preserved(self):
        digest = CONTEXT_RULE.digest()
        events = context_bundle_lifecycle() + (
            FactAtPrefix(4, "is", "attached", "key", "record:target", context_type_id="kind:artifact"),
            Activate(5, CONTEXT_RULE.definition_id, digest, STEWARD),
            FactAtPrefix(6, "is", "attached", "key", "record:target", context_type_id="kind:artifact"),
        )
        result = replay(
            events,
            steward=STEWARD,
            bootstrap_type_map_version="types@0",
            bootstrap_type_bindings=BOOTSTRAP_TYPES,
        )
        self.assertEqual(result.errors, ())
        contexts = dict(result.context_outcomes)
        self.assertEqual(contexts[4].outcome, Outcome.DERIVED)
        self.assertEqual(contexts[4].context, Context(Target.FRAME, OperandRole.SIGN))
        self.assertEqual(contexts[6].outcome, Outcome.DERIVED)
        self.assertEqual(contexts[6].context, Context(Target.WORLD, OperandRole.SUBSTANCE))

    def test_missing_bootstrap_map_is_ambiguous_until_bundle_activation(self):
        digest = CONTEXT_RULE.digest()
        result = replay(
            context_bundle_lifecycle()
            + (
                FactAtPrefix(4, "is", "attached", "key", "record:target", context_type_id="kind:artifact"),
                Activate(5, CONTEXT_RULE.definition_id, digest, STEWARD),
                FactAtPrefix(6, "is", "attached", "key", "record:target", context_type_id="kind:artifact"),
            ),
            steward=STEWARD,
        )
        contexts = dict(result.context_outcomes)
        self.assertEqual(contexts[4].outcome, Outcome.AMBIGUOUS)
        self.assertEqual(contexts[6].outcome, Outcome.DERIVED)

    def test_type_absent_from_active_map_stays_ambiguous(self):
        result = replay(
            (FactAtPrefix(1, "is", "attached", "key", "record:target", context_type_id="kind:unknown"),),
            steward=STEWARD,
            bootstrap_type_map_version="types@0",
            bootstrap_type_bindings=BOOTSTRAP_TYPES,
        )
        self.assertEqual(dict(result.context_outcomes)[1].outcome, Outcome.AMBIGUOUS)

    def test_activation_cannot_skip_check_or_affirmation(self):
        digest = RULE.digest()
        result = replay(
            (Propose(1, RULE), Activate(2, RULE.definition_id, digest, STEWARD)),
            steward=STEWARD,
        )
        self.assertEqual(len(result.errors), 1)
        self.assertIn("not previously affirmed", result.errors[0])

    def test_affirmation_cannot_skip_exact_proposal_check(self):
        result = replay(
            (Propose(1, RULE), Affirm(2, RULE.definition_id, RULE.digest(), STEWARD)),
            steward=STEWARD,
        )
        self.assertIn("not previously checked", result.errors[0])

    def test_check_is_bound_to_exact_definition_digest(self):
        result = replay(
            (
                Propose(1, RULE),
                Check(2, RULE.definition_id, "stale-digest", CHECKER),
                Affirm(3, RULE.definition_id, RULE.digest(), STEWARD),
            ),
            steward=STEWARD,
        )
        self.assertEqual(len(result.errors), 2)
        self.assertIn("check digest", result.errors[0])
        self.assertIn("not previously checked", result.errors[1])

    def test_wrong_authority_cannot_affirm_or_activate(self):
        digest = RULE.digest()
        result = replay(
            (
                Propose(1, RULE),
                Check(2, RULE.definition_id, digest, CHECKER),
                Affirm(3, RULE.definition_id, digest, "principal:other"),
                Activate(4, RULE.definition_id, digest, "principal:other"),
            ),
            steward=STEWARD,
        )
        self.assertEqual(len(result.errors), 2)
        self.assertIn("lacks bootstrap authority", result.errors[0])
        self.assertIn("lacks bootstrap authority", result.errors[1])

    def test_check_receipt_requires_the_fixed_reader_identity(self):
        digest = RULE.digest()
        result = replay(
            (
                Propose(1, RULE),
                Check(2, RULE.definition_id, digest, "reader:untrusted"),
                Affirm(3, RULE.definition_id, digest, STEWARD),
            ),
            steward=STEWARD,
        )
        self.assertEqual(len(result.errors), 2)
        self.assertIn("wrong reader identity", result.errors[0])
        self.assertIn("not previously checked", result.errors[1])

    def test_activation_requires_contiguous_addressed_history(self):
        result = replay((Propose(2, RULE),), steward=STEWARD)
        self.assertIn("expected address 1, got 2", result.errors[0])

    def test_unscoped_definition_fails_static_check(self):
        bad_rule = BindingRuleDefinition(
            definition_id="bad-rule",
            relation="may",
            fact_kind="attached",
            attachment_markers=("key",),
            inherited_role="subject",
            source="entry.target",
        )
        result = replay(
            (
                Propose(1, bad_rule),
                Check(2, bad_rule.definition_id, bad_rule.digest(), CHECKER),
                Affirm(3, bad_rule.definition_id, bad_rule.digest(), STEWARD),
            ),
            steward=STEWARD,
        )
        self.assertIn("static check failed", result.errors[0])
        self.assertIn("not previously checked", result.errors[1])


if __name__ == "__main__":
    unittest.main()
