"""Append-only candidate transition for IS/into/actual/instant.

This implements one Stage A candidate cell and nothing else. It is not the
canonical STREAM state machine, type system, or external-truth verifier.
"""

from dataclasses import dataclass
from enum import Enum


class TransitionStatus(str, Enum):
    ACCEPTED = "accepted"
    REFUSED = "refused"
    AMBIGUOUS = "ambiguous"
    INVALID = "invalid"
    UNSUPPORTED = "unsupported"


@dataclass(frozen=True)
class KindPolicy:
    definition_ref: str
    version: str
    kind: str
    value_type: str
    cardinality: str  # "single", "multiple", or "unknown"
    on_single_conflict: str | None = None  # "expose" or "refuse"


@dataclass(frozen=True)
class ClaimFact:
    occurrence_id: str
    relation: str
    direction: str
    modality: str
    phase: str
    subject: str | None
    kind: str | None
    value: object
    recorder: str | None
    source_ref: str
    evidence_refs: tuple[str, ...] = ()


@dataclass(frozen=True)
class Claim:
    occurrence_id: str
    subject: str
    kind: str
    value: object
    recorder: str
    source_ref: str
    evidence_refs: tuple[str, ...]
    kind_definition_ref: str
    kind_version: str


@dataclass(frozen=True)
class ClaimState:
    actual: tuple[Claim, ...] = ()
    possible: tuple[Claim, ...] = ()


@dataclass(frozen=True)
class TransitionResult:
    status: TransitionStatus
    state: ClaimState
    reason: str = ""
    conflicts: tuple[str, ...] = ()


def _validate_policy(policy: KindPolicy) -> str | None:
    if not policy.definition_ref or not policy.version:
        return "kind definition reference and version are required"
    if not policy.kind:
        return "kind definition must name its kind"
    if policy.value_type != "string":
        return "probe supports only string values"
    if policy.cardinality not in {"single", "multiple", "unknown"}:
        return "kind cardinality must be single, multiple, or unknown"
    if policy.cardinality == "single" and policy.on_single_conflict not in {"expose", "refuse"}:
        return "single-valued conflict policy is unresolved"
    if policy.cardinality != "single" and policy.on_single_conflict is not None:
        return "single-valued conflict policy requires single cardinality"
    return None


def apply_is_into_instant(
    state: ClaimState, fact: ClaimFact, policy: KindPolicy | None
) -> TransitionResult:
    """Check and append an IS/into/instant claim in its modality projection."""

    if (fact.relation, fact.direction, fact.phase) != ("is", "into", "instant") or fact.modality not in {"actual", "possible"}:
        return TransitionResult(
            TransitionStatus.UNSUPPORTED,
            state,
            "only IS/into/actual/instant is implemented",
        )
    if not all(isinstance(value, str) and value for value in (fact.occurrence_id, fact.source_ref, fact.recorder)):
        return TransitionResult(TransitionStatus.REFUSED, state, "identity, source, and recorder are required")
    if fact.subject is None or fact.kind is None:
        return TransitionResult(TransitionStatus.AMBIGUOUS, state, "subject and kind must be resolved")
    if not isinstance(fact.subject, str) or not fact.subject or not isinstance(fact.kind, str) or not fact.kind:
        return TransitionResult(TransitionStatus.INVALID, state, "subject and kind must be nonempty strings")
    if not isinstance(fact.evidence_refs, tuple) or any(
        not isinstance(ref, str) or not ref for ref in fact.evidence_refs
    ):
        return TransitionResult(TransitionStatus.INVALID, state, "evidence references must be nonempty strings")
    if not isinstance(fact.value, str):
        return TransitionResult(TransitionStatus.REFUSED, state, "probe requires a string value")
    if policy is None:
        return TransitionResult(TransitionStatus.AMBIGUOUS, state, "kind definition unavailable")
    policy_error = _validate_policy(policy)
    if policy_error:
        return TransitionResult(TransitionStatus.INVALID, state, policy_error)
    if policy.kind != fact.kind:
        return TransitionResult(TransitionStatus.INVALID, state, "kind definition does not match fact kind")
    if any(claim.occurrence_id == fact.occurrence_id for claim in state.actual + state.possible):
        return TransitionResult(TransitionStatus.REFUSED, state, "occurrence id already exists")

    claim = Claim(
        occurrence_id=fact.occurrence_id,
        subject=fact.subject,
        kind=fact.kind,
        value=fact.value,
        recorder=fact.recorder,
        source_ref=fact.source_ref,
        evidence_refs=fact.evidence_refs,
        kind_definition_ref=policy.definition_ref,
        kind_version=policy.version,
    )
    projection = state.actual if fact.modality == "actual" else state.possible
    existing = tuple(
        prior for prior in projection
        if prior.subject == fact.subject and prior.kind == fact.kind
    )
    differing = tuple(prior for prior in existing if prior.value != fact.value)
    if policy.cardinality == "unknown" and differing:
        return TransitionResult(
            TransitionStatus.AMBIGUOUS,
            state,
            "kind cardinality is unknown and existing values conflict",
            tuple(prior.occurrence_id for prior in differing),
        )
    if policy.cardinality == "single" and differing:
        if policy.on_single_conflict == "refuse":
            return TransitionResult(
                TransitionStatus.REFUSED,
                state,
                "single-valued kind already has a different active claim in this projection",
                tuple(prior.occurrence_id for prior in differing),
            )
        return TransitionResult(
            TransitionStatus.ACCEPTED,
            ClaimState(
                actual=state.actual + (claim,) if fact.modality == "actual" else state.actual,
                possible=state.possible + (claim,) if fact.modality == "possible" else state.possible,
            ),
            "claim appended; conflicting active values remain exposed",
            tuple(prior.occurrence_id for prior in differing),
        )
    if fact.modality == "possible":
        return TransitionResult(
            TransitionStatus.ACCEPTED,
            ClaimState(actual=state.actual, possible=state.possible + (claim,)),
            "claim appended to possible projection only",
        )
    return TransitionResult(
        TransitionStatus.ACCEPTED,
        ClaimState(
            actual=state.actual + (claim,) if fact.modality == "actual" else state.actual,
            possible=state.possible + (claim,) if fact.modality == "possible" else state.possible,
        ),
        f"claim appended to {fact.modality} projection",
    )

