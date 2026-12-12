"""Small prefix replay probe for proposal, check, affirmation, activation.

This is an executable research transcript, not the Stream reader or a
canonical governance protocol. It uses a supplied steward identity and a
deterministic content digest to make the evidence dependencies visible.
"""

from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json

from role_binding import (
    BindingStatus,
    RoleBinding,
    RoleCandidate,
    resolve_role,
)
from context import Outcome, OperandRole, Result, Target, TypedEvidence, derive_context
from activation import TypeMapActivation, active_type_map


@dataclass(frozen=True)
class BindingRuleDefinition:
    definition_id: str
    relation: str
    fact_kind: str
    attachment_markers: tuple[str, ...]
    inherited_role: str
    source: str
    type_map_version: str | None = None
    type_bindings: tuple["ContextTypeBinding", ...] = ()

    def digest(self) -> str:
        payload = {
            "definition_id": self.definition_id,
            "relation": self.relation,
            "fact_kind": self.fact_kind,
            "attachment_markers": list(self.attachment_markers),
            "inherited_role": self.inherited_role,
            "source": self.source,
            "type_map_version": self.type_map_version,
            "type_bindings": [
                {
                    "type_id": binding.type_id,
                    "target": int(binding.target),
                    "role": int(binding.role),
                }
                for binding in self.type_bindings
            ],
        }
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        return sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class ContextTypeBinding:
    type_id: str
    target: Target
    role: OperandRole


@dataclass(frozen=True)
class Propose:
    address: int
    definition: BindingRuleDefinition


@dataclass(frozen=True)
class Check:
    address: int
    definition_id: str
    definition_digest: str
    by: str


@dataclass(frozen=True)
class Affirm:
    address: int
    definition_id: str
    definition_digest: str
    by: str


@dataclass(frozen=True)
class Activate:
    address: int
    definition_id: str
    definition_digest: str
    by: str


@dataclass(frozen=True)
class FactAtPrefix:
    address: int
    relation: str
    fact_kind: str
    attachment_marker: str
    entry_target: str | None
    explicit_subject: str | None = None
    context_type_id: str | None = None


ReplayEvent = Propose | Check | Affirm | Activate | FactAtPrefix
CHECKER = "reader:fixed-probe-v1"


@dataclass(frozen=True)
class ReplayResult:
    outcomes: tuple[tuple[int, RoleBinding], ...]
    context_outcomes: tuple[tuple[int, Result], ...]
    errors: tuple[str, ...]


def _check_type_map(
    version: str | None, bindings: tuple[ContextTypeBinding, ...]
) -> str | None:
    if not isinstance(bindings, tuple):
        return "type-map entries must be a tuple"
    if version is None:
        return "type-map bindings supplied without a version" if bindings else None
    if not isinstance(version, str) or not version.strip():
        return "type-map version must be nonempty"
    if any(not isinstance(binding, ContextTypeBinding) for binding in bindings):
        return "type-map entries must be supported context bindings"
    type_ids = [binding.type_id for binding in bindings]
    if any(not isinstance(type_id, str) or not type_id for type_id in type_ids):
        return "type-map type ids must be nonempty strings"
    if len(type_ids) != len(set(type_ids)):
        return "type-map type ids must be unique"
    if any(
        not isinstance(binding.target, Target)
        or not isinstance(binding.role, OperandRole)
        for binding in bindings
    ):
        return "type-map bindings must use supported target and role values"
    return None


def _static_check(definition: BindingRuleDefinition) -> str | None:
    if not isinstance(definition.definition_id, str) or not definition.definition_id or not isinstance(definition.source, str) or not definition.source:
        return "definition id and source must be nonempty"
    if definition.relation != "is" or definition.fact_kind != "attached":
        return "probe rule must be scoped to attached IS facts"
    if not isinstance(definition.attachment_markers, tuple) or not definition.attachment_markers or any(
        not isinstance(marker, str) or marker not in {"key", "set"}
        for marker in definition.attachment_markers
    ):
        return "probe rule has unsupported attachment marker"
    if len(definition.attachment_markers) != len(set(definition.attachment_markers)):
        return "probe rule repeats an attachment marker"
    if definition.inherited_role != "subject":
        return "probe rule may bind only subject"
    if definition.source != "entry.target":
        return "probe rule may read only entry.target"
    return _check_type_map(definition.type_map_version, definition.type_bindings)


def replay(
    events: tuple[ReplayEvent, ...],
    *,
    steward: str,
    bootstrap_type_map_version: str | None = None,
    bootstrap_type_bindings: tuple[ContextTypeBinding, ...] = (),
) -> ReplayResult:
    """Replay a finite, ordered transcript using prefix-effective rules.

    A proposal is inert. Affirmation is only allowed after the fixed
    structural check passes, and binds the exact digest. Activation requires
    that exact prior affirmation and becomes effective at the next address.
    Existing facts are evaluated at their own historical address.
    """

    if not steward:
        return ReplayResult((), (), ("bootstrap steward must be supplied",))
    bootstrap_map_error = _check_type_map(bootstrap_type_map_version, bootstrap_type_bindings)
    if bootstrap_map_error is not None:
        return ReplayResult((), (), (f"invalid bootstrap type map: {bootstrap_map_error}",))
    proposals: dict[str, BindingRuleDefinition] = {}
    checked: set[tuple[str, str]] = set()
    affirmed: set[tuple[str, str]] = set()
    activated: list[tuple[int, BindingRuleDefinition]] = []
    outcomes: list[tuple[int, RoleBinding]] = []
    context_outcomes: list[tuple[int, Result]] = []
    errors: list[str] = []
    seen_addresses: set[int] = set()

    for expected_address, event in enumerate(events, 1):
        address = event.address
        if address != expected_address:
            errors.append(
                f"record {expected_address}: expected address {expected_address}, got {address}"
            )
            continue
        if address in seen_addresses:
            errors.append(f"address {address}: duplicate address")
            continue
        seen_addresses.add(address)

        if isinstance(event, Propose):
            definition = event.definition
            if definition.definition_id in proposals:
                errors.append(f"address {address}: definition id already proposed")
            else:
                proposals[definition.definition_id] = definition
            continue

        if isinstance(event, Check):
            definition = proposals.get(event.definition_id)
            if definition is None:
                errors.append(f"address {address}: cannot check unknown definition")
            elif event.by != CHECKER:
                errors.append(f"address {address}: check receipt has wrong reader identity")
            elif _static_check(definition) is not None:
                errors.append(f"address {address}: static check failed: {_static_check(definition)}")
            elif event.definition_digest != definition.digest():
                errors.append(f"address {address}: check digest does not match proposal")
            else:
                checked.add((event.definition_id, event.definition_digest))
            continue

        if isinstance(event, Affirm):
            definition = proposals.get(event.definition_id)
            if definition is None:
                errors.append(f"address {address}: cannot affirm unknown definition")
            elif event.by != steward:
                errors.append(f"address {address}: affirmation lacks bootstrap authority")
            elif event.definition_digest != definition.digest():
                errors.append(f"address {address}: affirmation digest does not match proposal")
            elif (event.definition_id, event.definition_digest) not in checked:
                errors.append(f"address {address}: exact proposal was not previously checked")
            else:
                affirmed.add((event.definition_id, event.definition_digest))
            continue

        if isinstance(event, Activate):
            definition = proposals.get(event.definition_id)
            exact_key = (event.definition_id, event.definition_digest)
            if definition is None:
                errors.append(f"address {address}: cannot activate unknown definition")
            elif event.by != steward:
                errors.append(f"address {address}: activation lacks bootstrap authority")
            elif _static_check(definition) is not None:
                errors.append(f"address {address}: activation static check failed")
            elif event.definition_digest != definition.digest():
                errors.append(f"address {address}: activation digest does not match proposal")
            elif exact_key not in affirmed:
                errors.append(f"address {address}: exact proposal was not previously affirmed")
            elif any(active_definition.definition_id == event.definition_id for _, active_definition in activated):
                errors.append(f"address {address}: definition already activated")
            else:
                activated.append((address + 1, definition))
            continue

        live = [
            definition
            for effective_from, definition in activated
            if effective_from <= address
            and event.relation == definition.relation
            and event.fact_kind == definition.fact_kind
            and event.attachment_marker in definition.attachment_markers
            and event.entry_target is not None
        ]
        candidates = tuple(
            RoleCandidate(
                value=event.entry_target or "",
                source=definition.source,
                rule_id=definition.definition_id,
                effective_from_address=next(
                    effective_from
                    for effective_from, active_definition in activated
                    if active_definition == definition
                ),
            )
            for definition in live
        )
        binding = resolve_role(
            explicit_present=event.explicit_subject is not None,
            explicit_value=event.explicit_subject,
            candidates=candidates,
            entry_address=address,
        )
        outcomes.append((address, binding))
        if event.context_type_id is not None:
            map_history: list[tuple[int, str, tuple[ContextTypeBinding, ...]]] = []
            if bootstrap_type_map_version is not None:
                map_history.append((1, bootstrap_type_map_version, bootstrap_type_bindings))
            map_history.extend(
                (effective_from, definition.type_map_version, definition.type_bindings)
                for effective_from, definition in activated
                if definition.type_map_version is not None
            )
            type_map = active_type_map(
                bootstrap_type_map_version,
                tuple(
                    TypeMapActivation(effective_from - 1, version)
                    for effective_from, version, _ in map_history
                    if effective_from > 1
                ),
                address,
            )
            if type_map.outcome != Outcome.DERIVED:
                context_outcomes.append(
                    (address, Result(type_map.outcome, reason=type_map.reason))
                )
                continue
            map_version = type_map.version
            _, _, type_bindings = max(
                (row for row in map_history if row[1] == map_version and row[0] <= address),
                key=lambda row: row[0],
            )
            type_binding = next(
                (item for item in type_bindings if item.type_id == event.context_type_id),
                None,
            )
            if type_binding is None:
                context_outcomes.append(
                    (address, Result(Outcome.AMBIGUOUS, reason="type id absent from active type map"))
                )
                continue
            evidence = TypedEvidence(
                source=event.context_type_id,
                type_map_version=map_version,
                target=type_binding.target,
                role=type_binding.role,
            )
            context_outcomes.append(
                (
                    address,
                    derive_context((evidence,), active_type_map_version=map_version),
                )
            )

    return ReplayResult(tuple(outcomes), tuple(context_outcomes), tuple(errors))

