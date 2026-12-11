"""Candidate working-log Genesis lifecycle guard, not the canonical reader."""

from dataclasses import dataclass
from enum import Enum
import re


class GenesisStatus(str, Enum):
    ACCEPTED = "accepted"
    REFUSED = "refused"
    INVALID = "invalid"
    UNSUPPORTED = "unsupported"


@dataclass(frozen=True)
class GenesisFact:
    address: tuple[int, int]
    segment0: bool
    log_id: str
    roots: tuple[str, ...]
    recorder: str
    clock: str
    timezone: str
    seed_hash: str
    policy_hash: str


@dataclass(frozen=True)
class WorkingLogState:
    genesis: GenesisFact | None = None
    last_address: tuple[int, int] | None = None


@dataclass(frozen=True)
class GenesisResult:
    status: GenesisStatus
    state: WorkingLogState
    reason: str = ""


_HASH = re.compile(r"sha256:[0-9a-f]{64}\Z")


def append_genesis(
    state: WorkingLogState,
    fact: GenesisFact,
    *,
    expected_seed_hash: str,
    available_policy_hashes: frozenset[str],
) -> GenesisResult:
    """Initialize a working log only with its first addressed Genesis."""
    if type(fact.segment0) is not bool:
        return GenesisResult(GenesisStatus.INVALID, state, "segment0 must be a boolean")
    if fact.segment0:
        return GenesisResult(GenesisStatus.UNSUPPORTED, state, "Genesis is excluded from construction Segment 0")
    if state.genesis is not None or state.last_address is not None:
        return GenesisResult(GenesisStatus.REFUSED, state, "Genesis can only be the first working-log entry")
    if (not isinstance(fact.address, tuple) or len(fact.address) != 2
            or any(type(part) is not int or part < 1 for part in fact.address)):
        return GenesisResult(GenesisStatus.INVALID, state, "Genesis address must contain positive segment and sequence")
    if fact.address != (1, 1):
        return GenesisResult(GenesisStatus.INVALID, state, "Genesis must be at the first working-log address 1:1")
    if not isinstance(fact.roots, tuple) or not fact.roots or any(
        not isinstance(root, str) or not root for root in fact.roots
    ):
        return GenesisResult(GenesisStatus.INVALID, state, "roots must be a non-empty tuple of identifiers")
    if len(fact.roots) != 1:
        return GenesisResult(GenesisStatus.UNSUPPORTED, state, "multi-root policy is unresolved in this probe")
    if not isinstance(fact.recorder, str) or not fact.recorder or fact.recorder not in fact.roots:
        return GenesisResult(GenesisStatus.REFUSED, state, "Genesis recorder must be one of its declared roots")
    if not all(isinstance(value, str) and value for value in (
        fact.log_id, fact.clock, fact.timezone,
    )):
        return GenesisResult(GenesisStatus.INVALID, state, "log, clock, and timezone are required")
    if not isinstance(expected_seed_hash, str) or not _HASH.fullmatch(expected_seed_hash):
        return GenesisResult(GenesisStatus.INVALID, state, "reader seed identity must be sha256:<lowercase hex>")
    if not isinstance(fact.seed_hash, str) or not _HASH.fullmatch(fact.seed_hash):
        return GenesisResult(GenesisStatus.INVALID, state, "Genesis seed must be sha256:<lowercase hex>")
    if fact.seed_hash != expected_seed_hash:
        return GenesisResult(GenesisStatus.REFUSED, state, "Genesis seed does not identify this reader")
    if not isinstance(fact.policy_hash, str) or not _HASH.fullmatch(fact.policy_hash):
        return GenesisResult(GenesisStatus.INVALID, state, "Genesis policy must be sha256:<lowercase hex>")
    if fact.policy_hash not in available_policy_hashes:
        return GenesisResult(GenesisStatus.REFUSED, state, "Genesis policy pack is unavailable")
    return GenesisResult(
        GenesisStatus.ACCEPTED,
        WorkingLogState(genesis=fact, last_address=fact.address),
        "working log initialized",
    )


def append_ordinary_entry(
    state: WorkingLogState,
    *,
    address: tuple[int, int],
    kind: str,
    segment0: bool = False,
) -> GenesisResult:
    """Require initialized state and prevent Genesis replacement on replay."""
    if segment0:
        return GenesisResult(GenesisStatus.UNSUPPORTED, state, "ordinary working-log entries are outside Segment 0")
    if state.genesis is None or state.last_address is None:
        return GenesisResult(GenesisStatus.REFUSED, state, "working log must begin with Genesis")
    if not isinstance(kind, str) or not kind:
        return GenesisResult(GenesisStatus.INVALID, state, "entry kind must be a non-empty string")
    if kind == "genesis":
        return GenesisResult(GenesisStatus.REFUSED, state, "a later Genesis cannot replace log identity or roots")
    if (not isinstance(address, tuple) or len(address) != 2
            or any(type(part) is not int or part < 1 for part in address)):
        return GenesisResult(GenesisStatus.INVALID, state, "entry address must contain positive segment and sequence")
    if address <= state.last_address:
        return GenesisResult(GenesisStatus.INVALID, state, "working-log addresses must increase")
    updated = WorkingLogState(genesis=state.genesis, last_address=address)
    return GenesisResult(GenesisStatus.ACCEPTED, updated, "entry follows initialized working log")
