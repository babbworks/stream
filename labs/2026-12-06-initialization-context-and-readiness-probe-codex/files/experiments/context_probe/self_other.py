"""Compare candidate self/other readings without selecting canonical meaning."""

from dataclasses import dataclass
from enum import Enum
from typing import Iterable


class Membership(str, Enum):
    INSIDE = "inside"
    OUTSIDE = "outside"
    UNKNOWN = "unknown"


class Side(str, Enum):
    SELF = "self"
    OTHER = "other"
    AMBIGUOUS = "ambiguous"


@dataclass(frozen=True)
class Case:
    name: str
    selected_principal: Membership
    actor: str
    recorder: str
    effect_endpoints: tuple[Membership, ...]


def principal_membership(value: Membership) -> Side:
    """Candidate O from one explicitly selected principal's boundary status."""

    if value is Membership.INSIDE:
        return Side.SELF
    if value is Membership.OUTSIDE:
        return Side.OTHER
    return Side.AMBIGUOUS


def actor_recorder_identity(actor: str, recorder: str) -> Side:
    """Alternative attribution reading; not established as the O meaning."""

    if not actor or not recorder:
        return Side.AMBIGUOUS
    return Side.SELF if actor == recorder else Side.OTHER


def effect_locality(endpoints: Iterable[Membership]) -> Side:
    """Candidate O from whether all effect endpoints lie inside one boundary."""

    values = tuple(endpoints)
    if not values or Membership.UNKNOWN in values:
        return Side.AMBIGUOUS
    return Side.SELF if all(value is Membership.INSIDE for value in values) else Side.OTHER


def compare(case: Case) -> dict[str, Side]:
    return {
        "selected-principal": principal_membership(case.selected_principal),
        "actor-recorder": actor_recorder_identity(case.actor, case.recorder),
        "effect-locality": effect_locality(case.effect_endpoints),
    }
