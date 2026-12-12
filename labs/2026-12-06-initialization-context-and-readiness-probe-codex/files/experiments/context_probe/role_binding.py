"""Provenance-carrying role binding for an entry/fact AST research probe.

The module defines resolution outcomes, not canonical STREAM inheritance rules.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Iterable


class BindingStatus(str, Enum):
    EXPLICIT = "explicit"
    INHERITED = "inherited"
    MISSING = "missing"
    AMBIGUOUS = "ambiguous"
    INVALID = "invalid"


@dataclass(frozen=True)
class RoleCandidate:
    value: str
    source: str
    rule_id: str
    effective_from_address: int


@dataclass(frozen=True)
class RoleBinding:
    status: BindingStatus
    value: str | None = None
    sources: tuple[str, ...] = ()
    reason: str = ""


def resolve_role(
    *,
    explicit_present: bool,
    explicit_value: str | None,
    candidates: Iterable[RoleCandidate],
    entry_address: int,
) -> RoleBinding:
    """Resolve one role without losing its origin or guessing precedence.

    Only candidates effective at ``entry_address`` participate. A live rule
    that contradicts an explicit value makes the fact invalid. Competing live
    candidate values are ambiguous; equal values from different sources retain
    every source in provenance.
    """

    if entry_address < 1:
        return RoleBinding(BindingStatus.INVALID, reason="entry address must be positive")
    candidate_items = tuple(candidates)
    if any(
        not candidate.value
        or not candidate.source
        or not candidate.rule_id
        or candidate.effective_from_address < 1
        for candidate in candidate_items
    ):
        return RoleBinding(BindingStatus.INVALID, reason="malformed role candidate")
    effective = tuple(
        candidate
        for candidate in candidate_items
        if candidate.effective_from_address <= entry_address
    )
    if explicit_present:
        if not explicit_value:
            return RoleBinding(BindingStatus.INVALID, reason="explicit role value is empty")
        if any(candidate.value != explicit_value for candidate in effective):
            return RoleBinding(
                BindingStatus.INVALID,
                reason="explicit role conflicts with an effective binding rule",
            )
        return RoleBinding(BindingStatus.EXPLICIT, explicit_value, ("fact",))
    if not effective:
        return RoleBinding(BindingStatus.MISSING, reason="no explicit or effective role value")
    values = {candidate.value for candidate in effective}
    if len(values) != 1:
        return RoleBinding(
            BindingStatus.AMBIGUOUS,
            reason="effective binding rules disagree",
        )
    value = next(iter(values))
    sources = tuple(sorted({f"{c.rule_id}:{c.source}" for c in effective}))
    return RoleBinding(BindingStatus.INHERITED, value, sources)


IS_ATTACHMENT_RULE = "is-attachment-subject-from-entry-target@probe1"


def candidate_is_attachment_subject(
    *,
    relation: str,
    fact_kind: str,
    attachment_marker: str,
    entry_target: str | None,
    effective_from_address: int,
) -> tuple[RoleCandidate, ...]:
    """Return a conditional candidate supported by the legacy model's shape.

    In the v1 payload model, attached property and ``set`` facts are nested
    under the line's target. This candidate makes that target binding explicit
    for comparison; it is not an approved or historically recorded rule.
    """

    if (
        relation != "is"
        or fact_kind != "attached"
        or attachment_marker not in {"key", "set"}
        or not entry_target
    ):
        return ()
    return (
        RoleCandidate(
            value=entry_target,
            source="entry.target",
            rule_id=IS_ATTACHMENT_RULE,
            effective_from_address=effective_from_address,
        ),
    )
