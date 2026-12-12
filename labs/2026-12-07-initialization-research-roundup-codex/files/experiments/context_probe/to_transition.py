"""Candidate paired posting for TO/out/instant; not a canonical ledger."""

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from enum import Enum


class TransferStatus(str, Enum):
    ACCEPTED = "accepted"
    REFUSED = "refused"
    INVALID = "invalid"
    UNSUPPORTED = "unsupported"


@dataclass(frozen=True)
class TransferFact:
    occurrence_id: str
    relation: str
    direction: str
    modality: str
    phase: str
    subject: str | None
    object: str | None
    unit: str | None
    quantity: str | None
    recorder: str | None
    source_ref: str


@dataclass(frozen=True)
class Posting:
    account: str
    unit: str
    delta: Decimal


@dataclass(frozen=True)
class Transfer:
    occurrence_id: str
    subject: str
    object: str
    unit: str
    quantity: Decimal
    postings: tuple[Posting, Posting]
    recorder: str
    source_ref: str


@dataclass(frozen=True)
class TransferState:
    actual: tuple[Transfer, ...] = ()
    possible: tuple[Transfer, ...] = ()


@dataclass(frozen=True)
class TransferResult:
    status: TransferStatus
    state: TransferState
    reason: str = ""


def apply_to_out_instant(
    state: TransferState,
    fact: TransferFact,
    *,
    known_accounts: frozenset[str],
    known_units: frozenset[str],
) -> TransferResult:
    """Append balanced postings for one candidate subject-to-object transfer."""
    if (fact.relation, fact.direction, fact.phase) != ("to", "out", "instant") or fact.modality not in {"actual", "possible"}:
        return TransferResult(TransferStatus.UNSUPPORTED, state, "only TO/out/instant is implemented")
    if not all(isinstance(value, str) and value for value in (
        fact.occurrence_id, fact.subject, fact.object, fact.unit,
        fact.quantity, fact.recorder, fact.source_ref,
    )):
        return TransferResult(TransferStatus.REFUSED, state, "identity, endpoints, unit, quantity, recorder, and source are required")
    if fact.subject == fact.object:
        return TransferResult(TransferStatus.INVALID, state, "transfer endpoints must differ")
    if fact.subject not in known_accounts or fact.object not in known_accounts:
        return TransferResult(TransferStatus.REFUSED, state, "both accounts must be declared")
    if fact.unit not in known_units:
        return TransferResult(TransferStatus.REFUSED, state, "unit must be declared")
    try:
        quantity = Decimal(fact.quantity)
    except (InvalidOperation, ValueError):
        return TransferResult(TransferStatus.INVALID, state, "quantity must be an exact decimal")
    if not quantity.is_finite() or quantity <= 0:
        return TransferResult(TransferStatus.INVALID, state, "quantity must be finite and positive")
    all_transfers = state.actual + state.possible
    if any(item.occurrence_id == fact.occurrence_id for item in all_transfers):
        return TransferResult(TransferStatus.REFUSED, state, "occurrence id already exists")

    postings = (Posting(fact.subject, fact.unit, -quantity), Posting(fact.object, fact.unit, quantity))
    if sum((posting.delta for posting in postings), Decimal(0)) != 0:
        return TransferResult(TransferStatus.INVALID, state, "paired postings do not balance")
    transfer = Transfer(
        occurrence_id=fact.occurrence_id,
        subject=fact.subject,
        object=fact.object,
        unit=fact.unit,
        quantity=quantity,
        postings=postings,
        recorder=fact.recorder,
        source_ref=fact.source_ref,
    )
    if fact.modality == "possible":
        return TransferResult(TransferStatus.ACCEPTED, TransferState(state.actual, state.possible + (transfer,)), "appended to possible projection only")
    return TransferResult(TransferStatus.ACCEPTED, TransferState(state.actual + (transfer,), state.possible), "appended to actual projection")
