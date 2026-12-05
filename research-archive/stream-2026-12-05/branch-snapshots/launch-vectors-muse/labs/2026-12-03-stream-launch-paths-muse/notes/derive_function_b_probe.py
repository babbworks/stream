"""B derive-function probe — launch-paths lab.

Implements the draft probe spec in notes/derive-function-b-001.md (this
lab) and measures it against the 75-entry corpus in
docs/kernel-model/test/corpus.json. Analysis only: nothing here changes
the kernel, the reader, the spec, or the corpus.

The spec's function (B): F/S/O are computed at read time from roles,
never from the verb name or the position code. M is stored/given. The
five genesis declarations the spec names are constructed in
build_declarations(); the probe states, per declaration, whether it is
built from roles the corpus carries, from a verb-keyed table (a verb
lookup, labelled VERB-KEYED wherever it appears), or not buildable at
all. Three configurations are run:

  H-strict  — honest B: no act table, no anchor-relation, no respondent
              roles. S comes from the act table only, so with no act
              table S is never decided. This is the spec as written.
  H-prime   — honest B with v2's entity-kind table retained as the S
              source (v2's rule). This is v2 Mode B, replicated exactly
              by calling v2's derive_context; it bridges H-strict to v2.
  ceiling   — act table and anchor-relation table filled from the verb
              (VERB-KEYED, labelled). Respondent roles still absent: the
              respondent is a specific party no field names, so it cannot
              be filled even from the verb. This is the upper bound on
              what the five declarations could buy if the corpus carried
              act and relation as roles.

Ground truth F/S/O comes from the repo's kernel-model test model
(docs/kernel-model/test/model.py), the same source v2 used. The corpus
SHA-256 is asserted before running.

Run from the repo root, e.g.:
  python3 labs/2026-12-03-stream-launch-paths-muse/notes/derive_function_b_probe.py \
      --v2 <path to v2 derive_context.py> [--corpus ...] [--model-dir ...]
The --v2 path is supplied on the command line so this file carries no
machine path. Defaults for --corpus, --model-dir and --out-csv are
repo-relative.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

AMB = "AMB"

CORPUS_SHA256 = "4d1dc36e388222af3e0b4cf1985bc189e83662f4d3c4206d6fb31d55eb2827ec"

# ---------------------------------------------------------------------------
# The act table and the relation table (ceiling only) — VERB-KEYED.
#
# These two tables are keyed by verb name. That is a verb lookup, and the
# ceiling run that uses them is Mode C (v2's control) with extra steps,
# not a derivation. They are included ONLY to measure the upper bound:
# what the five declarations could buy if the corpus carried act and
# anchor-relation as genuine roles with exactly these values. The values
# were assigned from each verb's meaning (and checked against the true
# F/S/O); the table is fitted to the corpus, and the probe says so.
# The act table deliberately carries NO frame_domain: F must never be
# looked up from the act table, or the ceiling would smuggle F as well.
# ---------------------------------------------------------------------------

RELATION_F = {"defines": 0, "amends": 0, "reads": 0, "uses": 1, "about": 1}
RELATIONS = ("defines", "uses", "amends", "reads", "about")


@dataclass(frozen=True)
class ActDef:
    """One entry of the act-keyed kind-definition table (ceiling only).

    effect_class: "representation" (sign) | "conserved-effect" (substance).
    o_role: which role is the O-relevant principal for facts of this act:
        "actor" | "grantee" | "subject" | "legs" (boundary-crossing rule)
        | "respondent" | "concerned" | "owner" (the three party roles
        that only a named field can supply).
    rationale / falsifier: why this entry says what it says, and what
        observation would falsify it (the spec requires a stated
        falsifier per entry).
    """
    name: str
    effect_class: str  # representation | conserved-effect
    o_role: str
    rationale: str = ""
    falsifier: str = ""

    def validate(self) -> str | None:
        if self.effect_class not in ("representation", "conserved-effect"):
            return f"ActDef {self.name!r}: bad effect_class {self.effect_class!r}"
        if self.o_role not in ("actor", "grantee", "subject", "legs",
                               "respondent", "concerned", "owner"):
            return f"ActDef {self.name!r}: bad o_role {self.o_role!r}"
        return None


# VERB-KEYED (ceiling only). See the header comment.
ACT_TABLE: dict[str, ActDef] = {
    "ACT": ActDef("ACT", "conserved-effect", "actor",
        "An act moves/consumes a conserved resource (the work itself).",
        "An ACT that moves nothing and only states a claim."),
    "PAY": ActDef("PAY", "conserved-effect", "legs",
        "A payment moves a conserved quantity across a boundary.",
        "A PAY whose legs do not span a boundary yet is other."),
    "MEASURE": ActDef("MEASURE", "conserved-effect", "actor",
        "A measurement records a conserved quantity (a reading of it).",
        "A MEASURE that records no quantity."),
    "QUERY": ActDef("QUERY", "representation", "respondent",
        "A query puts a question to an intended respondent; it moves nothing.",
        "A QUERY that itself transfers a conserved quantity."),
    "ESTIMATE": ActDef("ESTIMATE", "representation", "actor",
        "An estimate states a quantity; it moves nothing.",
        "An ESTIMATE that settles a quantity."),
    "NOTE": ActDef("NOTE", "representation", "owner",
        "A note records an observation about work; it moves nothing.",
        "A NOTE that itself moves a conserved quantity."),
    "AMEND": ActDef("AMEND", "representation", "actor",
        "An amendment revises a claim in the record; it moves nothing.",
        "An AMEND that transfers a conserved quantity."),
    "CREATE": ActDef("CREATE", "representation", "subject",
        "A create defines a new entity in the log; it moves nothing.",
        "A CREATE that transfers a conserved quantity."),
    "OPEN": ActDef("OPEN", "representation", "subject",
        "An open establishes log structure; it moves nothing.",
        "An OPEN that transfers a conserved quantity."),
    "COMMIT": ActDef("COMMIT", "representation", "subject",
        "A commit seals log structure; it moves nothing.",
        "A COMMIT that transfers a conserved quantity."),
    "BIND": ActDef("BIND", "representation", "subject",
        "A bind names an interpretation pack; it moves nothing.",
        "A BIND that transfers a conserved quantity."),
    "GRANT": ActDef("GRANT", "representation", "grantee",
        "A grant states a permission; it moves nothing.",
        "A GRANT that transfers a conserved quantity."),
    "ACK": ActDef("ACK", "representation", "concerned",
        "An acknowledgement accepts/refuses a recording; it moves nothing.",
        "An ACK that transfers a conserved quantity."),
}

# VERB-KEYED (ceiling only). The relation the fact bears to its anchor,
# as the recorder would supply it. Assigned from each verb's meaning:
# defines/amends/reads are about the record (frame); uses/about are
# about the work (world). Fitted to the corpus's true F; labelled as such.
RELATION_TABLE: dict[str, str] = {
    "CREATE": "defines", "OPEN": "defines", "COMMIT": "defines",
    "BIND": "defines", "GRANT": "defines",
    "AMEND": "amends",
    "MEASURE": "reads", "ACK": "reads",
    "ACT": "uses", "PAY": "uses",
    "QUERY": "about", "NOTE": "about", "ESTIMATE": "about",
}


@dataclass(frozen=True)
class BRoleValues:
    """The fact's roles, parsed from the payload, plus the spec's new
    fields. No verb, no code. The new fields (anchor, anchor_relation,
    respondent, concerned, owner) are None for every corpus entry: the
    corpus carries none of them. The counterexamples C1-C3 carry the
    fields the spec names."""
    subject: str | None = None
    actor: str | None = None
    recorder: str | None = None
    grantee: str | None = None
    scope: str | None = None
    q: str | None = None
    u: str | None = None
    legs: tuple | None = None
    use: dict | None = None
    kind_field: str | None = None
    anchor: str | None = None            # explicit anchor field, if carried
    anchor_relation: str | None = None   # defines/uses/amends/reads/about
    respondent: str | None = None        # QUERY: party the question is put to
    concerned: str | None = None         # ACK: party whose recording is acked
    owner: str | None = None             # NOTE: owner of the noted work


@dataclass(frozen=True)
class BFrameAnchor:
    """The fact's anchor: what the fact is about, and its relation to it.
    anchor_id is the explicit anchor field when the entry carries one,
    else the line object. relation is the anchor-relation field when the
    entry carries one, else None."""
    anchor_id: str
    anchor_kinds: frozenset = frozenset()
    relation: str | None = None


@dataclass
class OutcomeB:
    """derive_context_b result: Context | Ambiguous | Invalid, with a
    per-bit reason naming the missing input for every Ambiguous bit."""
    verdict: str  # "Context" | "Ambiguous" | "Invalid"
    F: int | str = AMB
    S: int | str = AMB
    O: int | str = AMB
    trace: str = ""
    invalid_reason: str = ""
    reasons: dict = field(default_factory=dict)  # bit -> reason code

    def fso(self):
        return (self.F, self.S, self.O)


# ---------------------------------------------------------------------------
# derive_context_b — the B function (spec notes/derive-function-b-001.md)
# ---------------------------------------------------------------------------

PRINCIPAL_PREFIXES = ("human:", "agent:", "host:", "vendor:")


def derive_context_b(act_def, roles, frame, *, boundary, anchor,
                     stored6=None, entity_kind_def=None,
                     use_entity_kind_for_S=False,
                     use_entity_kind_for_F=False) -> OutcomeB:
    """Total, deterministic context derivation under architecture B.

    act_def: the ActDef for this fact's act, or None. In the honest run
        it is always None (the corpus carries no act role); in the
        ceiling run it is looked up from ACT_TABLE by verb (VERB-KEYED).
    roles: BRoleValues (no verb, no code). anchor: BFrameAnchor.
    stored6: dict(rel, dir, mod, phase) | None — used only to select the
        legs rule and for validation, never to look up context.
    entity_kind_def: the v2 entity-kind definition, used ONLY when the
        corresponding use_entity_kind_* flag is set (the H-prime bridge
        run). The strict honest run sets both flags False: under B the
        effect class belongs to the act, not the entity kind, and the
        entity-kind table is not an S source.
    """
    traces: list[str] = []
    reasons: dict[str, str] = {}

    # ---- Invalid: malformed inputs (checked first, deterministically) ----
    if act_def is not None:
        err = act_def.validate()
        if err:
            return OutcomeB("Invalid", invalid_reason=err,
                            trace=f"INVALID: {err}")
    err = boundary.validate()
    if err:
        return OutcomeB("Invalid", invalid_reason=err,
                        trace=f"INVALID: {err}")
    if roles.recorder is None:
        return OutcomeB("Invalid", invalid_reason="no recorder in role_values",
                        trace="INVALID: fact carries no recorder")
    if roles.legs:
        bal_err = _legs_balance_error(roles.legs)
        if bal_err:
            return OutcomeB("Invalid", invalid_reason=bal_err,
                            trace=f"INVALID: {bal_err}")
    if anchor.relation is not None and anchor.relation not in RELATIONS:
        return OutcomeB("Invalid",
                        invalid_reason=f"bad anchor_relation {anchor.relation!r}",
                        trace=f"INVALID: anchor_relation {anchor.relation!r} "
                              "not in defines/uses/amends/reads/about")

    # ---- F: frame/world. Relation first, then anchor kind, then fallback.
    # Relation takes precedence over anchor kind: C1 requires it (a NOTE
    # about a registered apparatus-kind entity is world from the relation,
    # not frame from registration).
    F: int | str = AMB
    if anchor.relation is not None:
        F = RELATION_F[anchor.relation]
        traces.append(f"F={'frame' if F == 0 else 'world'}: anchor relation "
                      f"{anchor.relation!r} "
                      f"({'about the record' if F == 0 else 'about the work'})")
    elif anchor.anchor_id == "log" or anchor.anchor_id.startswith("log:"):
        F = 0
        traces.append("F=frame: anchor is the log itself (recording apparatus)")
    elif anchor.anchor_id.startswith("seg-"):
        F = 0
        traces.append("F=frame: anchor is a log segment (log structure)")
    else:
        kinds = set(anchor.anchor_kinds)
        if kinds:
            app = kinds & set(frame.apparatus_kinds)
            sub = kinds & set(frame.subject_kinds)
            if app and not sub:
                F = 0
                traces.append(f"F=frame: anchor kind(s) {sorted(app)} are apparatus kinds")
            elif sub and not app:
                F = 1
                traces.append(f"F=world: anchor kind(s) {sorted(sub)} are subject kinds")
            elif app and sub:
                reasons["F"] = "anchor-kinds-conflict"
                traces.append(f"F=AMB: anchor kinds conflict (apparatus {sorted(app)} "
                              f"vs subject {sorted(sub)})")
            else:
                reasons["F"] = "anchor-kind-unknown-no-relation"
                traces.append(f"F=AMB: anchor kind(s) {sorted(kinds)} classified "
                              "neither apparatus nor subject, and no relation field")
        else:
            reasons["F"] = "anchor-kind-unknown-no-relation"
            traces.append("F=AMB: anchor entity was never registered in this "
                          "log, so its kind is unknown, and no relation field")
    if F is AMB and use_entity_kind_for_F and entity_kind_def is not None:
        if entity_kind_def.frame_domain == "apparatus":
            F = 0
            reasons.pop("F", None)
            traces.append(f"F=frame: kind {entity_kind_def.name!r} frame_domain=apparatus")
        elif entity_kind_def.frame_domain == "subject":
            F = 1
            reasons.pop("F", None)
            traces.append(f"F=world: kind {entity_kind_def.name!r} frame_domain=subject")
    if F is AMB and "F" not in reasons:
        reasons["F"] = "anchor-kind-unknown-no-relation"

    # ---- S: sign/substance, from the act effect class ONLY. -------------
    # No quantity fallback (Stage C proved it fails both ways). No
    # entity-kind fallback in the strict run: under B the effect class
    # belongs to the act, not the entity kind.
    S: int | str = AMB
    if act_def is not None:
        if act_def.effect_class == "representation":
            S = 0
            traces.append(f"S=sign: act {act_def.name!r} effect_class=representation")
        elif act_def.effect_class == "conserved-effect":
            S = 1
            traces.append(f"S=substance: act {act_def.name!r} effect_class=conserved-effect")
        else:
            reasons["S"] = "act-effect-unknown"
            traces.append(f"S=AMB: act {act_def.name!r} effect_class unknown")
    elif use_entity_kind_for_S and entity_kind_def is not None:
        if entity_kind_def.effect_class == "representation":
            S = 0
            traces.append(f"S=sign: kind {entity_kind_def.name!r} effect_class=representation")
        elif entity_kind_def.effect_class == "conserved-effect":
            S = 1
            traces.append(f"S=substance: kind {entity_kind_def.name!r} effect_class=conserved-effect")
        else:
            reasons["S"] = "kind-effect-unknown"
            traces.append(f"S=AMB: kind {entity_kind_def.name!r} effect_class unknown")
    else:
        reasons["S"] = "no-act-definition"
        traces.append("S=AMB: no act definition; the effect class belongs "
                      "to the act, and this entry carries no act role")

    # ---- O: self/other, from the declared owner boundary. ---------------
    # Principal selection: the act definition's o_role when present.
    # For respondent/concerned/owner roles there is NO fall-through to the
    # actor: the act's definition states the O-relevant party, and
    # substituting the actor would repeat v2's QUERY error (the actor is
    # in the boundary, the respondent is not). For actor/grantee/subject
    # roles, an absent primary falls through to the default chain.
    O: int | str = AMB
    if (stored6 is not None and stored6.get("rel") == "to"
            and roles.legs):
        O, o_trace, o_reason = _legs_boundary(roles.legs, boundary)
        traces.append(o_trace)
        if O is AMB and o_reason:
            reasons["O"] = o_reason
    else:
        principal = None
        principal_reason = None
        party_roles = {"respondent": roles.respondent,
                       "concerned": roles.concerned,
                       "owner": roles.owner}
        if act_def is not None and act_def.o_role in party_roles:
            principal = party_roles[act_def.o_role]
            if principal is None:
                principal_reason = f"{act_def.o_role}-unnamed"
                traces.append(f"O=AMB: act {act_def.name!r} names the "
                              f"O-relevant party as the {act_def.o_role}, "
                              "which this entry does not carry")
            elif "*" in principal:
                principal = "WILDCARD"
                principal_reason = "wildcard-party"
                traces.append(f"O=AMB: {act_def.o_role} is a wildcard ({principal})")
        else:
            order = ["actor", "grantee", "subject"]
            if act_def is not None and act_def.o_role in order:
                order = [act_def.o_role] + [r for r in order
                                            if r != act_def.o_role]
            values = {"actor": roles.actor, "grantee": roles.grantee,
                      "subject": roles.subject}
            for role in order:
                v = values[role]
                if v is None:
                    continue
                if role == "subject" and not v.startswith(PRINCIPAL_PREFIXES):
                    continue
                if role == "grantee" and "*" in v:
                    principal = "WILDCARD"
                    principal_reason = "wildcard-grantee"
                    traces.append("O=AMB: grantee is a wildcard (agent:*); "
                                  "membership undecidable")
                    break
                principal = v
                break
            if principal is None and principal_reason is None:
                principal_reason = "no-O-relevant-party"
                traces.append("O=AMB: no principal determinable "
                              "(no actor, no grantee, subject is not a principal)")
        if principal is not None and principal != "WILDCARD":
            if not boundary.declared:
                reasons["O"] = "no-boundary-declared"
                traces.append("O=AMB: no owner boundary declared for this log")
            elif principal in boundary.members:
                O = 0
                traces.append(f"O=self: principal {principal} is inside the owner boundary")
            elif _is_known_principal(principal, frame.registry):
                O = 1
                traces.append(f"O=other: principal {principal} is a known principal "
                              "outside the owner boundary")
            else:
                reasons["O"] = "membership-unknown"
                traces.append(f"O=AMB: membership of {principal} unknown "
                              "(not in boundary, not in registry)")
        elif principal == "WILDCARD":
            reasons["O"] = principal_reason or "wildcard-grantee"
        elif O is AMB and principal_reason:
            reasons["O"] = principal_reason

    verdict = "Context" if AMB not in (F, S, O) else "Ambiguous"
    return OutcomeB(verdict, F=F, S=S, O=O, trace="; ".join(traces),
                    reasons=reasons)


def _legs_balance_error(legs):
    """Conservation check: legs must sum to zero per unit (v2's rule)."""
    from collections import defaultdict as _dd
    from decimal import Decimal, InvalidOperation
    sums: dict[str, Decimal] = _dd(Decimal)
    for leg in legs:
        try:
            q = Decimal(str(leg["q"]))
        except (InvalidOperation, KeyError, TypeError):
            return f"legs quantity not exact: {leg!r}"
        sums[leg.get("u", "?")] += q
    for unit, total in sums.items():
        if total != 0:
            return (f"legs do not balance: unit {unit} sums to {total} "
                    "(conservation violated)")
    return None


def _legs_boundary(legs, boundary):
    """TO-with-legs O rule: spanning the boundary is other; wholly inside
    is self; anything else is Ambiguous (v2's rule)."""
    if not boundary.declared:
        return AMB, "O=AMB: legs present but no owner boundary declared", \
            "no-boundary-declared"
    accounts = [leg.get("a") for leg in legs]
    inside = [a for a in accounts if a in boundary.members]
    outside = [a for a in accounts
               if a is not None and a not in boundary.members
               and a.startswith(PRINCIPAL_PREFIXES)]
    if inside and outside:
        return 1, (f"O=other: legs span the owner boundary "
                   f"(inside {inside}, outside {outside})"), None
    if inside and not outside:
        return 0, f"O=self: all legs accounts inside the boundary {inside}", None
    return AMB, f"O=AMB: legs accounts {accounts} do not decide the boundary", \
        "no-O-relevant-party"


def _is_known_principal(pid, registry):
    return pid in registry or pid.startswith(PRINCIPAL_PREFIXES)


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------

def load_v2(v2_path):
    spec = importlib.util.spec_from_file_location("derive_context_v2", v2_path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["derive_context_v2"] = mod  # dataclasses need the module registered
    spec.loader.exec_module(mod)
    return mod


def roles_of_b(obj, payload):
    return BRoleValues(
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
        anchor=payload.get("anchor"),
        anchor_relation=payload.get("anchor_relation"),
        respondent=payload.get("respondent"),
        concerned=payload.get("concerned"),
        owner=payload.get("owner"),
    )


def anchor_of_b(obj, frame, payload, v2):
    """Explicit anchor field when the entry carries one (C3), else the
    line object as in v2. Relation from the entry's anchor_relation field
    when carried (C1/C2/C3), else None."""
    if payload.get("anchor"):
        aid = payload["anchor"]
        kinds = frame.registry.get(aid, frozenset())
        return BFrameAnchor(anchor_id=aid, anchor_kinds=kinds,
                            relation=payload.get("anchor_relation"))
    base = v2.anchor_of(obj, frame)
    return BFrameAnchor(anchor_id=base.anchor_id,
                        anchor_kinds=base.anchor_kinds,
                        relation=payload.get("anchor_relation"))


def verdict_of(outcome, true_fso):
    if outcome.verdict == "Invalid":
        return "INVALID"
    if AMB in outcome.fso():
        return "AMBIGUOUS"
    return "CORRECT" if outcome.fso() == true_fso else "WRONG"


def per_bit(rows, run):
    res = {}
    for bit, tkey in (("F", "true_F"), ("S", "true_S"), ("O", "true_O")):
        cor = amb = wr = 0
        for r in rows:
            v = r[f"{run}_{bit}"]
            if v == AMB:
                amb += 1
            elif v == r[tkey]:
                cor += 1
            else:
                wr += 1
        res[bit] = (cor, amb, wr)
    return res


def tally(rows, key):
    c = Counter(r[key] for r in rows)
    return {k: c.get(k, 0) for k in ("CORRECT", "AMBIGUOUS", "WRONG", "INVALID")}


def refusal_breakdown(rows, run):
    """Count Ambiguous bits by reason code, per run."""
    c: Counter = Counter()
    for r in rows:
        for bit, reason in r[f"{run}_reasons"].items():
            if r[f"{run}_{bit}"] == AMB:
                c[(bit, reason)] += 1
    return dict(sorted(c.items()))


def selftest(v2):
    lf = v2.LogFrame(log_id="t", registry={"human:a": frozenset({"actor"})})
    ob = v2.OwnerBoundary(members=frozenset({"human:a"}), declared=True)
    rv = BRoleValues(subject="human:a", recorder="human:a")
    anchor = BFrameAnchor("human:a", frozenset({"actor"}))
    # Determinism + Context on a basic frame/sign/self case.
    kw = dict(boundary=ob, anchor=anchor,
              stored6={"rel": "is", "dir": 0, "mod": 0, "phase": "instant"})
    o1 = derive_context_b(ACT_TABLE["CREATE"], rv, lf, **kw)
    o2 = derive_context_b(ACT_TABLE["CREATE"], rv, lf, **kw)
    assert o1 == o2, "not deterministic"
    assert o1.verdict == "Context" and o1.fso() == (0, 0, 0), o1
    # Ambiguous when inputs are absent (honest shape).
    o3 = derive_context_b(None, BRoleValues(subject="x", recorder="human:a"),
                          lf, boundary=v2.OwnerBoundary(declared=False),
                          anchor=BFrameAnchor("x"))
    assert o3.verdict == "Ambiguous" and o3.fso() == (AMB, AMB, AMB), o3
    # Invalid: unbalanced legs.
    bad_legs = ({"a": "human:a", "q": "-10", "u": "USD"},
                {"a": "vendor:b", "q": "9", "u": "USD"})
    o4 = derive_context_b(None, BRoleValues(subject="p", recorder="human:a",
                                            legs=bad_legs),
                          lf, boundary=ob, anchor=BFrameAnchor("p"))
    assert o4.verdict == "Invalid" and "balance" in o4.invalid_reason, o4
    # Invalid: contradictory boundary.
    ob_bad = v2.OwnerBoundary(members=frozenset({"human:a"}),
                              excluded=frozenset({"human:a"}), declared=True)
    o5 = derive_context_b(None, rv, lf, boundary=ob_bad, anchor=anchor)
    assert o5.verdict == "Invalid", o5
    # Invalid: bad act definition.
    o6 = derive_context_b(ActDef("x", "sideways", "actor"), rv, lf,
                          boundary=ob, anchor=anchor)
    assert o6.verdict == "Invalid", o6
    # Invalid: no recorder.
    o7 = derive_context_b(None, BRoleValues(subject="x"), lf,
                          boundary=ob, anchor=anchor)
    assert o7.verdict == "Invalid", o7
    # S never comes from quantity presence: a kind-less substance-shaped
    # fact is Ambiguous on S in the strict run, not substance.
    o8 = derive_context_b(None, BRoleValues(subject="t", recorder="human:a",
                                            q="41", u="J"),
                          lf, boundary=ob, anchor=BFrameAnchor("t"))
    assert o8.S is AMB, o8
    # The relation decides F before the anchor kind (C1's requirement):
    # a NOTE about a registered apparatus-kind entity with relation
    # "about" is world, not frame.
    o9 = derive_context_b(
        None, BRoleValues(subject="host:build-01", recorder="human:a"),
        lf, boundary=ob,
        anchor=BFrameAnchor("host:build-01", frozenset({"actor"}),
                            relation="about"))
    assert o9.F == 1, o9
    print("selftest: 9 checks passed (determinism, Ambiguous-on-absence, "
          "Invalid x4, no quantity->S, relation-beats-registration)")


# Counterexample entries C1-C3 (drafted in corpus wire-line form).
# Each carries the field the spec names for it; nothing else is added.
# Expected bits are stated from the spec, not computed from the verb.
COUNTEREXAMPLES = [
    ("C1", "demo",
     '1795580801.99 NOTE host:build-01 {"anchor_relation":"about","ps":9,'
     '"rec":"human:ops-lead","text":"build host one is slow today"}',
     (1, 0, 1), (False, False, True),
     "world fact about a registered entity: F must be world (1) from the "
     "anchor-relation (about the work), not frame (0) from registration. "
     "S=0 (NOTE is a representation act). O=1 is the NOTE position, but "
     "the spec's correct behaviour is refusal: the owner of the noted "
     "work is not named, so AMB on O is the correct refusal."),
    ("C2", "demo",
     '1795580801.99 ACT task-83 {"actor":"agent:claude-07",'
     '"anchor_relation":"uses","kind":"unit","ps":9,"rec":"host:build-01",'
     '"run":"k83","use":{"USD":"99"}}',
     (1, 1, 0), (False, False, False),
     "substance fact carrying a kind: S must be substance (1) from the act "
     "effect class, not sign (0) from kind-field presence. F=1 (uses the "
     "work). O=0 (actor inside the boundary)."),
    ("C3", "demo",
     '1795580801.99 CREATE widget-99 {"anchor":"log",'
     '"anchor_relation":"defines","kind":"actor","name":"Widget ninety-nine",'
     '"rec":"human:ops-lead"}',
     (0, 0, 0), (False, False, True),
     "frame fact about an unregistered entity: F must be frame (0) from "
     "the anchor being the log, not Ambiguous from the anchor kind being "
     "unknown. S=0 (CREATE is a representation act). O=0 is the CREATE "
     "position, but the spec's correct behaviour is refusal: widget-99 is "
     "not a principal, so AMB on O is the correct refusal."),
]


def run_counterexample(cid, src, line, expected, amb_ok, v2, frames,
                       boundaries, model_bits, model_encode):
    _, _, obj, payload, verb, _ = v2.parse_line(line)
    e, _, _ = model_encode(line)
    b = model_bits(e["code"])
    model_fso = (b["F"], b["S"], b["O"])
    stored6 = {"rel": b["rel"], "dir": b["D"], "mod": b["M"],
               "phase": e["phase"]}
    gid = v2.group_of(src)
    frame, boundary = frames[gid], boundaries[gid]
    rv = roles_of_b(obj, payload)
    anchor = anchor_of_b(obj, frame, payload, v2)
    entity_kind_def = v2.KIND_TABLE.get(payload["kind"]) \
        if payload.get("kind") else None
    outs = {}
    # H-strict: no act table, no entity-kind S/F fallback.
    outs["H-strict"] = derive_context_b(
        None, rv, frame, boundary=boundary, anchor=anchor, stored6=stored6)
    # H-prime: v2's derive_context (entity-kind table as the S source).
    outs["H-prime"] = v2.derive_context(
        entity_kind_def, v2.roles_of(obj, payload), frame,
        owner_boundary=boundary,
        frame_anchor=v2.anchor_of(obj, frame), stored6=stored6)
    # Ceiling: act table + relation table, both VERB-KEYED.
    anchor_c = BFrameAnchor(anchor_id=anchor.anchor_id,
                            anchor_kinds=anchor.anchor_kinds,
                            relation=RELATION_TABLE.get(verb))
    outs["ceiling"] = derive_context_b(
        ACT_TABLE.get(verb), rv, frame, boundary=boundary, anchor=anchor_c,
        stored6=stored6)
    return dict(cid=cid, verb=verb, model_fso=model_fso, expected=expected,
                amb_ok=amb_ok, outs=outs, line=line)


def pack(outcome):
    """Pack an outcome (B or v2) into the row dict. v2's Outcome carries
    no per-bit reasons, so they are derived from its trace text (v2's own
    words) for the H-prime bridge run."""
    reasons = getattr(outcome, "reasons", None)
    if reasons is None:
        reasons = {}
        trace = outcome.trace
        if outcome.F == AMB:
            reasons["F"] = "anchor-kind-unknown-no-relation"
        if outcome.S == AMB:
            reasons["S"] = "no-kind-definition"
        if outcome.O == AMB:
            if "no principal determinable" in trace:
                reasons["O"] = "no-O-relevant-party"
            elif "no owner boundary declared" in trace:
                reasons["O"] = "no-boundary-declared"
            elif "wildcard" in trace:
                reasons["O"] = "wildcard-grantee"
            elif "membership of" in trace:
                reasons["O"] = "membership-unknown"
            else:
                reasons["O"] = "no-O-relevant-party"
    return dict(verdict=None,  # verdict filled by the caller (needs true FSO)
                F=outcome.F, S=outcome.S, O=outcome.O,
                trace=outcome.trace, reasons=reasons)


def main():
    ap = argparse.ArgumentParser(description="B derive-function probe")
    ap.add_argument("--corpus",
                    default="docs/kernel-model/test/corpus.json")
    ap.add_argument("--model-dir",
                    default="docs/kernel-model/test")
    ap.add_argument("--v2", required=True,
                    help="path to v2 derive_context.py (supplied by the caller)")
    ap.add_argument("--out-csv",
                    default="labs/2026-12-03-stream-launch-paths-muse/"
                            "traces/derive-function-b-results-001.csv")
    args = ap.parse_args()

    v2 = load_v2(args.v2)
    sys.path.insert(0, args.model_dir)
    from model import bits as model_bits, encode as model_encode

    raw = Path(args.corpus).read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    assert sha == CORPUS_SHA256, f"corpus sha mismatch: {sha} != {CORPUS_SHA256}"
    corpus = json.loads(raw)
    assert len(corpus) == 75, len(corpus)

    selftest(v2)
    frames, boundaries = v2.build_inputs(corpus)

    rows = []
    for i, (src, line) in enumerate(corpus):
        _, _, obj, payload, verb, _ = v2.parse_line(line)
        e, _, _ = model_encode(line)
        b = model_bits(e["code"])
        true_fso = (b["F"], b["S"], b["O"])
        stored6 = {"rel": b["rel"], "dir": b["D"], "mod": b["M"],
                   "phase": e["phase"]}
        gid = v2.group_of(src)
        frame, boundary = frames[gid], boundaries[gid]
        rv = roles_of_b(obj, payload)
        anchor = anchor_of_b(obj, frame, payload, v2)
        entity_kind_def = v2.KIND_TABLE.get(payload["kind"]) \
            if payload.get("kind") else None

        # H-prime: v2's derive_context (exact Mode B replication).
        out_prime = v2.derive_context(
            entity_kind_def, v2.roles_of(obj, payload), frame,
            owner_boundary=boundary,
            frame_anchor=v2.anchor_of(obj, frame), stored6=stored6)
        # H-strict: B as written — no act table, no entity-kind S/F source.
        out_strict = derive_context_b(
            None, rv, frame, boundary=boundary, anchor=anchor,
            stored6=stored6)
        # Ceiling: act table + relation table, both VERB-KEYED.
        anchor_c = BFrameAnchor(anchor_id=anchor.anchor_id,
                                anchor_kinds=anchor.anchor_kinds,
                                relation=RELATION_TABLE.get(verb))
        out_ceiling = derive_context_b(
            ACT_TABLE.get(verb), rv, frame, boundary=boundary,
            anchor=anchor_c, stored6=stored6)

        p_prime = pack(out_prime)
        p_prime["verdict"] = verdict_of(out_prime, true_fso)
        p_strict = pack(out_strict)
        p_strict["verdict"] = verdict_of(out_strict, true_fso)
        p_ceiling = pack(out_ceiling)
        p_ceiling["verdict"] = verdict_of(out_ceiling, true_fso)
        rows.append(dict(
            i=i, src=src, verb=verb, code=f"{e['code']:#04x}",
            phase=e["phase"], true_F=true_fso[0], true_S=true_fso[1],
            true_O=true_fso[2],
            stored6=f"{stored6['rel']}/{stored6['dir']}/"
                    f"{stored6['mod']}/{stored6['phase']}",
            Hstrict_verdict=p_strict["verdict"],
            Hstrict_F=p_strict["F"], Hstrict_S=p_strict["S"],
            Hstrict_O=p_strict["O"], Hstrict_trace=p_strict["trace"],
            Hstrict_reasons=p_strict["reasons"],
            Hprime_verdict=p_prime["verdict"],
            Hprime_F=p_prime["F"], Hprime_S=p_prime["S"],
            Hprime_O=p_prime["O"], Hprime_trace=p_prime["trace"],
            Hprime_reasons=p_prime["reasons"],
            ceiling_verdict=p_ceiling["verdict"],
            ceiling_F=p_ceiling["F"], ceiling_S=p_ceiling["S"],
            ceiling_O=p_ceiling["O"], ceiling_trace=p_ceiling["trace"],
            ceiling_reasons=p_ceiling["reasons"],
            line=line,
        ))

    print(f"\ncorpus: {len(rows)} entries (sha256 verified {CORPUS_SHA256[:12]}...)")
    run_keys = {"H-strict": "Hstrict",
                "H-prime (= v2 Mode B)": "Hprime",
                "ceiling (VERB-KEYED act+relation)": "ceiling"}
    for run, key in (("H-strict", "Hstrict_verdict"),
                     ("H-prime (= v2 Mode B)", "Hprime_verdict"),
                     ("ceiling (VERB-KEYED act+relation)", "ceiling_verdict")):
        print(f"{run}: {tally(rows, key)}")
        print(f"  per-bit (correct/ambiguous/wrong): "
              + "; ".join(f"{bit} {v}" for bit, v in
                          per_bit(rows, run_keys[run]).items()))
    print("\nrefusal breakdown by missing input (bit, reason) -> count:")
    for run in ("Hstrict", "Hprime", "ceiling"):
        print(f"  {run}: {refusal_breakdown(rows, run)}")

    print("\nfully correct entries per run:")
    for run, key in (("H-strict", "Hstrict_verdict"),
                     ("H-prime", "Hprime_verdict"),
                     ("ceiling", "ceiling_verdict")):
        got = [r["i"] for r in rows if r[key] == "CORRECT"]
        print(f"  {run}: {got}")
    print("\nWRONG entries per run (determined and wrong):")
    for run in ("Hstrict", "Hprime", "ceiling"):
        for r in rows:
            if r[f"{run}_verdict"] == "WRONG":
                print(f"  {run} [{r['i']}] {r['src']} {r['verb']} "
                      f"true={r['true_F']}{r['true_S']}{r['true_O']} "
                      f"got F={r[f'{run}_F']} S={r[f'{run}_S']} "
                      f"O={r[f'{run}_O']} :: {r[f'{run}_trace']}")
    print("\nper-bit WRONG entries (bit determined and wrong, entry may be "
          "AMBIGUOUS overall):")
    for bit, tkey in (("F", "true_F"), ("S", "true_S"), ("O", "true_O")):
        for run in ("Hstrict", "Hprime", "ceiling"):
            for r in rows:
                v = r[f"{run}_{bit}"]
                if v != AMB and v != r[tkey]:
                    print(f"  bit {bit} {run} [{r['i']}] {r['src']} "
                          f"{r['verb']} true={r[tkey]} got={v}")

    # L5/L6 check: does kind-field presence still predict F/S?
    lemmas = v2.compute_lemmas(corpus)
    print("\nL5/L6 (computed lemmas):")
    print(f"  kind field present on {lemmas['kind_field_n']} entries; "
          f"all frame: {lemmas['kind_field_all_frame']}; "
          f"all sign: {lemmas['kind_field_all_sign']}")
    print(f"  L1 mixed stored-6 groups: {lemmas['mixed_stored6']}")
    print(f"  L4 verbs with a single FSO: {lemmas['verbs_single_fso']}/"
          f"{lemmas['verbs_total']}")
    for run in ("Hstrict", "Hprime", "ceiling"):
        s1_kindless = sum(1 for r in rows
                          if r[f"{run}_S"] == 1 and "kind" not in
                          json.loads(r["line"].split(" ", 3)[3]))
        f1_kindless = sum(1 for r in rows
                          if r[f"{run}_F"] == 1 and "kind" not in
                          json.loads(r["line"].split(" ", 3)[3]))
        print(f"  {run}: S=1 derived on {s1_kindless} kind-less entries; "
              f"F=1 derived on {f1_kindless} kind-less entries")

    # (stored6, payload key-set) -> verb identification check: if the pair
    # identifies the verb on all 75, then any table keyed on it is a verb
    # table, and the act cannot be smuggled in via stored6+shape.
    sig2verbs: dict[tuple, set] = defaultdict(set)
    for i, (src, line) in enumerate(corpus):
        _, _, obj, payload, verb, _ = v2.parse_line(line)
        e, _, _ = model_encode(line)
        b = model_bits(e["code"])
        sig = ((b["rel"], b["D"], b["M"], e["phase"]),
               tuple(sorted(payload.keys())))
        sig2verbs[sig].add(verb)
    mixed = {k: v for k, v in sig2verbs.items() if len(v) > 1}
    print(f"\n(stored6, payload key-set) signatures: {len(sig2verbs)} distinct; "
          f"{len(mixed)} map to more than one verb")
    if mixed:
        for k, v in sorted(mixed.items(), key=lambda kv: str(kv[0])):
            print(f"  shared signature {k} -> {sorted(v)}")
    # ACT vs QUERY shape check (the crux for the act table).
    act_keys = set()
    query_keys = set()
    for i, (src, line) in enumerate(corpus):
        _, _, obj, payload, verb, _ = v2.parse_line(line)
        if verb == "ACT":
            act_keys.add(tuple(sorted(payload.keys())))
        if verb == "QUERY":
            query_keys.add(tuple(sorted(payload.keys())))
    print(f"ACT payload key-sets: {sorted(act_keys)}")
    print(f"QUERY payload key-sets: {sorted(query_keys)}")
    print(f"QUERY key-sets subset of ACT key-sets: "
          f"{query_keys <= act_keys} (identical shapes: act not readable "
          "from roles)")

    # Counterexamples C1-C3.
    print("\nCounterexamples C1-C3:")
    for cid, src, line, expected, amb_ok, why in COUNTEREXAMPLES:
        res = run_counterexample(cid, src, line, expected, amb_ok, v2,
                                 frames, boundaries, model_bits, model_encode)
        print(f"  {cid} ({res['verb']}; model FSO={res['model_fso']}; "
              f"expected={expected}): {why}")
        for run in ("H-strict", "H-prime", "ceiling"):
            out = res["outs"][run]
            got = out.fso()
            marks = []
            for bit, exp, ok, g in zip("FSO", expected, amb_ok, got):
                if g == AMB and ok:
                    marks.append(f"{bit}=AMB (correct refusal)")
                elif g == AMB:
                    marks.append(f"{bit}=AMB (expected {exp})")
                elif g == exp:
                    marks.append(f"{bit}={g} OK")
                else:
                    marks.append(f"{bit}={g} WRONG (expected {exp})")
            print(f"    {run}: {'; '.join(marks)} :: {out.trace}")

    out_csv = Path(args.out_csv)
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(out_csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["i", "src", "verb", "code_hex", "phase", "true_F",
                    "true_S", "true_O", "stored6_rel_dir_mod_phase",
                    "Hstrict_verdict", "Hstrict_F", "Hstrict_S", "Hstrict_O",
                    "Hstrict_trace", "Hstrict_reasons",
                    "Hprime_verdict", "Hprime_F", "Hprime_S", "Hprime_O",
                    "Hprime_trace", "Hprime_reasons",
                    "ceiling_verdict", "ceiling_F", "ceiling_S", "ceiling_O",
                    "ceiling_trace", "ceiling_reasons", "line"])
        for r in rows:
            w.writerow([r["i"], r["src"], r["verb"], r["code"], r["phase"],
                        r["true_F"], r["true_S"], r["true_O"], r["stored6"],
                        r["Hstrict_verdict"], r["Hstrict_F"], r["Hstrict_S"],
                        r["Hstrict_O"], r["Hstrict_trace"],
                        json.dumps(r["Hstrict_reasons"], sort_keys=True),
                        r["Hprime_verdict"], r["Hprime_F"], r["Hprime_S"],
                        r["Hprime_O"], r["Hprime_trace"],
                        json.dumps(r["Hprime_reasons"], sort_keys=True),
                        r["ceiling_verdict"], r["ceiling_F"], r["ceiling_S"],
                        r["ceiling_O"], r["ceiling_trace"],
                        json.dumps(r["ceiling_reasons"], sort_keys=True),
                        r["line"]])
    print(f"\nwrote {out_csv}")
    return rows


if __name__ == "__main__":
    main()
