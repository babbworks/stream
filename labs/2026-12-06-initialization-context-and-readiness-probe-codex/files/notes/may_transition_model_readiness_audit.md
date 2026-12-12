# MAY transition model readiness audit

## Question and disposition

Can the current evidence support an executable candidate model for instant
actual MAY issuance and revocation? **Not yet for a stateful authorization
model.** Plan 12 supplies a direction-level sketch, but the model's observable
authorization results depend on unresolved grant identity, root authority,
validity, delegation, and revocation policy. This audit records the exact
boundary and the minimum owner decisions needed to make a later probe
discriminating. It does not select those decisions.

## Evidence inspected

- Plan 12 §4 maps `into` to grant and `out` to revocation of a named grant;
  it requires scope, expiry, delegability, root path, no implicit
  transitivity, and explicit descendant behavior.
- Plan 12 BKL-03 proposes a grant tuple with principal, action set, scope,
  validity endpoints, delegation depth, and parent grant. Its acceptance
  condition requires a verified subsumption partial order and outcomes
  independent of arrival/cache order.
- Seed 15 §§8.7–8.8 gives a one-use issuance and an exact-occurrence consume
  inside a protected move. It does not settle a general MAY-out consume rule.
- Note 19 §4 broadens the vocabulary to issue, restrict, consume, or revoke;
  no reviewed source supplies one complete effect algebra for them.
- The current operator matrix marks instant actual into/out effects as
  candidates and keeps authorization evidence, policy, exact refusal, and
  lineage open. The existing MAY vectors already cover eight review cases,
  including validity endpoints, attenuation, possible-mode isolation, and
  descendant revocation.

## Considerations and decisions

1. **Possible model scope:** A descriptive append-only grant/revoke ledger
   could preserve event history without evaluating authority. That would
   duplicate existing review vectors and would not demonstrate BKL-03's
   subsumption or replay acceptance condition.
2. **Possible narrow direct-only profile:** Restrict to grants with no
   descendants and direct revocation. This could yield simple scenarios, but
   no owner-selected profile establishes that descendant-free examples define
   the intended general semantics. It risks presenting a trivial subcase as
   readiness progress.
3. **Authorization oracle:** Without a selected root/adoption premise and
   issuer/revoker authority rule, accepting or refusing issuance/revocation
   would encode invented policy.
4. **Grant identity:** The sources call for a named/exact grant occurrence,
   but do not settle its canonical address or duplicate/idempotent retry
   behavior. String IDs in a probe would be arbitrary placeholders.
5. **Validity and ordering:** BKL-03 asks for expiry and replay determinism,
   while endpoint convention, clock basis, effective time, and same-prefix
   revoke/use precedence remain open. Choosing these would make results
   non-source-derived.
6. **Delegation and revocation:** Child subsumption dimensions are proposed,
   but the relation is not proven a partial order. Parent revocation's effect
   on descendants is explicitly open, so a query result for a delegated
   capability lacks a unique oracle.
7. **Effect vocabulary:** Issue, restrict, consume, revoke, and expiry must
   stay distinct until their operation mapping is selected. In particular,
   action-internal exact consumption is not evidence that MAY `out` consumes.

**Initial decision (A-099):** Do not add another executable MAY model in
that pass; first resolve whether existing source material already contains
usable candidate behavior. This was a lab-scope choice, not a claim that no
isolated MAY probe can be built.

## A-100 correction: archived candidate reader evidence

A broader search found that this lab's source inventory was incomplete in
A-099. The archived `labs/2026-11-29-unfolding-kernel-muse/evidence/stage-d/`
contains executable `rewrites.py`, `discriminator.py`, both reader
implementations, and their reports/logs. These artifacts report 14/14
discriminator tests and 15/15 reader comparison tests passing at the time.
The current turn inspected the code, scenario reports, and preserved logs; it
did not rerun those tests.

The prior material has candidate behavior for instant actual grant, exact
direct revoke, action-internal one-use consumption, and delegation. It also
records a significant reader distinction: relational Reader A admits
branching delegation; forest Reader B refuses a second delegator. Both agree
on linear delegation. The artifacts therefore provide an executable
starting point and concrete profile alternatives. They do not select which
reader semantics are intended.

The broader BKL-03 gate still is not met: no identified vectors settle
validity endpoints/clock, expiry, parent revocation's descendant effects,
attenuation, arrival/cache-order independence, or possible/non-instant MAY.
The existing single-use revoke probes establish only direct-target behavior.
Accordingly, the corrected next step is to reuse and extend the preserved
Reader A/B candidate in the lab after making those profile forks explicit,
not to invent a third model or describe MAY as having no executable evidence.
The row-by-row evidence and limits are in
`experiments/context_probe/may_historical_evidence_crosswalk.csv`.

### Descendant-revocation discrimination

Added `experiments/context_probe/may_revocation_policy_vectors.csv` with
nine paired/profile cases. It distinguishes cascade retirement, dynamic
ancestry liveness, and independent issued-child authority. The vector set
also separates direct child revocation, delegation before/after root revoke,
historical prefix queries, and repeated-target refusal. These expected
differences are conditional descriptions, not selected semantics or executed
conformance vectors. The prior reader code has not been changed or rerun;
this current lab work makes the missing oracle explicit for future owner
review and controlled extension.

**Corrected conclusion:** A bounded executable MAY profile exists in the
historical lab evidence; full intended MAY/BKL-03 capability remains
unresolved. A-099's broad implication that executable stateful MAY evidence
was absent is corrected here. No owner approval is implied.

## Minimum decisions for a discriminating model

| Decision | Minimum selection needed | Evidence-backed alternative if unresolved |
|---|---|---|
| Effect mapping | Confirm instant actual into=issue and out=exact revoke, and locate consume/restrict | Keep effect rows separate; no direction semantics inferred |
| Grant occurrence identity | Define exact target addressing and duplicate/retry behavior | Treat IDs as opaque inputs; do not claim canonical addressing |
| Root and issuer authority | Select bootstrap/root premise and issue/revoke guard | Mark authorization oracle unevaluable |
| Grant validity | Select clock/effective-time source and endpoint convention | Do not evaluate use at validity boundaries |
| Delegation | Define subsumption dimensions, root paths, and strictness | Do not claim child authorization or a verified partial order |
| Revocation | Select direct/descendant behavior and duplicate revoke outcome | Keep descendant cases open; do not project effective authority |
| Replay/concurrency | Select prefix ordering and same-key/same-prefix behavior | Do not claim arrival/cache-independent conformance |
| Refusal | Select refusal classes, precedence, and journal effect | Record only candidate preconditions; no refusal oracle |

## Next research sequence

1. Find any owner-authored decision or source text that closes these rows;
   absence in the inspected files is not proof none exists.
2. If a profile is found, map each selection to exact source passages and
   update the MAY vectors with paired distinguishing cases.
3. Only then implement a bounded model. Keep unsupported operations explicit
   and report scenario outputs separately from any conformance claim.
4. Preserve a separate future track for the other modality/phase cells; an
   instant actual model would not close the 48 non-instant gates.

## Limits

This is a source/readiness audit, not a protocol decision, runtime, reader,
or BKL-03 conformance result. No tests, readers, or canonical design files
were run or changed.
