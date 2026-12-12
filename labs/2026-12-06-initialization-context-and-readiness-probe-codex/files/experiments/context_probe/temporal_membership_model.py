"""Bounded BKL-04 temporal-membership candidate model.

This module separates persistent structural edge identity from append-only
open/close interval events. It is an experiment, not the canonical IN reader.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Iterable


class Status(str, Enum):
    ACCEPTED = "accepted"
    REFUSED = "refused"
    AMBIGUOUS = "ambiguous"
    INVALID = "invalid"
    UNSUPPORTED = "unsupported"


@dataclass(frozen=True)
class TopologyEdge:
    edge_id: str
    member: str
    boundary: str


@dataclass(frozen=True)
class IntervalEvent:
    event_id: str
    interval_id: str
    operation: str  # "open" or "close"
    edge_id: str
    effective_at: int
    source_ref: str
    recorder: str


@dataclass(frozen=True)
class KindPolicy:
    allow_overlaps: bool | None
    acyclic_topology: bool | None


@dataclass(frozen=True)
class MembershipState:
    topology: tuple[TopologyEdge, ...] = ()
    events: tuple[IntervalEvent, ...] = ()


@dataclass(frozen=True)
class Result:
    status: Status
    state: MembershipState
    reason: str = ""


def _event_ids(state: MembershipState) -> set[str]:
    return {event.event_id for event in state.events}


def _open_events(state: MembershipState) -> dict[str, IntervalEvent]:
    return {
        event.interval_id: event
        for event in state.events
        if event.operation == "open"
    }


def _closed_at(state: MembershipState) -> dict[str, int]:
    return {
        event.interval_id: event.effective_at
        for event in state.events
        if event.operation == "close"
    }


def _active_interval(opened: int, closed: int | None, at: int) -> bool:
    """BKL-04 half-open interval: [opened, closed)."""
    return opened <= at and (closed is None or at < closed)


def active_edge_ids(state: MembershipState, at: int) -> frozenset[str]:
    opened = _open_events(state)
    closed = _closed_at(state)
    return frozenset(
        event.edge_id
        for interval_id, event in opened.items()
        if _active_interval(event.effective_at, closed.get(interval_id), at)
    )


def structural_edges(state: MembershipState) -> tuple[TopologyEdge, ...]:
    """Return persistent topology identities, including temporally closed edges."""
    return state.topology


def membership_at(
    state: MembershipState, member: str, boundary: str, at: int
) -> bool:
    active = active_edge_ids(state, at)
    return any(
        edge.edge_id in active
        and edge.member == member
        and edge.boundary == boundary
        for edge in state.topology
    )


def parent_at(
    state: MembershipState, member: str, at: int
) -> tuple[str, ...]:
    active = active_edge_ids(state, at)
    return tuple(sorted({
        edge.boundary
        for edge in state.topology
        if edge.edge_id in active and edge.member == member
    }))


def within_at(
    state: MembershipState, member: str, boundary: str, at: int
) -> bool:
    """Query transitive containment over edges effective at the query time."""
    active = active_edge_ids(state, at)
    adjacency: dict[str, set[str]] = {}
    for edge in state.topology:
        if edge.edge_id in active:
            adjacency.setdefault(edge.member, set()).add(edge.boundary)
    pending = list(adjacency.get(member, ()))
    seen: set[str] = set()
    while pending:
        node = pending.pop()
        if node == boundary:
            return True
        if node in seen:
            continue
        seen.add(node)
        pending.extend(adjacency.get(node, ()))
    return False


def _would_cycle(
    topology: Iterable[TopologyEdge], member: str, boundary: str
) -> bool:
    """Whether adding member -> boundary closes a path back to member."""
    adjacency: dict[str, set[str]] = {}
    for edge in topology:
        adjacency.setdefault(edge.member, set()).add(edge.boundary)
    pending = [boundary]
    seen: set[str] = set()
    while pending:
        node = pending.pop()
        if node == member:
            return True
        if node in seen:
            continue
        seen.add(node)
        pending.extend(adjacency.get(node, ()))
    return False


def open_membership(
    state: MembershipState,
    *,
    edge_id: str,
    interval_id: str,
    event_id: str,
    member: str,
    boundary: str,
    effective_at: int,
    source_ref: str,
    recorder: str,
    policy: KindPolicy,
    relation: str = "in",
    direction: str = "into",
    modality: str = "actual",
    phase: str = "instant",
) -> Result:
    """Append an IN/into/actual/instant opening and retain topology identity."""
    if (relation, direction, modality, phase) != ("in", "into", "actual", "instant"):
        return Result(Status.UNSUPPORTED, state, "only IN/into/actual/instant is modeled")
    if not all(isinstance(value, str) and value for value in (
        edge_id, interval_id, event_id, member, boundary, source_ref, recorder,
    )):
        return Result(Status.REFUSED, state, "edge, interval, event, endpoints, source, and recorder are required")
    if not isinstance(effective_at, int) or isinstance(effective_at, bool):
        return Result(Status.INVALID, state, "effective time must be an integer tick in this probe")
    if event_id in _event_ids(state):
        return Result(Status.REFUSED, state, "event id already exists")
    if interval_id in _open_events(state):
        return Result(Status.REFUSED, state, "interval id already exists")

    existing_edge = next((edge for edge in state.topology if edge.edge_id == edge_id), None)
    if existing_edge and (existing_edge.member, existing_edge.boundary) != (member, boundary):
        return Result(Status.INVALID, state, "edge id is already bound to different endpoints")

    new_edge = existing_edge is None
    if new_edge and _would_cycle(state.topology, member, boundary):
        if policy.acyclic_topology is None:
            return Result(Status.AMBIGUOUS, state, "cycle policy is undeclared")
        if policy.acyclic_topology:
            return Result(Status.REFUSED, state, "opening would create a structural-topology cycle")

    if membership_at(state, member, boundary, effective_at):
        if policy.allow_overlaps is None:
            return Result(Status.AMBIGUOUS, state, "overlap policy is undeclared")
        if not policy.allow_overlaps:
            return Result(Status.REFUSED, state, "overlapping membership is forbidden by the selected probe policy")

    edge = existing_edge or TopologyEdge(edge_id, member, boundary)
    event = IntervalEvent(
        event_id, interval_id, "open", edge_id, effective_at, source_ref, recorder
    )
    return Result(
        Status.ACCEPTED,
        MembershipState(
            topology=state.topology + ((edge,) if new_edge else ()),
            events=state.events + (event,),
        ),
        "appended interval opening; structural edge identity retained separately",
    )


def close_membership(
    state: MembershipState,
    *,
    interval_id: str,
    event_id: str,
    effective_at: int,
    source_ref: str,
    recorder: str,
    relation: str = "in",
    direction: str = "out",
    modality: str = "actual",
    phase: str = "instant",
) -> Result:
    """Append an exact interval close without deleting its topology edge."""
    if (relation, direction, modality, phase) != ("in", "out", "actual", "instant"):
        return Result(Status.UNSUPPORTED, state, "only IN/out/actual/instant is modeled")
    if not all(isinstance(value, str) and value for value in (
        interval_id, event_id, source_ref, recorder,
    )):
        return Result(Status.REFUSED, state, "interval, event, source, and recorder are required")
    if not isinstance(effective_at, int) or isinstance(effective_at, bool):
        return Result(Status.INVALID, state, "effective time must be an integer tick in this probe")
    if event_id in _event_ids(state):
        return Result(Status.REFUSED, state, "event id already exists")
    opened = _open_events(state).get(interval_id)
    if opened is None:
        return Result(Status.REFUSED, state, "matching opening interval does not exist")
    if interval_id in _closed_at(state):
        return Result(Status.REFUSED, state, "interval is already closed")
    if effective_at < opened.effective_at:
        return Result(Status.INVALID, state, "close time precedes opening time")
    event = IntervalEvent(
        event_id, interval_id, "close", opened.edge_id, effective_at, source_ref, recorder
    )
    return Result(
        Status.ACCEPTED,
        MembershipState(state.topology, state.events + (event,)),
        "appended interval close; structural edge identity and history remain",
    )
