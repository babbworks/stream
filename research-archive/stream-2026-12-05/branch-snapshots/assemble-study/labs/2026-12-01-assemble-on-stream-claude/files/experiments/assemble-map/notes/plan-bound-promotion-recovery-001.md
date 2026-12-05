# Plan-bound promotion after a partial commit

## Source boundary

MAKE `f670eb4` computes an ordered promotion plan from a Store snapshot and
the ordered Join proposals/baselines. `apply_plan` rechecks the plan and
Store authority, then commits each Join in its own transaction. A crash can
therefore leave a committed prefix and an uncommitted remainder. This probe
models that source behavior with synthetic hashes and Store history; it does
not execute MAKE.

## Reference-Reader sequence

The initial c2 plan fact and reviewer c10 attestation are followed by c12
Store authority in the same review batch. This plan contains two ordered Joins
and the c12 carries `uses=2`. The synthetic Store commits Join A; the reporting
process stops before Stream receives an effect row. Recovery reads the Store's
durable promotion history and appends an atomic report batch:

1. c72 reports Join A entering the production Store under c12 (`ev.under`);
2. c3 withdraws the old current-promotion hash, citing its c2 assertion;
3. c2 asserts the new current-promotion hash.

The generic Reader consumes one c12 use for c72 and leaves one. In an isolated
counterfactual, it accepts a c72 for uncommitted Join B under that remaining
use. The Reader can count uses; it cannot tell which ordered-plan item a use
belongs to. Therefore a Pack/service guard must compare the requested Join,
proposal hash, baseline and current Store state to the reviewed plan before any
effect. The use count alone is not plan membership.

The successful continuation revokes the unspent old-plan c12 with c13, then
records a fresh c2 plan for B against the post-A state and a new atomic
c10/c12 review batch with `uses=1`. B's c72/c3/c2 report consumes that new
authority and leaves the Reader Register at the final Store hash. The old
grant is refused after c13. Revocation is a useful explicit boundary: without
it, the generic Reader still recognizes an unspent c12 for a stale plan.

## Coordinate natures held fixed

- c2 standing/plan fact: `frame · sign · fact · self · is · into`
- c3 withdrawal: `frame · sign · fact · self · is · out of`
- c10 reviewer claim: `frame · sign · fact · other · is · into`
- c12 Store grant: `frame · sign · fact · other · may · into`
- c13 grant revocation: `frame · sign · fact · other · may · out of`
- c72 committed membership: `world · sign · fact · other · in · into`

The harness checks the six facets against each accepted record. It also
introduces `service:store` first as the subject of a grant, so the Reader
resolves it as a principal owned by itself. Mentioning it first only as a
target would create a root-owned object and flip O on c12/c13. Identity
creation order is part of this synthetic fixture, not an additional verb
meaning.

Evidence: `plan_bound_promotion_recovery_test.py` and
`traces/plan-bound-promotion-recovery-001/results.json`; passing Reader run
`20261204T052555986349Z`. Failed harness runs are retained in lab evidence:
the first attempts caught incorrect standing-line lookup, an unmodeled
record-for grant, and non-normalized Reader relation names before the final
trace passed. These are harness corrections, not MAKE or Stream defects.

## Scope and consequence

This composes the plan-binding and partial-recovery probes at the Reader
authority boundary. Plan/c10 equality, batch-id-to-plan-hash equality, Join
identity/order, Store-history reconciliation, and the decision to revoke the
old c12 remain Genero Pack/service rules; the generic Reader does not enforce
them. The existing tests separately show that wrong c10 hashes and split
c10/c12 batches pass the generic Reader, so the new sequence is not a native
Stream guarantee. No Stream Pack or live adapter executed.

The next composition is the earlier Digest-review → Join path: an accepted
Digest can permit a new proposal-only plan, followed by a fresh exact J1
review/grant for isolated staging. That flow must stay separate from S1
production promotion and preserve all six coordinate facets.
