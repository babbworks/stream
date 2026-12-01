"""Shared transcript loader for Reader A / Reader B (Stage D prep, local only).

Sources (babbworks/stream main 5d18970):
  - note 16, docs/creation/review/16-seed-dependencies-and-bootstrap-transcript.md
    (L:1-L:16 addressed semantic transcript; foundation bundle F; rule D)
  - note 15, docs/creation/review/15-candidate-seed-language-and-activation.md
    (eight seed forms; Kn/Bn/Cn state split; activation dialogue)
  - note 18, docs/creation/review/18-seed-reduction-against-the-transcript.md
    (one-use grant simplification; consume/produce delta; Books transfer)
  - experiments/mark-boundary/examples/entry-exit.json (v1 fixture)

This module holds DATA ONLY: the bundles, the transcript records, the
mark-boundary fixture, and state formatting. No reader logic lives here, so
both readers run the same input bytes and any difference in outcome is a
difference in the readers, not in the input.

State vocabulary (note 15 section 2):
  Kn -- active definitions at prefix n (relations, rules/derived defs, actions)
  Bn -- active base fact occurrences at prefix n (occ id -> typed tuple)
  Cn -- derived closure / derived view at prefix n (recomputed, disposable)

Occurrence addressing: a base fact emitted by a step gets the next integer
occurrence id. Transcript records that name an occurrence cite it as
["L:<addr>", <index>] -- the <index>-th base fact emitted by that step.
The driver resolves these against each reader's receipts before invoking.
Symbolic node names ("R", "B", ...) are presentation aliases only (note 15
section 3): make_node takes a "name" hint and the driver maps name -> ref
(the birth occurrence address, note 18 section 4).
"""

import json

# ---------------------------------------------------------------------------
# Foundation bundle F (note 16 section 4)
# ---------------------------------------------------------------------------

FOUNDATION = {
    "id": "F",
    "relations": {
        # base predicates: (name, arity, mode)
        "entity": {"arity": 1, "mode": "base"},
        "boundary": {"arity": 1, "mode": "base"},
        "parent": {"arity": 2, "mode": "base"},
        "binding_verified": {"arity": 2, "mode": "base"},
        # Reader A stores the grant as note 16 states it: a 5-tuple with a
        # remaining-uses integer. Reader B stores the note-18 reduction:
        # one_use_grant(holder, action, scope), occurrence identity as the
        # token, no counter. Both shapes are declared here; each reader
        # uses its own and the difference is a recorded translation, not
        # byte compatibility (note 18 section 6).
        "grant": {"arity": 5, "mode": "base",
                  "note": "Reader A shape: (g, holder, action, scope, remaining)"},
        "one_use_grant": {"arity": 3, "mode": "base",
                          "note": "Reader B shape: (holder, action, scope)"},
        "says": {"arity": 4, "mode": "base"},
        "balance": {"arity": 3, "mode": "base",
                    "note": "Books: (account, unit, amount); note 18 section 8"},
        # derived predicates
        "in": {"arity": 2, "mode": "derived"},
        "within": {"arity": 2, "mode": "derived"},
        "principal": {"arity": 1, "mode": "derived"},
    },
    # Reader A rules: positive typed implications (note 15 section 5).
    # "$x" style tokens are variables; anything else is a literal.
    "rules": [
        {"id": "in-base",
         "head": ["in", "$x", "$y"],
         "body": [["parent", "$x", "$y"]]},
        {"id": "in-trans",
         "head": ["in", "$x", "$z"],
         "body": [["parent", "$x", "$y"], ["in", "$y", "$z"]]},
        {"id": "within-refl",
         "head": ["within", "$x", "$x"],
         "body": [["entity", "$x"]]},
        {"id": "within-in",
         "head": ["within", "$x", "$y"],
         "body": [["in", "$x", "$y"]]},
    ],
    # Reader B derived definitions: acyclic derived expressions plus a
    # bounded forest traversal (note 18 section 6). These are NOT the same
    # definitions as the rules above: "in" is a walk over current parents,
    # not a recursive rule. A reader-B activation must refuse a recursive
    # rule; it accepts these translations instead.
    # NOTE: "principal" is NOT defined here. Note 16 section 4: F declares
    # principal with no defining rules; its extension is empty until bundle
    # D (proposed L:11, activated L:13) supplies the definition.
    "derived_definitions": [
        {"id": "in", "kind": "ancestor-walk", "over": "parent",
         "note": "in(x,y) iff y is a strict ancestor of x in the parent forest"},
        {"id": "within", "kind": "reflexive-or", "base": "entity", "via": "in",
         "note": "within(x,x) iff entity(x); within(x,y) iff in(x,y)"},
    ],
    # Actions: name, who may invoke, write set (note 15 section 7).
    # Guard/effect logic lives in each reader; this is the shared metadata.
    "actions": [
        {"name": "make_node", "caller": "steward", "writes": ["entity", "boundary"],
         "effect": "fresh x; emit entity(x), boundary(x)"},
        {"name": "attach", "caller": "steward", "writes": ["parent"],
         "effect": "emit parent(child, target)"},
        {"name": "attest_binding", "caller": "steward", "writes": ["binding_verified"],
         "effect": "emit binding_verified(entity, credential)"},
        {"name": "assert_claim", "caller": "any-authenticated", "writes": ["says"],
         "effect": "emit says(caller, subject, kind, value)"},
        {"name": "issue", "caller": "steward", "writes": ["grant", "one_use_grant"],
         "effect": "fresh grant; emit one-use grant(holder, action, scope)"},
        {"name": "move", "caller": "any-authenticated",
         "writes": ["parent", "grant", "one_use_grant"],
         "effect": "retire parent occ + grant occ; emit parent(item, target)"},
        {"name": "transfer", "caller": "any-authenticated", "writes": ["balance"],
         "effect": "retire balance(i), balance(j); emit balance(i, x-q), balance(j, y+q)"},
    ],
    "constraints": [
        "unique-parent: at most one live parent(child, _) per child",
        "acyclic: no in(x, x) in the post-state closure",
        "unique-grant: at most one live grant tuple per grant id",
    ],
}

# Bundle D (note 16 section 5): the dormant principal rule, proposed at L:11,
# activated at L:13. Same rule in both readers' idioms.
PRINCIPAL_RULE_D = {
    "id": "D",
    "rules": [
        {"id": "principal-rule",
         "head": ["principal", "$x"],
         "body": [["entity", "$x"], ["binding_verified", "$x", "$c"]]},
    ],
    "derived_definitions": [
        {"id": "principal", "kind": "conjunction-check",
         "body": [["entity", "$x"], ["binding_verified", "$x", "$c"]]},
    ],
}

BUNDLES = {"F": FOUNDATION, "D": PRINCIPAL_RULE_D}

# ---------------------------------------------------------------------------
# The L:1-L:16 addressed semantic transcript (note 16 section 5)
# ---------------------------------------------------------------------------
# Record kinds: propose | activate | invoke.
# invoke args use presentation names for nodes; "occ" args cite emitted
# occurrences as ["L:<addr>", <index>]; the driver resolves both.
# "key" is the idempotency submission key (note 16 section 5: identical
# retry returns the original receipt; a new key is a new attempt).

TRANSCRIPT = [
    {"addr": "L:1", "kind": "propose", "bundle": "F", "by": "C0",
     "summary": "C0 proposes foundation bundle F"},
    {"addr": "L:2", "kind": "activate", "bundle": "F", "by": "C0",
     "summary": "C0 activates F"},
    {"addr": "L:3", "kind": "invoke", "action": "make_node", "by": "C0",
     "key": "k3", "args": {"name": "R"},
     "summary": "C0 invokes make_node -> root node R"},
    {"addr": "L:4", "kind": "invoke", "action": "make_node", "by": "C0",
     "key": "k4", "args": {"name": "B"},
     "summary": "C0 invokes make_node -> node B"},
    {"addr": "L:5", "kind": "invoke", "action": "make_node", "by": "C0",
     "key": "k5", "args": {"name": "A"},
     "summary": "C0 invokes make_node -> node A"},
    {"addr": "L:6", "kind": "invoke", "action": "make_node", "by": "C0",
     "key": "k6", "args": {"name": "C"},
     "summary": "C0 invokes make_node -> node C"},
    {"addr": "L:7", "kind": "invoke", "action": "make_node", "by": "C0",
     "key": "k7", "args": {"name": "P"},
     "summary": "C0 invokes make_node -> node P; principal(P) still absent"},
    {"addr": "L:8", "kind": "invoke", "action": "attach", "by": "C0",
     "key": "k8", "args": {"child": "B", "target": "R"},
     "summary": "C0 invokes attach(B,R)"},
    {"addr": "L:9", "kind": "invoke", "action": "attach", "by": "C0",
     "key": "k9", "args": {"child": "A", "target": "B"},
     "summary": "C0 invokes attach(A,B) -> parent occurrence q9; in(A,R) derived"},
    {"addr": "L:10", "kind": "invoke", "action": "attach", "by": "C0",
     "key": "k10", "args": {"child": "C", "target": "B"},
     "summary": "C0 invokes attach(C,B) -> in(C,R) derived"},
    {"addr": "L:11", "kind": "propose", "bundle": "D", "by": "C0",
     "summary": "C0 proposes principal rule D (dormant)"},
    {"addr": "L:12", "kind": "invoke", "action": "attest_binding", "by": "C0",
     "key": "k12", "args": {"entity": "P", "credential": "CP"},
     "summary": "C0 invokes attest_binding(P,CP); principal(P) remains absent"},
    {"addr": "L:13", "kind": "activate", "bundle": "D", "by": "C0",
     "summary": "C0 activates D; closure then includes principal(P)"},
    {"addr": "L:14", "kind": "invoke", "action": "issue", "by": "C0",
     "key": "k14", "args": {"holder": "P", "action": "move", "scope": "B", "uses": 1},
     "summary": "C0 invokes issue(P,move,B,1) -> grant occurrence q14"},
    {"addr": "L:15", "kind": "invoke", "action": "move", "by": "CP",
     "key": "k15",
     "args": {"actor": "P", "item": "A", "old": "B", "target": "C",
            "grant_occ": ["L:14", 0], "parent_occ": ["L:9", 0]},
     "summary": "CP invokes move(P,A,B,C,G,q14,q9)"},
    {"addr": "L:16", "kind": "invoke", "action": "move", "by": "CP",
     "key": "k16-new",
     "args": {"actor": "P", "item": "A", "old": "B", "target": "C",
            "grant_occ": ["L:14", 0], "parent_occ": ["L:9", 0]},
     "summary": "CP retries the move with a new submission key and spent "
                "occurrence references -> REFUSED, no domain-state change"},
]

# Expected states used by the tests (refs are birth occurrence addresses:
# R=1, B=3, A=5, C=7, P=9; parent occs: L:8 -> 11, L:9 -> 12 (q9),
# L:10 -> 13, L:12 -> 14, L:14 -> 15 (q14), L:15 -> 16).
EXPECTED = {
    "after_L9_in": {(5, 3), (5, 1), (3, 1)},          # in(A,B), in(A,R), in(B,R)
    "after_L12_principal": set(),                      # D dormant: no principal
    "after_L13_principal": {(9,)},                     # principal(P)
    "after_L15_parent": {(3, 1), (7, 3), (5, 7)},     # (B,R), (C,B), (A,C)
    "after_L15_in": {(5, 7), (5, 3), (5, 1), (7, 3), (7, 1), (3, 1)},
    "after_L16_parent": {(3, 1), (7, 3), (5, 7)},     # unchanged by refusal
}

# ---------------------------------------------------------------------------
# Extra probes (not part of L:1-L:16; run on fresh readers unless noted)
# ---------------------------------------------------------------------------
# Each probe is a small script of records; the driver runs them and reports.
PROBES = {
    "pre_activation_invoke": [
        {"addr": "P0:1", "kind": "invoke", "action": "make_node", "by": "C0",
         "key": "p0", "args": {"name": "X"},
         "summary": "invoke make_node before any activation -> refuse inactive"},
    ],
    "second_genesis": [
        {"addr": "P1:1", "kind": "genesis", "by": "C0",
         "summary": "second GENESIS record -> refuse"},
    ],
    "pending_definition_invoke": [
        {"addr": "P2:1", "kind": "propose", "bundle": "F", "by": "C0",
         "summary": "propose F (pending)"},
        {"addr": "P2:2", "kind": "invoke", "action": "make_node", "by": "C0",
         "key": "p2", "args": {"name": "X"},
         "summary": "invoke make_node while F only proposed -> refuse inactive"},
    ],
    "same_key_retry": "run after L:15 on the transcript reader: re-invoke L:15 "
                      "with key k15 -> original receipt, no new event",
    "scope_refusal": "run after L:15 on a fresh transcript reader with a second "
                     "grant scoped to B, then move A from B to R -> refuse scope",
    "cycle_refusal": "attach R under A (after L:10) -> refuse: in(A,R) already, "
                     "would create in(R,R)",
}

# ---------------------------------------------------------------------------
# Mark-boundary entry/exit fixture (experiments/mark-boundary/examples/entry-exit.json)
# Copied verbatim as data; profile mark-boundary-v1.
# Steps: mark -> ref 1 ("*"); enclose [] -> boundary ref 2 ("*()");
# relocate 1 null->2 -> "(*)"; relocate 1 2->null -> "*()".
# ---------------------------------------------------------------------------

MARK_BOUNDARY_FIXTURE = {
    "profile": "mark-boundary-v1",
    "steps": [
        {"op": "mark"},
        {"op": "enclose", "children": []},
        {"op": "relocate", "item": 1, "source": None, "target": 2, "index": 0},
        {"op": "relocate", "item": 1, "source": 2, "target": None, "index": 0},
    ],
}
MARK_BOUNDARY_EXPECTED_SPELLINGS = ["*", "*()", "(*)", "*()"]
# inside(1, 2): False (undefined before boundary 2 exists) -> False -> True -> False
MARK_BOUNDARY_EXPECTED_INSIDE = ["undefined", False, True, False]


def bundle_bytes(bundle_id):
    """Canonical byte size of a bundle definition (definition-size metric)."""
    return len(json.dumps(BUNDLES[bundle_id], sort_keys=True).encode("utf-8"))


def transcript_bytes():
    """Canonical byte size of the transcript records (definition-size metric)."""
    return len(json.dumps(TRANSCRIPT, sort_keys=True).encode("utf-8"))


# ---------------------------------------------------------------------------
# State formatting (shared rendering for both readers' reports)
# ---------------------------------------------------------------------------

def fmt_tuple(tup):
    return "(" + ", ".join(str(v) for v in tup) + ")"


def format_state(report, label="state"):
    """Render a reader's state report (Kn/Bn/Cn) as text lines."""
    lines = [f"  [{label}]"]
    kn = report["Kn"]
    lines.append(f"    Kn active: {', '.join(kn['active']) or '(none)'}"
                 + (f" | pending: {', '.join(kn['pending'])}" if kn["pending"] else ""))
    bn = report["Bn"]
    if bn:
        occs = ", ".join(f"#{oid}:{pred}{fmt_tuple(tup)}"
                         for oid, (pred, tup) in sorted(bn.items()))
        lines.append(f"    Bn live: {occs}")
    else:
        lines.append("    Bn live: (none)")
    cn = report["Cn"]
    parts = []
    for pred in ("in", "within", "principal"):
        vals = cn.get(pred, set())
        if vals:
            parts.append(f"{pred}={{{', '.join(fmt_tuple(v) for v in sorted(vals))}}}")
    lines.append("    Cn: " + ("; ".join(parts) if parts else "(empty)"))
    if report.get("notes"):
        for note in report["notes"]:
            lines.append(f"    note: {note}")
    return "\n".join(lines)
