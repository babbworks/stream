"""STREAM gen-spec-2.1 candidate kernel. Cards 1-12 amendment 2026-12-19 staged: DIGEST-01 tagged typed digest (Card 1); sector_profile/operator_stance naming (Card 5, schemas/docs; kernel Profile class = sector profile).: 32 M=1,D=1 secondary-reachable (local, not adopted).
Secondary law: direct initiation refuses 600; kind=act citing live pending
antecedent c-1 via data.secondary_cite (in cites) closes/reverses it.

STREAM gen-spec-2 v2 lab kernel (stdlib only, proposal only).

Phase1 (2026-12-18, local, no adoption): amount-limited grants +
grant nesting, amend standing/clipping, multi-root initial grants,
request/record authority, settlement identity + records single-use,
one-place placement, all-or-nothing batches. See phase1 README.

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

F1-F6 compliance (2026-12-18, owner cards, local, no adoption):
F1 verb table/signature shapes match census-128 (in-relation m must
be typed if present); F2 CODES complete (602 added) + s1.6 order;
F3 duplicate 611 / flagged retry no-op (B2, retained); F4 posting
requires admitted boundary + grant (authority clause); F5 closed
centre vocabularies + bounded/instant deadline + genesis field list
(kernel side, retained); F6 self-consent scoped (admit-only actions,
never unbounded), anchor grant-scoped, born-empty grant bottom
(amendment 2026-12-18 sub-card 1B: empty actions and/or uses=0
mint, authorise nothing), revoke
standing granter/root (self-consent holder-granter may revoke own).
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
    "EMPTY_HISTORY_DIGEST", "act_footprint", "acts_conflict", "fold_name",
    "canonical_order", "canonical_history_digest",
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
    def secondary(self) -> bool:
        return self.m == 1 and self.d == 1

    @property
    def initiable(self) -> bool:
        return not self.secondary

    @property
    def reachable(self) -> bool:
        # All 128 reachable: 96 initiable, 32 secondary-reachable.
        return True


def coord_of(c: int) -> Coord:
    if not 0 <= c <= 127:
        raise ValueError("coordinate out of range")
    return Coord(c >> 6 & 1, c >> 5 & 1, c >> 4 & 1, c >> 3 & 1, c >> 1 & 3, c & 1)


def verb_at(c: int) -> str:
    return VERBS[c]


def _fold_ascii(value):
    """Fold A-Z only (owner law 2026-12-19): no Unicode casefold,
    so non-ASCII names refuse rather than silently merging."""
    if not isinstance(value, str):
        return value
    return value.translate(_ASCII_FOLD)


_ASCII_FOLD = str.maketrans(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")


def lookup_verb(name: str) -> int:
    """Case-insensitive name lookup (Q16); coordinate is identity.
    ASCII A-Z fold only; verb names are the header/table vocabulary,
    so the OPEN verb name itself is not a reserved-name refusal."""
    return _NAME_TO_C[_fold_ascii(name)]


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
    602: "single-use citation already settled/recorded",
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
    711: "canonical form (incl. name grammar, case-folding law)",
    712: "category law: axes/pair/equation (category layer)",
}

# Q45 total clause precedence, reconciled to spec s1.6 order (B7):
# stages run in this order, the FIRST violation is the verdict.
# Bridge compilation existence is form (clause 1) because coordinate
# and roles cannot be derived for an unlisted kind; bridge phase
# mismatch is phase (clause 7), not form. Within a stage, checks run
# in the order written in _apply / the handler; dict iteration never
# decides (coverage/missing lists are sorted before reporting).
PRECEDENCE = (
    "1 form (711 canonical/types, 600 unlisted/unmappable kind or verb, 601 seal-reverse)",
    "2 duplicate (611 exact duplicate; flagged identical retry idempotent no-op)",
    "3 coordinate (600 verb/bridge mismatch, M=1,D=1 direct initiation without secondary_cite)",
    "4 roles/typed-values/identity form (704 omission/identity, 710 typed/quantity/unit, 706 centre vocabulary, 705 anchor-jump form, 702/706 identity positions)",
    "5 stratum/derivation (701 strata leak, 500 F-tag/declared-O/GENESIS O=bottom)",
    "6 board/state (706 unknown/closed/suspended/no-resurrection/offer not live)",
    "7 phase/interval/citation (600 bridge/secondary phase mismatch, 603 end-without-begin/unresolved secondary citation, 602 single-use secondary/settlement citation, 601 secondary/settlement identity mismatch)",
    "8 bridge (compiles-or-refuses; existence at 1, phase at 7, roles at 4)",
    "9 time (705 horizon deadline; grant expiry judged in authority at effect moment)",
    "10 authority (702 no live covering grant incl. ancestor chain, 705 grant expired; in-rule C incl. F4 admitted-boundary posting; F6 revoke standing granter/root; placement; issuance)",
    "11 books (703 balance/reserve, 710 undeclared canonical unit, 704 disposition coverage)",
    "12 profile (707 params/narrower/no-profile-child/added refusals/pace promotion)",
    "13 contact (708 homomorphism/sender hash)",
)


@dataclass(frozen=True)
class Verdict:
    accepted: bool
    code: Optional[int] = None
    clause: str = ""
    detail: str = ""
    noop: bool = False   # idempotent retry: accepted, records nothing

    @classmethod
    def ok(cls, clause="accepted", noop=False):
        return cls(True, None, clause, "", noop)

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


# Card 1 (2026-12-19, DIGEST-01): spec wins -- typed digest value is
# algorithm-tagged sha256:<64 lowercase hex>; bare hex refuses 710.
# No silent normalisation: bare and tagged never compare equal.
_DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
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
            return Verdict.refuse(710, "Q53/DIGEST-01 digest value is sha256:<64 lowercase hex>; bare hex refuses")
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
        # F1 census shape: in m optional-or-explicit-open, typed if
        # present -- a bare int/str is not a typed value.
        return Verdict.refuse(710, "F1 in-relation m typed if present")
    if rel == "is":
        if m is None:
            return Verdict.refuse(704, "Q57 is-relation m required (typed value)")
        if isinstance(m, ExplicitOpen):
            return Verdict.refuse(704, "Q57 is m explicit-open refuses; use void")
        return validate_typed_value(m)
    if rel == "may":
        if m is None:
            return Verdict.refuse(704, "Q57 may m required: explicit-open "
                                       "states no bound, omission refuses")
        if isinstance(m, ExplicitOpen):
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
    # Phase1: per-act amount limit (may-relation limit, spec 8.6).
    # Defaults are OPEN for constructor compatibility with pre-Phase1
    # callers -- a declared compatibility loss, not absence-as-
    # wildcard in the spec sense: a stated limit must name its unit
    # (KU02) and kind, or validation refuses. Cumulative-allowance
    # semantics are NOT implemented; see amendment proposal.
    amount_limit: Any = OPEN
    amount_unit: Any = OPEN
    amount_kind: Any = OPEN

    def validate(self) -> Optional[Verdict]:
        for name in ("counterparty", "kind", "boundary", "uses", "expiry"):
            if getattr(self, name) is None:
                return Verdict.refuse(704, "Q23 absence-never-wildcard",
                                      f"scope.{name} omitted; explicit or OPEN required")
        for name in ("counterparty", "kind", "boundary"):
            v = getattr(self, name)
            if not isinstance(v, ExplicitOpen) and \
                    not (isinstance(v, str) and v):
                return Verdict.refuse(704, "scope identity field explicit "
                                           "string or OPEN", name)
        if not isinstance(self.uses, ExplicitOpen) and \
                not (_is_int(self.uses) and self.uses >= 0):
            return Verdict.refuse(710, "scope.uses int >= 0 or OPEN; "
                                       "zero is born-empty bottom (5.2)")
        if not isinstance(self.expiry, ExplicitOpen) and \
                not (_is_int(self.expiry) and self.expiry >= 0):
            return Verdict.refuse(710, "scope.expiry int tick >= 0 or OPEN")
        if self.amount_limit is None:
            return Verdict.refuse(704, "Q23 absence-never-wildcard",
                                  "scope.amount_limit omitted; explicit or OPEN")
        if not isinstance(self.amount_limit, ExplicitOpen):
            if not (_is_int(self.amount_limit) and self.amount_limit >= 0):
                return Verdict.refuse(710, "scope.amount_limit int >= 0 or OPEN")
            if not isinstance(self.amount_unit, str) or not self.amount_unit:
                return Verdict.refuse(704, "amount limit must name its unit "
                                           "(KU02: limit without unit refuses)")
            if self.amount_kind is None:
                return Verdict.refuse(704, "amount limit kind explicit or OPEN")
        return None

    def matches(self, counterparty, kind, boundary) -> bool:
        for want, got in ((self.counterparty, counterparty),
                          (self.kind, kind), (self.boundary, boundary)):
            if isinstance(want, ExplicitOpen):
                continue
            if _fold_ascii(want) != _fold_ascii(got):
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
        # Born-empty bottom (5.2, amendment 2026-12-18): empty actions
        # or uses_left 0 authorises nothing and is not live standing
        # for delegate/amend-by-holder either.
        return not self.revoked and bool(self.actions) and \
            (self.uses_left is None or self.uses_left > 0)

    def covers(self, action, counterparty=None, kind=None, boundary=None,
               clock=None, ignore_expiry=False):
        if not self.live:
            return False
        if clock is not None and not ignore_expiry and self.scope.expired_at(clock):
            return False
        if OPEN not in self.actions and _fold_ascii(action) not in \
                {_fold_ascii(a) for a in self.actions}:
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
        # Case-folding law: profile/sector name, author, schema keys
        # and added-refusal names fold before hashing; version,
        # parent hashes, supersedes and vector ids are exact, and a
        # schema unit value is exact (units exception).
        schema = {}
        for key, spec in (self.schema or {}).items():
            if isinstance(spec, dict):
                spec = {k: (_fold_ascii(v) if k == "type" else v)
                        for k, v in spec.items()}
            schema[_fold_ascii(key)] = spec
        promotions = []
        for promo in self.promotions:
            promo = dict(promo)
            if isinstance(promo.get("field"), str):
                promo["field"] = _fold_ascii(promo["field"])
            promotions.append(promo)
        return {"name": _fold_ascii(self.name), "version": self.version,
                "author": _fold_ascii(self.author),
                "schema": schema, "parents": list(self.parents),
                "promotions": promotions,
                "added_refusals": [_fold_ascii(x)
                                   for x in self.added_refusals],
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
            if _fold_ascii(p.get("field")) == "pace" and not _is_int(p.get("bound")) and \
                    not isinstance(p.get("bound"), float):
                return Verdict.refuse(707, "Q39 pace promotion needs numeric bound")
        if (self.added_refusals or self.promotions) and not self.vectors:
            return Verdict.refuse(707, "Q41 conformance vectors required")
        # Added refusals are evaluated, never decorative: unknown names
        # refuse; "pace" requires a pace promotion bound to evaluate.
        for raw_name in self.added_refusals:
            name = _fold_ascii(raw_name)
            if name not in KNOWN_ADDED_REFUSALS:
                return Verdict.refuse(707, "added refusal unmappable in kernel", name)
            if name == "pace" and not any(_fold_ascii(p.get("field")) == "pace"
                                          for p in self.promotions):
                return Verdict.refuse(707, "added refusal pace without bound")
        return None

    def check_params(self, params: dict) -> Optional[Verdict]:
        params = {_fold_ascii(k): v for k, v in (params or {}).items()}
        schema = {_fold_ascii(k): v for k, v in self.schema.items()}
        for name, spec in schema.items():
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
            if name not in schema:
                return Verdict.refuse(707, "Q38 undeclared parameter", name)
        return None

    def narrower_than(self, parent: "Profile") -> bool:
        """Q37 same-or-narrower, mechanically sound subset (2026-12-18
        holes fix): child schema keys exactly parent's (a new dimension
        accepts openings parent refuses as undeclared); per parameter
        type/unit identical, open_ok only if parent permits, a parent
        bound may only tighten and may never be omitted, a child may
        add a bound where parent had none; added refusals superset;
        every parent promotion retained with bound no wider (pace)."""
        if parent.hash not in self.parents:
            return False
        if not {_fold_ascii(x) for x in parent.added_refusals} <= \
                {_fold_ascii(x) for x in self.added_refusals}:
            return False
        child_schema = {_fold_ascii(k): v for k, v in self.schema.items()}
        parent_schema = {_fold_ascii(k): v for k, v in parent.schema.items()}
        if set(child_schema) != set(parent_schema):
            return False
        for name, ps in parent_schema.items():
            cs = child_schema.get(name)
            if not isinstance(cs, dict) or not isinstance(ps, dict):
                return False
            if _fold_ascii(cs.get("type", "int")) != \
                    _fold_ascii(ps.get("type", "int")):
                return False
            if cs.get("unit") != ps.get("unit"):
                return False
            if cs.get("open_ok") and not ps.get("open_ok"):
                return False
            if "min" in ps and ("min" not in cs or cs["min"] < ps["min"]):
                return False
            if "max" in ps and ("max" not in cs or cs["max"] > ps["max"]):
                return False
            # unknown schema keys must match exactly: an unrecognised
            # key is not a tightening the kernel can verify.
            for key in set(ps) | set(cs):
                if key in ("type", "unit", "open_ok", "min", "max"):
                    continue
                if cs.get(key) != ps.get(key):
                    return False
        for pp in parent.promotions:
            match = [cp for cp in self.promotions
                     if _fold_ascii(cp.get("field")) ==
                     _fold_ascii(pp.get("field"))]
            if not match:
                return False
            pb, cb = pp.get("bound"), match[0].get("bound")
            if isinstance(pb, (int, float)) and not isinstance(pb, bool):
                if not isinstance(cb, (int, float)) or isinstance(cb, bool) \
                        or cb > pb:
                    return False
            elif cb != pb:
                return False
        return True

    def pace_refusal(self, pace) -> Optional[Verdict]:
        """Evaluate pace promotion / added refusal (Q39)."""
        if pace is None:
            return None
        for p in self.promotions:
            if _fold_ascii(p.get("field")) == "pace" and pace > p.get("bound", float("inf")):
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
        # Case-folding law (owner, 2026-12-19): names fold A-Z
        # BEFORE canonicalisation/digest, so case twins are the
        # same act. Folding is canonicalisation, not mutation: the
        # submitted Act object is never changed in place; a folded
        # copy is canonicalised. Units, digests/citations, grant
        # ids and text (purpose/note/reason) stay exact.
        # idempotent_retry is submission metadata, not act identity:
        # a flagged retry of an unflagged original is the same act.
        try:
            folded = _fold_act(self, validate=False)
        except Exception:
            folded = self
        data = folded.data
        if isinstance(data, dict) and "idempotent_retry" in data:
            data = {k: v for k, v in data.items()
                    if k != "idempotent_retry"}
        phase = folded.phase.value if isinstance(folded.phase, Phase) \
            else folded.phase
        stratum = folded.stratum.value \
            if isinstance(folded.stratum, Stratum) else folded.stratum
        return {"kind": folded.kind, "actor": folded.actor,
                "board": folded.board,
                "c": compiled_coordinate(folded), "phase": phase,
                "stratum": stratum, "roles": folded.roles,
                "grant": folded.grant_id, "cites": list(folded.cites),
                "declared_o": folded.declared_o, "reason": folded.reason,
                "data": data}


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
    # Category bridge kinds (lab proposal, nothing adopted). They
    # compile here -- coordinate + phase + roles + grant action --
    # and are effected only by the category layer; the plain kernel
    # refuses them named (712) rather than inventing category state.
    "post_pair": Bridge("CREDIT", Phase.INSTANT, "post",
                        (("s", "actor"), ("o", "data.boundary"),
                         ("k", "const:category-pair"), ("m", "data.legs")),
                        "CREDIT coordinate reused as post, kind "
                        "distinguishes; two-or-more debit-positive legs "
                        "at one boundary in data.legs, derived pair "
                        "record in data.pair; debit-positive convention "
                        "assumed, owner decision pending"),
    "define_kind": Bridge("DECLARE", Phase.INSTANT, "define_kind",
                          (("s", "actor"), ("o", "board"),
                           ("k", "data.name"), ("m", "const:void")),
                          "kind unit/axes in data (axes dict, or explicit "
                          "null = uncategorized); derived category in "
                          "data.category"),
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

# Kernel built-in kinds (owner decision 2026-12-19, KIND-02):
# synthesized by bridge compilation at const:k sites -- revoke/
# amend_grant (grant), auto_accept (admit), post_pair
# (category-pair), close_offer/accept/carry_out/force (close),
# anchor (clock). Auto-declared in every genesis/initiate opening
# unit table: no board-creation friction, no hidden exemption --
# they are declared kinds, listed in board units, and redefining
# one refuses like any declared kind. Service kinds are NOT
# built-ins; they are opt-in per board template/profile.
# Census of other synthesized k sources, not kind references:
# grant/delegate k=data.actions is the action vocabulary (set-
# valued), initiate k=data.parent is a board identity. Neither
# is checked against declared kinds; grant scope.kind IS a kind
# reference and must be declared (712 otherwise).
BUILTIN_KINDS = {"grant": "unit", "admit": "unit",
                 "category-pair": "unit", "close": "unit",
                 "clock": "unit"}

# -- case-folding law (owner cards, 2026-12-19; issue #185) -----------
# (1) Names fold A-Z before canonicalisation/digest: case twins are
#     the same act (611 / flagged-retry no-op). Declared break for
#     mixed-case logs. (2) Closed lowercase ASCII grammar: fold A-Z,
#     refuse non-ASCII / outside-grammar in name positions; units and
#     header alphabet exact. (3) Two tiers: core segment
#     [a-z][a-z0-9]*([-_][a-z0-9]+)*, 1-32 chars; colon/slash only as
#     composition (outside:<name> boundary prefix, path-id segments).
# Refusal code 711 (canonical form, clause 1): the grammar is a
# canonical-form law judged before duplicate/coordinate, exactly
# where PRECEDENCE already puts 711; 710 stays quantity/unit/typed
# value (so unit KG still refuses 710, not 711), 704 stays omission.
# The typed OPEN sentinel is not a name: "open" is reserved in core
# name positions (any case), so case never decides legality. The
# wildcard "*" is outside the grammar and refuses 711 as a grant
# action (absence-as-wildcard is already refused law).
_NAME_CORE_RE = re.compile(r"^[a-z][a-z0-9]*([-_][a-z0-9]+)*$")
_NAME_VERSION_RE = re.compile(r"^v?[0-9]+$")


class _NameRefusal(Exception):
    pass


def fold_name(value, form="core"):
    """Fold one name A-Z and check the closed grammar. Raises
    _NameRefusal on non-ASCII / outside-grammar / reserved OPEN.
    form: core | boundary (core or outside:<core>) | path
    (segment(/segment-or-version)+, <=64) | vocab (fold only;
    the closed-vocabulary check that owns the field refuses)."""
    if not isinstance(value, str) or not value:
        raise _NameRefusal(f"name is a non-empty string: {value!r}")
    folded = _fold_ascii(value)
    if folded == "open" and form in ("core", "boundary"):
        raise _NameRefusal("open is reserved; explicit-open is typed")
    if form == "vocab":
        return folded
    if form == "boundary" and folded.startswith("outside:"):
        rest = folded[len("outside:"):]
        if len(rest) > 32 or not _NAME_CORE_RE.match(rest):
            raise _NameRefusal(f"boundary outside grammar: {value!r}")
        return folded
    if form == "path":
        parts = folded.split("/")
        if len(folded) > 64 or not parts or any(
                len(part) > 32 or not (_NAME_CORE_RE.match(part)
                                       or _NAME_VERSION_RE.match(part))
                for part in parts):
            raise _NameRefusal(f"path-id outside grammar: {value!r}")
        return folded
    if len(folded) > 32 or not _NAME_CORE_RE.match(folded):
        raise _NameRefusal(f"name outside grammar "
                           f"[a-z][a-z0-9]*([-_][a-z0-9]+)* 1-32: {value!r}")
    return folded


def _fold_value(value, form="core", validate=True):
    if not isinstance(value, str) or not value:
        return value  # OPEN sentinel / None / numbers: form checks own it
    if not validate:
        return value if value == "OPEN" else _fold_ascii(value)
    return fold_name(value, form)


def _fold_actions(actions, validate=True):
    if isinstance(actions, (set, frozenset, list, tuple)):
        folded = [_fold_value(a, "core", validate) for a in actions]
        return type(actions)(folded)
    return actions


def _fold_placement(placement, validate=True):
    if isinstance(placement, (set, frozenset, list, tuple)):
        folded = [_fold_value(p, "vocab", validate) for p in placement]
        return type(placement)(folded)
    return placement


def _fold_scope(scope, validate=True):
    if isinstance(scope, Scope):
        scope.counterparty = _fold_value(scope.counterparty,
                                         "boundary", validate)
        scope.kind = _fold_value(scope.kind, "core", validate)
        scope.boundary = _fold_value(scope.boundary, "boundary", validate)
        scope.amount_kind = _fold_value(scope.amount_kind, "core", validate)
        # amount_unit exact: units exception.
    return scope


def _fold_profile(profile, validate=True):
    if isinstance(profile, Profile):
        profile.name = _fold_value(profile.name, "path", validate)
        profile.author = _fold_value(profile.author, "core", validate)
        if isinstance(profile.schema, dict):
            schema = {}
            for key, spec in profile.schema.items():
                folded_key = _fold_value(key, "core", validate)
                if validate and folded_key in schema:
                    raise _NameRefusal(
                        f"duplicate schema name after fold: {key!r}")
                if isinstance(spec, dict) and "type" in spec:
                    spec = dict(spec)
                    spec["type"] = _fold_value(spec["type"], "vocab",
                                               validate)
                    # spec["unit"] exact: units exception.
                schema[folded_key] = spec
            profile.schema = schema
        profile.added_refusals = tuple(
            _fold_value(x, "core", validate)
            for x in profile.added_refusals)
        promotions = []
        for promo in profile.promotions:
            if isinstance(promo, dict) and "field" in promo:
                promo = dict(promo)
                promo["field"] = _fold_value(promo["field"], "core",
                                             validate)
            promotions.append(promo)
        profile.promotions = tuple(promotions)
        # version / parents (hashes) / supersedes / vectors exact.
    return profile


def _fold_grant_spec(spec, validate=True):
    if isinstance(spec, dict):
        if "holder" in spec:
            spec["holder"] = _fold_value(spec["holder"], "core", validate)
        if "actions" in spec:
            spec["actions"] = _fold_actions(spec["actions"], validate)
        if "scope" in spec:
            spec["scope"] = _fold_scope(spec["scope"], validate)
        if "placement" in spec:
            spec["placement"] = _fold_placement(spec["placement"],
                                                validate)
    return spec


def _fold_name_keyed(mapping, value_form=None, validate=True):
    """Dict keyed by names (units kind->unit, placement kind->level,
    params): keys fold+validate, duplicate-after-fold refuses;
    values fold only when value_form is given (units stay exact)."""
    if not isinstance(mapping, dict):
        return mapping
    out = {}
    for key, value in mapping.items():
        folded_key = _fold_value(key, "core", validate) \
            if isinstance(key, str) else key
        if validate and folded_key in out:
            raise _NameRefusal(f"duplicate name after fold: {key!r}")
        out[folded_key] = _fold_value(value, value_form, validate) \
            if value_form else value
    return out


# Data fields by name form. Anything not listed (purpose, note,
# reason, unit, amount_unit, target_grant, citations, digests,
# profile_hash, convention, gap_filler, target) is text / exact id
# and is never folded.
_DATA_CORE = frozenset({
    "holder", "member", "owner", "parent", "successor", "sender_board",
    "kind", "name", "action", "key", "offer_id", "auto_accept_member",
    "amount_kind", "category", "pace", "facet", "topic", "sensitivity",
    "sector", "profile_name", "src"})
_DATA_BOUNDARY = frozenset({"from_boundary", "to_boundary", "boundary",
                            "counterparty"})
_DATA_VOCAB = frozenset({"horizon", "reason_relation",
                         "suspension_mode", "disposition"})
_DATA_PATH = frozenset({"service"})


def _fold_data(data, validate=True):
    if not isinstance(data, dict):
        return data
    for field in list(data):
        value = data[field]
        if field in _DATA_CORE:
            data[field] = _fold_value(value, "core", validate)
        elif field in _DATA_BOUNDARY:
            data[field] = _fold_value(value, "boundary", validate)
        elif field in _DATA_PATH:
            data[field] = _fold_value(value, "path", validate)
        elif field == "horizon" or field in _DATA_VOCAB - {"disposition"}:
            data[field] = _fold_value(value, "vocab", validate)
        elif field == "actions":
            data[field] = _fold_actions(value, validate)
        elif field == "placement":
            # Opening placement is kind->level; grant placement is a
            # set of levels or OPEN. Both fold, by shape.
            data[field] = _fold_name_keyed(value, "vocab", validate) \
                if isinstance(value, dict) else \
                _fold_placement(value, validate)
        elif field == "scope":
            data[field] = _fold_scope(value, validate)
        elif field == "units":
            data[field] = _fold_name_keyed(value, None, validate)
        elif field == "params":
            data[field] = _fold_name_keyed(value, None, validate)
        elif field == "owner_grant":
            data[field] = _fold_grant_spec(value, validate)
        elif field == "initial_grants" and isinstance(value, (list, tuple)):
            data[field] = [_fold_grant_spec(ig, validate) for ig in value]
        elif field == "profile":
            data[field] = _fold_profile(value, validate)
        elif field == "profiles" and isinstance(value, (list, tuple)):
            data[field] = [_fold_profile(p, validate) for p in value]
        elif field == "genealogy":
            if isinstance(value, str):
                data[field] = _fold_value(value, "core", validate)
            elif isinstance(value, (list, tuple)):
                data[field] = type(value)(
                    _fold_value(x, "core", validate) for x in value)
        elif field == "legs" and isinstance(value, (list, tuple)):
            legs = []
            for leg in value:
                if isinstance(leg, (list, tuple)) and leg:
                    leg = [_fold_value(leg[0], "core", validate)] + \
                        list(leg[1:])
                legs.append(leg)
            data[field] = legs
        elif field == "axes" and isinstance(value, dict):
            data[field] = {k: _fold_value(v, "vocab", validate)
                           if k in ("persistence", "sign", "claim") else v
                           for k, v in value.items()}
        elif field == "disposition":
            if isinstance(value, str):
                data[field] = _fold_value(value, "vocab", validate)
            elif isinstance(value, dict):
                # Keys are composite book keys "boundary|kind"; a
                # reserve book key carries the derived ":reserve"
                # suffix, which is composition, not a submitted name.
                out = {}
                for key, how in value.items():
                    if isinstance(key, str) and "|" in key:
                        boundary, kind = key.rsplit("|", 1)
                        reserve = boundary.endswith(":reserve")
                        if reserve:
                            boundary = boundary[:-len(":reserve")]
                        boundary = _fold_value(boundary, "boundary",
                                               validate)
                        kind = _fold_value(kind, "core", validate)
                        key = boundary + (":reserve" if reserve else "") \
                            + "|" + kind
                    if validate and key in out:
                        raise _NameRefusal(
                            f"duplicate disposition book after fold: {key!r}")
                    out[key] = _fold_value(how, "vocab", validate)
                data[field] = out
        elif field == "pending_disposition" and isinstance(value, dict):
            # Keys are antecedent digests: exact. Values are how-vocab.
            data[field] = {k: _fold_value(v, "vocab", validate)
                           for k, v in value.items()}
        elif field in ("claimed_pair", "pair") and isinstance(value, dict):
            pair = dict(value)
            for sub, form in (("board", "core"), ("boundary", "boundary"),
                              ("class", "core"), ("mode", "vocab"),
                              ("reason", "core")):
                if sub in pair:
                    pair[sub] = _fold_value(pair[sub], form, validate)
            if isinstance(pair.get("legs"), (list, tuple)):
                pair["legs"] = [
                    [_fold_value(leg[0], "core", validate)] + list(leg[1:])
                    if isinstance(leg, (list, tuple)) and leg else leg
                    for leg in pair["legs"]]
            if isinstance(pair.get("categories"), (list, tuple)):
                pair["categories"] = [
                    _fold_value(c, "core", validate)
                    for c in pair["categories"]]
            # pair["code"] / pair["convention"] exact.
            data[field] = pair
        elif field == "facets" and isinstance(value, dict):
            data[field] = _fold_name_keyed(value, "core", validate)
    return data


_ROLE_BOUNDARY = frozenset({"s", "o"})
_ROLE_CORE = frozenset({
    "k", "src", "member", "for", "holder", "owner", "boundary_owner",
    "destination_owner", "to_owner", "noted_owner", "beneficiary",
    "facet", "topic", "service", "sensitivity"})


def _fold_roles(roles, validate=True):
    if not isinstance(roles, dict):
        return roles
    out = {}
    for key, value in roles.items():
        folded_key = _fold_value(key, "core", validate) \
            if isinstance(key, str) else key
        if validate and folded_key in out:
            raise _NameRefusal(f"duplicate role after fold: {key!r}")
        if folded_key in _ROLE_BOUNDARY:
            # A digest subject (facet-assertion s = capture digest)
            # is exact tier, not a name: never folded/grammar-judged.
            if not (isinstance(value, str) and re.fullmatch(
                    r"(sha256:)?[0-9a-f]{64}", value)):
                value = _fold_value(value, "boundary", validate)
        elif folded_key in _ROLE_CORE:
            value = _fold_value(value, "core", validate)
        elif folded_key == "m" and isinstance(value, dict) \
                and "type" in value:
            # Typed-value type is closed vocabulary and folds; the
            # value itself (text/enum/digest) is exact content.
            value = dict(value)
            value["type"] = _fold_value(value["type"], "vocab", validate)
        out[folded_key] = value
    return out


def _fold_act(act, validate=True):
    """Folded copy of an act; the submitted object is never mutated
    (immutability amendment: folding is canonicalisation). With
    validate=True a grammar refusal raises _NameRefusal; with
    validate=False folding is best-effort for canonical/digest of
    an act that apply() would refuse anyway."""
    folded = copy.deepcopy(act)
    folded.kind = _fold_value(folded.kind, "core", validate)
    folded.actor = _fold_value(folded.actor, "core", validate)
    folded.board = _fold_value(folded.board, "core", validate)
    if isinstance(folded.verb, str):
        # Verb table spelling is uppercase; coordinate is identity,
        # so this only normalises the recorded spelling.
        folded.verb = _fold_ascii(folded.verb).upper()
    if isinstance(folded.phase, str):
        folded.phase = {p.name.lower(): p for p in Phase}.get(
            _fold_ascii(folded.phase), folded.phase)
    if isinstance(folded.stratum, str):
        folded.stratum = {s.value: s for s in Stratum}.get(
            _fold_ascii(folded.stratum), folded.stratum)
    folded.roles = _fold_roles(folded.roles, validate)
    folded.data = _fold_data(folded.data, validate)
    # grant_id / cites / declared_o / reason exact (ids, digests, text).
    return folded




def compiled_coordinate(act: Act) -> Optional[int]:
    """Bridge-compiled coordinate (Q46). None if unmappable/verb absent."""
    bridge = BRIDGE.get(_fold_ascii(act.kind))
    if bridge is None:
        return act.coordinate if act.verb is not None else None
    if bridge.verb is not None:
        return lookup_verb(bridge.verb)
    return act.coordinate


def derive_o(act: Act, owner_boundary: str) -> Optional[int]:
    """d-113 effect-location O. None for GENESIS (O=bottom) or
    unresolvable principal (caller refuses when O was declared)."""
    if _fold_ascii(act.kind) == "genesis":
        return None
    r = act.roles
    c = compiled_coordinate(act)
    rel = RELATIONS[coord_of(c).r] if c is not None else None
    principal = None
    if _fold_ascii(act.kind) in ("grant", "delegate", "auto_accept") or rel == "may":
        principal = r.get("for") or r.get("beneficiary") or r.get("holder") \
            or act.data.get("holder")
    elif act.verb and isinstance(act.verb, str) and _fold_ascii(act.verb) == "note":
        principal = r.get("noted_owner")
    elif rel == "to":
        principal = r.get("destination_owner") or r.get("to_owner") \
            or act.data.get("destination_owner")
    elif rel == "is":
        principal = r.get("owner")
    elif rel == "in":
        # G2 (spec 2.5): member first -- effect lands on member's
        # standing; boundary owner only when no member named.
        principal = r.get("member") or r.get("boundary_owner")
    # G2: no generic fallback. A principal not read from the
    # relation's named role source is unresolvable (500), never
    # guessed from actor or a generic principal field.
    if principal is None:
        return None
    return 0 if _fold_ascii(principal) == _fold_ascii(owner_boundary) else 1


# -- canonical reorder / history digest (amendment 2026-12-18, card 2) --
# Owner ruling: canonical reorder of independent acts is LAW; the
# history digest is computed over the canonical order, not arrival
# order. Definitions (spec 10.1a, normative):
#
# Footprint: each RECORDED act has a read set and a write set over
# named resources, derived only from the recorded history itself
# (the act's canonical form plus the opening/mint acts in the same
# history that fix board deadlines and grant uses/expiry/parentage).
# No wall clock, no arrival index, no implementation state enters.
# Unknown/unresolvable context degrades conservatively (finite uses,
# clock read, sentinel conflict), never optimistically.
#
# Conflict: acts conflict iff one writes a resource the other reads
# or writes, with "*" matching any component. Write/write on
# append/set-add resources (history-all, bookkeys, member, clock)
# commutes and is not a conflict; a READ of one of those against a
# write still conflicts (seal reads history-all; closure reads
# bookkeys; posting reads member admission; expiry/horizon read
# clock). Independent = no conflict. The criterion is sufficient,
# not necessary: some conflicting pairs commute in fact and are
# nevertheless ordered (declared loss, CANON-01).
#
# Dependency DAG: edge earlier->later (arrival) for every conflicting
# pair. Canonical order = lexicographically smallest topological
# order, tie-break (act_digest, canonical_bytes). Histories related
# by independent adjacent swaps have the same nodes and the same
# conflict edges, hence the same canonical order and digest.
# Dependent relative order is never changed by the sort.
#
# Digest: H0 = sha256(b"stream:canonical-history:v1:empty");
# Hi = sha256(bytes.fromhex(H(i-1)) + canonical_bytes(act_i)) over
# canonical order. Arrival order of independent acts is therefore
# NOT attested by the digest (owner-accepted cost, card 2 option A);
# the log itself still records arrival sequence for replay/audit.
_CANON_APPEND = frozenset({"history-all", "bookkeys", "member", "clock"})
_LIFECYCLE_WRITE = frozenset({"suspend", "resume", "close_accept",
                              "close_carry_out", "close_force", "sever"})


def _canon_context(history, derived=None):
    """Board deadlines + grant uses/expiry/parentage from the recorded
    opening/mint acts in `history` itself. Deterministic in the set
    of recorded acts; arrival order does not change the result
    (a gid/board is minted/opened by exactly one recorded act)."""
    boards, grants = {}, {}
    derived = derived or {}
    for a in [_fold_act(x, validate=False) for x in history]:
        d = dict(a.data) if isinstance(a.data, dict) else {}
        rec = derived.get(act_digest(a), {})
        d.update({k: v for k, v in rec.items() if k != "covering_grant"})
        if a.kind in ("genesis", "initiate"):
            boards[a.board] = d.get("horizon_deadline")
            og = d.get("owner_grant") or {}
            gid = d.get("owner_grant_created")
            if gid:
                sc = og.get("scope")
                grants[gid] = {"uses": getattr(sc, "uses", None),
                               "expiry": getattr(sc, "expiry", None),
                               "parent": None}
            created = d.get("initial_grants_created") or []
            for ig, igid in zip(d.get("initial_grants", []) or [], created):
                sc = ig.get("scope")
                grants[igid] = {"uses": getattr(sc, "uses", None),
                                "expiry": getattr(sc, "expiry", None),
                                "parent": None}
        elif a.kind in ("grant", "delegate", "auto_accept"):
            gid = d.get("grant_created")
            if gid:
                sc = d.get("scope")
                grants[gid] = {"uses": getattr(sc, "uses", None),
                               "expiry": getattr(sc, "expiry", None),
                               "parent": rec.get("covering_grant", a.grant_id)}
    return {"boards": boards, "grants": grants}


def _grant_chain(gid, ctx):
    out, seen = [], set()
    while gid is not None and gid not in seen:
        seen.add(gid)
        out.append(gid)
        info = ctx["grants"].get(gid)
        gid = info.get("parent") if info else None
    return out


def act_footprint(act, ctx=None, derived_record=None):
    """(reads, writes) resource sets for a recorded act (spec 10.1a).
    `ctx` from _canon_context(history); without it, conservative."""
    if ctx is None:
        ctx = {"boards": {}, "grants": {}}
    act = _fold_act(act, validate=False)
    R, W = set(), set()
    b = act.board
    d = dict(act.data) if isinstance(act.data, dict) else {}
    if derived_record:
        d.update({k: v for k, v in derived_record.items()
                  if k != "covering_grant"})
    roles = act.roles if isinstance(act.roles, dict) else {}
    try:
        dig = act_digest(act)
    except Exception:
        return {("*",)}, {("*",)}
    R.add(("seen", dig)); W.add(("seen", dig))
    W.add(("history", dig)); W.add(("history-all",))
    if act.kind not in BRIDGE:
        R.add(("*",)); W.add(("*",))
        return R, W
    record_only = act.kind in ("act", "begin", "end") and (
        act.phase == Phase.SAMPLE or act.stratum != Stratum.ENACTED)
    for cite in act.cites or ():
        R.add(("history", cite))
    for key in ("secondary_cite", "settles", "records", "projection_cite"):
        tgt = d.get(key)
        if isinstance(tgt, str):
            R.add(("history", tgt))
            if key != "projection_cite" and not record_only:
                W.add(("claim", tgt))
            if key == "secondary_cite":
                R.add(("pending", b, tgt))
                if not record_only:
                    W.add(("pending", b, tgt))
    if act.kind in ("genesis", "initiate"):
        if act.kind == "initiate":
            parent = d.get("parent")
            R |= {("board-state", parent), ("profile", parent)}
        owner = d.get("owner", act.actor)
        W |= {("board-state", b), ("profile", b), ("clock", b),
              ("registry", b, owner), ("member", b, owner),
              ("gid-counter",)}
        if d.get("owner_grant_created"):
            W.add(("grant", d["owner_grant_created"]))
        for ig in d.get("initial_grants", []) or []:
            W.add(("registry", b, ig.get("holder")))
            W.add(("member", b, ig.get("holder")))
        for igid in d.get("initial_grants_created", []) or []:
            W.add(("grant", igid))
        units = d.get("units") or {}
        if isinstance(units, dict):
            for _kn in units:
                W.add(("kind", b, _kn))
        for _kn in BUILTIN_KINDS:
            W.add(("kind", b, _kn))
    else:
        R |= {("board-state", b), ("profile", b)}
    # KIND-01 audit fix: any explicit kind reference reads the
    # declaration resource, record-only included, so canonical
    # order never puts a use before its define_kind/opening.
    _refs = []
    if roles.get("k"):
        _refs.append(roles["k"])
    if d.get("kind"):
        _refs.append(d["kind"])
    for _leg in d.get("legs") or []:
        if isinstance(_leg, (list, tuple)) and _leg:
            _refs.append(_leg[0])
    _scope = d.get("scope")
    if isinstance(_scope, Scope):
        for _v in (_scope.kind, _scope.amount_kind):
            if isinstance(_v, str):
                _refs.append(_v)
    for _ref in _refs:
        if act.kind == "define_kind" and _ref == d.get("name"):
            continue
        R.add(("kind", b, _ref))
    if record_only:
        # Clause-7 exit: judged on form/coordinate/phase/citation and
        # board existence; effects nothing, consumes no use.
        c = compiled_coordinate(act)
        if c is not None and coord_of(c).secondary and \
                act.phase == Phase.END:
            R.add(("interval", b, d.get("secondary_cite")))
        return R, W
    # Authority (enacted, non-genesis): registry search, covering grant
    # + ancestors, finite-use consumption, clock via deadline/expiry.
    if act.kind != "genesis":
        auth_board = d.get("parent") if act.kind == "initiate" else b
        R.add(("registry", auth_board, act.actor))
        deadline = ctx["boards"].get(auth_board, "unknown")
        if deadline == "unknown" or _is_int(deadline):
            R.add(("clock", auth_board))
        covering = (derived_record or {}).get("covering_grant",
                                              act.grant_id)
        if covering is not None:
            for gid in _grant_chain(covering, ctx):
                R.add(("grant", gid)); R.add(("grant-subtree", gid))
                info = ctx["grants"].get(gid)
                if info is None or _is_int(info.get("expiry")):
                    R.add(("clock", auth_board))
            info = ctx["grants"].get(covering)
            if info is None or _is_int(info.get("uses")):
                W.add(("uses", covering))
        else:
            # No recorded covering grant (e.g. self-consent revoke,
            # member-side auto-accept): authority search outcome is
            # registry-dependent; clock conservatively read.
            R.add(("clock", auth_board))
    k = act.kind
    if k in ("grant", "delegate", "auto_accept"):
        holder = d.get("holder") or roles.get("holder") or roles.get("for")
        if k == "auto_accept":
            holder = d.get("auto_accept_member") or holder or \
                d.get("member") or act.actor
        W |= {("registry", b, holder), ("gid-counter",)}
        if d.get("grant_created"):
            W.add(("grant", d["grant_created"]))
    elif k == "revoke":
        W.add(("grant", d.get("target_grant")))
        R.add(("grant", d.get("target_grant")))
    elif k == "amend_grant":
        tgt = d.get("target_grant")
        R.add(("grant", tgt)); W.add(("grant", tgt))
        W.add(("uses", tgt)); W.add(("grant-subtree", tgt))
    elif k == "admit":
        member = d.get("member") or roles.get("member") or roles.get("s")
        W.add(("member", b, member))
        R.add(("registry", b, member))  # auto-accept search
        prov = d.get("admission_provenance")
        if isinstance(prov, str) and prov.startswith("auto:"):
            auto_gid = prov[5:]
            R.add(("grant", auto_gid))
            info = ctx["grants"].get(auto_gid)
            if info is None or _is_int(info.get("uses")):
                W.add(("uses", auto_gid))
    elif k in ("post", "reserve"):
        frm, to, kind = d.get("from_boundary"), d.get("to_boundary"), d.get("kind")
        W.add(("book", b, frm, kind))
        W.add(("book", b, (to + ":reserve") if k == "reserve"
               and isinstance(to, str) else to, kind))
        if k == "reserve":
            W.add(("book", b, to, kind))
        W.add(("bookkeys", b))
        R.add(("kind", b, kind)); R.add(("placement-level", b, kind))
        for bd in (frm, to):
            if isinstance(bd, str) and not bd.startswith("outside:"):
                R.add(("member", b, bd))
    elif k == "reserve_release":
        W.add(("book", b, str(d.get("boundary")) + ":reserve", d.get("kind")))
        W.add(("book", b, d.get("boundary"), d.get("kind")))
        R.add(("kind", b, d.get("kind")))
        if isinstance(d.get("boundary"), str):
            R.add(("member", b, d["boundary"]))
    elif k == "post_pair":
        for leg in d.get("legs", []) or []:
            if isinstance(leg, (list, tuple)) and len(leg) == 2:
                W.add(("book", b, d.get("boundary"), leg[0]))
                R.add(("kind", b, leg[0]))
        W.add(("bookkeys", b))
        if isinstance(d.get("boundary"), str):
            R.add(("member", b, d["boundary"]))
    elif k == "define_kind":
        W.add(("kind", b, d.get("name")))
    elif k == "anchor":
        W.add(("clock", b))
    elif k == "seal":
        R.add(("history-all",))  # seal_digest binds whole prefix
    elif k == "contact":
        R.add(("board-state", d.get("sender_board")))
        R.add(("profile", d.get("sender_board")))
    elif k in _LIFECYCLE_WRITE:
        W.add(("board-state", b))
        if k.startswith("close_") or k == "sever":
            R.add(("bookkeys", b)); R.add(("book", b, "*", "*"))
            R.add(("pending", b, "*")); W.add(("pending", b, "*"))
            W.add(("gaps", b)); W.add(("offer", b, "*"))
        if k == "sever":
            succ = d.get("successor")
            R.add(("board-state", succ))
            W.add(("book", succ, "*", "*")); W.add(("bookkeys", succ))
            W.add(("grant", "*"))  # admit grants revoked board-wide
    elif k == "close_offer":
        W.add(("offer", b, d.get("offer_id", "offer-1")))
    elif k == "close_refuse":
        R.add(("offer", b, d.get("offer_id", "offer-1")))
        W.add(("offer", b, d.get("offer_id", "offer-1")))
    elif k in ("act", "begin", "end"):
        c = compiled_coordinate(act)
        if c is not None:
            co = coord_of(c)
            rel = RELATIONS[co.r]
            if co.secondary:
                if act.phase == Phase.BEGIN:
                    W.add(("interval", b, d.get("secondary_cite")))
                elif act.phase == Phase.END:
                    R.add(("interval", b, d.get("secondary_cite")))
                    W.add(("interval", b, d.get("secondary_cite")))
                    W.add(("pending", b, "*"))
                else:
                    W.add(("pending", b, "*"))
                if rel == "to" and act.phase != Phase.BEGIN:
                    W.add(("gaps", b))
                if rel == "may" and d.get("target_grant"):
                    R.add(("grant", d["target_grant"]))
                    W.add(("grant", d["target_grant"]))
            else:
                if co.m == 1 and co.d == 0 and act.phase in (
                        Phase.INSTANT, Phase.BEGIN):
                    W.add(("pending", b, dig))
                    if rel == "is":
                        W.add(("assertion", b, roles.get("s"),
                               roles.get("k")))
                if rel == "in" and roles.get("k") is not None:
                    R.add(("placement", b, roles.get("s")))
                    W.add(("placement", b, roles.get("s")))
                if act.phase in (Phase.BEGIN, Phase.END):
                    key = d.get("key") or (act.actor, c)
                    R.add(("interval", b, str(key)))
                    W.add(("interval", b, str(key)))
                    if act.phase == Phase.END:
                        W.add(("pending", b, "*"))
    return R, W


def _res_match(x, y):
    return len(x) == len(y) and all(
        a == b or a == "*" or b == "*" for a, b in zip(x, y))


def _footprints_conflict(fa, fb):
    ra, wa = fa; rb, wb = fb
    if ("*",) in wa | wb:
        return True
    for w in wa:
        for r in rb:
            if _res_match(w, r):
                return True
    for w in wb:
        for r in ra:
            if _res_match(w, r):
                return True
    for w in wa:
        if w[0] in _CANON_APPEND:
            continue
        for w2 in wb:
            if w2[0] not in _CANON_APPEND and _res_match(w, w2):
                return True
    return False


def acts_conflict(a, b, ctx=None):
    """True iff recorded acts a, b are dependent (spec 10.1a)."""
    return _footprints_conflict(act_footprint(a, ctx),
                                 act_footprint(b, ctx))


def _derived_for(history):
    """Derived records recomputed by replaying submitted acts.
    Pure: derivation is a view, never authority (immutability
    amendment)."""
    k = Kernel()
    for a in history:
        k.apply(copy.deepcopy(a))
    return k.derived


def canonical_order(history, derived=None):
    """Lexicographically smallest topological order of the dependency
    DAG (edges earlier->later for conflicting pairs), tie-break
    (act_digest, canonical_bytes). Pure function of the recorded
    history; independent permutations yield the same order."""
    import heapq
    acts = list(history)
    if derived is None:
        derived = _derived_for(acts)
    ctx = _canon_context(acts, derived)
    fps = [act_footprint(a, ctx, derived.get(act_digest(a)))
           for a in acts]
    n = len(acts)
    succ = [[] for _ in range(n)]
    indeg = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if _footprints_conflict(fps[i], fps[j]):
                succ[i].append(j); indeg[j] += 1
    keys = [(act_digest(a), canonical_bytes(a.canonical()))
            for a in acts]
    heap = [(keys[i], i) for i in range(n) if indeg[i] == 0]
    heapq.heapify(heap)
    out = []
    while heap:
        _, i = heapq.heappop(heap)
        out.append(acts[i])
        for j in succ[i]:
            indeg[j] -= 1
            if indeg[j] == 0:
                heapq.heappush(heap, (keys[j], j))
    if len(out) != n:  # DAG by construction (edges go forward)
        raise ValueError("canonical order: dependency cycle")
    return out


EMPTY_HISTORY_DIGEST = _sha(b"stream:canonical-history:v1:empty")


def canonical_history_digest(history, derived=None):
    """History digest over canonical order (spec 10.1a, CANON-01)."""
    h = EMPTY_HISTORY_DIGEST
    for a in canonical_order(history, derived):
        h = _sha(bytes.fromhex(h) + canonical_bytes(a.canonical()))
    return h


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
    placements: dict = field(default_factory=dict)  # resource -> place (one-place)
    initial_holders: tuple = ()  # owner + any further GENESIS roots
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
    assertions: dict = field(default_factory=dict)  # (s,k)->m, is-relation pending
    pending: dict = field(default_factory=dict)     # antecedent digest -> situation

    @property
    def path(self):
        return "/".join(self.address) if self.address else self.bid




class Kernel:
    """Replay-as-fold kernel (d-099). State derived from accepted acts.

    History digest (amendment 2026-12-18 card 2, CANON-01) is a
    hash chain over the CANONICAL order of independent acts
    (spec 10.1a), not arrival order; computed lazily and cached,
    invalidated on append. Recompute is O(n^2) footprint pairs in
    this reference kernel -- a declared cost, not O(1) (Q48
    incremental construction superseded for history digest).
    Effect digest is cached and invalidated on mutation (recompute is
    O(state) on query after a change; not claimed incremental)."""

    def __init__(self):
        self.boards: dict[str, Board] = {}
        self.grants: dict[str, Grant] = {}
        self.history: list[Act] = []
        self.derived = {}  # canonical digest -> derived record (immutability amendment)
        self.verdicts: list[Verdict] = []
        self._seen: set = set()
        self._gid = 0
        self._history_digest = None  # canonical digest cache
        self._effect_digest: Optional[str] = None

    # -- digests -------------------------------------------------------
    def history_digest(self):
        if self._history_digest is None:
            self._history_digest = canonical_history_digest(self.history, self.derived)
        return self._history_digest

    def recompute_history_digest(self):
        """From-scratch canonical-order digest, verification/snapshot."""
        return canonical_history_digest(self.history, self.derived)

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
                "placements": dict(sorted(b.placements.items())),
                "initial_holders": list(b.initial_holders),
                "horizon_deadline": b.horizon_deadline,
                "forced_close": b.forced_close,
                "gaps": [_lower(g) for g in b.gaps],
                "genealogy": list(b.genealogy), "assertions": {f"{k[0]}|{k[1]}": _lower(v) for k, v in sorted(b.assertions.items(), key=lambda x: str(x[0]))}, "pending": sorted(b.pending),
            }
        out["$grants"] = {g: {"holder": gr.holder, "board": gr.board,
                              "granter": gr.granter,
                              "actions": sorted(str(a) for a in gr.actions),
                              "uses_left": gr.uses_left, "revoked": gr.revoked,
                              "expiry": gr.scope.expiry,
                              "amount_limit": (None if isinstance(
                                  gr.scope.amount_limit, ExplicitOpen)
                                  else gr.scope.amount_limit),
                              "parent_gid": gr.parent_gid}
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
                "derived": copy.deepcopy(getattr(self, "derived", {})),
                "history_digest": self.history_digest()}

    @classmethod
    def restore(cls, snap):
        k = cls()
        k.boards = copy.deepcopy(snap["boards"])
        k.grants = copy.deepcopy(snap["grants"])
        k.history = copy.deepcopy(snap["history"])
        k.verdicts = list(snap["verdicts"])
        k._seen = set(snap["seen"])
        k._gid = snap["gid"]
        k.derived = copy.deepcopy(snap.get("derived", {}))
        k._history_digest = snap["history_digest"]
        if k.recompute_history_digest() != k._history_digest:
            raise ValueError("snapshot history digest does not verify")
        return k

    # -- authority (Q47: owner acts under grants, no bypass) ------------
    def _chain_refusal(self, g, board):
        """Nested validity (spec 5.2, B1): a grant minted under a
        covering grant acts only while every ancestor grant is live
        (not revoked, not exhausted, not expired) and the grant still
        nests inside each ancestor as currently amended. Parent
        revocation/exhaustion therefore kills descendants at the
        effect moment; completed acts stand. Returns refusal|None."""
        seen = {g.gid}
        parent_gid = g.parent_gid
        while parent_gid is not None:
            if parent_gid in seen:
                return Verdict.refuse(702, "grant ancestor cycle")
            seen.add(parent_gid)
            parent = self.grants.get(parent_gid)
            if parent is None:
                return Verdict.refuse(702, "ancestor grant missing; "
                                           "validity does not nest")
            if parent.revoked:
                return Verdict.refuse(702, "ancestor grant revoked; "
                                           "descendant validity ended",
                                      parent_gid)
            if parent.uses_left is not None and parent.uses_left <= 0:
                return Verdict.refuse(702, "ancestor grant exhausted; "
                                           "descendant validity ended",
                                      parent_gid)
            if parent.scope.expired_at(board.clock):
                return Verdict.refuse(705, "ancestor grant expired at "
                                           "effect moment", parent_gid)
            widened = self._narrows(parent, g.actions, g.scope,
                                    g.placement, check_uses=False)
            if widened:
                return Verdict.refuse(702, "grant no longer nests inside "
                                           "amended ancestor", widened)
            parent_gid = parent.parent_gid
        return None

    def _authority(self, act: Act, board: Board, actions,
                   counterparty=None, kind=None, kinds=None,
                   any_action=False, predicate=None):
        """Checked at effect moment. Returns (refusal|None, grant|None).
        The board owner has no bypass: GENESIS/INITIATE mint an explicit
        owner grant from the opening declaration, and every later act
        (owner included) must be covered by a live, unexpired grant.
        Deterministic: specified grant first; else first covering grant
        in creation order; expired-only coverage refuses 705, else 702."""
        if isinstance(actions, str):
            actions = (actions,)
        clock = board.clock

        # kinds: every listed kind must be covered by the SAME grant
        # (post_pair legs); kind alone is the single-kind case.
        kind_list = list(kinds) if kinds is not None else [kind]

        def covers_all(g, ignore_expiry=False):
            # any_action: one listed action suffices (request/record);
            # default: every listed action required (post+issue).
            test = any if any_action else all
            return test(g.covers(a, counterparty, k, board.bid,
                                 clock=clock, ignore_expiry=ignore_expiry)
                        for a in actions for k in kind_list) \
                and (predicate is None or predicate(g))

        if act.grant_id is not None:
            if not isinstance(act.grant_id, str):
                return Verdict.refuse(702, "grant_id identity is a string"), None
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
            chain = self._chain_refusal(g, board)
            if chain:
                return chain, None
            if not covers_all(g):
                return Verdict.refuse(702, "Q5 grant does not cover action/scope"), None
            return None, g
        expired_only = False
        chain_refusal = None
        for g in self.grants.values():  # creation order, deterministic
            if g.holder != act.actor or g.board != board.bid:
                continue
            if covers_all(g):
                chain = self._chain_refusal(g, board)
                if chain is None:
                    act.grant_id = g.gid
                    return None, g
                if chain.code == 705:
                    expired_only = True
                elif chain_refusal is None:
                    chain_refusal = chain
                continue
            if covers_all(g, ignore_expiry=True) and g.scope.expired_at(clock):
                expired_only = True
        if expired_only:
            return Verdict.refuse(705, "grant expired at effect moment"), None
        if chain_refusal is not None:
            return chain_refusal, None
        return Verdict.refuse(702, "Q5 fail-closed matrix: act without grant",
                              f"{act.actor} holds no grant for {actions}"), None

    @staticmethod
    def _consume_grant(g: Optional[Grant]):
        if g is not None and g.uses_left is not None:
            g.uses_left -= 1

    # -- main entry: spec s1.6 clauses 1-9 generic, handler 10-13 ----
    def apply(self, act: Act) -> Verdict:
        """Refusal totality (B3): a malformed claimed move refuses
        with a verdict, never raises out of the fold.

        Case-folding law: names fold A-Z before canonicalisation /
        digest and are grammar-checked (711) at this entry, on a
        folded COPY. The caller's Act is never mutated; history
        holds the folded act (the canonical form), so a case twin
        is the same act (611 / flagged-retry no-op) and folded
        state is what every handler sees."""
        if not isinstance(act, Act):
            v = Verdict.refuse(711, "form: claimed move is an Act",
                               type(act).__name__)
            self.verdicts.append(v)
            return v
        submitted_act = copy.deepcopy(act)
        try:
            folded = _fold_act(act, validate=True)
        except _NameRefusal as e:
            v = Verdict.refuse(711, "canonical form: name grammar "
                               "(case-folding law)", str(e))
            self.verdicts.append(v)
            return v
        except Exception as e:
            v = Verdict.refuse(711, "form: malformed claimed move refuses",
                               f"{type(e).__name__}: {e}")
            self.verdicts.append(v)
            return v
        folded_submitted = copy.deepcopy(folded)
        try:
            v = self._apply(folded)
        except Exception as e:  # last-resort totality net; form checks
            # are expected to refuse every malformed shape before here
            v = Verdict.refuse(711, "form: malformed claimed move refuses",
                               f"{type(e).__name__}: {e}")
        self.verdicts.append(v)
        mutated = copy.deepcopy(folded)
        # Caller act restored: judging never mutates the submitted act.
        act.__dict__.clear()
        act.__dict__.update(copy.deepcopy(submitted_act.__dict__))
        if v.accepted and not v.noop:
            # Immutability amendment (owner-adopted 2026-12-19):
            # history holds the act as submitted in canonical
            # (folded) form; handler derivation (grant_id filled,
            # grant_created/pair/seal data) lives in a derived
            # record keyed by canonical digest, never in the act.
            # Canonical digest is the one identity.
            digest = act_digest(folded_submitted)
            derived = {}
            if mutated.grant_id != folded_submitted.grant_id:
                derived["covering_grant"] = mutated.grant_id
            for key, value in (mutated.data or {}).items():
                if key not in (folded_submitted.data or {}) or \
                        (folded_submitted.data or {}).get(key) != value:
                    derived[key] = copy.deepcopy(value)
            if derived:
                self.derived[digest] = derived
            folded_submitted._submitted_digest = digest
            self.history.append(folded_submitted)
            self._seen.add(digest)
            self._history_digest = None  # canonical cache dirty
            self._effect_digest = None
        return v

    def derived_record(self, act_or_digest):
        """Derived record for an act/digest (immutability amendment)."""
        digest = act_or_digest if isinstance(act_or_digest, str) \
            else act_digest(act_or_digest)
        return self.derived.get(digest, {})

    def apply_batch(self, acts, mode="all_or_nothing"):
        """Phase1 batches (KB01/KB02). all_or_nothing: simulate the
        whole batch; if any act refuses, every act in the batch is
        refused and no effect stands (books, grants, placements,
        history, digests rolled back; grant uses unconsumed). The
        failing act keeps its own verdict, the rest refuse 703
        batch/all-or-nothing. each: acts stand or refuse on their
        own, sequentially. Citations inside a legal batch resolve
        against earlier batch acts. Mode is explicit; an unknown
        mode is API misuse and raises."""
        if mode not in ("all_or_nothing", "each"):
            raise ValueError(f"unknown batch mode {mode!r}")
        acts = list(acts)
        if mode == "each" or not acts:
            return [self.apply(a) for a in acts]
        snap = self.snapshot()
        verdicts = [self.apply(a) for a in acts]
        if all(v.accepted for v in verdicts):
            return verdicts
        restored = type(self).restore(snap)
        self.__dict__.clear()
        self.__dict__.update(restored.__dict__)
        self._effect_digest = None
        out = []
        for v in verdicts:
            out.append(v if not v.accepted else Verdict.refuse(
                703, "batch/all-or-nothing: batch refused, "
                     "no entry in it stands"))
            self.verdicts.append(out[-1])
        return out

    def _apply(self, act: Act) -> Verdict:
        # Clause 1: form. Bridge existence is form: an unlisted kind
        # has no coordinate/roles to check at clauses 3-4 (B7).
        if not isinstance(act.kind, str) or act.kind not in LISTED_KINDS:
            return Verdict.refuse(600, "Q5/Q46 unlisted purpose kind refuses",
                                  repr(act.kind))
        if act.kind in UNMAPPABLE:
            code = 701 if act.kind == "promote_stratum" else 600
            return Verdict.refuse(code, "Q46 unmappable purpose kind",
                                  UNMAPPABLE[act.kind])
        bridge = BRIDGE[act.kind]
        if not isinstance(act.roles, dict) or not isinstance(act.data, dict):
            return Verdict.refuse(711, "roles/data must be objects")
        if not isinstance(act.phase, Phase):
            return Verdict.refuse(600, "phase form: sample/begin/end/instant",
                                  repr(act.phase))
        if not isinstance(act.stratum, Stratum):
            return Verdict.refuse(701, "stratum form: enacted/reported/projected",
                                  repr(act.stratum))
        if not isinstance(act.cites, (tuple, list)) or \
                not all(isinstance(x, str) for x in act.cites):
            return Verdict.refuse(711, "cites must be act digests")
        if act.data.get("reverse") and act.kind == "seal":
            return Verdict.refuse(601, "d-093 seals irreversible")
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
        # Immutability amendment: canonical digest over submitted act
        # BEFORE derivation. Derived records (pair/category) live in
        # derived[digest], never in act identity. Hook never refuses.
        try:
            digest = act_digest(act)
        except Exception as e:
            return Verdict.refuse(711, "canonical form refuses",
                                  f"{type(e).__name__}: {e}")
        act._submitted_digest = digest
        self._derive_record(act)
        # Clause 2: duplicate. Identical retry flagged idempotent is
        # a no-op (never double-produces, s7.2); unflagged exact
        # duplicate refuses 611. Which duplicates are which is the
        # declared class distinction (owner item, Phase3 F3).
        if digest in self._seen:
            if act.data.get("idempotent_retry") is True:
                return Verdict.ok("s7.2 identical retry idempotent: "
                                  "no second effect, nothing recorded",
                                  noop=True)
            return Verdict.refuse(611, "exact duplicate")
        # Clause 3: coordinate
        if bridge.verb is None and act.verb is None:
            return Verdict.refuse(600, "Q46 verb required to compile", act.kind)
        if bridge.verb is not None and supplied is not None and \
                supplied != lookup_verb(bridge.verb):
            return Verdict.refuse(600, "Q46 verb does not match bridge compilation",
                                  f"{act.kind} compiles to {bridge.verb}")
        c = compiled_coordinate(act)
        co = coord_of(c)
        if co.secondary and not (act.kind in ("act", "begin", "end")
                                 and isinstance(act.data.get("secondary_cite"), str)
                                 and act.data.get("secondary_cite")):
            return Verdict.refuse(600, "M=1,D=1 secondary position: direct "
                                       "initiation refuses; cite live pending "
                                       "antecedent via data.secondary_cite",
                                  VERBS[c])
        # Clause 4: roles / typed values / identity form
        bad = self._form_checks(act, bridge, co)
        if bad:
            return bad
        # Clause 5: stratum / derivation. Board may not exist yet;
        # O derivation then compares against the actor (owner
        # fallback) and board existence is clause 6.
        if act.stratum != Stratum.ENACTED and act.kind in ENACTED_ONLY and not (
                act.kind in ("begin", "end") and co.secondary):
            return Verdict.refuse(701, "strata never leak: reported/projected "
                                       "cannot effect enacted state", act.kind)
        board_hint = self.boards.get(act.board) \
            if isinstance(act.board, str) else None
        if act.kind == "initiate":
            parent_id = act.data.get("parent")
            board_hint = self.boards.get(parent_id) \
                if isinstance(parent_id, str) else None
        bad = self._derivation_checks(act, co, board_hint)
        if bad:
            return bad
        # Clause 6: board / state
        board, bad = self._board_state_checks(act)
        if bad:
            return bad
        bad = self._o_checks(act, co, board)
        if bad:
            return bad
        if act.kind in ("close_accept", "close_refuse") and board is not None:
            _offer, bad = self._live_offer(act, board)
            if bad:
                return bad
        # Clause 7: phase / interval / citation. Bridge phase
        # mismatch is judged here, after stratum and board (B7).
        if bridge.phase is not None and act.phase != bridge.phase:
            return Verdict.refuse(600, "Q46 phase does not match bridge compilation",
                                  f"{act.kind} compiles to {bridge.phase.name}")
        bad = self._interval_citation_checks(act, board)
        if bad:
            return bad
        # Kind declaration (spec 8.5a, KIND-01/KIND-02): undeclared
        # kind reference refuses 712 every phase/stratum, before
        # the record-only exit. Declared = opening units (kernel
        # built-ins auto-declared there) + define_kind. References
        # include roles.k, kind data, posting legs, grant
        # scope.kind/amount_kind (owner decision: prospective
        # grant scope naming an undeclared kind refuses), opening
        # owner/initial grant scopes, and synthesized const:k
        # bridge labels. Not kind references (census): grant/
        # delegate k=data.actions (action vocabulary), initiate
        # k=data.parent (board identity).
        if board is not None or act.kind in ("genesis", "initiate"):
            if act.kind in ("genesis", "initiate"):
                declared = set(BUILTIN_KINDS) | set(
                    (act.data or {}).get("units") or {})
            else:
                declared = set(board.units or {})
                for h in self.history:
                    if h.kind == "define_kind" and h.board == act.board:
                        declared.add((h.data or {}).get("name"))
            refs = []
            if isinstance(act.roles, dict) and act.roles.get("k"):
                refs.append(act.roles["k"])
            if bridge is not None:
                for _role, _source in bridge.roles:
                    if _role == "k" and _source.startswith("const:"):
                        refs.append(_source[6:])
            if isinstance(act.data, dict):
                if act.data.get("kind"):
                    refs.append(act.data["kind"])
                for leg in act.data.get("legs") or []:
                    if isinstance(leg, (list, tuple)) and leg:
                        refs.append(leg[0])
                _scopes = [act.data.get("scope")]
                for _spec in [act.data.get("owner_grant")] + list(
                        act.data.get("initial_grants") or []):
                    if isinstance(_spec, dict):
                        _scopes.append(_spec.get("scope"))
                for _scope in _scopes:
                    if isinstance(_scope, Scope):
                        for _v in (_scope.kind, _scope.amount_kind):
                            if isinstance(_v, str):
                                refs.append(_v)
            for ref in refs:
                if act.kind == "define_kind" and isinstance(act.data, dict) \
                        and ref == act.data.get("name"):
                    continue  # exempt only the kind it declares (8.5a)
                if isinstance(ref, str) and \
                        ref not in declared:
                    return Verdict.refuse(
                        712, "kind/undeclared unknown-kind: declare via opening "
                        "units or define_kind (spec 8.5a)", ref)
        # Facet binding (audit fix): facet-assertion subject is the
        # capture digest and cites that same digest; ghost subject
        # or mismatched/absent citation refuses.
        _is_facet = (isinstance(act.roles, dict)
                     and act.roles.get("k") == "facet-assertion") or \
            (isinstance(act.data, dict)
             and act.data.get("kind") == "facet-assertion")
        if _is_facet and board is not None:
            _subj = act.roles.get("s") if isinstance(act.roles, dict) else None
            _norm = _subj[7:] if isinstance(_subj, str) and \
                _subj.startswith("sha256:") else _subj
            _hist = {act_digest(h) for h in self.history}
            _cites = {c[7:] if isinstance(c, str) and
                      c.startswith("sha256:") else c
                      for c in (act.cites or ())}
            if not isinstance(_subj, str) or _norm not in _hist \
                    or _norm not in _cites:
                return Verdict.refuse(
                    712, "facet/subject-citation binding: s must be a "
                         "recorded capture digest cited by this act",
                    str(_subj))
        # Clause-7 record-only exit (spec 1.6): sample / non-enacted
        # generic acts passing clauses 1-7 accept here; clauses 8-13
        # (bridge effect, board time/horizon, authority, books,
        # profile, contact) are NOT evaluated. Secondary begin/end
        # in reported/projected stratum are record-only every phase.
        if act.kind in ("act", "begin", "end") and (
                act.phase == Phase.SAMPLE
                or act.stratum != Stratum.ENACTED) and (
                act.kind == "act" or co.secondary):
            return Verdict.ok("clause-7 record only (Q7/Q44/G1, spec 2.8): "
                              "posts nothing, consumes no use, mints nothing")
        # Clause 8: bridge -- compilation existence was clause 1,
        # roles clause 4, phase clause 7; nothing remains generic.
        # Clause 9: time (horizon deadline at effect moment)
        bad = self._time_checks(act, board)
        if bad:
            return bad
        # Clauses 10-13 in the handler: authority, books, profile,
        # contact, in that order within each handler.
        handler = getattr(self, "_do_" + act.kind)
        return handler(act, board)

    def _derive_record(self, act):
        """No-op in the plain kernel; category layer overrides."""
        return None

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
        # Identity positions are never explicit-open (B4): OPEN is a
        # typed wildcard for scope/m where the row permits, not a
        # name. Codes match the clause that owns the identity:
        # actor 702, board 706, other identities 704.
        if not isinstance(act.actor, str) or not act.actor:
            return Verdict.refuse(702, "actor identity explicit string")
        if not isinstance(act.board, str) or not act.board:
            return Verdict.refuse(706, "board identity explicit string")
        for role in ("s", "o", "src", "member", "for", "holder",
                     "owner", "boundary_owner", "destination_owner",
                     "to_owner", "noted_owner", "beneficiary"):
            if role in act.roles and act.roles[role] is not None and \
                    not isinstance(act.roles[role], str):
                return Verdict.refuse(704, "identity role explicit string; "
                                           "explicit-open is not a name", role)
        if isinstance(act.roles.get("k"), ExplicitOpen):
            return Verdict.refuse(704, "k identity explicit; explicit-open "
                                       "is not a kind", "k")
        d0 = act.data
        for field in ("holder", "member", "from_boundary", "to_boundary",
                      "boundary", "kind", "unit", "name", "owner",
                      "counterparty", "action"):
            if field in d0 and d0[field] is not None and \
                    not isinstance(d0[field], str):
                return Verdict.refuse(704, "identity field explicit string; "
                                           "explicit-open is not a name", field)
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
            if co.f == 1 and not isinstance(act.roles.get("src"), str):
                return Verdict.refuse(704, "reported act requires src identity")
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
        if act.kind == "post_pair":
            if not isinstance(d.get("boundary"), str) or not d["boundary"]:
                return Verdict.refuse(704, "post_pair boundary explicit")
            legs = d.get("legs")
            if not isinstance(legs, (list, tuple)) or len(legs) < 2:
                return Verdict.refuse(
                    704, "post_pair legs explicit, two or more",
                    "one-leg or empty posting is not a pair posting")
            for leg in legs:
                if not isinstance(leg, (list, tuple)) or len(leg) != 2 \
                        or not isinstance(leg[0], str) or not leg[0]:
                    return Verdict.refuse(
                        704, "post_pair leg is [kind, signed quantity]")
                if not _is_int(leg[1]) or leg[1] == 0:
                    return Verdict.refuse(
                        710, "post_pair leg quantity nonzero int "
                             "(debit-positive; bool is not int)", leg[0])
            claimed = d.get("claimed_pair")
            if claimed is not None and (not isinstance(claimed, dict)
                                        or "class" not in claimed
                                        or "code" not in claimed):
                return Verdict.refuse(704, "claimed_pair states class "
                                           "and code explicitly "
                                           "(code may be null)")
        if act.kind == "define_kind":
            for req in ("name", "unit"):
                if not isinstance(d.get(req), str) or not d[req]:
                    return Verdict.refuse(704, "define_kind name/unit "
                                               "explicit", req)
            if "axes" not in d:
                return Verdict.refuse(
                    704, "define_kind axes explicit: object, or null "
                         "for uncategorized (absence is not a wildcard)")
            axes = d["axes"]
            if axes is not None:
                if not isinstance(axes, dict) or not all(
                        k in axes for k in
                        ("persistence", "sign", "claim", "operating")):
                    return Verdict.refuse(
                        704, "define_kind axes {persistence, sign, "
                             "claim, operating} explicit")
                if not all(isinstance(axes[k], str) for k in
                           ("persistence", "sign", "claim")) \
                        or not (axes["operating"] is None
                                or isinstance(axes["operating"], bool)):
                    return Verdict.refuse(
                        710, "define_kind axes field types: strings, "
                             "operating bool or null")
        if act.kind == "close_force" and act.reason is None:
            return Verdict.refuse(704, "forced close requires typed reason")
        if act.kind in ("close_offer", "close_accept", "close_refuse") \
                and "offer_id" in d and \
                (not isinstance(d["offer_id"], str) or not d["offer_id"]):
            return Verdict.refuse(704, "offer_id identity explicit string")
        if act.kind == "sever":
            if d.get("genealogy") is None:
                return Verdict.refuse(704, "Q37 severance declares genealogy")
            gen = d["genealogy"]
            if not (isinstance(gen, str) and gen) and not (
                    isinstance(gen, (list, tuple)) and gen and
                    all(isinstance(x, str) and x for x in gen)):
                return Verdict.refuse(704, "genealogy is a name or list of names")
            if not isinstance(d.get("successor"), str) or not d["successor"]:
                return Verdict.refuse(706, "severance successor board identity")
        if act.kind == "contact" and \
                (not isinstance(d.get("sender_board"), str)
                 or not d["sender_board"]):
            return Verdict.refuse(706, "contact sender board identity")
        if act.kind in ("revoke", "amend_grant"):
            if d.get("target_grant") is None:
                return Verdict.refuse(704, "target_grant explicit")
            if not isinstance(d["target_grant"], str):
                return Verdict.refuse(702, "target_grant identity string")
        if act.kind in ("begin", "end"):
            if "key" in d and d["key"] is not None and \
                    not (isinstance(d["key"], str) and d["key"]):
                return Verdict.refuse(704, "interval key identity string")
            if "action" in d and not isinstance(d["action"], str):
                return Verdict.refuse(704, "begin/end action explicit string")
        if act.kind == "admit" and \
                not isinstance(d.get("member") or act.roles.get("member")
                               or act.roles.get("s"), str):
            return Verdict.refuse(704, "admit member identity explicit")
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
        if d["horizon"] == "standing-review":  # legacy alias, canonicalised
            d["horizon"] = "standing-with-review"
        if d["horizon"] not in ("instant", "bounded", "standing-with-review",
                                "generational", "parked"):
            return Verdict.refuse(706, "horizon shape", str(d["horizon"]))
        if d["reason_relation"] not in ("serves", "refines", "replaces",
                                         "contests", "watches"):
            return Verdict.refuse(706, "reason-relation vocabulary "
                                       "serves/refines/replaces/contests/watches",
                                  str(d["reason_relation"]))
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
        # Phase1 multi-root (KR01, d-091): GENESIS may declare further
        # initial grants explicitly (spec 5.7 "initial grants"); each
        # is validated exactly like the owner grant. No root exists
        # that GENESIS did not declare.
        igs = d.get("initial_grants", [])
        if not isinstance(igs, (list, tuple)):
            return Verdict.refuse(704, "initial_grants is a list of declarations")
        for ig in igs:
            if not isinstance(ig, dict) or not isinstance(ig.get("holder"), str) \
                    or not ig["holder"]:
                return Verdict.refuse(704, "initial grant holder explicit")
            bad = self._grant_spec_form(ig.get("actions"), ig.get("scope"),
                                        ig.get("placement"))
            if bad:
                return bad
            if ig["scope"].boundary != act.board:
                return Verdict.refuse(704, "initial grant scope.boundary is the board")
        if "owner" in d and not (isinstance(d["owner"], str) and d["owner"]):
            return Verdict.refuse(704, "opening owner identity explicit string")
        units = d.get("units", {})
        if not isinstance(units, dict) or \
                not all(isinstance(k, str) and isinstance(v, str)
                        for k, v in units.items()):
            return Verdict.refuse(710, "Q55 declared units kind->unit strings")
        placement = d.get("placement", {})
        if not isinstance(placement, dict):
            return Verdict.refuse(704, "placement kind->level object")
        for kind, level in placement.items():
            if not isinstance(kind, str) or \
                    level not in ("main", "ancestor", "board"):
                return Verdict.refuse(704, "placement level main|ancestor|board",
                                      repr(kind))
        genealogy = d.get("genealogy", ())
        if not isinstance(genealogy, (list, tuple)) or \
                not all(isinstance(x, str) for x in genealogy):
            return Verdict.refuse(704, "opening genealogy list of names")
        if "params" in d and not isinstance(d["params"], dict):
            return Verdict.refuse(707, "profile params object")
        if d.get("profile") is not None and \
                not isinstance(d["profile"], Profile):
            return Verdict.refuse(707, "profile is a Profile document")
        profiles = d.get("profiles")
        if profiles is not None and \
                (not isinstance(profiles, (list, tuple)) or len(profiles) != 1
                 or not isinstance(profiles[0], Profile)):
            return Verdict.refuse(707, "Q36 one profile per board, never stacked")
        return None

    def _grant_spec_form(self, actions, scope, placement):
        if actions is None:
            return Verdict.refuse(704, "Q23 grant actions explicit or OPEN")
        if not isinstance(actions, (set, frozenset, tuple, list)):
            return Verdict.refuse(704, "grant actions explicit set; "
                                       "empty set is born-empty bottom (5.2), "
                                       "omission/null still refuses")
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
        bad = self._grant_spec_form(actions, d.get("scope"), placement)
        if bad or act.kind != "auto_accept":
            return bad
        # F6 self-consent scoped (d-112: scoped, revocable, never
        # unbounded). A consent grant is admit-only: any other action
        # (incl. OPEN) would let the member self-mint authority the
        # boundary never granted. Scope must bound at least one
        # dimension (counterparty/kind/uses/expiry/amount); all-OPEN
        # is unbounded standing consent and refuses. Scope
        # counterparty, if named, is the consenting member.
        if set(actions) != {"admit"}:
            return Verdict.refuse(704, "F6 auto-accept consent actions "
                                       "are admit-only")
        scope = d["scope"]
        if isinstance(scope.counterparty, str) and \
                scope.counterparty != holder:
            return Verdict.refuse(704, "F6 auto-accept scope counterparty "
                                       "is the consenting member")
        bounded = isinstance(scope.counterparty, str) \
            or isinstance(scope.kind, str) \
            or _is_int(scope.uses) or _is_int(scope.expiry) \
            or _is_int(scope.amount_limit)
        if not bounded:
            return Verdict.refuse(704, "F6 auto-accept scope never "
                                       "unbounded (d-112): bound "
                                       "counterparty/kind/uses/expiry")
        return None

    # -- clause 6 board/state, clause 9 time ---------------------------
    _ALLOW_SUSPENDED = frozenset({"resume", "anchor", "close_offer",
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
            parent = self.boards.get(act.data.get("parent")) \
                if isinstance(act.data.get("parent"), str) else None
            if parent is None:
                return None, Verdict.refuse(706, "initiate requires parent board")
            if parent.state == "suspended":
                return None, Verdict.refuse(706, "cannot spawn from suspended board")
            if parent.state == "severed":
                return None, Verdict.refuse(706, "cannot spawn from severed board")
            # closed/exhausted parent: continuation is legal new initiation;
            # horizon-expired open parent is clause 9 time, below
            return parent, None
        b = self.boards.get(act.board)
        if b is None:
            return None, Verdict.refuse(706, "unknown board", act.board)
        if b.state in ("closed", "exhausted", "severed"):
            return None, Verdict.refuse(706, "no resurrection", b.state)
        if act.kind == "resume":
            if b.state != "suspended":
                return None, Verdict.refuse(706, "resume requires suspended board")
            return b, None
        if b.state == "suspended" and act.kind not in self._ALLOW_SUSPENDED:
            return None, Verdict.refuse(706, "board suspended")
        if act.kind == "sever":
            successor = self.boards.get(act.data.get("successor")) \
                if isinstance(act.data.get("successor"), str) else None
            if successor is None:
                return None, Verdict.refuse(706, "severance successor board required")
            if successor.bid == b.bid:
                return None, Verdict.refuse(706, "self-severance refuses; "
                                                 "books would be destroyed")
            if successor.state != "open":
                return None, Verdict.refuse(706, "severance successor must be open",
                                            successor.state)
        if act.kind == "contact" and \
                (not isinstance(act.data.get("sender_board"), str)
                 or act.data.get("sender_board") not in self.boards):
            return None, Verdict.refuse(706, "contact sender board unknown")
        return b, None

    def _time_checks(self, act, board):
        """Clause 9: horizon deadline judged at the effect moment,
        after board/state and phase, before authority (B7)."""
        if board is None or act.kind == "genesis":
            return None
        if act.kind == "initiate":
            parent = board
            if parent.state == "open" and _is_int(parent.horizon_deadline) \
                    and parent.clock > parent.horizon_deadline:
                return Verdict.refuse(705, "cannot spawn from "
                                           "horizon-expired parent")
            return None
        b = board
        if act.kind == "resume":
            if b.suspension_mode == "consuming" and \
                    _is_int(b.horizon_deadline) and b.clock > b.horizon_deadline:
                return Verdict.refuse(706, "consuming suspension: horizon expired")
            return None
        if _is_int(b.horizon_deadline) and b.clock > b.horizon_deadline and \
                act.kind not in self._HORIZON_EXEMPT:
            return Verdict.refuse(705, "horizon deadline expired",
                                  f"deadline {b.horizon_deadline} clock {b.clock}")
        return None

    # -- clause 5 stratum/derivation -----------------------------------
    def _derivation_checks(self, act, co, board):
        """Clause 5: F/stratum tag only. O is clause 6 (spec 1.6/2.5)."""
        if act.kind == "act":
            if co.f == 1 and act.stratum == Stratum.ENACTED:
                return Verdict.refuse(500, "d-111 F stratum tag mismatch")
            if co.f == 0 and act.stratum == Stratum.REPORTED:
                return Verdict.refuse(500, "d-111 F stratum tag mismatch")
            if co.f == 1 and act.stratum == Stratum.PROJECTED:
                return Verdict.refuse(500, "d-111 F=1 is reported frame; "
                                           "projection is F=0 plan record")
        return None

    def _o_checks(self, act, co, board):
        """Clause 6 O derivation (d-113/G2, holes fix): declared O and,
        for generic acts where the verb/coordinate is supplied, the
        coordinate O bit itself are checked against derived O whenever
        the named principal source resolves. S has no derivation rule
        in adopted text (identity/pairing only: secondary c-1 pairing
        enforces S equality); no S rule is invented here -- residual
        spec gap documented in holes-fix report. Unresolvable
        principal with declared O refuses 500; without declared O the
        Appendix B role shape does not require principal fields, so
        coordinate O cannot be derived -- residual, not silent pass
        claimed as proof."""
        if act.kind == "genesis":
            if act.declared_o is not None:
                return Verdict.refuse(500, "d-113 GENESIS O is bottom")
            return None
        if act.declared_o is not None and (
                act.declared_o not in (0, 1)
                or isinstance(act.declared_o, bool)):
            return Verdict.refuse(500, "d-113 declared O is 0 or 1")
        owner = board.owner if board is not None else act.actor
        # initiate: board is parent; comparator parent owner
        derived = derive_o(act, owner)
        if derived is None:
            if act.declared_o is not None:
                return Verdict.refuse(500, "d-113 unresolvable O principal")
            return None
        if act.declared_o is not None and derived != act.declared_o:
            return Verdict.refuse(500, "d-113 O effect-location mismatch",
                                  f"derived {derived} declared {act.declared_o}")
        if act.kind in ("act", "begin", "end") and derived != co.o:
            return Verdict.refuse(500, "coordinate O contradicts derived O "
                                       "(spec 2.5 F/S/O derived and checked)",
                                  f"derived {derived} coordinate {co.o} {VERBS[co.c]}")
        return None

    # -- stage 9 ---------------------------------------------------------
    def _secondary_antecedent(self, act):
        cite = act.data.get("secondary_cite")
        by_digest = {act_digest(a): a for a in self.history}
        return cite, by_digest.get(cite) if isinstance(cite, str) else None

    def _secondary_consumed(self, cite):
        for a in self.history:
            if a.data.get("secondary_cite") == cite and a.phase in (Phase.INSTANT, Phase.END) \
                    and a.stratum == Stratum.ENACTED:
                return True
        return False

    def _secondary_checks(self, act, board):
        c = compiled_coordinate(act)
        if c is None or not coord_of(c).secondary:
            return None
        if act.kind not in ("act", "begin", "end"):
            return Verdict.refuse(600, "secondary position compiles only as generic act/begin/end")
        cite, target = self._secondary_antecedent(act)
        if cite not in act.cites:
            return Verdict.refuse(603, "secondary_cite must be in cites", str(cite)[:12])
        if target is None:
            return Verdict.refuse(603, "secondary citation unresolved", cite[:12])
        tc = compiled_coordinate(target)
        if tc != c - 1 or target.kind not in ("act", "begin"):
            return Verdict.refuse(601, "secondary identity mismatch: antecedent "
                                       "must be pending twin c-1 (M=1,D=0)",
                                  f"{VERBS[c]} cites c{tc}")
        if target.board != act.board:
            return Verdict.refuse(601, "secondary antecedent on another board")
        if target.phase in (Phase.SAMPLE, Phase.END):
            return Verdict.refuse(601, "antecedent not a live pending situation "
                                       "(sample/end derives none, spec 2.8)")
        if target.stratum != act.stratum:
            return Verdict.refuse(601, "secondary stratum/frame must match antecedent; "
                                       "cross-stratum is wrong pair (spec 2.8 clause 7)")
        claimed = any(a.data.get("secondary_cite") == cite
                      and a.phase == Phase.BEGIN and a.stratum == Stratum.ENACTED
                      for a in self.history) and not self._secondary_consumed(cite)
        consumed = self._secondary_consumed(cite)
        if consumed and not (act.stratum == Stratum.ENACTED
                             and act.phase != Phase.SAMPLE):
            return Verdict.refuse(601, "antecedent not live: already consumed; "
                                       "record-only form cites live pending only")
        if act.stratum == Stratum.ENACTED and act.phase != Phase.SAMPLE:
            if consumed:
                return Verdict.refuse(602, "secondary citation single-use: "
                                           "pending situation already closed")
            if claimed and act.phase != Phase.END:
                return Verdict.refuse(602, "secondary citation claimed by live secondary begin")
        # G1 strict phase every stratum: secondary end needs a live
        # secondary begin in the same stratum (record-only included).
        if act.phase == Phase.END:
            begun = any(a.data.get("secondary_cite") == cite
                        and a.phase == Phase.BEGIN
                        and a.stratum == act.stratum
                        for a in self.history)
            if not begun:
                return Verdict.refuse(603, "secondary end without live secondary begin (G1)")
        # Liveness (spec 2.8): own begin interval ended, or pending
        # fold entry gone (relation-law close / disposition), means
        # not live -- except completing end of a claimed secondary.
        completing = claimed and act.phase == Phase.END
        if target.phase == Phase.BEGIN and not completing:
            tkey = target.data.get("key") or (target.actor, tc)
            ended = False
            seen_target = False
            for a in self.history:
                if a is target or act_digest(a) == cite:
                    seen_target = True
                    continue
                if seen_target and a.phase == Phase.END \
                        and a.stratum == Stratum.ENACTED \
                        and compiled_coordinate(a) == tc \
                        and (a.data.get("key") or (a.actor, tc)) == tkey \
                        and not a.data.get("secondary_cite"):
                    ended = True
            if ended:
                return Verdict.refuse(601, "antecedent not live: its own "
                                           "begin interval ended (spec 2.8)")
        if act.stratum == Stratum.ENACTED and board is not None \
                and cite not in board.pending and not completing:
            return Verdict.refuse(601, "antecedent not a live pending "
                                       "situation in the fold (spec 2.8)")
        # Role identity exact incl. typed absence: an absent
        # antecedent role may not be filled by the secondary act.
        for role in ("s", "o", "k"):
            if act.roles.get(role) != target.roles.get(role):
                return Verdict.refuse(601, "secondary role identity mismatch", role)
        rel = RELATIONS[coord_of(c).r]
        if rel == "in" and act.roles.get("m") is not None \
                and act.roles.get("m") != target.roles.get("m"):
            return Verdict.refuse(601, "secondary in m must equal antecedent location")
        if rel == "is" and act.roles.get("m") != target.roles.get("m"):
            return Verdict.refuse(601, "secondary is typed value must equal antecedent")
        if rel == "may":
            tv, av = target.roles.get("m"), act.roles.get("m")
            tv = tv.get("value") if isinstance(tv, dict) else tv
            av = av.get("value") if isinstance(av, dict) else av
            if _is_int(tv) and isinstance(act.roles.get("m"), ExplicitOpen):
                return Verdict.refuse(601, "secondary may explicit-open widens finite antecedent limit")
            if _is_int(tv) and _is_int(av) and av > tv:
                return Verdict.refuse(601, "secondary may limit widens antecedent")
        if rel == "may" and act.data.get("target_grant") is not None:
            tg = self.grants.get(act.data["target_grant"])
            if tg is None:
                return Verdict.refuse(603, "secondary may target_grant unresolved")
            if tg.board != act.board or tg.revoked or (tg.uses_left is not None and tg.uses_left <= 0):
                return Verdict.refuse(601, "secondary may target grant other board/revoked")
        if rel == "to":
            tq = target.roles.get("m"); aq = act.roles.get("m")
            tv = tq.get("value") if isinstance(tq, dict) else tq
            av = aq.get("value") if isinstance(aq, dict) else aq
            if _is_int(av) and av < 1:
                return Verdict.refuse(601, "secondary to quantity >= 1 (spec 2.8)")
            if _is_int(tv) and _is_int(av) and av > tv:
                return Verdict.refuse(601, "secondary to quantity exceeds pending quantity")
        return None

    def _interval_citation_checks(self, act, board):
        bad = self._secondary_checks(act, board)
        if bad:
            return bad
        _c = compiled_coordinate(act)
        if _c is not None and coord_of(_c).secondary:
            # Secondary interval handled in _secondary_checks; generic
            # end-without-begin key (actor,c) does not apply.
            pass
        elif board is not None and (act.kind in ("begin", "end") or
                (act.kind == "act"
                 and act.phase in (Phase.BEGIN, Phase.END))):
            # G1: strict phase every stratum; record-only end
            # without live begin refuses 603 like enacted.
            key = act.data.get("key") or (act.actor, compiled_coordinate(act))
            opening = act.kind == "begin" or act.phase == Phase.BEGIN
            if opening and key in board.intervals:
                return Verdict.refuse(706, "interval already open")
            if not opening and key not in board.intervals:
                return Verdict.refuse(603, "end without live begin")
        by_digest = None
        for cite in act.cites:
            if by_digest is None:
                by_digest = {act_digest(a): a for a in self.history}
            if cite not in by_digest:
                return Verdict.refuse(603, "unresolved citation", cite[:12])
        settles = act.data.get("settles")
        if settles is not None:
            if settles not in act.cites:
                return Verdict.refuse(603, "settles must cite its target")
            target = {act_digest(a): a for a in self.history}.get(settles)
            if target is None:
                return Verdict.refuse(603, "settlement target unresolved")
            # Phase1 settlement identity (P02): a transfer cannot settle
            # a permission request, whatever the amount. Continuation
            # must match target kind: grant answers REQUEST; amend
            # targets a grant; post/act settles a hold/transfer only.
            tc = compiled_coordinate(target)
            if act.kind in ("grant", "delegate"):
                ident_ok = tc == lookup_verb("REQUEST")
            elif act.kind == "amend_grant":
                ident_ok = target.kind == "grant"
            elif act.kind in ("post", "reserve") or \
                    compiled_coordinate(act) in (6, 7, 14):
                ident_ok = target.kind in ("post", "reserve") or \
                    tc in (6, 14, 22)
            else:
                ident_ok = False
            if not ident_ok:
                return Verdict.refuse(601, "settlement identity mismatch: "
                                           "continuation does not match "
                                           "cited act kind",
                                      f"{act.kind} cannot settle {target.kind}/c{tc}")
            if any(a.data.get("settles") == settles for a in self.history):
                return Verdict.refuse(602, "settlement/records/reverse "
                                           "citation is single-use; "
                                           "target already settled")
            tq = target.data.get("quantity")
            if tq is None and isinstance(target.roles.get("m"), dict):
                tq = target.roles["m"].get("value")
            aq = act.data.get("quantity")
            if aq is None and isinstance(act.roles.get("m"), dict):
                aq = act.roles["m"].get("value")
            # Amend amount is the new limit, not a settlement amount;
            # narrowing is checked in the amend handler.
            if act.kind != "amend_grant" and _is_int(tq) and _is_int(aq) \
                    and tq != aq and act.reason is None:
                return Verdict.refuse(601, "settlement amount differs "
                                           "from cited act without reason")
        records = act.data.get("records")
        if records is not None:
            # Phase1 records single-use (E01): a reported line is
            # recorded into the books once; second recording refuses.
            if records not in act.cites:
                return Verdict.refuse(603, "records must cite its target")
            target = {act_digest(a): a for a in self.history}.get(records)
            if target is None:
                return Verdict.refuse(603, "records target unresolved")
            if target.stratum == Stratum.ENACTED and \
                    coord_of(compiled_coordinate(target)).f == 0:
                return Verdict.refuse(601, "records target is not a "
                                           "reported/projected line")
            if any(a.data.get("records") == records for a in self.history):
                return Verdict.refuse(602, "reported line already recorded; "
                                           "records citation is single-use")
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
                  units={**BUILTIN_KINDS, **dict(d.get("units", {}))},
                  horizon_deadline=d["horizon_deadline"],
                  genealogy=tuple(d.get("genealogy", ())))
        b.members.add(owner)
        b.initial_holders = (owner,) + tuple(
            ig["holder"] for ig in d.get("initial_grants", []))
        self.boards[act.board] = b
        og = d["owner_grant"]
        g = self._mint_grant(board=b, granter=act.actor, holder=owner,
                             actions=og["actions"], scope=copy.deepcopy(og["scope"]),
                             placement=copy.deepcopy(og["placement"]))
        act.data["owner_grant_created"] = g.gid
        created = []
        for ig in d.get("initial_grants", []):
            b.members.add(ig["holder"])
            created.append(self._mint_grant(
                board=b, granter=act.actor, holder=ig["holder"],
                actions=ig["actions"], scope=copy.deepcopy(ig["scope"]),
                placement=copy.deepcopy(ig["placement"])).gid)
        if created:
            act.data["initial_grants_created"] = created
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

    @staticmethod
    def _narrows(parent, actions, scope, placement, check_uses=True):
        """Authority only narrows (spec 5.2, boundary pin 2026-12-18):
        a minted grant must nest inside the covering grant --
        actions, scope counterparty/kind (boundary pinned to board,
        not compared), uses,
        expiry, amount limit, placement. OPEN parent nests anything;
        OPEN child under a bounded parent widens and refuses.
        Born-empty bottom (5.2): empty actions or uses=0 authorises
        nothing, so it narrows inside every parent whatever its
        stated scope dimensions say."""
        if not set(actions) or scope.uses == 0:
            return None
        if OPEN not in parent.actions and \
                (OPEN in actions or not set(actions) <= set(parent.actions)):
            return "actions"
        for name in ("counterparty", "kind"):
            pv, cv = getattr(parent.scope, name), getattr(scope, name)
            if not isinstance(pv, ExplicitOpen) and \
                    (isinstance(cv, ExplicitOpen) or cv != pv):
                return f"scope.{name}"
        # scope.boundary is NOT a dimension of the permission order
        # (amendment 2026-12-18, boundary pin): grant comparison is
        # pinned to the board, so boundary differences neither narrow
        # nor widen. Boundary still governs where acts land --
        # admission, placement, posting destination scope (F4) are
        # judged at effect, untouched here. No syntactic join: each
        # act is authorised by one named grant alone (see _authority
        # single-grant search); grants are never merged.
        if check_uses and parent.uses_left is not None and \
                (isinstance(scope.uses, ExplicitOpen)
                 or scope.uses > parent.uses_left):
            return "uses"
        if _is_int(parent.scope.expiry) and \
                (isinstance(scope.expiry, ExplicitOpen)
                 or scope.expiry > parent.scope.expiry):
            return "expiry"
        if _is_int(parent.scope.amount_limit):
            if not _is_int(scope.amount_limit) or \
                    scope.amount_limit > parent.scope.amount_limit:
                return "amount_limit"
            if scope.amount_unit != parent.scope.amount_unit or \
                    (not isinstance(parent.scope.amount_kind, ExplicitOpen)
                     and scope.amount_kind != parent.scope.amount_kind):
                return "amount unit/kind"
        if not isinstance(parent.placement, ExplicitOpen):
            if isinstance(placement, ExplicitOpen) or \
                    not set(placement) <= set(parent.placement):
                return "placement"
        return None

    def _do_grant(self, act, b):
        # Phase1: minting nests inside the covering grant (KG pos6
        # sub-grant, P03 larger-than-held). Authority search takes a
        # covering grant that also nests the new grant; a grant-action
        # holder may not mint OPEN/unbounded authority from a bounded
        # grant. Counterparty/kind of the new scope are the authority
        # scope checked (post grant over a named source book).
        scope = act.data["scope"]
        cp = scope.counterparty if isinstance(scope.counterparty, str) else None
        kd = scope.kind if isinstance(scope.kind, str) else None
        bad, grant = self._authority(
            act, b, "grant", cp, kd,
            predicate=lambda g: self._narrows(
                g, act.data["actions"], scope,
                act.data["placement"]) is None)
        if bad:
            # Distinguish widening from no grant at all, for the clause.
            probe = Act("act", act.actor, b.bid, grant_id=act.grant_id)
            bad2, parent = self._authority(probe, b, "grant", cp, kd)
            if parent is not None:
                return Verdict.refuse(
                    702, "authority only narrows: minted grant widens "
                         "covering grant",
                    self._narrows(parent, act.data["actions"], scope,
                                  act.data["placement"]) or "")
            if bad2 is not None and bad2.code == 705:
                return bad2  # expired covering grant: time clause owns it
            return bad
        g = self._mint_grant(b, act.actor, self._holder_of(act),
                             act.data["actions"],
                             copy.deepcopy(scope),
                             copy.deepcopy(act.data["placement"]),
                             parent_gid=grant.gid)
        act.data["grant_created"] = g.gid
        self._consume_grant(grant)
        return Verdict.ok("grant under grant (Q47), nested in covering grant")

    def _do_delegate(self, act, b):
        parent = self.grants.get(act.grant_id or "")
        if parent is None or parent.holder != act.actor or parent.board != b.bid \
                or not parent.live:
            return Verdict.refuse(702, "delegate requires live held grant")
        if parent.scope.expired_at(b.clock):
            return Verdict.refuse(705, "grant expired at effect moment")
        chain = self._chain_refusal(parent, b)
        if chain:
            return chain
        actions, scope = act.data["actions"], act.data["scope"]
        # Authority only narrows: single _narrows guard (actions,
        # scope, uses, expiry, amount, placement).
        widened = self._narrows(parent, actions, scope,
                                act.data["placement"])
        if widened:
            return Verdict.refuse(702, "d-096 delegation never widens",
                                  widened)
        g = self._mint_grant(b, act.actor, self._holder_of(act), actions,
                             copy.deepcopy(scope),
                             copy.deepcopy(act.data["placement"]),
                             parent_gid=parent.gid)
        act.data["grant_created"] = g.gid
        self._consume_grant(parent)
        return Verdict.ok("delegate narrows")

    def _do_revoke(self, act, b):
        # F6 revoke standing: granter or root (board owner / initial
        # holders) only, under a revoke grant -- a revoke-action
        # holder who neither minted the target nor is root has no
        # standing over it. Exception: a self-consent grant
        # (granter == holder, d-112 revocable) may be revoked by its
        # holder-granter standing on the target itself, no separate
        # revoke grant needed. Holder alone (granted by another)
        # does not revoke; surrender is a different act.
        target = self.grants.get(act.data.get("target_grant", ""))
        grant = None
        self_consent = target is not None and target.board == b.bid \
            and act.actor == target.granter == target.holder
        if not self_consent:
            bad, grant = self._authority(act, b, "revoke")
            if bad:
                return bad
        if target is None or target.board != b.bid:
            return Verdict.refuse(702, "revoke unknown grant")
        if act.actor not in (target.granter, b.owner) \
                and act.actor not in b.initial_holders:
            return Verdict.refuse(702, "F6 revoke standing: granter or "
                                       "root only", target.gid)
        if target.revoked:
            return Verdict.refuse(706, "revoke final: grant already revoked")
        target.revoked = True
        self._consume_grant(grant)
        return Verdict.ok("revoke final; completed acts stand")

    def _do_amend_grant(self, act, b):
        # Phase1 (KG01-05 tails): standing is granter, holder, or board
        # owner; a stranger with an amend grant still has no standing
        # over someone else's grant. Holder self-narrowing stands on
        # the target grant itself; granter/owner amend under an
        # amend_grant covering grant. Amend never widens (spec 5.2;
        # KG04 root-widen is a declared break) and narrowing an amount
        # limit clips descendant grants to the new limit (KG01).
        g = self.grants.get(act.data.get("target_grant", ""))
        if g is None or g.board != b.bid:
            return Verdict.refuse(702, "amend unknown grant")
        if g.revoked:
            return Verdict.refuse(702, "d-096 amend never resurrects")
        chain = self._chain_refusal(g, b)
        if chain:
            return chain
        if act.actor not in (g.holder, g.granter, b.owner):
            return Verdict.refuse(702, "amend standing: granter, holder, "
                                       "or board owner only")
        grant = None
        if act.actor == g.holder and act.actor not in (g.granter, b.owner) \
                and not g.live:
            # Holder standing derives from the grant itself; a
            # born-empty/exhausted bottom authorises no holder act.
            # Granter/owner amend under their own amend_grant below.
            return Verdict.refuse(702, "born-empty grant authorises "
                                       "nothing: no holder amend standing")
        if act.actor != g.holder:
            bad, grant = self._authority(act, b, "amend_grant")
            if bad:
                return bad
        new_uses = act.data.get("uses_left")
        if new_uses is not None and \
                (not _is_int(new_uses) or new_uses < 0
                 or (g.uses_left is not None and new_uses > g.uses_left)):
            return Verdict.refuse(702, "d-096 amend never widens (uses)")
        new_actions = act.data.get("actions")
        if new_actions is not None and OPEN not in g.actions and \
                (OPEN in new_actions or not set(new_actions) <= set(g.actions)):
            return Verdict.refuse(702, "d-096 amend never widens (actions)")
        new_amount = act.data.get("amount_limit")
        if new_amount is not None:
            if not _is_int(new_amount) or new_amount < 0:
                return Verdict.refuse(710, "amend amount_limit int >= 0")
            if _is_int(g.scope.amount_limit) and \
                    new_amount > g.scope.amount_limit:
                return Verdict.refuse(702, "d-096 amend never widens "
                                           "(amount_limit)")
            unit = act.data.get("amount_unit", g.scope.amount_unit)
            kind = act.data.get("amount_kind", g.scope.amount_kind)
            if _is_int(g.scope.amount_limit) and \
                    (unit != g.scope.amount_unit
                     or (not isinstance(g.scope.amount_kind, ExplicitOpen)
                         and kind != g.scope.amount_kind)):
                return Verdict.refuse(702, "amend amount unit/kind must "
                                           "match the grant it narrows")
            if not isinstance(unit, str) or not unit:
                return Verdict.refuse(704, "amend amount limit must name "
                                           "its unit")
        # Commit (validate-all-then-commit).
        if new_uses is not None:
            g.uses_left = new_uses
            # Clip descendants to the narrowed budget (B1/P4): a
            # descendant never outlives the ancestor's remaining uses.
            frontier = [g.gid]
            while frontier:
                gid = frontier.pop()
                for child in self.grants.values():
                    if child.parent_gid == gid:
                        if child.uses_left is None or \
                                child.uses_left > new_uses:
                            child.uses_left = new_uses
                        frontier.append(child.gid)
        if new_actions is not None:
            g.actions = frozenset(new_actions)
        if new_amount is not None:
            g.scope.amount_limit = new_amount
            g.scope.amount_unit = act.data.get(
                "amount_unit", g.scope.amount_unit)
            g.scope.amount_kind = act.data.get(
                "amount_kind", g.scope.amount_kind)
            # Clip descendants (sub-grants minted under this grant).
            frontier = [g.gid]
            while frontier:
                gid = frontier.pop()
                for child in self.grants.values():
                    if child.parent_gid == gid:
                        if not _is_int(child.scope.amount_limit) or \
                                child.scope.amount_limit > new_amount:
                            child.scope.amount_limit = new_amount
                            child.scope.amount_unit = g.scope.amount_unit
                            child.scope.amount_kind = g.scope.amount_kind
                        frontier.append(child.gid)
        self._consume_grant(grant)
        return Verdict.ok("amend narrows (standing checked, descendants clipped)")

    # -- generic enacted act / intervals ---------------------------------
    def _do_act(self, act, b):
        c = compiled_coordinate(act)
        if coord_of(c).secondary:
            return self._do_secondary(act, b)
        action = VERBS[c].lower()  # data.action is record data, never authority (holes fix)
        # Phase1 (P01/P02 c20): REQUEST is consent-seeking (spec 5.5);
        # a record grant or a request grant authorises asking. It
        # effects nothing over the target -- the answering grant is
        # the authority act. Other generic acts still need their
        # verb action (record is not a universal act grant).
        if action == "request":
            bad, grant = self._authority(
                act, b, ("request", "record"),
                act.data.get("counterparty"), act.data.get("kind"),
                any_action=True)
        else:
            # Bridge action "act" or the verb itself; never data.action.
            bad, grant = self._authority(act, b, (action, "act"),
                                         act.data.get("counterparty"),
                                         act.data.get("kind"),
                                         any_action=True)
        if bad:
            return bad
        if b.profile:
            bad = b.profile.pace_refusal(act.data.get("pace"))
            if bad:
                return bad
        # Phase1 one-place (R01): an in-relation act naming k places
        # resource s in o; a resource already placed elsewhere refuses
        # (conservation). Census must still mark which in positions
        # are placement vs membership -- see amendment proposal.
        place = None
        if RELATIONS[coord_of(c).r] == "in" and act.roles.get("k") is not None:
            res, where = act.roles.get("s"), act.roles.get("o")
            if res in b.placements and b.placements[res] != where:
                return Verdict.refuse(703, "conservation/one-place: "
                                           "resource already placed",
                                      f"{res} in {b.placements[res]}")
            place = (res, where)
        if place:
            b.placements[place[0]] = place[1]
        if act.phase in (Phase.BEGIN, Phase.END):
            key = act.data.get("key") or (act.actor, c)
            if act.phase == Phase.BEGIN:
                b.intervals[key] = {"actor": act.actor,
                                    "index": len(self.history)}
            else:
                opened = b.intervals.pop(key, None)
                if opened is not None and opened.get("index") is not None \
                        and opened["index"] < len(self.history):
                    b.pending.pop(act_digest(self.history[opened["index"]]), None)
        if coord_of(c).m == 1 and coord_of(c).d == 0 and act.phase in (Phase.INSTANT, Phase.BEGIN):
            b.pending[getattr(act, "_submitted_digest", act_digest(act))] = {"c": c, "actor": act.actor,
                                          "roles": copy.deepcopy(act.roles)}
            if RELATIONS[coord_of(c).r] == "is":
                b.assertions[(act.roles.get("s"), act.roles.get("k"))] = copy.deepcopy(act.roles.get("m"))
        self._consume_grant(grant)
        return Verdict.ok("act under grant")

    def _do_secondary(self, act, b):
        c = compiled_coordinate(act)
        cite, target = self._secondary_antecedent(act)
        action = VERBS[c].lower()  # grant must name verb or OPEN (2.8)
        bad, grant = self._authority(act, b, action,
                                     act.data.get("counterparty"),
                                     act.data.get("kind"))
        if bad:
            return bad
        # Standing: antecedent actor, owner, or holder of verb/OPEN
        # grant (authority above already proved the grant).
        if b.profile:
            bad = b.profile.pace_refusal(act.data.get("pace"))
            if bad:
                return bad
        rel = RELATIONS[coord_of(c).r]
        if any(k in act.data for k in ("claimed_pair", "pair", "category",
                                       "claimed_category")):
            return Verdict.refuse(712, "secondary act derives no pair/category "
                                       "record; claimed pair refuses clause 11")
        # Standing (spec 2.8): antecedent actor, owner, or verb/OPEN
        # grant holder -- authority above proved grant held by actor.
        if act.actor not in (target.actor, b.owner) and grant.holder != act.actor:
            return Verdict.refuse(702, "secondary standing required")
        # Validate may-effect before commit.
        tgt_grant = None
        if rel == "may" and act.data.get("target_grant") is not None:
            tgt_grant = self.grants.get(act.data["target_grant"])
            if tgt_grant is None or tgt_grant.board != b.bid:
                return Verdict.refuse(702, "secondary may: unknown target grant")
            if act.actor not in (tgt_grant.granter, b.owner) and act.actor not in b.initial_holders:
                return Verdict.refuse(702, "secondary may: revoke standing granter/root only")
            if not grant.scope.matches(tgt_grant.holder,
                                       act.roles.get("k"), b.bid):
                return Verdict.refuse(702, "secondary may: target grant outside covering grant scope")
        if act.phase == Phase.BEGIN:
            b.intervals[cite] = {"actor": act.actor, "index": len(self.history),
                                 "secondary": True}
            self._consume_grant(grant)
            return Verdict.ok(f"secondary {VERBS[c]} begin claims pending {VERBS[c-1]}")
        # Commit effect per relation: close pending situation, never
        # rewrite antecedent, never post books (to releases pending qty).
        pend = b.pending.pop(cite, None)
        b.intervals.pop(cite, None)
        if rel == "to":
            tq = target.roles.get("m"); aq = act.roles.get("m")
            tv = tq.get("value") if isinstance(tq, dict) else tq
            av = aq.get("value") if isinstance(aq, dict) else aq
            if _is_int(tv) and _is_int(av) and tv > av:
                b.gaps.append(Absence("secondary-remainder", filler=f"{cite}:{tv-av}"))
        if rel in ("in", "is"):
            pass  # pending situation ends only; membership/assertion stand
        elif rel == "may" and tgt_grant is not None:
            tgt_grant.revoked = True
        # to: pending quantity released; books unchanged, conservation held.
        self._consume_grant(grant)
        return Verdict.ok(f"secondary {VERBS[c]} closes pending {VERBS[c-1]} ({rel})")

    def _do_begin(self, act, b):
        if coord_of(compiled_coordinate(act)).secondary:
            return self._do_secondary(act, b)
        bad, grant = self._authority(act, b, (VERBS[compiled_coordinate(act)].lower(), "begin"), any_action=True)
        if bad:
            return bad
        key = act.data.get("key") or (act.actor, compiled_coordinate(act))
        c = compiled_coordinate(act)
        if RELATIONS[coord_of(c).r] == "in" and act.roles.get("k") is not None:
            res, where = act.roles.get("s"), act.roles.get("o")
            if res in b.placements and b.placements[res] != where:
                return Verdict.refuse(703, "conservation/one-place: "
                                           "resource already placed",
                                      f"{res} in {b.placements[res]}")
            b.placements[res] = where
        b.intervals[key] = {"actor": act.actor, "index": len(self.history)}
        if coord_of(c).m == 1 and coord_of(c).d == 0:
            b.pending[getattr(act, "_submitted_digest", act_digest(act))] = {"c": c, "actor": act.actor,
                                          "roles": copy.deepcopy(act.roles)}
        self._consume_grant(grant)
        return Verdict.ok("begin")

    def _do_end(self, act, b):
        if coord_of(compiled_coordinate(act)).secondary:
            return self._do_secondary(act, b)
        bad, grant = self._authority(act, b, (VERBS[compiled_coordinate(act)].lower(), "end"), any_action=True)
        if bad:
            return bad
        key = act.data.get("key") or (act.actor, compiled_coordinate(act))
        opener = b.intervals[key]["actor"]
        if act.actor != opener and OPEN not in grant.actions \
                and "end" not in grant.actions:
            return Verdict.refuse(702, "end by interval opener or end-grant only")
        opener_index = b.intervals[key].get("index")
        del b.intervals[key]
        if opener_index is not None and opener_index < len(self.history):
            b.pending.pop(act_digest(self.history[opener_index]), None)
        c = compiled_coordinate(act)
        if RELATIONS[coord_of(c).r] == "in" and act.roles.get("k") is not None:
            res, where = act.roles.get("s"), act.roles.get("o")
            if b.placements.get(res) == where:
                del b.placements[res]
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
            # Boundary-side pre-consent needs boundary authority, and
            # the minted consent grant nests inside it (B1).
            actions = d.get("actions", {"admit"})
            placement = d.get("placement", OPEN)
            bad, grant = self._authority(
                act, b, "auto_accept", member, d.get("kind"),
                predicate=lambda g: self._narrows(
                    g, actions, d["scope"], placement) is None)
            if bad:
                probe = Act("act", act.actor, b.bid, grant_id=act.grant_id)
                bad2, _parent = self._authority(probe, b, "auto_accept",
                                                member, d.get("kind"))
                if bad2 is not None and bad2.code == 705:
                    return bad2
                return bad
        # Member-side pre-consent is the member's own act; granter is
        # the actor, never forged as the board owner.
        g = self._mint_grant(b, act.actor, member,
                             d.get("actions", {"admit"}),
                             copy.deepcopy(d["scope"]),
                             copy.deepcopy(d.get("placement", OPEN)),
                             parent_gid=grant.gid if grant else None)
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
            # Preserve the owning clause (B6): expired boundary grant
            # is 705, not rewrapped as 702.
            return Verdict.refuse(bad.code, "d-110 in-rule C: boundary "
                                            "authority required: " + bad.clause,
                                  bad.detail)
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
                            act.data.get("kind"), b.bid) \
                        and self._chain_refusal(g, b) is None:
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
    @staticmethod
    def _admitted_boundary(b, boundary) -> bool:
        """F4: a boundary is admitted iff it is the board itself
        (admitted by its opening), the owner, an initial holder, or
        a member admitted under in-rule C. Boundary/member are one
        registry in this kernel (spec gap declared); outside:<src>
        is not a board boundary and is exempt here, grant-scoped
        under Q55 instead."""
        return boundary == b.bid or boundary in b.members

    def _posting_admission_refusal(self, b, boundaries):
        """Authority clause 10, after the covering-grant check and
        before books: every non-outside boundary a posting touches
        must already be admitted; posting does not birth admission
        (book birth follows admission + grant, s8.7)."""
        for boundary in boundaries:
            if isinstance(boundary, str) and \
                    boundary.startswith("outside:"):
                continue
            if not self._admitted_boundary(b, boundary):
                return Verdict.refuse(
                    702, "F4 posting requires admitted boundary + grant "
                         "(in-rule C): boundary not admitted", boundary)
        return None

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
        def within_amount(g):
            # Per-act amount limit (KU01): quantity in the named
            # kind/unit must not exceed the grant limit.
            if not _is_int(g.scope.amount_limit):
                return True
            if not isinstance(g.scope.amount_kind, ExplicitOpen) and \
                    g.scope.amount_kind != d["kind"]:
                return False
            return d["quantity"] <= g.scope.amount_limit
        def f4_scope(g):
            # Every leg boundary covered (holes fix): a non-board,
            # non-outside boundary must be the grant counterparty
            # (or OPEN counterparty); judging from_boundary only let
            # plant->bob pass under a counterparty=plant grant.
            if not within_amount(g):
                return False
            # Counterparty scope names the destination boundary
            # (issuance: the outside source, checked in covers).
            dest = d["to_boundary"]
            if not issuing and dest != b.bid and \
                    not isinstance(g.scope.counterparty, ExplicitOpen) \
                    and g.scope.counterparty != dest:
                return False
            # Residual (documented): Q55 issuance grant naming
            # unit/maximum/expiry vs OPEN owner grant is a broader
            # declared break (34 fixtures); not silently widened here
            # beyond source/kind/post+issue coverage already checked.
            return True
        bad, grant = self._authority(
            act, b, actions,
            d["from_boundary"] if issuing else d["to_boundary"],
            d["kind"], predicate=f4_scope)
        if bad:
            probe = Act("act", act.actor, b.bid, grant_id=act.grant_id)
            bad2, covering = self._authority(
                probe, b, actions,
                d["from_boundary"] if issuing else d["to_boundary"],
                d["kind"])
            if covering is not None:
                return Verdict.refuse(
                    702, "grant amount limit: quantity exceeds the "
                         "limit the grant names",
                    f"{d['quantity']} > {covering.scope.amount_limit} "
                    f"{covering.scope.amount_unit}")
            if issuing and bad.code == 702 and "ancestor" not in bad.clause:
                return Verdict.refuse(702, "Q55 outside issuance grant-scoped: "
                                           "grant must cover post+issue for "
                                           "this source/kind", bad.detail)
            return bad
        bad = self._posting_admission_refusal(
            b, (d["from_boundary"], d["to_boundary"]))
        if bad:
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
        # G3 self-post: same (boundary,kind) both sides, net zero,
        # gross legs recorded in history as submitted; balance is
        # judged net over the act, so no insufficient-balance
        # refusal from reading the debit leg first. Reserve to the
        # reserve book is a different key and still judged gross.
        self_post = (src == dst and not reserve)
        if not issuing and not self_post and \
                b.books.get(src, 0) < d["quantity"]:
            return Verdict.refuse(703, "insufficient balance")
        # Commit (conservation: outside goes negative, total invariant).
        b.books[src] = b.books.get(src, 0) - d["quantity"]
        target = (d["to_boundary"] + ":reserve", d["kind"]) if reserve else dst
        b.books[target] = b.books.get(target, 0) + d["quantity"]
        if reserve and dst not in b.books:
            b.books[dst] = 0  # zero book exists; closure must disposition it
        self._consume_grant(grant)
        return Verdict.ok("conservation posting" + (" (issuance)" if issuing else "")
                          + (" (self-post, net zero, gross legs recorded)" if self_post else ""))

    def _do_reserve_release(self, act, b):
        d = act.data
        bad, grant = self._authority(act, b, "reserve_release",
                                     d["boundary"], d["kind"])
        if bad:
            return bad
        bad = self._posting_admission_refusal(b, (d["boundary"],))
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

    # -- category bridge kinds: plain kernel refuses named --------------
    def _do_post_pair(self, act, b):
        # Authority clause 10 before category law clause 11 (B7):
        # unauthorised actors refuse 702/705, not 712.
        bad, _grant = self._authority(
            act, b, ("post",), act.data["boundary"],
            kinds=[leg[0] for leg in act.data["legs"]])
        if bad:
            return bad
        bad = self._posting_admission_refusal(b, (act.data["boundary"],))
        if bad:
            return bad
        return Verdict.refuse(
            712, "post_pair compiles via bridge but the plain kernel "
                 "has no category layer: kind axes undeclared here",
            "use CategoryKernel")

    def _do_define_kind(self, act, b):
        bad, _grant = self._authority(act, b, "define_kind",
                                      None, act.data["name"])
        if bad:
            return bad
        return Verdict.refuse(
            712, "define_kind compiles via bridge but the plain kernel "
                 "has no category layer: kind axes undeclared here",
            "use CategoryKernel")

    def balance(self, board, boundary, kind):
        """Derived Reader view, never kernel truth."""
        return self.boards[_fold_ascii(board)].books.get(
            (_fold_ascii(boundary), _fold_ascii(kind)), 0)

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
        # Pending situations / secondary intervals are pending items
        # (spec 2.8/4.4): disposition each by digest, never silently
        # drop or complete. data.pending_disposition {digest: how}.
        # (Checked by caller via _pending_disposition_refusal; here
        # books only.)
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

    def _pending_disposition_refusal(self, act, b):
        want = set(b.pending) | {k for k, v in b.intervals.items()
                                 if isinstance(v, dict) and v.get("secondary")}
        if not want:
            return None
        disp = act.data.get("pending_disposition")
        if not isinstance(disp, dict) or set(disp) != want or any(
                v not in ("settle", "transfer", "typed-gap")
                for v in disp.values()):
            return Verdict.refuse(
                704, "closure disposition must cover every live pending "
                     "situation/secondary interval by digest "
                     "(spec 2.8/4.4 settle/transfer/typed-gap)",
                f"pending {sorted(want)}")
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
        pdisp = act.data.get("pending_disposition") or {}
        for digest in sorted(pdisp):
            if pdisp[digest] == "typed-gap":
                b.gaps.append(Absence("pending-closure-gap", filler=digest))
        b.pending.clear()
        for key in [k for k, v in b.intervals.items()
                    if isinstance(v, dict) and v.get("secondary")]:
            del b.intervals[key]
        for offer in b.offers.values():
            if offer["state"] == "live":
                offer["state"] = "void-closed"
        for g in self.grants.values():
            if g.board == b.bid and g.actions == frozenset({"admit"}):
                g.revoked = True  # pending consent dies with board
        b.state = "closed"
        b.forced_close = forced
        return Verdict.ok("closed" + (" forced, Reader-marked" if forced else ""))

    def _close_with_authority(self, act, b, action, forced=False):
        bad, grant = self._authority(act, b, action)
        if bad:
            return bad
        bad = self._validate_disposition(b, act.data.get("disposition")) \
            or self._pending_disposition_refusal(act, b)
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
        if b.offers.get(oid, {}).get("state") == "live":
            return Verdict.refuse(706, "live close offer already recorded", oid)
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
        bad = self._validate_disposition(b, act.data.get("disposition")) \
            or self._pending_disposition_refusal(act, b)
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
        bad = self._pending_disposition_refusal(act, b)
        if bad:
            return bad
        pdisp = act.data.get("pending_disposition") or {}
        for digest, how in pdisp.items():
            if how == "transfer" and digest in b.pending:
                successor.pending[digest] = b.pending[digest]
            elif how == "typed-gap":
                b.gaps.append(Absence("pending-severance-gap", filler=digest))
        b.pending.clear()
        for k, v in list(b.books.items()):
            successor.books[k] = successor.books.get(k, 0) + v
        b.books.clear()
        for offer in b.offers.values():
            if offer["state"] == "live":
                offer["state"] = "void-severed"
        for g in self.grants.values():
            if g.board == b.bid and g.actions == frozenset({"admit"}):
                g.revoked = True
        b.state = "severed"
        successor.genealogy = successor.genealogy + (b.bid,)
        self._consume_grant(grant)
        return Verdict.ok("severance: books transferred, genealogy declared")

    # -- seal / contact ------------------------------------------------------
    def _do_seal(self, act, b):
        bad, grant = self._authority(act, b, "seal")
        if bad:
            return bad
        act.data["seal_digest"] = self.history_digest()  # canonical prefix digest, 10.1a
        self._consume_grant(grant)
        return Verdict.ok("seal prefix integrity (canonical-order digest)")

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
