# Stage D conformance evidence plan

## Purpose

A-124 showed why “two readers agree” needs an exact scope. This plan translates
Plan 12 §§3–6, the Stage A–D requirements, and BKL-01–06 into evidence that a
future frozen profile would have to supply. The [matrix](../experiments/context_probe/stage_d_conformance_evidence_plan.csv)
tracks eleven evidence families and prerequisites.

This is a planning artifact, not an assertion that the vectors exist or can yet
be run. Most rows are explicitly marked not executable or blocked by upstream
semantics. No test suite or reader was run for A-125.

## Per-vector contract

For every valid, invalid and adversarial submission, keep one source-controlled
vector containing:

- profile/seed/version and initial prefix state;
- exact canonical input, attempt key and authentication/evidence envelope;
- resolved entry/fact addresses and reference targets;
- expected accept/refuse result and durable outcome-journal record;
- typed deltas and each semantic projection after every prefix;
- rules/guards invoked and a derivation or refusal explanation;
- full replay and incremental result, expected to agree byte-for-byte where
  the contract specifies canonical bytes.

Expected outputs must come from the frozen contract plus an independently
reviewed oracle, not be copied from one implementation. Invalid and unsupported
cells need explicit refusal outcomes. An empty expected result is not a refusal
specification.

## Independence and comparison

The two readers must be separate implementations of the *same* frozen
language/profile. Architecture alternatives such as general recursive closure
and single-parent traversal may still be compared, but their intended semantic
differences must be labeled as alternatives rather than counted as
conformance. Shared serialization, business rules, fixtures or expected-output
generators are common-mode dependencies to disclose and, where possible,
independently check.

At every prefix compare canonical state, all projections, accumulated typed
deltas, addressed evidence/link resolutions, refusal journal and retry
receipts. Aggregate end-state agreement is insufficient: it can hide divergent
intermediate states, different refusals or address instability. Include a
restart/full-replay path and tampered/stale-index path; an in-memory transcript
run does not exercise durability.

## Dependency order

1. Freeze seed/profile identity, parser/canonical AST, ordered fact identity and
   address/reference rules.
2. Freeze the admitted cell contracts, typed cross-fact links, context/role
   derivation and authority/evidence boundaries.
3. Define accepted/refused journaling, retry identity and atomic commit.
4. Build independent readers and reviewed expected vectors for the admitted
   profile; compare every prefix.
5. Only then claim Stage D. Stage E projection parity and Stage F encoding
   equivalence remain their own gates; successful D vectors cannot silently
   close them.

The plan does not require all 64 cells to be supported at once. It does require
an explicit unsupported/refusal rule for every unadmitted cell and forbids a
partial vector set from being described as full gate closure. Preserving
intended breadth means documenting where the first frozen profile draws its
boundary and retaining extension paths without treating the restricted profile
as the complete STREAM capability.

## Recommendation

Use the candidate general semantic reference plus proven specializations from
A-124. Generate conformance vectors from the canonical AST/profile and compare
all per-prefix outputs across separately implemented readers. Keep Stage D
blocked on the upstream contract decisions listed in the matrix; do not spend
reader implementation effort pretending those inputs are frozen.

## Limits

The matrix derives from Plan 12 and the current lab gates; it does not select
profile boundaries, operation meanings, legal cells, trust policy or owner
intent. The recommendation preserves broad semantics but is not an implementation
plan with sized estimates. All statuses remain unchanged.
