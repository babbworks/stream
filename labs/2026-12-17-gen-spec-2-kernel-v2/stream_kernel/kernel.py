"""STREAM gen-spec-2 v2 lab kernel (stdlib only, proposal only).

Statement sources: gen-spec-2 extended companion; Q1-Q57 (answers
2026-12-17); d-093..d-113; deep-analysis defects 2026-12-17.
No PR #128 code consulted. Nothing adopted; adoption gated AUD-01..09.

v2 fixes (each pinned by a counterexample test in tests/test_defects_v2.py):
projected/reported strata never effect (Q44 fresh enacted act citing a
projection is the only crossing); owner acts under grants, no bypass
(Q47); stranger close-refuse/end refuse; self-severance refuses and
books survive; no-profile child under profiled parent refuses (Q37);
marker-only promotion abolished (Q44); grant/horizon expiry enforced;
bridge compilation table, unmappable purpose kinds refuse (Q46);
total clause precedence, first violation wins (Q45); incremental
history digest hash chain (Q48); typed values text/digest/enum/
ordinal/void/quantity (Q53/Q57); outside issuance grant-scoped with
declared canonical unit (Q55); closure disposition covers every book
incl. zero/negative/reserve (Q56); profile frozen+cached at opening
and snapshot discipline (Q50); address monoid defined (Q43).

Refusal totality: every apply() returns a Verdict, never raises for a
claimed move, never half-applies (validate-all-then-commit per act).
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Optional

__all__ = [
    "VERBS", "Coord", "coord_of", "verb_at", "lookup_verb", "Phase",
    "Stratum", "ExplicitOpen", "OPEN", "Absence", "Verdict", "Act",
    "Grant", "Scope", "Profile", "Board", "Kernel", "canonical_bytes",
    "parse_canonical", "derive_o", "CODES", "BRIDGE", "UNMAPPABLE",
    "PRECEDENCE", "compiled_coordinate", "act_digest",
    "validate_typed_value", "compose_address", "ADDRESS_IDENTITY",
    "EMPTY_HISTORY_DIGEST",
]

VERBS = ['OPEN', 'SEAL', 'CREATE', 'SUPERSEDE', 'AUTHORISE', 'SURRENDER', 'ACCEPT', 'SPEND', 'ADMIT', 'RELEASE', 'ATTEST', 'DISPUTE', 'GRANT', 'REVOKE', 'CREDIT', 'DISBURSE', 'NEST', 'UNNEST', 'DECLARE', 'RETRACT', 'REQUEST', 'EXPIRE', 'RESERVE', 'BUDGET', 'INVITE', 'SPLIT', 'ALLEGE', 'DISAVOW', 'DELEGATE', 'RECALL', 'PLEDGE', 'ALLOT', 'RESUME', 'SUSPEND', 'CONFIGURE', 'UNSET', 'REINSTATE', 'LOCK', 'CHARGE', 'DISCHARGE', 'INTAKE', 'RETURN', 'GRADE', 'DEGRADE', 'LICENCE', 'FORBID', 'DRAW', 'TAP', 'REHEARSE', 'MOTHBALL', 'AUTOMATE', 'DEPRECATE', 'APPLY', 'LAPSE', 'ORDER', 'PROJECT', 'TRIAL', 'RECLAIM', 'SPECIFY', 'WAIVE', 'OFFER', 'WARN', 'TENDER', 'BILL', 'CAPTURE', 'DISCARD', 'JOURNAL', 'STRIKE', 'SHARE', 'RESTRICT', 'LEARN', 'GIVE', 'JOIN', 'LEAVE', 'NOTE', 'WITHDRAW', 'ALLOW', 'BAR', 'RECEIVE', 'SEND', 'STAGE', 'PACK', 'ESTIMATE', 'QUESTION', 'ASK', 'VOID', 'EARMARK', 'SAVE', 'SCHEDULE', 'CANCEL', 'RECOMMEND', 'RESCHEDULE', 'DEPUTISE', 'DEFER', 'QUERY', 'REMIND', 'ACT', 'PAUSE', 'START', 'FINISH', 'UNLOCK', 'TRIP', 'LOAD', 'EXPENSE', 'ATTEND', 'DEPART', 'INSPECT', 'REJECT', 'CLEAR', 'DENY', 'DELIVER', 'PAY', 'TRY', 'PARK', 'AIM', 'CONDEMN', 'PETITION', 'UNPETITION', 'FETCH', 'FORECAST', 'BOOK', 'RELINQUISH', 'AGREE', 'COMPLETE', 'ASSIGN', 'UNASSIGN', 'INVOICE', 'QUOTE']
assert len(VERBS) == 128 and len(set(VERBS)) == 128
_NAME_TO_C = {n.casefold(): i for i, n in enumerate(VERBS)}
RELATIONS = ("in", "is", "may", "to")


@dataclass(frozen=True)
class Coord:
    f: int; s: int; m: int; o: int; r: int; d: int

    @property
    def c(self) -> int:
        return 64*self.f + 32*self.s + 16*self.m + 8*self.o + 2*self.r + self.d

    @property
    def verb(self) -> str:
        return VERBS[self.c]

    @property
    def reachable(self) -> bool:
        return not (self.m == 1 and self.d == 1)


def coord_of(c: int) -> Coord:
    if not 0 <= c <= 127:
        raise ValueError("coordinate out of range")
    return Coord(c >> 6 & 1, c >> 5 & 1, c >> 4 & 1, c >> 3 & 1, c >> 1 & 3, c & 1)


def verb_at(c: int) -> str:
    return VERBS[c]


def lookup_verb(name: str) -> int:
    """Case-insensitive name lookup (Q16); coordinate is identity."""
    return _NAME_TO_C[name.casefold()]


class Phase(Enum):
    SAMPLE = 0; END = 1; BEGIN = 2; INSTANT = 3


class Stratum(Enum):
    ENACTED = "enacted"; REPORTED = "reported"; PROJECTED = "projected"


class ExplicitOpen:
    """Typed explicit-open (Q23): open on purpose, digest-bound.
    Distinct from omission/None, which refuse."""
    _inst = None
    def __new__(cls):
        if cls._inst is None:
            cls._inst = super().__new__(cls)
        return cls._inst
    def __repr__(self): return "OPEN"
    def __bool__(self): return True
    def __deepcopy__(self, memo): return self
    def __copy__(self): return self

OPEN = ExplicitOpen()


@dataclass(frozen=True)
class Absence:
    """Typed absence (d-095): kinds incomparable, no supremum."""
    kind: str
    filler: Optional[str] = None
    expires: Optional[Any] = None


CODES = {
    500: "derivation mismatch (F/S/O)",
    600: "unreachable / unlisted / unmappable bridge cell",
    601: "seal irreversible / cross-frame undo",
    603: "end without live begin / unresolved citation",
    611: "exact duplicate",
    701: "stratum guard: reported/projected as enacted",
    702: "authority: no live grant at effect moment",
    703: "insufficient book balance / reserve",
    704: "absent required role / omission where explicit required",
    705: "anchor/window/validity/expiry",
    706: "lifecycle state",
    707: "profile legality",
    708: "contact homomorphism absent",
    710: "quantity/unit/typed-value form",
    711: "canonical form",
}

# Q45 total clause precedence: stages run in this order, the FIRST
# violation is the verdict. Within a stage, checks run in the order
# written in _apply / the handler; dict iteration never decides
# (coverage/missing lists are sorted before reporting).
PRECEDENCE = (
    "1 bridge-form (600 unlisted/unmappable/verb-phase mismatch, 601 seal-reverse)",
    "2 canonical-form (711)",
    "3 duplicate (611)",
    "4 coordinate-reachable (600)",
    "5 roles/typed-values/form (704 omission, 710 typed/quantity/unit form)",
    "6 strata (701 enacted-only kinds in reported/projected)",
    "7 board/state/horizon (706 unknown/closed/suspended/no-resurrection, 705 horizon expired)",
    "8 derivation (500 F-tag, declared-O mismatch, GENESIS O=bottom)",
    "9 phase/interval/citation (603 end-without-begin, unresolved/projection citation)",
    "10 authority (702 no live covering grant, 705 grant expired; in-rule C; placement; issuance scope)",
    "11 books (703 balance/reserve, 710 undeclared canonical unit)",
    "12 profile (707 params/narrower/no-profile-child/added refusals/pace promotion)",
    "13 contact (708 homomorphism/sender hash)",
    "14 lifecycle-completion (706 offer not live, 704 disposition coverage)",
)


@dataclass(frozen=True)
class Verdict:
    accepted: bool
    code: Optional[int] = None
    clause: str = ""
    detail: str = ""

    @classmethod
    def ok(cls, clause="accepted"):
        return cls(True, None, clause)

    @classmethod
    def refuse(cls, code, clause, detail=""):
        return cls(False, code, clause, detail)


def canonical_bytes(obj: Any) -> bytes:
    """Canonical-or-refused (Q11): sorted keys, tight separators,
    OPEN/Absence/Enum lowered to typed objects, NaN refused."""
    return json.dumps(_lower(obj), sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode()


def _lower(obj):
    if isinstance(obj, ExplicitOpen):
        return {"$open": True}
    if isinstance(obj, Absence):
        return {"$absence": obj.kind, "filler": obj.filler, "expires": obj.expires}
    if isinstance(obj, Enum):
        return obj.value
    if hasattr(obj, "__dataclass_fields__"):
        return {k: _lower(getattr(obj, k)) for k in obj.__dataclass_fields__}
    if isinstance(obj, dict):
        return {str(k): _lower(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_lower(v) for v in obj]
    if isinstance(obj, (set, frozenset)):
        return sorted(_lower(v) for v in obj)
    return obj


def parse_canonical(data: bytes):
    """Refuse non-canonical encodings rather than normalising (Q11)."""
    obj = json.loads(data.decode())
    if canonical_bytes(obj) != data:
        raise ValueError("non-canonical encoding refuses (711)")
    return obj


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


_DIGEST_RE = re.compile(r"^[0-9a-f]{64}$")
TYPED_KINDS = ("text", "digest", "enum", "ordinal", "void", "quantity")


def validate_typed_value(m) -> Optional[Verdict]:
    """Typed value {type, value?}: text/digest/enum/ordinal/void (Q53)
    plus quantity. Void is the explicit zero shape (Q57)."""
    if not isinstance(m, dict) or m.get("type") not in TYPED_KINDS:
        return Verdict.refuse(710, "Q53 typed value required",
                              "m must be {type: text|digest|enum|ordinal|void|quantity}")
    t, v = m["type"], m.get("value")
    if t == "void":
        if v is not None:
            return Verdict.refuse(710, "Q53 void carries no value")
    elif t == "text":
        if not isinstance(v, str) or v == "":
            return Verdict.refuse(710, "Q53 text value non-empty string")
    elif t == "digest":
        if not isinstance(v, str) or not _DIGEST_RE.match(v):
            return Verdict.refuse(710, "Q53 digest value is 64 lowercase hex")
    elif t == "enum":
        values = m.get("values")
        if not isinstance(values, (list, tuple)) or not values or v not in values:
            return Verdict.refuse(710, "Q53 enum value must be in declared values")
    elif t == "ordinal":
        if not _is_int(v) or v < 0:
            return Verdict.refuse(710, "Q53 ordinal value int >= 0")
    elif t == "quantity":
        if not _is_int(v) or v < 0:
            return Verdict.refuse(710, "Q57 quantity value int >= 0 (zero is typed)")
    return None


def _validate_m_for_relation(m, rel: str) -> Optional[Verdict]:
    """Q57 explicit-open m per relation; zero has a typed shape.
    in: optional/OPEN ok. is: typed required, OPEN refuses (void is
    the shape). may: limit optional/OPEN else ordinal/quantity/int>=0.
    to: quantity required (int>=1 or typed quantity incl. typed zero)."""
    if rel == "in":
        if m is None or isinstance(m, ExplicitOpen):
            return None
        if isinstance(m, dict):
            return validate_typed_value(m)
        return None
    if rel == "is":
        if m is None:
            return Verdict.refuse(704, "Q57 is-relation m required (typed value)")
        if isinstance(m, ExplicitOpen):
            return Verdict.refuse(704, "Q57 is m explicit-open refuses; use void")
        return validate_typed_value(m)
    if rel == "may":
        if m is None or isinstance(m, ExplicitOpen):
            return None
        if _is_int(m):
            return None if m >= 0 else Verdict.refuse(710, "Q57 may limit >= 0")
        bad = validate_typed_value(m)
        if bad:
            return bad
        if m["type"] not in ("ordinal", "quantity", "void"):
            return Verdict.refuse(710, "Q57 may limit is ordinal/quantity/void")
        return None
    if m is None:
        return Verdict.refuse(704, "Q57 to-relation m quantity required")
    if isinstance(m, ExplicitOpen):
        return Verdict.refuse(704, "Q57 to m explicit-open refuses; use typed zero")
    if _is_int(m):
        return None if m >= 1 else Verdict.refuse(
            710, "Q57 bare quantity >= 1; zero must be typed quantity")
    bad = validate_typed_value(m)
    if bad:
        return bad
    if m["type"] != "quantity":
        return Verdict.refuse(710, "Q57 to-relation m is quantity, not " + m["type"])
    return None


# Address monoid (Q43): carrier = finite tuples of board-id segments,
# operation = concatenation, identity = (). Associative.
# address(child) = compose_address(address(parent), (child_id,)).
ADDRESS_IDENTITY: tuple = ()


def compose_address(a: tuple, b: tuple) -> tuple:
    return tuple(a) + tuple(b)


@dataclass
class Scope:
    """Grant/auto-accept scope. Every field explicit value or OPEN;
    None (omission) refuses (Q23, d-112). expiry: int board-clock
    tick, last valid tick inclusive, or OPEN. uses: int >= 1 or OPEN."""
    counterparty: Any = None
    kind: Any = None
    boundary: Any = None
    uses: Any = None
    expiry: Any = None

    def validate(self) -> Optional[Verdict]:
        for name in ("counterparty", "kind", "boundary", "uses", "expiry"):
            if getattr(self, name) is None:
                return Verdict.refuse(704, "Q23 absence-never-wildcard",
                                      f"scope.{name} omitted; explicit or OPEN required")
        if not isinstance(self.uses, ExplicitOpen) and \
                not (_is_int(self.uses) and self.uses >= 1):
            return Verdict.refuse(710, "scope.uses int >= 1 or OPEN")
        if not isinstance(self.expiry, ExplicitOpen) and \
                not (_is_int(self.expiry) and self.expiry >= 0):
            return Verdict.refuse(710, "scope.expiry int tick >= 0 or OPEN")
        return None

    def matches(self, counterparty, kind, boundary) -> bool:
        for want, got in ((self.counterparty, counterparty),
                          (self.kind, kind), (self.boundary, boundary)):
            if isinstance(want, ExplicitOpen):
                continue
            if want != got:
                return False
        return True

    def expired_at(self, clock: int) -> bool:
        return _is_int(self.expiry) and clock > self.expiry


@dataclass
class Grant:
    gid: str
    board: str
    granter: str
    holder: str
    actions: frozenset          # action kinds, or frozenset({OPEN}) explicit-open
    scope: Scope
    uses_left: Optional[int] = None   # None only if scope.uses is OPEN
    revoked: bool = False
    parent_gid: Optional[str] = None
    placement: Any = None       # placement levels covered, or OPEN (explicit)

    @property
    def live(self):
        return not self.revoked and (self.uses_left is None or self.uses_left > 0)

    def covers(self, action, counterparty=None, kind=None, boundary=None,
               clock=None, ignore_expiry=False):
        if not self.live:
            return False
        if clock is not None and not ignore_expiry and self.scope.expired_at(clock):
            return False
        if OPEN not in self.actions and action not in self.actions:
            return False
        return self.scope.matches(counterparty, kind, boundary)


KNOWN_ADDED_REFUSALS = frozenset({"pace"})


@dataclass
class Profile:
    """Hash-identified profile document (Q35-Q41). Frozen by deepcopy
    + cached hash at board opening (Q50); mutating the author's object
    afterwards cannot change a board's profile identity."""
    name: str
    version: str
    author: str
    schema: dict = field(default_factory=dict)
    parents: tuple = ()
    promotions: tuple = ()
    added_refusals: tuple = ()
    supersedes: Optional[str] = None
    vectors: tuple = ()

    def document(self):
        return {"name": self.name, "version": self.version, "author": self.author,
                "schema": self.schema, "parents": list(self.parents),
                "promotions": [dict(p) for p in self.promotions],
                "added_refusals": list(self.added_refusals),
                "supersedes": self.supersedes, "vectors": list(self.vectors)}

    @property
    def hash(self) -> str:
        return _sha(canonical_bytes(self.document()))

    def validate(self) -> Optional[Verdict]:
        for p in self.promotions:
            for req in ("field", "bridge", "loss", "vectors", "cost"):
                if not p.get(req):
                    return Verdict.refuse(707, "Q39 promotion discipline",
                                          f"promotion missing {req}")
            if p.get("field") == "pace" and not _is_int(p.get("bound")) and \
                    not isinstance(p.get("bound"), float):
                return Verdict.refuse(707, "Q39 pace promotion needs numeric bound")
        if (self.added_refusals or self.promotions) and not self.vectors:
            return Verdict.refuse(707, "Q41 conformance vectors required")
        # Added refusals are evaluated, never decorative: unknown names
        # refuse; "pace" requires a pace promotion bound to evaluate.
        for name in self.added_refusals:
            if name not in KNOWN_ADDED_REFUSALS:
                return Verdict.refuse(707, "added refusal unmappable in kernel", name)
            if name == "pace" and not any(p.get("field") == "pace"
                                          for p in self.promotions):
                return Verdict.refuse(707, "added refusal pace without bound")
        return None

    def check_params(self, params: dict) -> Optional[Verdict]:
        for name, spec in self.schema.items():
            if name not in params or params[name] is None:
                return Verdict.refuse(704, "Q38 explicit parameters, no defaults", name)
            v = params[name]
            if isinstance(v, ExplicitOpen):
                if not spec.get("open_ok"):
                    return Verdict.refuse(707, "Q38 explicit-open not permitted", name)
                continue
            t = spec.get("type", "int")
            if t == "int" and not _is_int(v):
                return Verdict.refuse(707, "Q38 parameter type", name)
            if t == "str" and not isinstance(v, str):
                return Verdict.refuse(707, "Q38 parameter type", name)
            if "min" in spec and v < spec["min"]:
                return Verdict.refuse(707, "Q38 parameter below range", name)
            if "max" in spec and v > spec["max"]:
                return Verdict.refuse(707, "Q38 parameter above range", name)
        for name in params:
            if name not in self.schema:
                return Verdict.refuse(707, "Q38 undeclared parameter", name)
        return None

    def narrower_than(self, parent: "Profile") -> bool:
        """Q37 author-asserted narrowing, mechanically checked subset."""
        if parent.hash not in self.parents:
            return False
        if not set(parent.added_refusals) <= set(self.added_refusals):
            return False
        for name, ps in parent.schema.items():
            cs = self.schema.get(name)
            if cs is None:
                return False
            if "min" in ps and cs.get("min", ps["min"]) < ps["min"]:
                return False
            if "max" in ps and cs.get("max", ps["max"]) > ps["max"]:
                return False
        return True

    def pace_refusal(self, pace) -> Optional[Verdict]:
        """Evaluate pace promotion / added refusal (Q39)."""
        if pace is None:
            return None
        for p in self.promotions:
            if p.get("field") == "pace" and pace > p.get("bound", float("inf")):
                return Verdict.refuse(707, "Q39 profile pace promotion",
                                      p.get("clause", "pace bound"))
        return None


@dataclass
class Act:
    kind: str                       # purpose kind, compiled via BRIDGE (Q46)
    actor: str
    board: str
    verb: Optional[Any] = None      # name (case-insensitive) or coordinate int
    phase: Phase = Phase.INSTANT
    stratum: Stratum = Stratum.ENACTED
    roles: dict = field(default_factory=dict)
    grant_id: Optional[str] = None
    cites: tuple = ()               # digests of recorded history acts
    declared_o: Optional[int] = None
    reason: Any = None
    data: dict = field(default_factory=dict)

    @property
    def coordinate(self) -> Optional[int]:
        """Verb-supplied coordinate only; see compiled_coordinate()."""
        if self.verb is None:
            return None
        if _is_int(self.verb):
            return self.verb
        return lookup_verb(self.verb)

    def canonical(self):
        return {"kind": self.kind, "actor": self.actor, "board": self.board,
                "c": compiled_coordinate(self), "phase": self.phase.value,
                "stratum": self.stratum.value, "roles": self.roles,
                "grant": self.grant_id, "cites": list(self.cites),
                "declared_o": self.declared_o, "reason": self.reason,
                "data": self.data}


def act_digest(act: Act) -> str:
    """Citation identity of a recorded act: sha256 of its canonical form."""
    return _sha(canonical_bytes(act.canonical()))


# -- bridge compilation table (Q46) ------------------------------------
# Every purpose kind compiles fully to coordinate + phase + roles +
# grant action, with declared loss where the verb name's connotation
# does not carry the purpose meaning, or it refuses as unmappable.
# Role sources: "actor" / "board" / "roles.<k>" / "data.<k>" /
# "const:<value>", alternatives joined by "|".
@dataclass(frozen=True)
class Bridge:
    verb: Optional[str]        # None = verb must be supplied by the act
    phase: Optional[Phase]     # None = any phase
    action: str                # grant action that authorises the effect
    roles: tuple               # ((role, source), ...)
    loss: str = ""


_ZERO_Q = {"type": "quantity", "value": 0}
_VOID = {"type": "void"}

BRIDGE = {
    "genesis": Bridge("OPEN", Phase.INSTANT, "genesis",
                      (("s", "actor"), ("o", "board"))),
    "initiate": Bridge("NEST", Phase.INSTANT, "initiate",
                       (("s", "actor"), ("o", "board"), ("k", "data.parent")),
                       "purpose declared at INITIATE (Q42); centre fields in data"),
    "grant": Bridge("GRANT", Phase.INSTANT, "grant",
                    (("s", "actor"), ("o", "data.holder|roles.holder|roles.for"),
                     ("k", "data.actions"))),
    "delegate": Bridge("DELEGATE", Phase.INSTANT, "delegate",
                       (("s", "actor"), ("o", "data.holder|roles.holder|roles.for"),
                        ("k", "data.actions"))),
    "revoke": Bridge("REVOKE", Phase.INSTANT, "revoke",
                     (("s", "actor"), ("o", "data.target_grant"), ("k", "const:grant"))),
    "amend_grant": Bridge("AUTHORISE", Phase.INSTANT, "amend_grant",
                          (("s", "actor"), ("o", "data.target_grant"),
                           ("k", "const:grant")), "amendment narrows only"),
    "act": Bridge(None, None, "act", (),
                  "verb+phase supplied; roles by relation pattern"),
    "admit": Bridge("ADMIT", Phase.INSTANT, "admit",
                    (("s", "data.member|roles.member|roles.s"), ("o", "board"))),
    "auto_accept": Bridge("AUTHORISE", Phase.INSTANT, "auto_accept",
                          (("s", "actor"), ("o", "board"), ("k", "const:admit")),
                          "standing pre-consent, not ACCEPT book act"),
    "post": Bridge("CREDIT", Phase.INSTANT, "post",
                   (("s", "data.from_boundary"), ("o", "data.to_boundary"),
                    ("k", "data.kind"), ("m", "data.quantity"))),
    "reserve": Bridge("RESERVE", Phase.INSTANT, "reserve",
                      (("s", "data.from_boundary"), ("o", "data.to_boundary"),
                       ("k", "data.kind"), ("m", "data.quantity"))),
    "reserve_release": Bridge("RELEASE", Phase.INSTANT, "reserve_release",
                              (("s", "data.boundary"), ("o", "board"),
                               ("k", "data.kind")),
                              "reserve release stated (Q56)"),
    "suspend": Bridge("SUSPEND", Phase.INSTANT, "suspend",
                      (("s", "actor"), ("o", "board"))),
    "resume": Bridge("RESUME", Phase.INSTANT, "resume",
                     (("s", "actor"), ("o", "board"))),
    "close_offer": Bridge("OFFER", Phase.INSTANT, "close_offer",
                          (("s", "actor"), ("o", "board"), ("k", "const:close"))),
    "close_accept": Bridge("ACCEPT", Phase.INSTANT, "close_accept",
                           (("s", "actor"), ("o", "board"), ("k", "const:close"),
                            ("m", "const:zero-quantity")),
                           "closure has no own verb; ACCEPT coordinate reused, "
                           "kind distinguishes, m is typed zero"),
    "close_refuse": Bridge("DISPUTE", Phase.INSTANT, "close_refuse",
                           (("s", "actor"), ("o", "board"), ("m", "const:void")),
                           "REJECT/DENY are F1 reported; DISPUTE is enacted"),
    "close_carry_out": Bridge("DISCHARGE", Phase.INSTANT, "close_carry_out",
                              (("s", "actor"), ("o", "board"), ("k", "const:close"),
                               ("m", "const:zero-quantity")),
                              "COMPLETE unreachable; DISCHARGE of books"),
    "close_force": Bridge("DISCHARGE", Phase.INSTANT, "close_force",
                          (("s", "actor"), ("o", "board"), ("k", "const:close"),
                           ("m", "const:zero-quantity")),
                          "forced variant: typed reason + Reader mark"),
    "sever": Bridge("RELEASE", Phase.INSTANT, "sever",
                    (("s", "actor"), ("o", "data.successor")),
                    "SPLIT/UNNEST unreachable (M=1,D=1); RELEASE of the "
                    "board to its successor + genealogy"),
    "contact": Bridge("ADMIT", Phase.INSTANT, "contact",
                      (("s", "data.sender_board"), ("o", "board")),
                      "receiver admission under own profile (Q40)"),
    "anchor": Bridge("SPECIFY", Phase.INSTANT, "anchor",
                     (("s", "actor"), ("o", "board"), ("k", "const:clock")),
                     "clock anchor; wall-clock never truth"),
    "seal": Bridge("SEAL", Phase.INSTANT, "seal",
                   (("s", "actor"), ("o", "board")),
                   "pack/prefix seal (d-093), not verb connotation alone"),
    "begin": Bridge(None, Phase.BEGIN, "begin", (),
                    "verb supplied; interval key in data"),
    "end": Bridge(None, Phase.END, "end", (),
                  "verb supplied; must match live begin"),
}

# Purpose kinds with no discipline compilation: refuse, never invent.
UNMAPPABLE = {
    "sample": "sample is a phase, not a kind: use kind=act phase=SAMPLE",
    "promote_stratum": "marker-only promotion abolished (Q44): fresh enacted "
                       "act citing the projection is the only crossing",
}

LISTED_KINDS = frozenset(BRIDGE) | frozenset(UNMAPPABLE)

# Kinds that change enacted state: reported/projected may not perform
# them (strata never leak). Only kind=act (record) and sample phase
# may be non-enacted, and they effect nothing and consume no use.
ENACTED_ONLY = frozenset(BRIDGE) - {"act"}

CANONICAL_UNITS = {"material": "kg", "hours": "h", "credit": "unit",
                   "delivery": "unit", "work": "unit"}


def compiled_coordinate(act: Act) -> Optional[int]:
    """Bridge-compiled coordinate (Q46). None if unmappable/verb absent."""
    bridge = BRIDGE.get(act.kind)
    if bridge is None:
        return act.coordinate if act.verb is not None else None
    if bridge.verb is not None:
        return lookup_verb(bridge.verb)
    return act.coordinate


def derive_o(act: Act, owner_boundary: str) -> Optional[int]:
    """d-113 effect-location O. None for GENESIS (O=bottom) or
    unresolvable principal (caller refuses when O was declared)."""
    if act.kind == "genesis":
        return None
    r = act.roles
    c = compiled_coordinate(act)
    rel = RELATIONS[coord_of(c).r] if c is not None else None
    principal = None
    if act.kind in ("grant", "delegate", "auto_accept") or rel == "may":
        principal = r.get("for") or r.get("beneficiary") or r.get("holder") \
            or act.data.get("holder")
    elif act.verb and isinstance(act.verb, str) and act.verb.casefold() == "note":
        principal = r.get("noted_owner")
    elif rel == "to":
        principal = r.get("destination_owner") or r.get("to_owner")
    elif rel == "is":
        principal = r.get("owner")
    elif rel == "in":
        principal = r.get("boundary_owner") or r.get("member")
    if principal is None:
        principal = r.get("for") or r.get("owner") or r.get("member")
    if principal is None:
        return None
    return 0 if principal == owner_boundary else 1


@dataclass
class Board:
    bid: str
    owner: str
    parent: Optional[str] = None
    address: tuple = ()
    state: str = "open"              # open/suspended/closed/exhausted/severed
    horizon: str = "bounded"
    reason_relation: str = "serves"
    purpose: Any = None              # annotation, digest-bound (Q3/Q42)
    pace: Any = None
    suspension_mode: str = "holding"
    profile: Optional[Profile] = None       # frozen copy (Q50)
    profile_hash: Optional[str] = None      # cached at opening (Q50)
    params: dict = field(default_factory=dict)
    members: set = field(default_factory=set)
    books: dict = field(default_factory=dict)        # (boundary,kind)->int
    placement: dict = field(default_factory=dict)    # kind -> main|ancestor|board
    units: dict = field(default_factory=dict)        # kind -> declared unit (Q55)
    offers: dict = field(default_factory=dict)
    intervals: dict = field(default_factory=dict)    # key -> {actor,index}
    gaps: list = field(default_factory=list)
    clock: int = 0
    horizon_deadline: Any = None     # int tick or OPEN, explicit at opening
    forced_close: bool = False
    genealogy: tuple = ()

    @property
    def path(self):
        return "/".join(self.address) if self.address else self.bid


EMPTY_HISTORY_DIGEST = _sha(b"stream:empty-history:v2")


class Kernel:
    """Replay-as-fold kernel (d-099). State derived from accepted acts.

    History digest (Q48) is an incremental hash chain, O(act) per
    accepted act, O(1) to read/seal:
      h0 = sha256(b"stream:empty-history:v2")
      hn = sha256(bytes.fromhex(h(n-1)) + canonical_bytes(act_n))
    Effect digest is cached and invalidated on mutation (recompute is
    O(state) on query after a change; not claimed incremental)."""

    def __init__(self):
        self.boards: dict[str, Board] = {}
        self.grants: dict[str, Grant] = {}
        self.history: list[Act] = []
        self.verdicts: list[Verdict] = []
        self._seen: set = set()
        self._gid = 0
        self._history_digest = EMPTY_HISTORY_DIGEST
        self._effect_digest: Optional[str] = None

    # -- digests -------------------------------------------------------
    def history_digest(self):
        return self._history_digest

    def recompute_history_digest(self):
        """Independent from-scratch chain, for verification/snapshot."""
        h = EMPTY_HISTORY_DIGEST
        for a in self.history:
            h = _sha(bytes.fromhex(h) + canonical_bytes(a.canonical()))
        return h

    def effect_state(self):
        out = {}
        for bid, b in sorted(self.boards.items()):
            out[bid] = {
                "owner": b.owner, "parent": b.parent,
                "address": list(b.address), "state": b.state,
                "horizon": b.horizon, "reason": b.reason_relation,
                "suspension": b.suspension_mode,
                "profile": b.profile_hash,
                "params": b.params, "members": sorted(b.members),
                "books": {f"{k[0]}|{k[1]}": v for k, v in sorted(b.books.items())},
                "placement": b.placement, "units": b.units, "clock": b.clock,
                "horizon_deadline": b.horizon_deadline,
                "forced_close": b.forced_close,
                "gaps": [_lower(g) for g in b.gaps],
                "genealogy": list(b.genealogy),
            }
        out["$grants"] = {g: {"holder": gr.holder, "board": gr.board,
                              "granter": gr.granter,
                              "actions": sorted(str(a) for a in gr.actions),
                              "uses_left": gr.uses_left, "revoked": gr.revoked,
                              "expiry": gr.scope.expiry}
                          for g, gr in sorted(self.grants.items())}
        return out

    def effect_digest(self):
        if self._effect_digest is None:
            self._effect_digest = _sha(canonical_bytes(self.effect_state()))
        return self._effect_digest

    def equivalence_key(self):
        return (tuple((v.accepted, v.code) for v in self.verdicts),
                self.history_digest(), self.effect_digest())

    # -- snapshot discipline (Q50) --------------------------------------
    def snapshot(self):
        """Deep-copied fold state + history digest. Restoring and
        folding the tail must equal folding the whole log."""
        return {"boards": copy.deepcopy(self.boards),
                "grants": copy.deepcopy(self.grants),
                "history": copy.deepcopy(self.history),
                "verdicts": list(self.verdicts),
                "seen": set(self._seen), "gid": self._gid,
                "history_digest": self._history_digest}

    @classmethod
    def restore(cls, snap):
        k = cls()
        k.boards = copy.deepcopy(snap["boards"])
        k.grants = copy.deepcopy(snap["grants"])
        k.history = copy.deepcopy(snap["history"])
        k.verdicts = list(snap["verdicts"])
        k._seen = set(snap["seen"])
        k._gid = snap["gid"]
        k._history_digest = snap["history_digest"]
        if k.recompute_history_digest() != k._history_digest:
            raise ValueError("snapshot history digest does not verify")
        return k

    # -- authority (Q47: owner acts under grants, no bypass) ------------
    def _authority(self, act: Act, board: Board, actions,
                   counterparty=None, kind=None):
        """Checked at effect moment. Returns (refusal|None, grant|None).
        The board owner has no bypass: GENESIS/INITIATE mint an explicit
        owner grant from the opening declaration, and every later act
        (owner included) must be covered by a live, unexpired grant.
        Deterministic: specified grant first; else first covering grant
        in creation order; expired-only coverage refuses 705, else 702."""
        if isinstance(actions, str):
            actions = (actions,)
        clock = board.clock

        def covers_all(g, ignore_expiry=False):
            return all(g.covers(a, counterparty, kind, board.bid,
                                clock=clock, ignore_expiry=ignore_expiry)
                       for a in actions)

        if act.grant_id is not None:
            g = self.grants.get(act.grant_id)
            if g is None or g.holder != act.actor or g.board != board.bid:
                return Verdict.refuse(702, "Q5 grant not held by actor"), None
            if g.revoked:
                return Verdict.refuse(702, "d-096 revoked grant is final"), None
            if g.uses_left is not None and g.uses_left <= 0:
                return Verdict.refuse(702, "d-096 exhausted grant is final"), None
            if g.scope.expired_at(clock):
                return Verdict.refuse(705, "grant expired at effect moment",
                                      f"expiry {g.scope.expiry} clock {clock}"), None
            if not covers_all(g):
                return Verdict.refuse(702, "Q5 grant does not cover action/scope"), None
            return None, g
        expired_only = False
        for g in self.grants.values():  # creation order, deterministic
            if g.holder != act.actor or g.board != board.bid:
                continue
            if covers_all(g):
                act.grant_id = g.gid
                return None, g
            if covers_all(g, ignore_expiry=True) and g.scope.expired_at(clock):
                expired_only = True
        if expired_only:
            return Verdict.refuse(705, "grant expired at effect moment"), None
        return Verdict.refuse(702, "Q5 fail-closed matrix: act without grant",
                              f"{act.actor} holds no grant for {actions}"), None

    @staticmethod
    def _consume_grant(g: Optional[Grant]):
        if g is not None and g.uses_left is not None:
            g.uses_left -= 1

    # -- main entry: stages 1-9 generic, handler stages 10-14 ----------
    def apply(self, act: Act) -> Verdict:
        v = self._apply(act)
        self.verdicts.append(v)
        if v.accepted:
            self.history.append(act)
            self._seen.add(act_digest(act))
            self._history_digest = _sha(
                bytes.fromhex(self._history_digest)
                + canonical_bytes(act.canonical()))
            self._effect_digest = None
        return v

    def _apply(self, act: Act) -> Verdict:
        # Stage 1: bridge form (Q46)
        if act.kind not in LISTED_KINDS:
            return Verdict.refuse(600, "Q5/Q46 unlisted purpose kind refuses",
                                  act.kind)
        if act.kind in UNMAPPABLE:
            code = 701 if act.kind == "promote_stratum" else 600
            return Verdict.refuse(code, "Q46 unmappable purpose kind",
                                  UNMAPPABLE[act.kind])
        bridge = BRIDGE[act.kind]
        if act.data.get("reverse") and act.kind == "seal":
            return Verdict.refuse(601, "d-093 seals irreversible")
        if bridge.verb is None and act.verb is None:
            return Verdict.refuse(600, "Q46 verb required to compile", act.kind)
        supplied = None
        if act.verb is not None:
            if _is_int(act.verb):
                if not 0 <= act.verb <= 127:
                    return Verdict.refuse(600, "coordinate out of range")
                supplied = act.verb
            elif isinstance(act.verb, str):
                try:
                    supplied = lookup_verb(act.verb)
                except KeyError:
                    return Verdict.refuse(600, "unknown verb", act.verb)
            else:
                return Verdict.refuse(600, "verb form")
        if bridge.verb is not None and supplied is not None and \
                supplied != lookup_verb(bridge.verb):
            return Verdict.refuse(600, "Q46 verb does not match bridge compilation",
                                  f"{act.kind} compiles to {bridge.verb}")
        if bridge.phase is not None and act.phase != bridge.phase:
            return Verdict.refuse(600, "Q46 phase does not match bridge compilation",
                                  f"{act.kind} compiles to {bridge.phase.name}")
        if not isinstance(act.roles, dict) or not isinstance(act.data, dict):
            return Verdict.refuse(711, "roles/data must be objects")
        if not isinstance(act.cites, (tuple, list)) or \
                not all(isinstance(x, str) for x in act.cites):
            return Verdict.refuse(711, "cites must be act digests")
        # Stage 2: canonical form
        try:
            digest = act_digest(act)
        except (ValueError, TypeError) as e:
            return Verdict.refuse(711, "canonical form refuses", str(e))
        # Stage 3: duplicate
        if digest in self._seen and not act.data.get("idempotent_retry"):
            return Verdict.refuse(611, "exact duplicate")
        # Stage 4: coordinate reachable
        c = compiled_coordinate(act)
        co = coord_of(c)
        if not co.reachable:
            return Verdict.refuse(600, "M=1,D=1 unreachable position", VERBS[c])
        # Stage 5: roles / typed values / kind form
        bad = self._form_checks(act, bridge, co)
        if bad:
            return bad
        # Stage 6: strata never leak
        if act.stratum != Stratum.ENACTED and act.kind in ENACTED_ONLY:
            return Verdict.refuse(701, "strata never leak: reported/projected "
                                       "cannot effect enacted state", act.kind)
        # Stage 7: board / state / horizon
        board, bad = self._board_state_checks(act)
        if bad:
            return bad
        # Stage 8: derivation (F tag, declared O, GENESIS O=bottom)
        bad = self._derivation_checks(act, co, board)
        if bad:
            return bad
        # Stage 9: phase / interval / citation
        bad = self._interval_citation_checks(act, board)
        if bad:
            return bad
        # Record-only paths: sample purity and non-enacted act effect
        # nothing, consume no use, need no grant (Q7, Q44).
        if act.kind == "act" and (act.phase == Phase.SAMPLE
                                  or act.stratum != Stratum.ENACTED):
            return Verdict.ok("Q7/Q44 record only: posts nothing, "
                              "consumes no use, mints nothing")
        handler = getattr(self, "_do_" + act.kind)
        return handler(act, board)

    # -- stage 5 ---------------------------------------------------------
    def _role_value(self, act, source):
        for alt in source.split("|"):
            if alt == "actor":
                return act.actor
            if alt == "board":
                return act.board
            if alt.startswith("const:"):
                return alt[6:]
            if alt.startswith("roles."):
                v = act.roles.get(alt[6:])
            elif alt.startswith("data."):
                v = act.data.get(alt[5:])
            else:
                v = None
            if v is not None:
                return v
        return None

    def _form_checks(self, act, bridge, co):
        for role, source in bridge.roles:
            if self._role_value(act, source) is None:
                return Verdict.refuse(704, "Q46 bridge role absent",
                                      f"{act.kind}.{role} via {source}")
        if act.kind in ("act", "begin", "end"):
            rel = RELATIONS[co.r]
            req = {"in": ("s", "o"), "is": ("s", "o"),
                   "may": ("s", "o", "k"), "to": ("s", "o", "k")}[rel]
            for role in req:
                # begin/end bridge supplies s=actor, o=board (Q46)
                if act.kind in ("begin", "end") and role in ("s", "o"):
                    continue
                if act.roles.get(role) is None:
                    return Verdict.refuse(704, "Q8 missing required role", role)
            bad = _validate_m_for_relation(act.roles.get("m"), rel)
            if bad:
                return bad
            if co.f == 1 and act.roles.get("src") is None:
                return Verdict.refuse(704, "reported act requires src")
        d = act.data
        if act.kind in ("genesis", "initiate"):
            return self._opening_form(act)
        if act.kind in ("grant", "delegate", "auto_accept"):
            return self._grant_form(act)
        if act.kind in ("post", "reserve"):
            for req in ("from_boundary", "to_boundary", "kind", "quantity", "unit"):
                if d.get(req) is None:
                    return Verdict.refuse(704, "posting roles explicit", req)
            if not _is_int(d["quantity"]) or d["quantity"] < 1:
                return Verdict.refuse(710, "quantity steps >= 1 (bool is not int)")
            if d["to_boundary"] == "outside" or d["from_boundary"] == "outside":
                return Verdict.refuse(704, "outside:<source> required, no catch-all")
        if act.kind == "reserve_release":
            for req in ("boundary", "kind", "quantity", "unit"):
                if d.get(req) is None:
                    return Verdict.refuse(704, "reserve release explicit", req)
            if not _is_int(d["quantity"]) or d["quantity"] < 1:
                return Verdict.refuse(710, "quantity steps >= 1")
        if act.kind == "close_force" and act.reason is None:
            return Verdict.refuse(704, "forced close requires typed reason")
        if act.kind == "sever" and d.get("genealogy") is None:
            return Verdict.refuse(704, "Q37 severance declares genealogy")
        if act.kind == "anchor":
            jump = d.get("jump", 1)
            if not _is_int(jump) or jump < 0:
                return Verdict.refuse(705, "anchor jump form")
        return None

    def _opening_form(self, act):
        d = act.data
        if not isinstance(act.board, str) or not act.board or "/" in act.board:
            return Verdict.refuse(704, "board id is one address segment (Q43)")
        for req in ("horizon", "reason_relation", "purpose", "pace",
                    "suspension_mode", "horizon_deadline", "owner_grant"):
            if d.get(req) is None:
                return Verdict.refuse(704, "opening declares centre fields "
                                           "explicitly (Q42/Q47)", req)
        if d["horizon"] not in ("instant", "bounded", "standing-review",
                                "generational", "parked"):
            return Verdict.refuse(706, "horizon shape", str(d["horizon"]))
        if d["suspension_mode"] not in ("consuming", "holding"):
            return Verdict.refuse(706, "suspension mode declared")
        deadline = d["horizon_deadline"]
        if not isinstance(deadline, ExplicitOpen) and \
                not (_is_int(deadline) and deadline >= 0):
            return Verdict.refuse(704, "horizon_deadline int tick or OPEN explicit")
        if d["horizon"] in ("instant", "bounded") and \
                isinstance(deadline, ExplicitOpen):
            return Verdict.refuse(704, "bounded/instant horizon needs a deadline; "
                                       "OPEN deadline is omission-as-wildcard")
        og = d["owner_grant"]
        if not isinstance(og, dict):
            return Verdict.refuse(704, "Q47 owner_grant declaration required")
        bad = self._grant_spec_form(og.get("actions"), og.get("scope"),
                                    og.get("placement"))
        if bad:
            return bad
        if og["scope"].boundary != act.board:
            return Verdict.refuse(704, "Q47 owner grant scope.boundary is the board")
        units = d.get("units", {})
        if not isinstance(units, dict) or \
                not all(isinstance(k, str) and isinstance(v, str)
                        for k, v in units.items()):
            return Verdict.refuse(710, "Q55 declared units kind->unit strings")
        for kind, level in d.get("placement", {}).items():
            if level not in ("main", "ancestor", "board"):
                return Verdict.refuse(704, "placement level main|ancestor|board", kind)
        profiles = d.get("profiles")
        if profiles is not None and len(profiles) != 1:
            return Verdict.refuse(707, "Q36 one profile per board, never stacked")
        return None

    def _grant_spec_form(self, actions, scope, placement):
        if actions is None:
            return Verdict.refuse(704, "Q23 grant actions explicit or OPEN")
        if not isinstance(actions, (set, frozenset, tuple, list)) or not actions:
            return Verdict.refuse(704, "grant actions non-empty explicit set")
        if not all(isinstance(a, str) or isinstance(a, ExplicitOpen)
                   for a in actions):
            return Verdict.refuse(704, "grant actions are strings or OPEN")
        if not isinstance(scope, Scope):
            return Verdict.refuse(704, "d-112 scope must be explicit Scope")
        bad = scope.validate()
        if bad:
            return bad
        if placement is None:
            return Verdict.refuse(704, "grant placement explicit or OPEN")
        if not isinstance(placement, ExplicitOpen) and \
                not (isinstance(placement, (set, frozenset, tuple, list))
                     and all(p in ("main", "ancestor", "board")
                             for p in placement)):
            return Verdict.refuse(704, "placement levels or OPEN")
        return None

    def _grant_form(self, act):
        d = act.data
        holder = d.get("holder") or act.roles.get("holder") or act.roles.get("for")
        if act.kind == "auto_accept":
            holder = holder or d.get("member") or \
                (d["scope"].counterparty if isinstance(d.get("scope"), Scope)
                 and isinstance(d["scope"].counterparty, str) else None)
        if holder is None:
            return Verdict.refuse(704, "grant requires holder/beneficiary")
        actions = d.get("actions", {"admit"}) if act.kind == "auto_accept" \
            else d.get("actions")
        placement = d.get("placement", OPEN) if act.kind == "auto_accept" \
            else d.get("placement")
        return self._grant_spec_form(actions, d.get("scope"), placement)

    # -- stage 7 ---------------------------------------------------------
    _ALLOW_SUSPENDED = frozenset({"suspend", "resume", "anchor", "close_offer",
                                  "close_accept", "close_refuse",
                                  "close_carry_out", "close_force", "sever"})
    _HORIZON_EXEMPT = frozenset({"anchor", "close_offer", "close_accept",
                                 "close_refuse", "close_carry_out",
                                 "close_force", "sever", "resume"})

    def _board_state_checks(self, act):
        if act.kind == "genesis":
            if act.board in self.boards:
                return None, Verdict.refuse(706, "board already exists")
            return None, None
        if act.kind == "initiate":
            if act.board in self.boards:
                return None, Verdict.refuse(706, "board already exists")
            parent = self.boards.get(act.data.get("parent", ""))
            if parent is None:
                return None, Verdict.refuse(706, "initiate requires parent board")
            if parent.state == "suspended":
                return None, Verdict.refuse(706, "cannot spawn from suspended board")
            if parent.state == "severed":
                return None, Verdict.refuse(706, "cannot spawn from severed board")
            # closed/exhausted parent: continuation is legal new initiation
            return parent, None
        b = self.boards.get(act.board)
        if b is None:
            return None, Verdict.refuse(706, "unknown board", act.board)
        if b.state in ("closed", "exhausted", "severed"):
            return None, Verdict.refuse(706, "no resurrection", b.state)
        if act.kind == "resume":
            if b.state != "suspended":
                return None, Verdict.refuse(706, "resume requires suspended board")
            if b.suspension_mode == "consuming" and _is_int(b.horizon_deadline) \
                    and b.clock > b.horizon_deadline:
                return None, Verdict.refuse(
                    706, "consuming suspension: horizon expired")
            return b, None
        if b.state == "suspended" and act.kind not in self._ALLOW_SUSPENDED:
            return None, Verdict.refuse(706, "board suspended")
        if act.kind == "sever":
            successor = self.boards.get(act.data.get("successor", ""))
            if successor is None:
                return None, Verdict.refuse(706, "severance successor board required")
            if successor.bid == b.bid:
                return None, Verdict.refuse(706, "self-severance refuses; "
                                                 "books would be destroyed")
            if successor.state != "open":
                return None, Verdict.refuse(706, "severance successor must be open",
                                            successor.state)
        if act.kind == "contact" and \
                act.data.get("sender_board") not in self.boards:
            return None, Verdict.refuse(706, "contact sender board unknown")
        if _is_int(b.horizon_deadline) and b.clock > b.horizon_deadline and \
                act.kind not in self._HORIZON_EXEMPT:
            return None, Verdict.refuse(705, "horizon deadline expired",
                                        f"deadline {b.horizon_deadline} clock {b.clock}")
        return b, None

    # -- stage 8 ---------------------------------------------------------
    def _derivation_checks(self, act, co, board):
        if act.kind == "genesis":
            if act.declared_o is not None:
                return Verdict.refuse(500, "d-113 GENESIS O is bottom")
            return None
        if act.kind == "act":
            if co.f == 1 and act.stratum == Stratum.ENACTED:
                return Verdict.refuse(500, "d-111 F stratum tag mismatch")
            if co.f == 0 and act.stratum == Stratum.REPORTED:
                return Verdict.refuse(500, "d-111 F stratum tag mismatch")
        if act.declared_o is not None:
            owner = board.owner if board is not None else act.actor
            derived = derive_o(act, owner)
            if derived is None:
                return Verdict.refuse(500, "d-113 unresolvable O principal")
            if derived != act.declared_o:
                return Verdict.refuse(500, "d-113 O effect-location mismatch",
                                      f"derived {derived} declared {act.declared_o}")
        return None

    # -- stage 9 ---------------------------------------------------------
    def _interval_citation_checks(self, act, board):
        if board is not None and act.kind in ("begin", "end"):
            key = act.data.get("key") or (act.actor, compiled_coordinate(act))
            if act.kind == "begin" and key in board.intervals:
                return Verdict.refuse(706, "interval already open")
            if act.kind == "end" and key not in board.intervals:
                return Verdict.refuse(603, "end without live begin")
        by_digest = None
        for cite in act.cites:
            if by_digest is None:
                by_digest = {act_digest(a): a for a in self.history}
            if cite not in by_digest:
                return Verdict.refuse(603, "unresolved citation", cite[:12])
        proj = act.data.get("projection_cite")
        if proj is not None:
            # Q44: fresh enacted act citing a projection. The citation
            # confers no authority; the fresh act must stand on its own
            # grant. It must resolve to a projected record on this board.
            if act.stratum != Stratum.ENACTED:
                return Verdict.refuse(701, "Q44 citing act must be enacted")
            if proj not in act.cites:
                return Verdict.refuse(603, "projection_cite must be in cites")
            target = {act_digest(a): a for a in self.history}.get(proj)
            if target is None or target.stratum != Stratum.PROJECTED \
                    or target.board != act.board:
                return Verdict.refuse(603, "projection citation does not "
                                           "resolve to a projection on this board")
        return None

    # -- opening (stages 10 authority for initiate, 12 profile) ---------
    def _do_genesis(self, act, _board):
        # GENESIS is the stipulated first self-authorising opening; it
        # mints the explicit owner grant. No act after it is grant-free.
        return self._open(act, parent=None, parent_board=None)

    def _do_initiate(self, act, parent):
        probe = Act("act", act.actor, parent.bid, grant_id=act.grant_id)
        bad, grant = self._authority(probe, parent, "initiate")
        if bad:
            return bad
        act.grant_id = probe.grant_id
        v = self._open(act, parent=parent.bid, parent_board=parent)
        if v.accepted:
            self._consume_grant(grant)
        return v

    def _open(self, act, parent, parent_board):
        d = act.data
        profiles = d.get("profiles")
        profile = d.get("profile") or (profiles[0] if profiles else None)
        params = d.get("params", {})
        # Stage 12: profile. No-profile child under a profiled parent
        # is the Q37 omission escape and refuses.
        if parent_board is not None and parent_board.profile is not None:
            if profile is None:
                return Verdict.refuse(707, "Q37 child of profiled parent must "
                                           "declare same-or-narrower profile")
            if profile.hash != parent_board.profile_hash and \
                    not profile.narrower_than(parent_board.profile):
                return Verdict.refuse(707, "Q37 child same-or-narrower profile only")
        if profile is not None:
            bad = profile.validate()
            if bad:
                return bad
            if not isinstance(params, dict):
                return Verdict.refuse(707, "profile params object")
            bad = profile.check_params(params)
            if bad:
                return bad
            declared = d.get("profile_hash")
            if declared is not None and declared != profile.hash:
                return Verdict.refuse(707, "Q35 profile hash governs")
        # Commit: profile frozen by deepcopy, hash cached (Q50).
        frozen = copy.deepcopy(profile) if profile is not None else None
        owner = d.get("owner", act.actor)
        address = compose_address(
            parent_board.address if parent_board else ADDRESS_IDENTITY,
            (act.board,))
        b = Board(bid=act.board, owner=owner, parent=parent, address=address,
                  horizon=d["horizon"], reason_relation=d["reason_relation"],
                  purpose=d["purpose"], pace=d["pace"],
                  suspension_mode=d["suspension_mode"], profile=frozen,
                  profile_hash=frozen.hash if frozen else None,
                  params=copy.deepcopy(params),
                  placement=dict(d.get("placement", {})),
                  units=dict(d.get("units", {})),
                  horizon_deadline=d["horizon_deadline"],
                  genealogy=tuple(d.get("genealogy", ())))
        b.members.add(owner)
        self.boards[act.board] = b
        og = d["owner_grant"]
        g = self._mint_grant(board=b, granter=act.actor, holder=owner,
                             actions=og["actions"], scope=copy.deepcopy(og["scope"]),
                             placement=copy.deepcopy(og["placement"]))
        act.data["owner_grant_created"] = g.gid
        return Verdict.ok("initiation: purpose at INITIATE (Q42), "
                          "owner grant minted (Q47)")

    def _mint_grant(self, board, granter, holder, actions, scope,
                    placement, parent_gid=None):
        self._gid += 1
        g = Grant(gid=f"g{self._gid}", board=board.bid, granter=granter,
                  holder=holder, actions=frozenset(actions), scope=scope,
                  uses_left=None if isinstance(scope.uses, ExplicitOpen)
                  else int(scope.uses),
                  parent_gid=parent_gid, placement=placement)
        self.grants[g.gid] = g
        return g

    # -- grants ----------------------------------------------------------
    def _holder_of(self, act):
        d = act.data
        return d.get("holder") or act.roles.get("holder") or act.roles.get("for")

    def _do_grant(self, act, b):
        bad, grant = self._authority(act, b, "grant")
        if bad:
            return bad
        g = self._mint_grant(b, act.actor, self._holder_of(act),
                             act.data["actions"],
                             copy.deepcopy(act.data["scope"]),
                             copy.deepcopy(act.data["placement"]))
        act.data["grant_created"] = g.gid
        self._consume_grant(grant)
        return Verdict.ok("grant under grant (Q47)")

    def _do_delegate(self, act, b):
        parent = self.grants.get(act.grant_id or "")
        if parent is None or parent.holder != act.actor or parent.board != b.bid \
                or not parent.live:
            return Verdict.refuse(702, "delegate requires live held grant")
        if parent.scope.expired_at(b.clock):
            return Verdict.refuse(705, "grant expired at effect moment")
        actions, scope = act.data["actions"], act.data["scope"]
        # Authority only narrows: actions, scope fields, uses, expiry.
        if OPEN not in parent.actions and \
                (OPEN in actions or not set(actions) <= set(parent.actions)):
            return Verdict.refuse(702, "d-096 delegation never widens (actions)")
        for name in ("counterparty", "kind", "boundary"):
            pv, cv = getattr(parent.scope, name), getattr(scope, name)
            if not isinstance(pv, ExplicitOpen) and \
                    (isinstance(cv, ExplicitOpen) or cv != pv):
                return Verdict.refuse(702, "d-096 delegation never widens (scope)",
                                      name)
        if parent.uses_left is not None and \
                (isinstance(scope.uses, ExplicitOpen)
                 or scope.uses > parent.uses_left):
            return Verdict.refuse(702, "d-096 nested uses")
        if _is_int(parent.scope.expiry) and \
                (isinstance(scope.expiry, ExplicitOpen)
                 or scope.expiry > parent.scope.expiry):
            return Verdict.refuse(702, "d-096 nested expiry")
        g = self._mint_grant(b, act.actor, self._holder_of(act), actions,
                             copy.deepcopy(scope),
                             copy.deepcopy(act.data["placement"]),
                             parent_gid=parent.gid)
        act.data["grant_created"] = g.gid
        self._consume_grant(parent)
        return Verdict.ok("delegate narrows")

    def _do_revoke(self, act, b):
        target = self.grants.get(act.data.get("target_grant", ""))
        bad, grant = self._authority(act, b, "revoke")
        if bad:
            return bad
        if target is None or target.board != b.bid:
            return Verdict.refuse(702, "revoke unknown grant")
        target.revoked = True
        self._consume_grant(grant)
        return Verdict.ok("revoke final; completed acts stand")

    def _do_amend_grant(self, act, b):
        bad, grant = self._authority(act, b, "amend_grant")
        if bad:
            return bad
        g = self.grants.get(act.data.get("target_grant", ""))
        if g is None or g.board != b.bid:
            return Verdict.refuse(702, "amend unknown grant")
        if g.revoked:
            return Verdict.refuse(702, "d-096 amend never resurrects")
        new_uses = act.data.get("uses_left")
        if new_uses is not None and \
                (not _is_int(new_uses) or new_uses < 0 or g.uses_left is None
                 or new_uses > g.uses_left):
            return Verdict.refuse(702, "d-096 amend never widens (uses)")
        new_actions = act.data.get("actions")
        if new_actions is not None and OPEN not in g.actions and \
                (OPEN in new_actions or not set(new_actions) <= set(g.actions)):
            return Verdict.refuse(702, "d-096 amend never widens (actions)")
        if new_uses is not None:
            g.uses_left = new_uses
        if new_actions is not None:
            g.actions = frozenset(new_actions)
        self._consume_grant(grant)
        return Verdict.ok("amend narrows")

    # -- generic enacted act / intervals ---------------------------------
    def _do_act(self, act, b):
        action = act.data.get("action") or VERBS[compiled_coordinate(act)].lower()
        bad, grant = self._authority(act, b, action,
                                     act.data.get("counterparty"),
                                     act.data.get("kind"))
        if bad:
            return bad
        if b.profile:
            bad = b.profile.pace_refusal(act.data.get("pace"))
            if bad:
                return bad
        self._consume_grant(grant)
        return Verdict.ok("act under grant")

    def _do_begin(self, act, b):
        bad, grant = self._authority(act, b, act.data.get("action", "begin"))
        if bad:
            return bad
        key = act.data.get("key") or (act.actor, compiled_coordinate(act))
        b.intervals[key] = {"actor": act.actor, "index": len(self.history)}
        self._consume_grant(grant)
        return Verdict.ok("begin")

    def _do_end(self, act, b):
        bad, grant = self._authority(act, b, act.data.get("action", "end"))
        if bad:
            return bad
        key = act.data.get("key") or (act.actor, compiled_coordinate(act))
        opener = b.intervals[key]["actor"]
        if act.actor != opener and OPEN not in grant.actions \
                and "end" not in grant.actions:
            return Verdict.refuse(702, "end by interval opener or end-grant only")
        del b.intervals[key]
        self._consume_grant(grant)
        return Verdict.ok("end")

    # -- admission: in-rule C + auto-accept -------------------------------
    def _do_auto_accept(self, act, b):
        d = act.data
        member = d.get("member") or \
            (d["scope"].counterparty
             if isinstance(d["scope"].counterparty, str) else None) \
            or self._holder_of(act)
        if member is None:
            return Verdict.refuse(704, "auto-accept member explicit")
        grant = None
        if act.actor != member:
            # Boundary-side pre-consent needs boundary authority.
            bad, grant = self._authority(act, b, "auto_accept", member,
                                         d.get("kind"))
            if bad:
                return bad
        # Member-side pre-consent is the member's own act; granter is
        # the actor, never forged as the board owner.
        g = self._mint_grant(b, act.actor, member,
                             d.get("actions", {"admit"}),
                             copy.deepcopy(d["scope"]),
                             copy.deepcopy(d.get("placement", OPEN)))
        act.data["grant_created"] = g.gid
        act.data["auto_accept_member"] = member
        self._consume_grant(grant)
        return Verdict.ok("auto-accept standing consent (d-112)")

    def _do_admit(self, act, b):
        member = act.data.get("member") or act.roles.get("member") \
            or act.roles.get("s")
        probe = Act("act", act.actor, b.bid, grant_id=act.grant_id)
        bad, boundary_grant = self._authority(
            probe, b, "admit", act.data.get("counterparty", member),
            act.data.get("kind"))
        if bad:
            return Verdict.refuse(702, "d-110 in-rule C: boundary authority "
                                       "required", bad.detail)
        act.grant_id = probe.grant_id
        member_ok = bool(act.data.get("member_consent")) or act.actor == member
        auto = None
        if not member_ok:
            for g in self.grants.values():
                if g.board == b.bid and g.holder == member \
                        and "admit" in g.actions and g.live \
                        and not g.scope.expired_at(b.clock) \
                        and g.scope.matches(
                            act.data.get("counterparty", member),
                            act.data.get("kind"), b.bid):
                    member_ok, auto = True, g
                    break
        if not member_ok:
            return Verdict.refuse(702, "d-110 in-rule C: member authority "
                                       "required (consent or auto-accept)")
        b.members.add(member)
        self._consume_grant(boundary_grant)
        if auto is not None:
            self._consume_grant(auto)
            act.data["admission_provenance"] = f"auto:{auto.gid}"
        else:
            act.data["admission_provenance"] = "manual"
        return Verdict.ok("admit (in-rule C)")

    # -- books -------------------------------------------------------------
    def _declared_unit(self, b, kind):
        return b.units.get(kind, CANONICAL_UNITS.get(kind))

    def _do_post(self, act, b):
        return self._post(act, b, reserve=False)

    def _do_reserve(self, act, b):
        return self._post(act, b, reserve=True)

    def _post(self, act, b, reserve):
        d = act.data
        issuing = str(d["from_boundary"]).startswith("outside:")
        # Stage 10: authority. Outside issuance is grant-scoped (Q55):
        # the covering grant must carry both post/reserve and issue,
        # with scope matching source counterparty and kind.
        actions = ("reserve" if reserve else "post",) + \
            (("issue",) if issuing else ())
        bad, grant = self._authority(act, b, actions, d["from_boundary"],
                                     d["kind"])
        if bad:
            if issuing and bad.code == 702:
                return Verdict.refuse(702, "Q55 outside issuance grant-scoped: "
                                           "grant must cover post+issue for "
                                           "this source/kind", bad.detail)
            return bad
        level = b.placement.get(d["kind"], "board")
        if level in ("main", "ancestor") and not (
                grant.placement == OPEN
                or (isinstance(grant.placement, (list, tuple, set, frozenset))
                    and level in grant.placement)):
            return Verdict.refuse(702, "posting above authority refuses", level)
        # Stage 11: books. Canonical unit must be declared (Q55).
        unit = self._declared_unit(b, d["kind"])
        if unit is None:
            return Verdict.refuse(710, "Q55 canonical unit undeclared for kind",
                                  d["kind"])
        if d["unit"] != unit:
            return Verdict.refuse(710, "non-canonical unit leg refuses",
                                  f"{d['kind']} unit is {unit}")
        src = (d["from_boundary"], d["kind"])
        dst = (d["to_boundary"], d["kind"])
        if not issuing and b.books.get(src, 0) < d["quantity"]:
            return Verdict.refuse(703, "insufficient balance")
        # Commit (conservation: outside goes negative, total invariant).
        b.books[src] = b.books.get(src, 0) - d["quantity"]
        target = (d["to_boundary"] + ":reserve", d["kind"]) if reserve else dst
        b.books[target] = b.books.get(target, 0) + d["quantity"]
        if reserve and dst not in b.books:
            b.books[dst] = 0  # zero book exists; closure must disposition it
        self._consume_grant(grant)
        return Verdict.ok("conservation posting" + (" (issuance)" if issuing else ""))

    def _do_reserve_release(self, act, b):
        d = act.data
        bad, grant = self._authority(act, b, "reserve_release",
                                     d["boundary"], d["kind"])
        if bad:
            return bad
        unit = self._declared_unit(b, d["kind"])
        if unit is None or d["unit"] != unit:
            return Verdict.refuse(710, "Q55 canonical unit declared/matching")
        src = (d["boundary"] + ":reserve", d["kind"])
        if b.books.get(src, 0) < d["quantity"]:
            return Verdict.refuse(703, "insufficient reserve")
        b.books[src] -= d["quantity"]
        dst = (d["boundary"], d["kind"])
        b.books[dst] = b.books.get(dst, 0) + d["quantity"]
        self._consume_grant(grant)
        return Verdict.ok("reserve released (Q56)")

    def balance(self, board, boundary, kind):
        """Derived Reader view, never kernel truth."""
        return self.boards[board].books.get((boundary, kind), 0)

    # -- lifecycle ---------------------------------------------------------
    def _simple_authorised(self, act, b, action, commit, clause):
        bad, grant = self._authority(act, b, action)
        if bad:
            return bad
        commit()
        self._consume_grant(grant)
        return Verdict.ok(clause)

    def _do_suspend(self, act, b):
        return self._simple_authorised(
            act, b, "suspend", lambda: setattr(b, "state", "suspended"),
            f"suspend-{b.suspension_mode}")

    def _do_resume(self, act, b):
        return self._simple_authorised(
            act, b, "resume", lambda: setattr(b, "state", "open"), "resume")

    def _do_anchor(self, act, b):
        bad, grant = self._authority(act, b, "anchor")
        if bad:
            return bad
        b.clock += act.data.get("jump", 1)
        self._consume_grant(grant)
        return Verdict.ok("anchor: anchors-only clock")

    def _validate_disposition(self, b, disp):
        """Q56: disposition covers ALL books incl. zero/negative/
        reserve. With books present it is a dict {"boundary|kind": how}
        covering exactly the book keys; how in settle/transfer/
        typed-gap, plus release for reserve books (stated release).
        With no books, a bare label or empty dict suffices."""
        if not b.books:
            if disp is None or disp == {} or \
                    disp in ("settle", "transfer", "typed-gap"):
                return None
            return Verdict.refuse(706, "disposition settle/transfer/typed-gap")
        if not isinstance(disp, dict):
            return Verdict.refuse(704, "Q56 closure disposition must cover "
                                       "every book (dict boundary|kind -> how)")
        want = {f"{boundary}|{kind}" for boundary, kind in b.books}
        got = set(disp)
        if got != want:
            missing = sorted(want - got)
            extra = sorted(got - want)
            return Verdict.refuse(704, "Q56 disposition coverage incomplete",
                                  f"missing {missing} extra {extra}")
        for key in sorted(disp):
            how = disp[key]
            boundary = key.rsplit("|", 1)[0]
            if how == "release" and boundary.endswith(":reserve"):
                continue
            if how not in ("settle", "transfer", "typed-gap"):
                return Verdict.refuse(706, "disposition how settle/transfer/"
                                           "typed-gap (release: reserve only)",
                                      f"{key}={how}")
        return None

    def _commit_close(self, act, b, forced=False):
        disp = act.data.get("disposition")
        if isinstance(disp, dict):
            for key in sorted(disp):
                boundary, kind = key.rsplit("|", 1)
                if disp[key] == "typed-gap":
                    b.gaps.append(Absence("closure-gap", filler=key))
                if disp[key] == "release":
                    amount = b.books.get((boundary, kind), 0)
                    base = boundary[: -len(":reserve")]
                    b.books[(base, kind)] = b.books.get((base, kind), 0) + amount
                    b.books[(boundary, kind)] = 0
        elif disp == "typed-gap":
            b.gaps.append(Absence("closure-gap",
                                  filler=act.data.get("gap_filler")))
        b.state = "closed"
        b.forced_close = forced
        return Verdict.ok("closed" + (" forced, Reader-marked" if forced else ""))

    def _close_with_authority(self, act, b, action, forced=False):
        bad, grant = self._authority(act, b, action)
        if bad:
            return bad
        bad = self._validate_disposition(b, act.data.get("disposition"))
        if bad:
            return bad
        v = self._commit_close(act, b, forced)
        self._consume_grant(grant)
        return v

    def _do_close_offer(self, act, b):
        bad, grant = self._authority(act, b, "close_offer")
        if bad:
            return bad
        oid = act.data.get("offer_id", "offer-1")
        b.offers[oid] = {"by": act.actor, "state": "live"}
        self._consume_grant(grant)
        return Verdict.ok("offer alone does not close")

    def _live_offer(self, act, b):
        oid = act.data.get("offer_id", "offer-1")
        offer = b.offers.get(oid)
        if offer is None or offer["state"] != "live":
            return None, Verdict.refuse(706, "closure act without live offer")
        return offer, None

    def _do_close_accept(self, act, b):
        bad, grant = self._authority(act, b, "close_accept")
        if bad:
            return bad
        offer, bad = self._live_offer(act, b)
        if bad:
            return bad
        bad = self._validate_disposition(b, act.data.get("disposition"))
        if bad:
            return bad  # offer stays live; no half-apply
        offer["state"] = "accepted"
        v = self._commit_close(act, b)
        self._consume_grant(grant)
        return v

    def _do_close_refuse(self, act, b):
        bad, grant = self._authority(act, b, "close_refuse")
        if bad:
            return bad
        offer, bad = self._live_offer(act, b)
        if bad:
            return bad
        offer["state"] = "refused"
        self._consume_grant(grant)
        return Verdict.ok("closure refused, board open")

    def _do_close_carry_out(self, act, b):
        return self._close_with_authority(act, b, "close_carry_out")

    def _do_close_force(self, act, b):
        return self._close_with_authority(act, b, "close_force", forced=True)

    def _do_sever(self, act, b):
        bad, grant = self._authority(act, b, "sever")
        if bad:
            return bad
        successor = self.boards[act.data["successor"]]
        # Stage 12: profile continuity, unless profile severance is
        # explicitly declared with the genealogy (declared loss).
        if b.profile is not None and not act.data.get("profile_severance"):
            if successor.profile is None or \
                    (successor.profile_hash != b.profile_hash
                     and not successor.profile.narrower_than(b.profile)):
                return Verdict.refuse(707, "severance successor same-or-"
                                           "narrower profile, or declare "
                                           "profile_severance")
        for k, v in list(b.books.items()):
            successor.books[k] = successor.books.get(k, 0) + v
        b.books.clear()
        b.state = "severed"
        successor.genealogy = successor.genealogy + (b.bid,)
        self._consume_grant(grant)
        return Verdict.ok("severance: books transferred, genealogy declared")

    # -- seal / contact ------------------------------------------------------
    def _do_seal(self, act, b):
        bad, grant = self._authority(act, b, "seal")
        if bad:
            return bad
        act.data["seal_digest"] = self.history_digest()  # O(1), Q48
        self._consume_grant(grant)
        return Verdict.ok("seal prefix integrity (incremental chain)")

    def _do_contact(self, act, b):
        sender = self.boards[act.data["sender_board"]]
        bad, grant = self._authority(act, b, "contact",
                                     act.data.get("counterparty"),
                                     act.data.get("kind"))
        if bad:
            return bad
        if b.profile:
            bad = b.profile.pace_refusal(act.data.get("pace"))
            if bad:
                return bad
        sp, rp = sender.profile_hash, b.profile_hash
        if act.data.get("sender_profile_hash") not in (None, sp):
            return Verdict.refuse(708, "Q40 sender profile hash mismatch")
        if sp != rp:
            hom = act.data.get("homomorphism")
            if not hom or not hom.get("map") or hom.get("loss") is None:
                return Verdict.refuse(708, "Q40 homomorphism or refuse")
        self._consume_grant(grant)
        return Verdict.ok("contact admitted under receiver profile")

    # -- replay ---------------------------------------------------------------
    @classmethod
    def replay(cls, acts):
        k = cls()
        for a in acts:
            k.apply(copy.deepcopy(a))
        return k
