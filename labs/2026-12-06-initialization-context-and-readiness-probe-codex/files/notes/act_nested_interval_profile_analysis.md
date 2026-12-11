# Conditional nested ACT interval profile

## Purpose

This analysis takes A-104's two paired ACT spans and asks what a
phase-paired interval interpretation would require. The raw ACT-end header
choice (D=0, phase=end) is owner-selected in decision D-023 for the v0.1b
draft. Treating those spans specifically as candidate IN membership
intervals remains a cross-version counterfactual; it is not selected by
D-023 and it makes no claim that legacy ACT is candidate IN.

## Conditional profile and result

**Correction (A-107):** This is a counterfactual membership-interval profile,
not the phase behavior implemented by the archived v0.1b reference reader.
That reader's `begin` creates an in-progress item and defers the relation
effect; a matching `end` cites that exact live item with the same position,
marks it done, and applies the ordinary relation effect at end. For IN with
D=0, the reader records persistent membership at end. It does not remove
membership when the activity later ends. The table below remains useful only
for the distinct hypothetical where ACT spans are explicitly projected as
membership intervals. See A-107 and the code inspection in that entry.

Assume each `run` string uniquely identifies one span within a log; `begin`
opens that interval, `end` closes the exact same interval, intervals are
half-open, and overlapping intervals on one persistent member/boundary edge
are allowed. Under that profile:

| Event | Open interval IDs after event | Actor-in-task membership at event time |
|---|---|---|
| Begin `k83` | `{k83}` | true |
| Begin `k83.t1` | `{k83, k83.t1}` | true |
| End `k83.t1` | `{k83}` | true (the outer task span remains open) |
| End `k83` | `{}` | false |

The explicit rows, including timestamps and attached TO counts, are in
`experiments/context_probe/act_nested_interval_scenarios.csv`. This result
uses two distinct identities: a persistent topology edge for
`agent:claude-07 → task-83`, and separate temporal interval IDs for the task
and tool-call spans. It is structurally compatible with the BKL-04 distinction
between topology and interval occurrences and its conditional overlap
policy.

## Why the profile is discriminating

- If the inner tool-call end simply closes the member/boundary edge, the
  outer task span is lost too early.
- If repeated `into` writes create multiple undifferentiated edges, the end
  event lacks an exact target and cannot show which span it closes.
- The source `run` value makes a precise pairing candidate available, but
  does not establish canonical identity, uniqueness, reuse prevention, or
  replay behavior.
- The end-phase records have 2 and 4 attached TO facts from `use`. Those
  effects can be represented alongside a span close, but atomicity and the
  TO phase rule are not established by this example.

## Conflict with the candidate direction contract

All four main ACT rows have legacy `D=0`, and the corpus maps them to
candidate IN/into. For v0.1b, D-023 selects ACT end as D=0, phase=end, and
the v0.1b design rationale says closing is phase's job. But Plan 12's
separate candidate operator map assigns IN/into=open and IN/out=close, with
phase independent. Applying that operator map literally cannot close the
ACT begin occurrence at D=0. The raw header decision is resolved for the
v0.1b draft; the cross-version operator mapping is not. Changing the legacy
end fact to D=1 would reopen the owner-selected v0.1b choice and requires a
new decision, so it is not treated as the default fix here.

The current operator matrix correctly keeps the relevant begin/end cells
unsupported-open. This profile is a useful distinguishing oracle only after
someone selects the phase/direction relationship and the identity policy.

## Required decisions before executable conformance

1. Whether ACT spans are to be represented as IN membership intervals or as
   another fact/relation structure.
2. Whether `run` can serve as a log-scoped span reference or needs a fresh
   canonical occurrence ID and an explicit link from the end event.
3. Whether phase controls interval boundaries, direction controls
   open/close, or an explicit pairing rule mediates both.
4. Whether nested/overlapping spans on the same topology edge are legal and
   how membership projection behaves at equal endpoints.
5. Whether end plus attached TO effects commit atomically, and how refusals
   affect the span and Books projections.
6. Which time basis orders events: source timestamps, append positions, or a
   declared effective-time field.

## Limits

The table is a hand-calculated conditional profile from four legacy rows. It
is not a run of the BKL-04 model or proof that run strings are identities,
and it does not match the archived v0.1b reader's defer-then-apply lifecycle.
D-023 is an owner decision for the v0.1b draft, not a decision that the
Plan 12 operator matrix adopts its semantics. No tests/readers were run and
no canonical design files were changed.
