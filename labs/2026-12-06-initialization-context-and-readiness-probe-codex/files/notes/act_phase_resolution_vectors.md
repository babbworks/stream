# ACT phase resolution vectors

## Purpose

These review vectors make the ACT/IN semantic fork concrete after A-107.
They place statically inspected v0.1b behavior next to two candidate models
and a version-bridge question. They are not executable tests, and their
expected outcomes do not claim that the candidate profiles have been
selected.

## Source-backed v0.1b cases

The archived reader requires an end to cite an open in-progress item with the
same encoded position `c`. It refuses a missing, stale, or mismatched target
with code 603. A begin item defers the relation effect. A successful end
completes the cited item and applies the normal effect at end; for IN/D=0,
that effect adds persistent membership. Retiring an in-progress item closes
it without applying its deferred effect. These are code-inspection findings,
not rerun test results, and the archived version is still draft.

## Candidate discriminators

The hypothetical interval profile gives each activity span a distinct
occurrence identity and treats end as occurrence closure. The Plan 12 literal
candidate map treats IN/into as opening and IN/out as closing a named
membership. On the legacy ACT pair, both facts store D=0, so those models do
not by themselves produce the v0.1b end result. The bridge must explicitly
map, migrate, or reject that case. The full cases and evidence labels are in
`experiments/context_probe/act_phase_resolution_vectors.csv`.

## Review questions

1. Is the intended object a persistent membership, a temporal occurrence,
   or both with separate identities?
2. If `end` completes a deferred action, what canonical address must `cites`
   contain, and how is it derived from existing source correlation data?
3. If a temporal occurrence is selected, which endpoint/order basis and
   overlap policy apply, and can attached TO effects be atomic with closure?
4. How does a frozen Plan 12 profile handle legacy ACT ends with D=0 when its
   IN/out candidate close operation uses D=1?

Until these are answered, retain separate evidence grades and leave the
affected Stage A cells and R07 open.
