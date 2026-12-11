"""Prefix-correct type-map selection for a proposed activation sequence."""

from dataclasses import dataclass

from context import Outcome


@dataclass(frozen=True)
class TypeMapActivation:
    declared_at_address: int
    version: str


@dataclass(frozen=True)
class VersionResult:
    outcome: Outcome
    version: str | None = None
    reason: str = ""


def active_type_map(
    bootstrap_version: str | None,
    activations: tuple[TypeMapActivation, ...],
    entry_address: int,
) -> VersionResult:
    """Select the map effective at an entry's historical log prefix.

    An activation declared at address n becomes effective at n+1, following
    the proposed seed-machine plan. The bootstrap map is supplied as seed
    knowledge and is effective before any later activation.
    """

    if entry_address < 1:
        return VersionResult(Outcome.INVALID, reason="entry address must be positive")
    if bootstrap_version is not None and not bootstrap_version:
        return VersionResult(Outcome.INVALID, reason="empty bootstrap type-map version")
    for activation in activations:
        if activation.declared_at_address < 1 or not activation.version:
            return VersionResult(Outcome.INVALID, reason="malformed type-map activation")
    declared_addresses = [item.declared_at_address for item in activations]
    if len(declared_addresses) != len(set(declared_addresses)):
        return VersionResult(Outcome.INVALID, reason="multiple type-map activations at one address")

    effective = [item for item in activations if item.declared_at_address + 1 <= entry_address]
    if effective:
        selected = max(effective, key=lambda item: item.declared_at_address)
        return VersionResult(Outcome.DERIVED, selected.version)
    if bootstrap_version is None:
        return VersionResult(Outcome.AMBIGUOUS, reason="no type map active at this prefix")
    return VersionResult(Outcome.DERIVED, bootstrap_version)
