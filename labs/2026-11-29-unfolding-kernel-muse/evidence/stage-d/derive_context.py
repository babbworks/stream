"""derive_context v2 — Stage D prep, Python stdlib only, local.

Status: design + test harness. No GitHub writes, no Lab tool work.

What Stage C found (STAGE-C-REPORT.md, ~/workspace/stream-stage-c/):
  * Full-position recovery 75/75, round-trip 74/75, Books identical.
  * The specified derive_context did NOT EXIST (note 12 defines only the
    signature and the constraints; "Define a total, deterministic function"
    is an open task). Best audit candidate (CAND-A): 4/75 correct.
  * F and O are properties of the verb's assigned position, not of any
    payload field. S is not determined by carrying a quantity.

This file WRITES the function, taking the three inputs Stage C says are
missing:
  1. a kind-definition table (KindTable),
  2. a declared owner boundary (OwnerBoundary),
  3. a per-fact frame anchor (FrameAnchor).

Design verdict, stated up front (see REPORT for the evidence):
  v2 is total and honest — it refuses (Ambiguous) where its inputs do not
  decide — but it does NOT pass on this corpus, and it CANNOT pass without
  the verb table, because on this corpus F/S/O are constant per verb while
  every one of the three new inputs is constant across verbs that share it.
  The no-label-lookup constraint HAS to go if the claim is to be kept: the
  only passing construction (Mode C control, included for comparison) keys
  the kind table on the verb. The stored form is therefore really
  "6 bits + a verb table", not "6 bits + derivation".

  The function itself never sees the verb name or the position code. The
  harness enforces this: derive_context receives only kind_definition,
  role_values, log_frame, owner_boundary, frame_anchor and the stored six
  bits (used ONLY to select which role is the O-relevant principal and to
  check legs balance — never to look up context).

Signature (extends note 12 §2, which gave
    derive_context(kind_definition, role_values, log_frame)
        -> Context | Ambiguous | Invalid
with constraints: no label lookup, no wall-clock heuristic):

    derive_context(kind_definition, role_values, log_frame,
                   *, owner_boundary, frame_anchor, stored6=None)
        -> Outcome  # verdict: "Context" | "Ambiguous" | "Invalid"

  kind_definition : KindDef | None — the definition of the fact's *entity*
      kind, from the payload `kind` field (actor, pool, meter, unit,
      profile, view, genesis, segment, seal), or None if the fact carries
      no kind. NOTE: this is the kind of the entity the fact is about, NOT
      the kind of the fact (the verb). That distinction is the whole story.
  role_values     : RoleValues — subject, object, actor, recorder, grantee
      (`for`), measure (q/u/legs/use), scope. Parsed from the payload.
  log_frame       : LogFrame — log id, apparatus kind set, conserved units,
      whole-log entity registry (id -> kind, from CREATE facts).
  owner_boundary  : OwnerBoundary — declared member principals (Genesis
      roots + registered actors), excluded principals, declared flag.
  frame_anchor    : FrameAnchor | None — the fact's anchor: the line object
      plus its kind resolved from the registry, or the log itself.
  stored6         : dict(rel, dir, mod, phase) | None — the six stored bits.
      Used only for role selection and legs validation, never for context.

Rules per bit (full statement in the REPORT, §2):
  F (frame/world): from the frame anchor — the anchor is the log itself,
      a segment, or an entity whose kind is an apparatus kind -> frame;
      an anchor whose kind is a declared subject kind -> world; else
      Ambiguous. Falls back to kind_definition.frame_domain if no anchor.
  S (sign/substance): from kind_definition.effect_class ONLY — a
      representation act -> sign, a conserved-effect act -> substance.
      Quantity presence is NEVER used (Stage C proved it fails both ways:
      ACT without `use` is substance; QUERY/ESTIMATE/AMEND with quantities
      are sign). No kind definition -> Ambiguous.
  M (actual/possible): NOT derived. M is one of the six stored bits, so it
      is given, not recovered. There is no M rule in v2 by design.
  O (self/other): from the owner boundary — the O-relevant principal
      (actor, else grantee, else subject-if-principal; legs accounts for
      TO facts) inside the boundary -> self; a known principal outside
      it -> other; wildcard / unregistered / absent principal -> Ambiguous.
      The recorder is NOT the comparator (that was CAND-A's error: every
      CREATE in the corpus is self regardless of recorder).

Return contract (note 12: "Each valid fact must either derive one context
or produce a specified refusal/unknown result"):
  Outcome.verdict == "Context"   -> f, s, o are all 0/1.
  Outcome.verdict == "Ambiguous" -> at least one bit is "AMB", with a
      per-bit reason naming the missing input. Refusal, not failure.
  Outcome.verdict == "Invalid"   -> the INPUTS are contradictory or
      malformed (bad enum in the kind table; a principal both in and out
      of the boundary; legs that do not balance per unit; no recorder).
      Invalid is about the inputs, never about the corpus entry's verb.
  The function never raises on well-formed input: totality is tested.

Modes run by the harness (see main()):
  Mode A — corpus as-is, v2 inputs ABSENT (empty kind table, undeclared
      boundary, no anchors). Expected: 0 correct, 75 Ambiguous, 0 wrong.
      The honest "total function that refuses".
  Mode B — corpus + the v2 inputs as the seed would have to supply them,
      built ONLY from non-verb information (payload kinds, Genesis roots,
      CREATE registry, line objects). The real test.
  Mode C — CONTROL, not v2: a verb-keyed kind table (kind := verb, FSO
      read from the position table). 75/75 by construction. Included ONLY
      to demonstrate that a pass requires the verb table, i.e. that the
      no-label-lookup constraint must go. Labelled CONTROL everywhere.

Lemmas computed by the harness (not asserted):
  L1 stored bits alone cannot determine context: stored-6 groups with
     mixed FSO (expect 2: (is,0,0,instant) CREATE/NOTE, (to,1,0,instant)
     ACK/PAY).
  L2 same actor, different O: ACT vs QUERY, actor agent:claude-07.
  L3 same object, different F: task-83, AMEND (frame) vs NOTE (world).
  L4 FSO constant per verb (expect 13/13 verbs single-valued).
  L5/L6 the verb-proxy artefact: kind-field presence implies F=0 (42/42)
     and S=0 (42/42) in this corpus — so any kind-table score on F/S is
     measured on frame/sign facts only.
"""

from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from pathlib import Path

# ---------------------------------------------------------------------------
# Paths / corpus provenance
# ---------------------------------------------------------------------------

STAGE_C_DIR = Path.home() / "workspace" / "stream-stage-c"
WORK_DIR = Path.home() / "workspace" / "stream-unfolding-work"
CORPUS_SHA256 = "4d1dc36e388222af3e0b4cf1985bc189e83662f4d3c4206d6fb31d55eb2827ec"
# Corpus at babbworks/stream main 5d18970, verified byte-identical 2026-11-29.
# Stage C local copies are from main 7761b9a (PR #8, child of 5d18970).

sys.path.insert(0, str(STAGE_C_DIR))
from model import bits as position_bits  # noqa: E402  (ground truth only)
from model import encode as position_encode  # noqa: E402  (ground truth only)

CONSERVED_UNITS = {"h", "xs", "J", "kWh", "B", "kg", "L", "m3", "#", "USD",
                   "ti", "to", "tr", "tw"}  # si-units@1 + agent-ops@1; s is NOT conserved

PRINCIPAL_PREFIXES = ("human:", "agent:", "host:", "vendor:")

AMB = "AMB"  # ambiguous bit value


# ---------------------------------------------------------------------------
# v2 input structures
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class KindDef:
    """One entry of the kind-definition table.

    frame_domain: "apparatus" | "subject" | "unknown" — whether instances
        of this kind belong to the recording apparatus/definitions or to
        the represented subject matter (note 19 §7, F obligation).
    effect_class: "representation" | "conserved-effect" | "unknown" —
        whether the described act of this kind only conveys a
        representation (sign) or moves/consumes a conserved resource
        (substance). This is about the DESCRIBED ACT, not the bytes and
        not the presence of a quantity (note 19 §7, S obligation).
    rationale: why this entry says what it says, and what would falsify it.
    """
    name: str
    frame_domain: str  # apparatus | subject | unknown
    effect_class: str  # representation | conserved-effect | unknown
    rationale: str = ""

    def validate(self) -> str | None:
        if self.frame_domain not in ("apparatus", "subject", "unknown"):
            return f"KindDef {self.name!r}: bad frame_domain {self.frame_domain!r}"
        if self.effect_class not in ("representation", "conserved-effect", "unknown"):
            return f"KindDef {self.name!r}: bad effect_class {self.effect_class!r}"
        return None


# The v2 kind table. Built ONLY from the sources' semantics and the kinds
# that actually occur in the corpus payloads. It is keyed on ENTITY kind
# (the payload `kind` field), never on the verb.
#
# JUDGEMENT CALLS, flagged rather than hidden (see REPORT §2):
#   * actor/pool -> apparatus: the log's own register of actors/pools is
#     part of the recording apparatus (the Register is a projection of the
#     log, note 12 §5; Genesis establishes roots as log structure, §3.3).
#     The entities themselves are world entities, and this entry encodes
#     "facts that define/register instances of this kind are frame acts".
#     It works ONLY because the corpus never uses kind=actor/pool in a
#     non-definitional fact. Sensitivity run in main() measures the cost
#     of the opposite declaration (actor/pool -> subject).
#   * meter -> apparatus: the meter is the recording instrument itself
#     ("PDU 4, outlet 3", sampling every 8) — part of the recording
#     apparatus per note 19 §7 F ("recording apparatus/definitions").
#   * unit/profile/view/genesis/segment/seal -> apparatus + representation:
#     definitions and log structure (note 12 §2.1 layer 4: interpretation
#     packs are reader knowledge K, not world facts).
#   * NO kind has effect_class "conserved-effect": defining a unit — even
#     a conserved one — is a representation act. The entity-kind table
#     cannot yield substance, because substance is a property of the
#     described ACT and no entity kind in the corpus names an act. This is
#     a finding, not an omission: S=1 is never derived in Mode B.
KIND_TABLE: dict[str, KindDef] = {
    "genesis": KindDef("genesis", "apparatus", "representation",
        "Genesis establishes the log boundary itself (note 12 §3.3)."),
    "segment": KindDef("segment", "apparatus", "representation",
        "Segments are log structure, not subject matter."),
    "seal": KindDef("seal", "apparatus", "representation",
        "A seal is a commitment over log bytes (note 12 §6.3)."),
    "unit": KindDef("unit", "apparatus", "representation",
        "A unit definition belongs to an interpretation pack (note 12 §2.1 "
        "layer 4); defining a conserved unit states a definition, it moves nothing."),
    "profile": KindDef("profile", "apparatus", "representation",
        "A profile defines run-span pairing rules; a definition, not a transfer."),
    "view": KindDef("view", "apparatus", "representation",
        "A view defines a projection method; a definition, not a transfer."),
    "meter": KindDef("meter", "apparatus", "representation",
        "JUDGEMENT: the meter is the recording instrument itself, part of "
        "the recording apparatus (note 19 §7 F). Its definition states what "
        "is measured; it moves nothing."),
    "actor": KindDef("actor", "apparatus", "representation",
        "JUDGEMENT (verb-proxy warning, REPORT §4): the log's register of "
        "actors is apparatus; this encodes 'facts defining/registering an "
        "actor are frame acts'. The actor itself is a world entity. Only "
        "valid because the corpus never uses kind=actor outside CREATE/GRANT/AMEND."),
    "pool": KindDef("pool", "apparatus", "representation",
        "JUDGEMENT (same warning as actor): a pool is the log's own "
        "bookkeeping structure for a host's resources; registering it is a frame act."),
}

# Subject kinds declared in the v2 seed table: NONE. No kind occurring in
# the corpus is declared a subject-matter kind, because every kind that
# occurs is a definition/registry/log kind. A world fact's kind (e.g. a
# task kind, a payment kind) does not exist in this corpus. This empty set
# is itself a finding: the anchor rule can only ever say "frame" or "don't
# know", never "world", on this corpus.


@dataclass(frozen=True)
class RoleValues:
    """The fact's roles, parsed from the payload. No verb, no code."""
    subject: str | None = None      # line object
    actor: str | None = None        # payload `actor`
    recorder: str | None = None     # payload `rec`
    grantee: str | None = None      # payload `for` (MAY facts)
    scope: str | None = None        # payload `scope`
    q: str | None = None            # payload `q`
    u: str | None = None            # payload `u`
    legs: tuple | None = None       # payload `legs`
    use: dict | None = None         # payload `use`
    kind_field: str | None = None   # payload `kind` (entity kind)


@dataclass(frozen=True)
class LogFrame:
    """The log frame: what the reader knows about this log (note 12 §2)."""
    log_id: str
    apparatus_kinds: frozenset = frozenset(
        {"genesis", "segment", "seal", "unit", "profile", "view", "meter",
         "actor", "pool"})
    subject_kinds: frozenset = frozenset()  # none declared (see above)
    conserved_units: frozenset = frozenset(CONSERVED_UNITS)
    # Whole-log entity registry: id -> set of kinds ever CREATE'd for it.
    # Set-valued DELIBERATELY: an entity can hold several kinds at once
    # (host:build-01 is registered as both actor and pool), and the
    # Register never erases a claim (note 12 §2.2; BKL-02). A single-kind
    # registry would make membership order-dependent on which CREATE came
    # last — a harness bug caught by the first run (see REPORT §3).
    registry: dict = field(default_factory=dict)


@dataclass(frozen=True)
class OwnerBoundary:
    """A declared owner/responsibility boundary (note 19 §7, O obligation).

    members: principals that count as self for this log (Genesis roots +
        registered actors). excluded: principals explicitly outside.
    declared: False means no boundary was ever declared for this log —
        then O is ALWAYS Ambiguous (membership unknown is not "outside").
    """
    members: frozenset = frozenset()
    excluded: frozenset = frozenset()
    declared: bool = False

    def validate(self) -> str | None:
        clash = self.members & self.excluded
        if clash:
            return f"OwnerBoundary: principals both in and out: {sorted(clash)}"
        return None


@dataclass(frozen=True)
class FrameAnchor:
    """A per-fact frame anchor: what the fact is about, and how.

    anchor_id: the entity the fact concerns (here: the line object).
    anchor_kinds: that entity's kinds from the registry (a set — an
        entity can hold several), or empty if the entity was never
        registered in this log. Note the anchor does NOT say whether the
        fact defines, uses, or amends the anchor — the corpus carries no
        such field, and that missing relation is itself one of the
        findings (REPORT §5).
    """
    anchor_id: str
    anchor_kinds: frozenset = frozenset()


@dataclass
class Outcome:
    """derive_context result: Context | Ambiguous | Invalid, with traces."""
    verdict: str  # "Context" | "Ambiguous" | "Invalid"
    F: int | str = AMB
    S: int | str = AMB
    O: int | str = AMB
    trace: str = ""
    invalid_reason: str = ""

    def fso(self):
        return (self.F, self.S, self.O)


# ---------------------------------------------------------------------------
# derive_context v2
# ---------------------------------------------------------------------------

def derive_context(kind_definition, role_values, log_frame,
                   *, owner_boundary, frame_anchor, stored6=None) -> Outcome:
    """Total, deterministic context derivation (v2).

    Never raises on well-formed input. Returns Context (all three bits),
    Ambiguous (at least one bit undecided, with reasons), or Invalid (the
    INPUTS are contradictory/malformed). The verb name and position code
    are never consulted: they are not parameters.
    """
    traces: list[str] = []

    # ---- Invalid: malformed inputs (checked first, deterministically) ----
    if kind_definition is not None:
        err = kind_definition.validate()
        if err:
            return Outcome("Invalid", invalid_reason=err,
                           trace=f"INVALID: {err}")
    err = owner_boundary.validate()
    if err:
        return Outcome("Invalid", invalid_reason=err, trace=f"INVALID: {err}")
    if role_values.recorder is None:
        return Outcome("Invalid", invalid_reason="no recorder in role_values",
                       trace="INVALID: fact carries no recorder (AST contract: "
                             "Entry has a recorder, note 12 §2.2)")
    if role_values.legs:
        bal_err = _legs_balance_error(role_values.legs)
        if bal_err:
            return Outcome("Invalid", invalid_reason=bal_err,
                           trace=f"INVALID: {bal_err}")

    # ---- F: frame/world, from the frame anchor, else the kind definition --
    F: int | str = AMB
    if frame_anchor is not None:
        aid = frame_anchor.anchor_id
        kinds = set(frame_anchor.anchor_kinds)
        if aid == "log" or aid.startswith("log:"):
            F = 0
            traces.append("F=frame: anchor is the log itself (recording apparatus)")
        elif aid.startswith("seg-"):
            F = 0
            traces.append("F=frame: anchor is a log segment (log structure)")
        elif kinds:
            app = kinds & set(log_frame.apparatus_kinds)
            sub = kinds & set(log_frame.subject_kinds)
            if app and not sub:
                F = 0
                traces.append(f"F=frame: anchor kind(s) {sorted(app)} are apparatus kinds")
            elif sub and not app:
                F = 1
                traces.append(f"F=world: anchor kind(s) {sorted(sub)} are subject kinds")
            elif app and sub:
                traces.append(f"F=AMB: anchor kinds conflict (apparatus {sorted(app)} "
                              f"vs subject {sorted(sub)})")
            else:
                traces.append(f"F=AMB: anchor kind(s) {sorted(kinds)} classified "
                              "neither apparatus nor subject")
        else:
            traces.append("F=AMB: anchor entity was never registered in this "
                          "log, so its kind is unknown")
    if F is AMB and kind_definition is not None:
        if kind_definition.frame_domain == "apparatus":
            F = 0
            traces.append(f"F=frame: kind {kind_definition.name!r} frame_domain=apparatus")
        elif kind_definition.frame_domain == "subject":
            F = 1
            traces.append(f"F=world: kind {kind_definition.name!r} frame_domain=subject")
        else:
            traces.append(f"F=AMB: kind {kind_definition.name!r} frame_domain=unknown")
    if F is AMB:
        traces.append("F=AMB: no frame anchor and no kind frame_domain")

    # ---- S: sign/substance, from the kind definition ONLY ----------------
    # Deliberately NO quantity fallback: Stage C proved carrying a quantity
    # does not determine S (ACT without `use` is substance; QUERY with
    # `use`, ESTIMATE with q USD, AMEND with `legs` are sign). Quantity
    # presence is recorded as a validation NOTE only; it never flips S.
    S: int | str = AMB
    if kind_definition is not None:
        if kind_definition.effect_class == "representation":
            S = 0
            traces.append(f"S=sign: kind {kind_definition.name!r} effect_class=representation")
        elif kind_definition.effect_class == "conserved-effect":
            S = 1
            traces.append(f"S=substance: kind {kind_definition.name!r} effect_class=conserved-effect")
        else:
            traces.append(f"S=AMB: kind {kind_definition.name!r} effect_class=unknown")
    else:
        traces.append("S=AMB: no kind definition; quantity presence does not "
                      "determine S (Stage C: ACT-no-use is substance, "
                      "QUERY/ESTIMATE/AMEND-with-quantity are sign)")
    qty = _carries_quantity(role_values, log_frame.conserved_units)
    if S == 0 and qty:
        traces.append(f"S-NOTE: sign fact carries a quantity ({qty}); legal — "
                      "the quantity is the content of a message/claim, not an expenditure")
    if S == 1 and not qty:
        traces.append("S-NOTE: substance fact carries no itemised quantity; legal — "
                      "the expenditure may be itemised by a later fact (cf. ACT begin/end)")

    # ---- O: self/other, from the declared owner boundary -----------------
    # Principal selection (in order): actor, else grantee, else subject if
    # it is a principal id. For TO facts with legs, the boundary-crossing
    # rule applies instead (note 19 §7: internal allocation vs exchange
    # across declared parties; BKL-05 boundary accounting).
    # The recorder is NOT the comparator (CAND-A's error).
    O: int | str = AMB
    if (stored6 is not None and stored6.get("rel") == "to"
            and role_values.legs):
        O, o_trace = _legs_boundary(role_values.legs, owner_boundary)
        traces.append(o_trace)
    else:
        principal = _o_principal(role_values)
        if principal is None:
            traces.append("O=AMB: no principal determinable "
                          "(no actor, no grantee, subject is not a principal)")
        elif principal == "WILDCARD":
            traces.append("O=AMB: grantee is a wildcard (agent:*); membership undecidable")
        elif not owner_boundary.declared:
            traces.append("O=AMB: no owner boundary declared for this log")
        elif principal in owner_boundary.members:
            O = 0
            traces.append(f"O=self: principal {principal} is inside the owner boundary")
        elif _is_known_principal(principal, log_frame.registry):
            O = 1
            traces.append(f"O=other: principal {principal} is a known principal "
                          "outside the owner boundary")
        else:
            traces.append(f"O=AMB: membership of {principal} unknown "
                          "(not in boundary, not in registry)")

    verdict = "Context" if (F, S, O) != (AMB, AMB, AMB) and AMB not in (F, S, O) \
        else "Ambiguous"
    return Outcome(verdict, F=F, S=S, O=O, trace="; ".join(traces))


def _carries_quantity(rv: RoleValues, conserved) -> str:
    """What conserved quantity, if any, the fact carries (NOTE only)."""
    if rv.legs:
        return "legs"
    if rv.q is not None and rv.u in conserved:
        return f"q with conserved unit {rv.u}"
    if rv.use:
        return "use"
    return ""


def _o_principal(rv: RoleValues) -> str | None:
    if rv.actor is not None:
        return rv.actor
    if rv.grantee is not None:
        return "WILDCARD" if "*" in rv.grantee else rv.grantee
    if rv.subject is not None and rv.subject.startswith(PRINCIPAL_PREFIXES):
        return rv.subject
    return None


def _is_known_principal(pid: str, registry: dict) -> bool:
    return pid in registry or pid.startswith(PRINCIPAL_PREFIXES)


def _legs_balance_error(legs) -> str | None:
    """Conservation check (BKL-05): legs must sum to zero per unit."""
    sums: dict[str, Decimal] = defaultdict(Decimal)
    for leg in legs:
        try:
            q = Decimal(str(leg["q"]))
        except (InvalidOperation, KeyError, TypeError):
            return f"legs quantity not exact: {leg!r}"
        sums[leg.get("u", "?")] += q
    for unit, total in sums.items():
        if total != 0:
            return (f"legs do not balance: unit {unit} sums to {total} "
                    "(conservation violated, BKL-05)")
    return None


def _legs_boundary(legs, boundary: OwnerBoundary):
    """TO-with-legs O rule: a transfer spanning the boundary is other;
    wholly inside is self; anything else is Ambiguous."""
    if not boundary.declared:
        return AMB, "O=AMB: legs present but no owner boundary declared"
    accounts = [leg.get("a") for leg in legs]
    inside = [a for a in accounts if a in boundary.members]
    outside = [a for a in accounts
               if a is not None and a not in boundary.members
               and a.startswith(PRINCIPAL_PREFIXES)]
    if inside and outside:
        return 1, (f"O=other: legs span the owner boundary "
                   f"(inside {inside}, outside {outside})")
    if inside and not outside:
        return 0, f"O=self: all legs accounts inside the boundary {inside}"
    return AMB, f"O=AMB: legs accounts {accounts} do not decide the boundary"


# ---------------------------------------------------------------------------
# Harness: parse the corpus, build v2 inputs from non-verb information only
# ---------------------------------------------------------------------------

def parse_line(line):
    t, ty, obj, js = line.split(" ", 3)
    payload = json.loads(js)
    profile, _, rest = ty.rpartition(":") if ":" in ty else ("", "", ty)
    mark = rest[-1] if rest[-1] in "()*" else ""
    verb = rest[:len(rest) - len(mark)]
    return t, ty, obj, payload, verb, mark


def build_inputs(corpus):
    """Build v2 inputs from the corpus using ONLY non-verb information.

    Log groups: demo + "your log" are one log (acme: shared Genesis
    log:acme, shared task-83, COMMIT rec log:acme). conformance is logs
    c1/c2 (roots actor:root). pack is definition bundles with no Genesis
    and hence no declared owner boundary.
    Registry: whole-log (all CREATE facts in the log), NOT prefix-only.
    This is GENEROUS to v2: a prefix-correct registry would resolve fewer
    anchors (a CREATE's own subject does not exist yet at its prefix) and
    could only make more entries Ambiguous. Any failure below therefore
    cannot be blamed on the registry approximation.
    """
    groups = {"acme": [], "conformance": [], "pack": []}
    for src, line in corpus:
        groups["pack" if src == "pack" else
               "conformance" if src == "conformance" else "acme"].append(line)

    frames: dict[str, LogFrame] = {}
    boundaries: dict[str, OwnerBoundary] = {}
    for gid, lines in groups.items():
        registry: dict[str, set] = defaultdict(set)
        roots: set[str] = set()
        for line in lines:
            _, _, obj, payload, verb, _ = parse_line(line)
            if verb == "CREATE" and payload.get("kind"):
                registry[obj].add(payload["kind"])
            if payload.get("kind") == "genesis":
                roots.update(payload.get("root", []))
        frames[gid] = LogFrame(
            log_id=gid,
            registry={eid: frozenset(ks) for eid, ks in registry.items()})
        members = set(roots) | {eid for eid, ks in registry.items()
                                if "actor" in ks}
        boundaries[gid] = OwnerBoundary(members=frozenset(members),
                                        declared=bool(roots))
    return frames, boundaries


def group_of(src: str) -> str:
    return "pack" if src == "pack" else "conformance" if src == "conformance" else "acme"


def roles_of(obj, payload) -> RoleValues:
    return RoleValues(
        subject=obj,
        actor=payload.get("actor"),
        recorder=payload.get("rec"),
        grantee=payload.get("for"),
        scope=payload.get("scope"),
        q=payload.get("q"),
        u=payload.get("u"),
        legs=tuple(payload["legs"]) if "legs" in payload else None,
        use=payload.get("use"),
        kind_field=payload.get("kind"),
    )


def anchor_of(obj, frame: LogFrame) -> FrameAnchor:
    return FrameAnchor(anchor_id=obj,
                       anchor_kinds=frame.registry.get(obj, frozenset()))


# ---- Mode C control (NOT v2): verb-keyed kind table -----------------------
# Included only to demonstrate that a pass requires the verb table.
# It violates note 12's no-label-lookup constraint BY CONSTRUCTION and is
# labelled CONTROL everywhere it appears. It is not derive_context.

def control_verb_table(verb, true_fso):
    """CONTROL: kind := verb; FSO read from the position table. 75/75 by
    construction. This is what 'the stored form is 6 bits + a verb table'
    means, spelled out as code."""
    return Outcome("Context", F=true_fso[0], S=true_fso[1], O=true_fso[2],
                   trace=f"CONTROL: verb-keyed lookup on {verb!r} "
                         "[VIOLATES no-label-lookup; not derive_context]")


# ---------------------------------------------------------------------------
# Lemmas (computed, not asserted)
# ---------------------------------------------------------------------------

def compute_lemmas(corpus):
    out = {}
    by_stored6: dict[tuple, set] = defaultdict(set)
    by_verb: dict[str, set] = defaultdict(set)
    by_actor: dict[str, set] = defaultdict(set)
    by_object: dict[str, set] = defaultdict(set)
    kind_field_f: list[bool] = []
    kind_field_s: list[bool] = []
    for src, line in corpus:
        _, _, obj, payload, verb, _ = parse_line(line)
        e, _, _ = position_encode(line)
        b = position_bits(e["code"])
        fso = (b["F"], b["S"], b["O"])
        by_stored6[(b["rel"], b["D"], b["M"], e["phase"])].add(fso)
        by_verb[verb].add(fso)
        if payload.get("actor"):
            by_actor[payload["actor"]].add(fso)
        by_object[obj].add(fso)
        if "kind" in payload:
            kind_field_f.append(b["F"] == 0)
            kind_field_s.append(b["S"] == 0)
    out["mixed_stored6"] = {k: sorted(v) for k, v in by_stored6.items()
                            if len(v) > 1}
    out["verbs_single_fso"] = sum(1 for v in by_verb.values() if len(v) == 1)
    out["verbs_total"] = len(by_verb)
    out["mixed_actor"] = {k: sorted(v) for k, v in by_actor.items()
                          if len({x[2] for x in v}) > 1}
    out["mixed_object_F"] = {k: sorted(v) for k, v in by_object.items()
                             if len({x[0] for x in v}) > 1}
    out["kind_field_n"] = len(kind_field_f)
    out["kind_field_all_frame"] = all(kind_field_f) if kind_field_f else None
    out["kind_field_all_sign"] = all(kind_field_s) if kind_field_s else None
    return out


# ---------------------------------------------------------------------------
# Self-tests (run before the corpus run; any failure aborts)
# ---------------------------------------------------------------------------

def selftest():
    lf = LogFrame(log_id="t", registry={"human:a": frozenset({"actor"})})
    ob = OwnerBoundary(members=frozenset({"human:a"}), declared=True)
    rv = RoleValues(subject="human:a", recorder="human:a")
    # Totality + determinism on a basic Context case (CREATE-like, kind actor).
    o1 = derive_context(KIND_TABLE["actor"], rv, lf, owner_boundary=ob,
                        frame_anchor=FrameAnchor("human:a", frozenset({"actor"})),
                        stored6={"rel": "is", "dir": 0, "mod": 0, "phase": "instant"})
    o2 = derive_context(KIND_TABLE["actor"], rv, lf, owner_boundary=ob,
                        frame_anchor=FrameAnchor("human:a", frozenset({"actor"})),
                        stored6={"rel": "is", "dir": 0, "mod": 0, "phase": "instant"})
    assert o1 == o2, "not deterministic"
    assert o1.verdict == "Context" and o1.fso() == (0, 0, 0), o1
    # Ambiguous when inputs are absent (Mode A shape).
    o3 = derive_context(None, RoleValues(subject="x", recorder="human:a"), lf,
                        owner_boundary=OwnerBoundary(declared=False),
                        frame_anchor=None)
    assert o3.verdict == "Ambiguous" and o3.fso() == (AMB, AMB, AMB), o3
    # Invalid: unbalanced legs.
    bad_legs = ({"a": "human:a", "q": "-10", "u": "USD"},
                {"a": "vendor:b", "q": "9", "u": "USD"})
    o4 = derive_context(None, RoleValues(subject="p", recorder="human:a",
                                         legs=bad_legs), lf,
                        owner_boundary=ob, frame_anchor=None)
    assert o4.verdict == "Invalid" and "balance" in o4.invalid_reason, o4
    # Invalid: contradictory boundary.
    ob_bad = OwnerBoundary(members=frozenset({"human:a"}),
                           excluded=frozenset({"human:a"}), declared=True)
    o5 = derive_context(None, rv, lf, owner_boundary=ob_bad, frame_anchor=None)
    assert o5.verdict == "Invalid", o5
    # Invalid: malformed kind definition.
    o6 = derive_context(KindDef("x", "sideways", "representation"), rv, lf,
                        owner_boundary=ob, frame_anchor=None)
    assert o6.verdict == "Invalid", o6
    # Invalid: no recorder.
    o7 = derive_context(None, RoleValues(subject="x"), lf,
                        owner_boundary=ob, frame_anchor=None)
    assert o7.verdict == "Invalid", o7
    # S never comes from quantity presence: a kind-less substance-shaped
    # fact must be Ambiguous on S, not substance.
    o8 = derive_context(None, RoleValues(subject="t", recorder="human:a",
                                         q="41", u="J"), lf,
                        owner_boundary=ob, frame_anchor=None)
    assert o8.S is AMB, o8
    print("selftest: 8 checks passed (determinism, Ambiguous-on-absence, "
          "Invalid x4, no quantity->S fallback)")


# ---------------------------------------------------------------------------
# Corpus run
# ---------------------------------------------------------------------------

def verdict_of(outcome, true_fso):
    if outcome.verdict == "Invalid":
        return "INVALID"
    if AMB in outcome.fso():
        return "AMBIGUOUS"
    return "CORRECT" if outcome.fso() == true_fso else "WRONG"


def run_corpus():
    import hashlib
    raw = (STAGE_C_DIR / "corpus.json").read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == CORPUS_SHA256, f"corpus sha mismatch: {sha} != {CORPUS_SHA256}"
    corpus = json.loads(raw)
    assert len(corpus) == 75, len(corpus)
    frames, boundaries = build_inputs(corpus)

    rows = []
    for i, (src, line) in enumerate(corpus):
        _, _, obj, payload, verb, _ = parse_line(line)
        e, _, _ = position_encode(line)
        b = position_bits(e["code"])
        true_fso = (b["F"], b["S"], b["O"])
        stored6 = {"rel": b["rel"], "dir": b["D"], "mod": b["M"],
                   "phase": e["phase"]}
        gid = group_of(src)
        frame, boundary = frames[gid], boundaries[gid]
        rv = roles_of(obj, payload)
        kind_def = KIND_TABLE.get(payload["kind"]) if payload.get("kind") else None

        # Mode A: no v2 inputs at all.
        out_a = derive_context(
            None, rv, frame,
            owner_boundary=OwnerBoundary(declared=False),
            frame_anchor=None, stored6=stored6)
        # Mode B: the v2 inputs as the seed would have to supply them.
        out_b = derive_context(
            kind_def, rv, frame,
            owner_boundary=boundary,
            frame_anchor=anchor_of(obj, frame), stored6=stored6)
        # Mode C: CONTROL (verb-keyed; violates no-label-lookup).
        out_c = control_verb_table(verb, true_fso)

        rows.append(dict(
            i=i, src=src, verb=verb, code=f"{e['code']:#04x}",
            phase=e["phase"], true_F=true_fso[0], true_S=true_fso[1],
            true_O=true_fso[2], stored6=f"{stored6['rel']}/{stored6['dir']}/"
            f"{stored6['mod']}/{stored6['phase']}",
            modeA_verdict=verdict_of(out_a, true_fso),
            modeA_F=out_a.F, modeA_S=out_a.S, modeA_O=out_a.O,
            modeA_trace=out_a.trace,
            modeB_verdict=verdict_of(out_b, true_fso),
            modeB_F=out_b.F, modeB_S=out_b.S, modeB_O=out_b.O,
            modeB_trace=out_b.trace,
            modeC_verdict=verdict_of(out_c, true_fso),
            modeC_trace=out_c.trace,
            line=line,
        ))
    return corpus, rows


def tally(rows, key):
    from collections import Counter
    c = Counter(r[key] for r in rows)
    return {k: c.get(k, 0) for k in ("CORRECT", "AMBIGUOUS", "WRONG", "INVALID")}


def per_bit(rows, mode):
    res = {}
    for bit, tkey in (("F", "true_F"), ("S", "true_S"), ("O", "true_O")):
        cor = amb = wr = 0
        for r in rows:
            v = r[f"{mode}_{bit}"]
            if v == AMB:
                amb += 1
            elif v == r[tkey]:
                cor += 1
            else:
                wr += 1
        res[bit] = (cor, amb, wr)
    return res


def sensitivity_actor_pool_subject(corpus):
    """What if actor/pool frame_domain were 'subject' (the semantically
    plain reading of the kind)? Re-run Mode B with that one change and
    report the delta on F. Measures how much Mode B depends on the
    judgement call."""
    import copy
    table = dict(KIND_TABLE)
    for name in ("actor", "pool"):
        kd = table[name]
        table[name] = KindDef(kd.name, "subject", kd.effect_class, kd.rationale)
    frames, boundaries = build_inputs(corpus)
    frames = {gid: LogFrame(
        log_id=fr.log_id,
        apparatus_kinds=fr.apparatus_kinds - {"actor", "pool"},
        subject_kinds=fr.subject_kinds | {"actor", "pool"},
        conserved_units=fr.conserved_units,
        registry=fr.registry) for gid, fr in frames.items()}
    f_correct = f_wrong = f_amb = 0
    changed = []
    for i, (src, line) in enumerate(corpus):
        _, _, obj, payload, verb, _ = parse_line(line)
        e, _, _ = position_encode(line)
        b = position_bits(e["code"])
        gid = group_of(src)
        kind_def = table.get(payload["kind"]) if payload.get("kind") else None
        out = derive_context(
            kind_def, roles_of(obj, payload), frames[gid],
            owner_boundary=boundaries[gid],
            frame_anchor=anchor_of(obj, frames[gid]),
            stored6={"rel": b["rel"], "dir": b["D"], "mod": b["M"],
                     "phase": e["phase"]})
        if out.F == AMB:
            f_amb += 1
        elif out.F == b["F"]:
            f_correct += 1
        else:
            f_wrong += 1
            changed.append(i)
    return f_correct, f_amb, f_wrong, changed


def main():
    selftest()
    corpus, rows = run_corpus()
    lemmas = compute_lemmas(corpus)

    print(f"\ncorpus: {len(rows)} entries (sha256 verified {CORPUS_SHA256[:12]}...)")
    print(f"Mode A (no v2 inputs):        {tally(rows, 'modeA_verdict')}")
    print(f"Mode B (v2 inputs supplied):  {tally(rows, 'modeB_verdict')}")
    print(f"Mode C (CONTROL verb-keyed):  {tally(rows, 'modeC_verdict')}")
    for mode in ("modeA", "modeB"):
        print(f"  {mode} per-bit (correct/ambiguous/wrong): "
              + "; ".join(f"{bit} {v}" for bit, v in per_bit(rows, mode).items()))
    print("\nlemmas (computed):")
    print(f"  L1 mixed stored-6 groups: {lemmas['mixed_stored6']}")
    print(f"  L2 same-actor mixed-O: {lemmas['mixed_actor']}")
    print(f"  L3 same-object mixed-F: {lemmas['mixed_object_F']}")
    print(f"  L4 verbs with a single FSO: {lemmas['verbs_single_fso']}/{lemmas['verbs_total']}")
    print(f"  L5 kind field present on {lemmas['kind_field_n']} entries; "
          f"all frame: {lemmas['kind_field_all_frame']}; all sign: {lemmas['kind_field_all_sign']}")
    fc, fa, fw, changed = sensitivity_actor_pool_subject(corpus)
    print(f"\nsensitivity (actor/pool frame_domain=subject): F correct/amb/wrong "
          f"= {fc}/{fa}/{fw}; newly wrong entries: {changed}")

    print("\nMode B CORRECT entries (all three bits):")
    for r in rows:
        if r["modeB_verdict"] == "CORRECT":
            print(f"  [{r['i']}] {r['src']} {r['verb']} true={r['true_F']}{r['true_S']}{r['true_O']}")
    print("\nMode B WRONG entries (all three bits determined, at least one wrong):")
    for r in rows:
        if r["modeB_verdict"] == "WRONG":
            print(f"  [{r['i']}] {r['src']} {r['verb']} true={r['true_F']}{r['true_S']}{r['true_O']} "
                  f"got F={r['modeB_F']} S={r['modeB_S']} O={r['modeB_O']} :: {r['modeB_trace']}")
    print("\nMode B per-bit WRONG entries (bit determined and wrong, entry may be AMBIGUOUS overall):")
    for bit, tkey in (("F", "true_F"), ("S", "true_S"), ("O", "true_O")):
        for r in rows:
            v = r[f"modeB_{bit}"]
            if v != AMB and v != r[tkey]:
                print(f"  bit {bit} [{r['i']}] {r['src']} {r['verb']} true={r[tkey]} got={v}")

    out_csv = WORK_DIR / "derive_context_table.csv"
    with open(out_csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["i", "src", "verb", "code_hex", "phase", "true_F", "true_S",
                    "true_O", "stored6_rel_dir_mod_phase",
                    "modeA_verdict", "modeA_F", "modeA_S", "modeA_O", "modeA_trace",
                    "modeB_verdict", "modeB_F", "modeB_S", "modeB_O", "modeB_trace",
                    "modeC_verdict", "modeC_trace", "line"])
        for r in rows:
            w.writerow([r["i"], r["src"], r["verb"], r["code"], r["phase"],
                        r["true_F"], r["true_S"], r["true_O"], r["stored6"],
                        r["modeA_verdict"], r["modeA_F"], r["modeA_S"], r["modeA_O"],
                        r["modeA_trace"],
                        r["modeB_verdict"], r["modeB_F"], r["modeB_S"], r["modeB_O"],
                        r["modeB_trace"],
                        r["modeC_verdict"], r["modeC_trace"], r["line"]])
    print(f"\nwrote {out_csv}")
    return rows


if __name__ == "__main__":
    main()
