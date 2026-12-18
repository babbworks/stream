"""The gen-spec prototype's data model: identities, kinds and the few helpers every part shares. No v0.1c kernel code.

Register indexes 0 to 7 are the seed kinds, 8 to 12 the kernel properties (spec v0.1c section 3.2; shared data model, not behaviour).
"""
from dataclasses import dataclass

PRINCIPAL, BOUNDARY, KIND, PACK, BOOK, THING, UNIT, ITEM = range(8)
TIME, PACKPROP, PEER, OUTSIDE, ISSUER = 8, 9, 10, 11, 12
REL = ["in", "is", "may", "to"]
CONTINUATION_BITS = 0b0011001            # the bits of c a continuation may change: M, O, D


class Refusal(Exception):
    def __init__(self, code, reason, clause=None, rule=None):
        super().__init__(reason)
        self.code, self.reason, self.clause, self.rule = code, reason, clause, rule


@dataclass
class Sym:
    kind: object
    owner: object                         # a register index, or a tuple of roots
    principal: bool = False
    cls: str = "record"                   # for kinds: record or resource


@dataclass
class Item:
    pos: int
    c: int
    phase: str
    actor: int
    rec: int
    fact: dict
    slots: dict
    kind: str = "establishment"           # establishment, pending, inprogress, reading, retire
    state: str = "live"
    link: str = None
    target: int = None


def cited(fact):
    """The position a fact continues: its cites link (a move record is not modelled here)."""
    return next((int(l["path"].split(".")[0]) for l in fact.get("links", []) if l["kind"] == "cites"), None)
