"""IN / IS / MAY / TO as typed guarded rewrites — shared spec data.

Stage D prep, local only. Python stdlib only. No GitHub writes.

Sources (babbworks/stream main 5d18970):
  - note 19, docs/creation/review/19-generative-world-model-and-matrix.md
    §3–§4: the four families as a 2x2 (referent/transition x
    membership/evaluation); the candidate equations
        IN_B(x,S)  = [x in extent(B,S)]
        IS_k(x,v,S)= [observe_k(x,S) = v]
        MAY_P(a,tau,S) = [tau in Allowed_P(a,S)]
        TO_tau(S,S') = [G_tau(S) and U_tau(S) = S']
    and the shared execution machinery: every family uses the occurrence
    delta B' = (B minus C) union A with immutable append to H. "This is
    execution machinery, not the entire meaning of each family."
  - note 12, docs/creation/review/12-codeable-unfolding-kernel-plan.md
    §4: the codeable defaults (signatures, direction, state effect,
    invariant/refusal per operator); BKL-03 grant subsumption
    (g_child <= g_parent by action subset, nested scope, contained
    validity interval, strictly smaller remaining delegation depth)
    and "MAY is evaluated from active grants and explicit
    delegation/revocation rules; no general permission-transitivity
    law is assumed."
  - note 18 §8–§9: TO as paired conserved transfer; the deliverable
    itself ("express IN, IS, MAY and TO as typed guarded rewrites;
    mark which parts share machinery and which require distinct laws").

This module holds SPEC DATA ONLY: the four rewrite specs, the kind
registry for IS, the delegation rules (Reader A form) and the
delegation derived definition (Reader B form), and the RW / DL
bundles. The evaluation lives in discriminator.py, one
implementation per reader, so any difference in outcome is a
difference in the readers, not in the input.

A "typed guarded rewrite" here is: typed operands (Ref / Int / unit
/ kind, checked before any guard), a named guard list evaluated in a
fixed order, and a consume/produce delta (C, A) applied atomically.
Guards are named after the note-12 invariant/refusal column wherever
one exists; anything else is marked [discriminator] as new.
"""

from transcript import BUNDLES, FOUNDATION

# ---------------------------------------------------------------------------
# Shared constants
# ---------------------------------------------------------------------------

MAX_DELEG_DEPTH = 3   # root grants confer depth 3; each delegation must
                      # strictly decrease the remaining depth (note 12 BKL-03)

# IS kind registry: which kinds are single-valued (one active value per
# subject) and which are multi-valued. A kind not listed here is
# undeclared and any IS rewrite naming it is refused [unknown_kind].
# "height" is the single-valued example; "note" the multi-valued one.
KIND_TYPES = {
    "height": "single",
    "note": "multi",
}

# ---------------------------------------------------------------------------
# The four rewrites (spec data)
# ---------------------------------------------------------------------------
# Each spec: signature (typed operands), direction meaning, guards in
# evaluation order (name -> what it checks), effect (consume/produce),
# distinct law (what only this family needs), shared machinery.

REWRITES = {
    "IN": {
        "signature": "(subject: Ref, boundary: Ref)",
        "direction": "into opens membership; out closes the matching "
                     "membership (note 12 §4)",
        "guards": [
            ("typed_operands", "subject and boundary are Refs"),
            ("subject_exists", "entity(subject) holds"),
            ("boundary_exists", "boundary(boundary) holds"),
            ("distinct", "subject != boundary"),
            ("open: no_current_membership",
             "into: not already in(subject, boundary); a second parent "
             "for the same child is refused [unique_parent / "
             "already_parented]"),
            ("open: no_cycle",
             "into: not in(boundary, subject); would create "
             "in(subject, subject)"),
            ("out: matched_membership",
             "out: a live parent(subject, boundary) occurrence is named; "
             "no unmatched close"),
        ],
        "effect": {
            "into": "consume {} ; produce parent(subject, boundary)",
            "out": "consume parent(subject, boundary) occurrence ; "
                   "produce {}",
        },
        "distinct_law": "Declared topology / acyclicity: cycles refused "
                        "where the kind declares acyclic containment; "
                        "overlapping membership only by declared policy "
                        "(note 12 §4). In these skeletons the policy is "
                        "unique-parent, enforced as a post-state constraint "
                        "in A and as a representation invariant in B.",
        "shared_machinery": ["typed operands", "entity/boundary existence",
                             "atomic consume/produce delta",
                             "occurrence addressing"],
    },
    "IS": {
        "signature": "(subject: Ref, kind: Kind, value: Value)",
        "direction": "into asserts a value; out supersedes/withdraws a "
                     "named prior assertion (note 12 §4)",
        "guards": [
            ("typed_operands", "subject is a Ref; kind is a declared Kind"),
            ("subject_exists", "entity(subject) holds"),
            ("known_kind", "kind is in the kind registry"),
            ("assert: single_value",
             "into on a single-valued kind: no live claim with the same "
             "subject+kind and a different value; conflict refuses "
             "[conflicting_claim] and names the live occurrence"),
            ("supersede: named_target",
             "supersede/withdraw: the target claim occurrence is live and "
             "has the same subject+kind; every supersession names its "
             "target (note 12 §4)"),
            ("supersede: value_differs",
             "supersede: the new value differs from the target's value"),
        ],
        "effect": {
            "assert": "consume {} ; produce says(caller, subject, kind, value)",
            "supersede": "consume target says occurrence ; produce "
                         "says(caller, subject, kind, new_value)",
            "withdraw": "consume target says occurrence ; produce {}",
        },
        "distinct_law": "Kind typing + conflict state: single-valued kinds "
                        "reject or expose conflicting active values; no "
                        "overwrite (note 12 §4, note 19 §4); history is "
                        "never erased — supersession retires the occurrence "
                        "from Bn but it persists in H.",
        "shared_machinery": ["typed operands", "entity existence",
                             "atomic consume/produce delta",
                             "occurrence addressing"],
    },
    "MAY": {
        "signature": "(principal: Ref, action: Action, scope: Ref, "
                     "policy: Policy)",
        "direction": "into grants; out revokes a named grant (note 12 §4)",
        "guards": [
            ("typed_operands", "principal/action/scope are typed Refs"),
            ("holder_is_principal", "principal(holder) holds"),
            ("action_active", "the named action is active"),
            ("scope_exists", "boundary(scope) holds"),
            ("grant: one_use", "a grant occurrence is live or consumed; "
                              "no numeric counter (note 18 §2)"),
            ("revoke: named_target",
             "revoke: the grant occurrence is live and is named exactly"),
            ("delegate: delegator_authorized",
             "delegate: can(delegator, action, scope) holds — delegation "
             "cannot exceed its grant (note 12 §4) [discriminator]"),
            ("delegate: depth_decreases",
             "delegate: new remaining depth is strictly smaller than the "
             "delegator's remaining depth (note 12 BKL-03) "
             "[discriminator]"),
            ("delegate: single_delegator",
             "delegate (Reader B only): one delegator per (delegatee, "
             "action) — the delegation forest is single-parent; a second "
             "delegator refuses [multi_parent_delegation] "
             "[discriminator]"),
        ],
        "effect": {
            "grant": "consume {} ; produce grant/one_use_grant occurrence",
            "revoke": "consume named grant occurrence ; produce {}",
            "delegate": "consume {} ; produce delegate(delegator, "
                        "delegatee, action, scope, depth) occurrence",
            "consume": "the authorized action retires the grant/delegate "
                       "occurrence it relied on ; produce the action's "
                       "effect",
        },
        "distinct_law": "No implicit transitivity: MAY is evaluated from "
                        "active grants and explicit delegation/revocation "
                        "rules; delegation cannot exceed its grant; "
                        "revocation behaviour for descendants is explicit "
                        "(note 12 §4, BKL-03). This is the only family "
                        "whose core predicate (can) is recursive.",
        "shared_machinery": ["typed operands", "principal derivation",
                             "atomic consume/produce delta",
                             "occurrence addressing"],
    },
    "TO": {
        "signature": "(anchor: Account, counterpart: Account, unit: Unit, "
                     "measure q: Int)",
        "direction": "out means anchor -> counterpart; into means "
                     "counterpart -> anchor, relative to the subject anchor "
                     "(note 12 §4)",
        "guards": [
            ("typed_operands", "q is an exact non-negative Int; unit is a "
                              "declared Unit"),
            ("distinct_accounts", "anchor != counterpart (self-transfer "
                                 "needs an explicit policy; refused)"),
            ("unit_match", "both balances carry the same unit"),
            ("sufficient_funds", "anchor balance >= q (where the domain "
                                "forbids overdraft)"),
            ("range", "both postings stay inside exact Int range"),
            ("conservation", "(x-q) + (y+q) = x+y on the staged delta"),
        ],
        "effect": {
            "transfer": "consume balance(anchor, unit, x) and "
                        "balance(counterpart, unit, y) ; produce "
                        "balance(anchor, unit, x-q) and "
                        "balance(counterpart, unit, y+q)",
        },
        "distinct_law": "Exact units, paired effects, boundary accounting; "
                        "copying is not depletion (note 19 §4). "
                        "1^T dH = 0 only for internal transfers over a "
                        "closed boundary and compatible units (note 12 "
                        "§4.2). Reservations, conversions, partial "
                        "settlement, losses and external flows are beyond "
                        "this rewrite.",
        "shared_machinery": ["typed operands", "exact integer arithmetic",
                             "atomic consume/produce delta",
                             "occurrence addressing"],
    },
}

# Which parts of each rewrite are shared machinery and which are distinct
# laws (note 18 §9's marking requirement, summarized):
#   shared by all four: typed operands, occurrence addressing, atomic
#     consume/produce delta B' = (B minus C) union A, immutable H append.
#   distinct per family: IN topology/acyclicity; IS kind typing + conflict
#     state; MAY grant/delegation/revocation policy (incl. the recursive
#     can); TO exact units + paired conservation.

# ---------------------------------------------------------------------------
# Recursive delegation: the `can` predicate
# ---------------------------------------------------------------------------
# Reader A form: positive typed rules (note 15 §5 safety: every head
# variable bound by a positive body atom).
#   can-base:  can(P,A,S) :- grant(G,P,A,S2,R), within(S,S2)
#              (a root grant scoped to S2 authorizes any S within S2;
#              the within atom is load-bearing — without it a grant
#              scoped to R would not authorize a delegation scoped to B,
#              which D2 caught while building)
#   can-deleg: can(P,A,S) :- delegate(Q,P,A,S2,D), can(Q,A,S),
#                            within(S,S2)
# Scope narrows down the chain: the delegator must be authorized for the
# *requested* scope S, and S must lie within the delegated scope S2.
# Depth is NOT re-checked by these rules: note 15 rules carry no
# arithmetic, so the strictly-decreasing-depth law (BKL-03) is enforced
# only by the delegate action's guard at issuance time. That asymmetry
# with B (whose walk re-checks depth at query time) is a recorded
# finding, not a hidden assumption.
DELEGATION_RULES_A = [
    {"id": "can-base",
     "head": ["can", "$p", "$a", "$s"],
     "body": [["grant", "$g", "$p", "$a", "$s2", "$r"],
              ["within", "$s", "$s2"]]},
    {"id": "can-deleg",
     "head": ["can", "$p", "$a", "$s"],
     "body": [["delegate", "$q", "$p", "$a", "$s2", "$d"],
              ["can", "$q", "$a", "$s"],
              ["within", "$s", "$s2"]]},
]

# Reader B form: a supplied acyclic derived definition (note 18 §6).
# `can` is a delegation-walk: follow the delegatee's single delegator
# slot toward a root grant, checking at every edge that the requested
# scope lies within the edge scope and the remaining depth strictly
# decreases, and checking the root grant's scope at the end. This is a
# semantic translation for a restricted domain, not byte compatibility:
# it only covers delegation graphs that are single-parent forests.
DELEGATION_DERIVED_B = [
    {"id": "can", "kind": "delegation-walk", "over": "delegate",
     "note": "can(P,A,S) iff walking P's delegator chain for action A "
             "reaches a live root grant for A whose scope contains S, "
             "with scope nesting and strictly decreasing depth at every "
             "edge"},
]

# ---------------------------------------------------------------------------
# Bundles RW (the four rewrites' new actions) and DL (delegation)
# ---------------------------------------------------------------------------
# RW has no rules: its actions are guarded consume/produce deltas over
# base predicates both readers already hold. DL carries the recursive
# `can` rules for A and the covering delegation-walk definition for B.

BUNDLE_RW = {
    "id": "RW",
    "relations": dict(FOUNDATION["relations"]),
    "rules": [],
    "derived_definitions": [],
    "actions": [
        {"name": "detach", "caller": "steward", "writes": ["parent"],
         "effect": "retire parent(subject, boundary) occurrence (IN out)"},
        {"name": "supersede", "caller": "any-authenticated",
         "writes": ["says"],
         "effect": "retire target says occurrence; emit new says (IS out)"},
        {"name": "withdraw", "caller": "any-authenticated",
         "writes": ["says"],
         "effect": "retire target says occurrence (IS out)"},
        {"name": "revoke", "caller": "any-authenticated",
         "writes": ["grant", "one_use_grant"],
         "effect": "retire named grant occurrence (MAY out)"},
    ],
}

BUNDLE_DL = {
    "id": "DL",
    "relations": dict(FOUNDATION["relations"],
                      **{"can": {"arity": 3, "mode": "derived"},
                         "delegate": {"arity": 5, "mode": "base"}}),
    "rules": list(DELEGATION_RULES_A),
    "derived_definitions": list(DELEGATION_DERIVED_B),
    "actions": [
        {"name": "delegate", "caller": "any-authenticated",
         "writes": ["delegate"],
         "effect": "emit delegate(delegator, delegatee, action, scope, "
                   "depth) (MAY into, delegated)"},
        {"name": "move_via_delegation", "caller": "any-authenticated",
         "writes": ["parent", "delegate"],
         "effect": "retire parent occ + delegate occ; emit "
                   "parent(item, target) (MAY consume + IN into)"},
    ],
}


def install_bundles():
    """Register RW and DL in the shared BUNDLES table (same pattern as
    the existing tests' BAD/BAD2 injection). Idempotent."""
    BUNDLES["RW"] = BUNDLE_RW
    BUNDLES["DL"] = BUNDLE_DL
