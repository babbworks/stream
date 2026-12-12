import unittest
import json

from audit_corpus import MODEL_DIR
from is_transition import (
    ClaimFact,
    ClaimState,
    KindPolicy,
    TransitionStatus,
    apply_is_into_instant,
)
from model import encode
from role_binding import candidate_is_attachment_subject, resolve_role


MULTIPLE_POLICY = KindPolicy(
    definition_ref="candidate:kind:dimension",
    version="probe-v1",
    kind="dimension",
    value_type="string",
    cardinality="multiple",
)
UNRESOLVED_POLICY = KindPolicy(
    definition_ref="candidate:kind:dimension",
    version="probe-v1",
    kind="dimension",
    value_type="string",
    cardinality="unknown",
)


def source_fact(occurrence_id=None, *, value=None, modality="actual"):
    corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
    row_index, line = next(
        (index, line)
        for index, (group, line) in enumerate(corpus, 1)
        if group == "pack" and line.split(" ", 3)[2] == "unit:s"
        and json.loads(line.split(" ", 3)[3]).get("dimension") == "time"
    )
    _timestamp, _entry_type, entry_target, payload_text = line.split(" ", 3)
    payload = json.loads(payload_text)
    encoded, _, _ = encode(line)
    attached_index, attached = next(
        (index, fact)
        for index, fact in enumerate(encoded["facts"], 1)
        if fact.get("_key") == "dimension"
    )
    candidate = candidate_is_attachment_subject(
        relation=attached["rel"],
        fact_kind="attached",
        attachment_marker="key",
        entry_target=entry_target,
        effective_from_address=1,
    )
    binding = resolve_role(
        explicit_present="subject" in attached,
        explicit_value=attached.get("subject"),
        candidates=candidate,
        entry_address=1,
    )
    return ClaimFact(
        occurrence_id=occurrence_id or f"corpus:pack:{row_index}:attached-{attached_index}",
        relation=attached["rel"],
        direction="into",
        modality=modality,
        phase=encoded["phase"],
        subject=binding.value if binding.status.value in {"explicit", "inherited"} else None,
        kind=attached.get("kind"),
        value=value if value is not None else attached.get("measure"),
        recorder=payload.get("rec"),
        source_ref=f"docs/kernel-model/test/corpus.json#row-{row_index}/attached-fact-{attached_index}",
        evidence_refs=(f"corpus:pack:{row_index}:attached-{attached_index}",),
    )


class IsTransitionTests(unittest.TestCase):
    def test_fixture_is_derived_from_the_current_checked_in_pack_row(self):
        fact = source_fact()
        self.assertEqual(fact.occurrence_id, "corpus:pack:48:attached-3")
        self.assertEqual((fact.relation, fact.subject, fact.kind, fact.value),
                         ("is", "unit:s", "dimension", "time"))
        self.assertEqual(fact.recorder, "pack:si-units@1")
        self.assertEqual(fact.phase, "instant")

    def test_source_shaped_claim_appends_with_attribution_and_kind_version(self):
        result = apply_is_into_instant(ClaimState(), source_fact(), UNRESOLVED_POLICY)
        self.assertEqual(result.status, TransitionStatus.ACCEPTED)
        self.assertEqual(len(result.state.actual), 1)
        claim = result.state.actual[0]
        self.assertEqual((claim.subject, claim.kind, claim.value), ("unit:s", "dimension", "time"))
        self.assertEqual(claim.recorder, "pack:si-units@1")
        self.assertEqual(claim.source_ref, "docs/kernel-model/test/corpus.json#row-48/attached-fact-3")
        self.assertEqual(claim.kind_definition_ref, "candidate:kind:dimension")
        self.assertEqual(claim.kind_version, "probe-v1")

    def test_existing_claim_is_never_overwritten(self):
        first = apply_is_into_instant(ClaimState(), source_fact(), MULTIPLE_POLICY)
        second = apply_is_into_instant(
            first.state,
            source_fact("claim:second", value="duration"),
            MULTIPLE_POLICY,
        )
        self.assertEqual(second.status, TransitionStatus.ACCEPTED)
        self.assertEqual([claim.value for claim in second.state.actual], ["time", "duration"])
        self.assertEqual([claim.occurrence_id for claim in second.state.actual],
                         ["corpus:pack:48:attached-3", "claim:second"])

    def test_unknown_cardinality_with_conflicting_values_stays_ambiguous(self):
        unknown_policy = KindPolicy("candidate:kind:dimension", "probe-v1", "dimension", "string", "unknown")
        first = apply_is_into_instant(ClaimState(), source_fact(), unknown_policy)
        result = apply_is_into_instant(
            first.state, source_fact("claim:conflict", value="duration"), unknown_policy
        )
        self.assertEqual(result.status, TransitionStatus.AMBIGUOUS)
        self.assertEqual(result.state, first.state)
        self.assertEqual(result.conflicts, ("corpus:pack:48:attached-3",))

    def test_single_valued_conflict_can_be_exposed_with_both_claims_retained(self):
        policy = KindPolicy("kind:dimension", "v1", "dimension", "string", "single", "expose")
        first = apply_is_into_instant(ClaimState(), source_fact(), policy)
        second = apply_is_into_instant(first.state, source_fact("claim:other", value="duration"), policy)
        self.assertEqual(second.status, TransitionStatus.ACCEPTED)
        self.assertEqual(len(second.state.actual), 2)
        self.assertEqual(second.conflicts, ("corpus:pack:48:attached-3",))

    def test_single_valued_conflict_can_be_refused_without_state_change(self):
        policy = KindPolicy("kind:dimension", "v1", "dimension", "string", "single", "refuse")
        first = apply_is_into_instant(ClaimState(), source_fact(), policy)
        result = apply_is_into_instant(first.state, source_fact("claim:other", value="duration"), policy)
        self.assertEqual(result.status, TransitionStatus.REFUSED)
        self.assertEqual(result.state, first.state)

    def test_possible_claim_changes_only_the_possible_projection(self):
        result = apply_is_into_instant(
            ClaimState(), source_fact("claim:possible", modality="possible"), MULTIPLE_POLICY
        )
        self.assertEqual(result.status, TransitionStatus.ACCEPTED)
        self.assertEqual(result.state.actual, ())
        self.assertEqual(len(result.state.possible), 1)

    def test_out_and_noninstant_cells_are_not_silently_treated_as_into_instant(self):
        for overrides in ({"direction": "out"}, {"phase": "begin"}, {"phase": "sample"}):
            base = source_fact()
            values = base.__dict__ | overrides
            result = apply_is_into_instant(ClaimState(), ClaimFact(**values), MULTIPLE_POLICY)
            self.assertEqual(result.status, TransitionStatus.UNSUPPORTED)
            self.assertEqual(result.state, ClaimState())

    def test_missing_subject_or_kind_remains_ambiguous(self):
        missing_subject = ClaimFact(**(source_fact().__dict__ | {"subject": None}))
        result = apply_is_into_instant(ClaimState(), missing_subject, MULTIPLE_POLICY)
        self.assertEqual(result.status, TransitionStatus.AMBIGUOUS)

    def test_missing_kind_policy_remains_ambiguous(self):
        result = apply_is_into_instant(ClaimState(), source_fact(), None)
        self.assertEqual(result.status, TransitionStatus.AMBIGUOUS)

    def test_duplicate_occurrence_identity_is_refused(self):
        first = apply_is_into_instant(ClaimState(), source_fact(), MULTIPLE_POLICY)
        result = apply_is_into_instant(first.state, source_fact(), MULTIPLE_POLICY)
        self.assertEqual(result.status, TransitionStatus.REFUSED)
        self.assertEqual(result.state, first.state)

    def test_conflict_policy_without_single_cardinality_is_invalid(self):
        invalid = KindPolicy("kind:dimension", "v1", "dimension", "string", "unknown", "expose")
        result = apply_is_into_instant(ClaimState(), source_fact(), invalid)
        self.assertEqual(result.status, TransitionStatus.INVALID)

    def test_kind_policy_must_name_the_fact_kind(self):
        wrong_kind = KindPolicy("kind:other", "v1", "other", "string", "multiple")
        result = apply_is_into_instant(ClaimState(), source_fact(), wrong_kind)
        self.assertEqual(result.status, TransitionStatus.INVALID)


if __name__ == "__main__":
    unittest.main()
