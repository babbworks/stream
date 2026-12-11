# Resolution paths toward a strong STREAM spec

## Purpose and status

This note synthesizes the paths identified by initialization and operator
research through A-123. It is a research recommendation and decision map,
not an owner-selected design. None of the alternatives below is silently
promoted to normative semantics.

## Paths

### 1. Type the algebra before closing operator cells

A-121 separates term rewrites, typed state operators and coordinate dispatch; A-123 gives a candidate product state with a separate submission-outcome journal.
Choose or derive the carrier/equality and define how forms, valuations,
capabilities and quantities compose in a typed state before treating the 64
cell table as an evaluator. The typed product-state architecture is a current
research hypothesis; demonstrate cross-projection invariants and order effects
before selecting it.

### 2. Close operator semantics by explicit cells

Define each relation × direction × modality × phase cell with its signature,
preconditions, authority rule, state effect, refusal behavior, identity and
replay consequence. Preserve unsupported status for cells without an evidence
backed rule. This path keeps the present 64-cell matrix and turns it into a
reviewable contract; it does not imply every cell must be supported in the
first frozen profile. The existing occupancy audits (A-102/A-103) show why
corpus frequency alone is not a semantic oracle: non-instant cell occupancy
does not supply complete candidate rules.

### 3. Separate topology from temporal occurrences

Specify persistent membership/topology separately from any activity or
interval occurrence. An occurrence needs its own identity, endpoint and
closure rules, time basis, and replay behavior. If ACT begin/end is instead a
deferred relation action, specify the exact begin reference and end effect.
The archived v0.1b reference reader implements the latter shape for its
draft: begin defers its effect, and end completes the exact cited in-progress
item before applying the relation effect. A-105's nested interval table is a
different hypothetical. The 2-versus-4 attached TO effects at the two ACT
ends also leave atomicity and ordering to specify.

### 4. State the version bridge

For the D-023-selected v0.1b draft behavior, choose and document either (a) a
compatibility mapping into the Plan 12 candidate contract, including legacy
to canonical address conversion, or (b) an explicit semantic break with
migration and rejection rules. Do not treat D-023 as settling Plan 12: it
selects ACT-end D=0/phase=end for a version still marked draft, while the
candidate IN direction rule is independently written as into=open/out=close.
Discriminating traces should cover nested begin/end, repeated use of a
correlation key, missing/wrong `cites`, end with attached facts, and replay at
each prefix.

### 5. Choose a minimal bootstrap profile

Specify typed root/steward identities and their authority link; first-kind
identity and admissibility; the initial quantity source; the first-TO route;
canonical fact order and addresses; and durable refusal/retry records. Then
write one Genesis-to-first-claim trace with explicit types, prefix states,
authority checks and conservation. Existing A-073–A-096 work shows that
choosing one dependency order does not itself resolve those contracts, and
that a strict balanced TO cannot create the first quantity from an empty
state.

### 6. Specify fact-level evidence and cross-fact links

Resolve Fact identity and order before evidence scope. A-118 research-favors
an explicitly ordered canonical `facts[]` sequence with positional addresses,
while preserving child IDs as an optional extension for references that must
survive rewrites. The source does not say whether list order changes evaluation.
Then decide whether evidence attaches to each Fact, applies universally to every
Fact in an Entry, or is represented as a typed occurrence. Define target
addresses, reference scope, prefix/external lookup, missing/revoked/unavailable
target behavior, and distinguish evidence support from causal or fulfillment
links. A-117 research-favors per-Fact refs with only explicit, deterministic
bundle expansion. A-119 records why each cross-fact semantic link needs its own typed contract
and why v0.1b link behavior cannot fill the Plan 12 gap. These interfaces are
prerequisites for mixed-provenance application traces and evidence behavior
in each admitted operator cell. A-120 confirms the
conditional first-claim trace also needs canonical addresses, a declared or
rule-defined authorization dependency, and durable refusal/retry outcomes;
caller authentication remains separate from evidence for claim truth.

### 7. Close gates with independent conformance

Freeze the selected grammar and semantics first. Then require independent
readers to agree on valid, invalid and adversarial logs, including durable
refusals, exact addresses, and incremental versus full-prefix replay. Keep
historical readers, finite models, hand calculations and single-family probes
as evidence of specific candidate behavior; they do not substitute for the
full gate or a second implementation.

## Recommended order of work

1. Record owner decisions for the version bridge and topology-versus-span
   representation, because these determine the ACT/IN oracle.
2. Resolve fact identity, canonical order/address assignment, evidence scope
   and typed cross-fact links. Then build mixed-provenance application traces.
3. Turn those choices into small discriminating traces and explicit cell
   rules; keep unresolved cells marked unsupported.
4. Select the typed bootstrap profile and close a Genesis-to-first-claim
   prefix trace, including initial quantity and authority.
5. Freeze grammar, addresses, ordering, effect/refusal persistence and replay
   behavior, then implement independent conformance readers.
6. Only after semantic closure, use the same reference contract for full
   projections, compact encodings, performance, and migration gates.

## Limits

This ordering is a proposed way to reduce unresolved dependencies, not a
claim that only one project plan is valid. Several paths can proceed in
parallel when their interfaces are explicit, but downstream gates cannot
claim semantic conformance while their inputs remain provisional. A-107
records the immediate ACT/IN scope correction; A-116/A-117/A-118/A-119/A-120/A-121 add upstream fact identity, evidence
association, typed-link and first-claim trace dependencies to application and
operator-cell work; the broader gate status remains
Stage A–D partial and later gates open or dependent.
