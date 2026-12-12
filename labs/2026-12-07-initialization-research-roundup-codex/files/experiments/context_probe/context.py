"""Small executable model for the candidate F/S context inference contract.

This is a research probe. It does not define canonical Stream semantics.
"""

from dataclasses import dataclass
from enum import Enum, IntEnum
from typing import Iterable


class Target(IntEnum):
    FRAME = 0
    WORLD = 1


class OperandRole(IntEnum):
    SIGN = 0
    SUBSTANCE = 1


class Outcome(str, Enum):
    DERIVED = "derived"
    AMBIGUOUS = "ambiguous"
    INVALID = "invalid"


@dataclass(frozen=True)
class Context:
    target: Target
    role: OperandRole

    @property
    def index(self) -> int:
        return 2 * int(self.target) + int(self.role)


@dataclass(frozen=True)
class TypedEvidence:
    """One resolved type assertion contributing an axis candidate.

    A type is already resolved under a particular type-map version. Resolution
    of names, trust in that map, and historical activation are outside this
    probe and are readiness obligations recorded in the lab report.
    """

    source: str
    type_map_version: str
    target: Target | None = None
    role: OperandRole | None = None


@dataclass(frozen=True)
class Result:
    outcome: Outcome
    context: Context | None = None
    reason: str = ""


def _resolve_axis(
    values: Iterable[int], explicit: int | None, axis_name: str
) -> tuple[int | None, str | None]:
    candidates = set(values)
    if explicit is not None:
        if candidates and candidates != {explicit}:
            return None, f"explicit {axis_name} conflicts with typed evidence"
        return explicit, None
    if not candidates:
        return None, f"no {axis_name} evidence"
    if len(candidates) > 1:
        return None, f"typed evidence disagrees on {axis_name}"
    return next(iter(candidates)), None


def derive_context(
    evidence: Iterable[TypedEvidence],
    explicit: Context | None = None,
    active_type_map_version: str | None = None,
) -> Result:
    """Derive F/S only when each axis has one supported value.

    Missing or mutually inconsistent type evidence is ambiguous. An explicit
    coordinate contradicted by type evidence is invalid. Raw payloads are
    intentionally not accepted as inputs to this function.
    """

    items = tuple(evidence)
    if any(
        not item.source
        or not item.type_map_version
        or (item.target is not None and not isinstance(item.target, Target))
        or (item.role is not None and not isinstance(item.role, OperandRole))
        or (item.target is None and item.role is None)
        for item in items
    ):
        return Result(Outcome.INVALID, reason="malformed typed evidence")
    if explicit is not None and (
        not isinstance(explicit.target, Target)
        or not isinstance(explicit.role, OperandRole)
    ):
        return Result(Outcome.INVALID, reason="malformed explicit coordinate")
    if items:
        if active_type_map_version is None:
            return Result(Outcome.AMBIGUOUS, reason="active type-map version unavailable")
        if any(item.type_map_version != active_type_map_version for item in items):
            return Result(Outcome.INVALID, reason="typed evidence is not from the active type map")

    targets = [int(item.target) for item in items if item.target is not None]
    roles = [int(item.role) for item in items if item.role is not None]
    f_explicit = int(explicit.target) if explicit else None
    s_explicit = int(explicit.role) if explicit else None

    f, f_error = _resolve_axis(targets, f_explicit, "target")
    s, s_error = _resolve_axis(roles, s_explicit, "operand role")
    errors = [error for error in (f_error, s_error) if error]
    if errors:
        invalid = any("conflicts" in error for error in errors)
        return Result(
            Outcome.INVALID if invalid else Outcome.AMBIGUOUS,
            reason="; ".join(errors),
        )
    assert f is not None and s is not None
    return Result(Outcome.DERIVED, Context(Target(f), OperandRole(s)))


def encode_full_coordinate(
    context: Context, mode: int, self_other: int, relation: int, direction: int
) -> int:
    """Candidate full 128-cell mapping from the white paper."""

    if mode not in (0, 1) or self_other not in (0, 1) or direction not in (0, 1):
        raise ValueError("mode, self_other and direction must be binary")
    if relation not in range(4):
        raise ValueError("relation must be in 0..3")
    return (
        64 * int(context.target)
        + 32 * int(context.role)
        + 16 * mode
        + 8 * self_other
        + 2 * relation
        + direction
    )


def decode_full_coordinate(code: int) -> tuple[int, int, int, int, int, int]:
    if code not in range(128):
        raise ValueError("coordinate must be in 0..127")
    return (
        code // 64,
        (code // 32) % 2,
        (code // 16) % 2,
        (code // 8) % 2,
        (code // 2) % 4,
        code % 2,
    )
