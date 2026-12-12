import unittest

from role_binding import (
    BindingStatus,
    RoleCandidate,
    candidate_is_attachment_subject,
    resolve_role,
)


class RoleBindingTests(unittest.TestCase):
    def test_explicit_role_keeps_fact_provenance(self):
        result = resolve_role(
            explicit_present=True,
            explicit_value="principal:one",
            candidates=(),
            entry_address=1,
        )
        self.assertEqual(result.status, BindingStatus.EXPLICIT)
        self.assertEqual(result.sources, ("fact",))

    def test_missing_role_stays_missing_without_effective_rule(self):
        result = resolve_role(
            explicit_present=False,
            explicit_value=None,
            candidates=(RoleCandidate("x", "entry.target", "r1", 4),),
            entry_address=3,
        )
        self.assertEqual(result.status, BindingStatus.MISSING)

    def test_inheritance_starts_at_effective_address_and_retains_source(self):
        candidate = RoleCandidate("record:x", "entry.target", "r1", 4)
        before = resolve_role(
            explicit_present=False, explicit_value=None,
            candidates=(candidate,), entry_address=3,
        )
        after = resolve_role(
            explicit_present=False, explicit_value=None,
            candidates=(candidate,), entry_address=4,
        )
        self.assertEqual(before.status, BindingStatus.MISSING)
        self.assertEqual(after.status, BindingStatus.INHERITED)
        self.assertEqual(after.value, "record:x")
        self.assertEqual(after.sources, ("r1:entry.target",))

    def test_equal_live_sources_bind_value_but_keep_both_sources(self):
        candidates = (
            RoleCandidate("record:x", "entry.target", "r1", 1),
            RoleCandidate("record:x", "parent.fact.subject", "r2", 1),
        )
        result = resolve_role(
            explicit_present=False, explicit_value=None,
            candidates=candidates, entry_address=2,
        )
        self.assertEqual(result.status, BindingStatus.INHERITED)
        self.assertEqual(len(result.sources), 2)

    def test_disagreeing_live_sources_are_ambiguous(self):
        candidates = (
            RoleCandidate("record:x", "entry.target", "r1", 1),
            RoleCandidate("record:y", "parent.fact.subject", "r2", 1),
        )
        result = resolve_role(
            explicit_present=False, explicit_value=None,
            candidates=candidates, entry_address=2,
        )
        self.assertEqual(result.status, BindingStatus.AMBIGUOUS)

    def test_live_rule_conflicting_with_explicit_role_is_invalid(self):
        result = resolve_role(
            explicit_present=True,
            explicit_value="record:x",
            candidates=(RoleCandidate("record:y", "entry.target", "r1", 1),),
            entry_address=2,
        )
        self.assertEqual(result.status, BindingStatus.INVALID)

    def test_candidate_rule_is_narrow_to_attached_is_key_or_set_facts(self):
        eligible = candidate_is_attachment_subject(
            relation="is", fact_kind="attached", attachment_marker="key",
            entry_target="record:x", effective_from_address=1,
        )
        excluded = candidate_is_attachment_subject(
            relation="may", fact_kind="attached", attachment_marker="key",
            entry_target="record:x", effective_from_address=1,
        )
        self.assertEqual(len(eligible), 1)
        self.assertEqual(eligible[0].value, "record:x")
        self.assertEqual(excluded, ())


if __name__ == "__main__":
    unittest.main()
