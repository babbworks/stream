"""Exploratory model of staged vocabulary activation; not production STREAM."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Event:
    op: str
    actor: str
    data: dict


@dataclass
class Reader:
    """A fixed toy reader with externally supplied root trust.

    The reader already knows the meta-operations and the `IN` family. A
    definition can add an addressable relation code for that family. It does
    not teach the evaluator a new primitive or a new family.
    """

    trusted_root: str
    history: list[tuple[int, Event | tuple[str, str]]] = field(default_factory=list)
    definitions: dict[str, dict] = field(default_factory=dict)
    affirmed: set[str] = field(default_factory=set)
    active_from: dict[str, int] = field(default_factory=dict)
    facts: list[tuple[str, str, str, int]] = field(default_factory=list)

    def step(self, event: Event) -> tuple[int, str]:
        address = len(self.history) + 1
        why = self._guard(address, event)
        if why:
            receipt = ("REFUSED", why)
            self.history.append((address, receipt))
            return address, why

        if event.op == "OPEN":
            pass  # trusted-root equality was checked; genesis is now fixed
        elif event.op == "PROPOSE":
            self.definitions[event.data["id"]] = dict(event.data)
        elif event.op == "AFFIRM":
            self.affirmed.add(event.data["id"])
        elif event.op == "ACTIVATE":
            self.active_from[event.data["id"]] = address + 1
        elif event.op == "FACT":
            definition_id = event.data["definition"]
            self.facts.append((
                definition_id,
                event.data["subject"],
                event.data["object"],
                address,
            ))

        self.history.append((address, event))
        return address, "ACCEPTED"

    def _guard(self, address: int, event: Event) -> str | None:
        if address == 1:
            if event.op != "OPEN":
                return "first record must be OPEN"
            if event.actor != self.trusted_root or event.data.get("root") != self.trusted_root:
                return "genesis root is not the externally provisioned trust anchor"
            return None

        if event.op == "OPEN":
            return "OPEN genesis is first-record only"
        if event.actor != self.trusted_root:
            return "toy seed only admits root-authored meta-operations"

        if event.op == "PROPOSE":
            if event.data.get("family") != "IN" or event.data.get("arity") != 2:
                return "definition outside the fixed meta-language"
            if event.data["id"] in self.definitions:
                return "definition identity already used"
        elif event.op == "AFFIRM":
            definition = self.definitions.get(event.data.get("id"))
            if not definition:
                return "no proposal to affirm"
            if definition.get("family") != "IN" or definition.get("arity") != 2:
                return "proposal failed the fixed signature check"
        elif event.op == "ACTIVATE":
            ident = event.data.get("id")
            if ident not in self.affirmed:
                return "definition has not been affirmed"
            if ident in self.active_from:
                return "definition already active"
        elif event.op == "FACT":
            ident = event.data.get("definition")
            if ident not in self.active_from or self.active_from[ident] > address:
                return "definition is not effective at this address"
        else:
            return "operation is outside the fixed seed grammar"
        return None


def run() -> list[str]:
    out: list[str] = []
    reader = Reader(trusted_root="actor:founder")
    sequence = [
        Event("OPEN", "actor:founder", {"root": "actor:founder"}),
        Event("PROPOSE", "actor:founder", {"id": "r:inside", "family": "IN", "arity": 2}),
        Event("AFFIRM", "actor:founder", {"id": "r:inside"}),
        Event("FACT", "actor:founder", {"definition": "r:inside", "subject": "x", "object": "B"}),
        Event("ACTIVATE", "actor:founder", {"id": "r:inside"}),
        Event("FACT", "actor:founder", {"definition": "r:inside", "subject": "x", "object": "B"}),
    ]
    for expected, event in enumerate(sequence, start=1):
        address, result = reader.step(event)
        assert address == expected
        out.append(f"{address}: {event.op} -> {result}")

    assert reader.active_from["r:inside"] == 6
    assert len(reader.facts) == 1
    assert reader.facts[0] == ("r:inside", "x", "B", 6)
    assert reader.history[3][1] == ("REFUSED", "definition is not effective at this address")
    out.append("assertions: refused pre-activation fact changed no semantic facts")
    out.append("assertions: activation at 5 is effective from address 6")

    untrusted = Reader(trusted_root="actor:founder")
    address, result = untrusted.step(Event("OPEN", "actor:impostor", {"root": "actor:impostor"}))
    assert (address, result, untrusted.facts, untrusted.history) == (
        1,
        "genesis root is not the externally provisioned trust anchor",
        [],
        [(1, ("REFUSED", "genesis root is not the externally provisioned trust anchor"))],
    )
    out.append("assertions: genesis cannot establish its own root in this trust profile")
    return out


if __name__ == "__main__":
    print("seed-transition-probe: exploratory, not conformance")
    print("fixed knowledge: framing, meta-operations, root trust, IN semantics")
    print("learned data: relation code r:inside -> fixed IN family")
    for line in run():
        print(line)
