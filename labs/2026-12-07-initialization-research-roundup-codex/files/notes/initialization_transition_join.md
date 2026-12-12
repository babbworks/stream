# Initialization transition join: prefix, envelope, delta, replay

## Question and status

Can the first-log readiness candidates be expressed through the shared typed transition shell without silently selecting a Genesis, identity, quantity, or journal policy? This joins the first-post-Genesis readiness audit (A-073), initial-quantity dependency analysis (A-074), prefix-model comparison (A-075), typed envelope audit (A-057), and outcome sequence discriminator (A-058). It is a source-bounded research contract, not an executable trace or adopted schema.

The machine-readable join is [`initialization_transition_join.csv`](../experiments/context_probe/initialization_transition_join.csv). Rows E0–E5 describe candidate initialization events; E4a–E4c are mutually distinct initial-balance branches, not a sequence to combine. R1/R2 anchor refusal and retry behavior to the same envelope model.

## Shared transition fields required for a meaningful trace

A reviewable event needs an input identity (raw and/or canonical digest as applicable), key/retry identity, exact effective prefix, operation and occurrence identity, authenticated actor distinct from claimed identity, rule/profile references, guard witnesses, staged typed delta, outcome, and replay address. Not every field exists for every event: malformed bytes have no semantic fact identity; unauthenticated attempts need not have an authenticated recorder; seed activation may precede working-log Entry addresses. The distinction must be explicit in any future wire schema.

For accepted transitions, evaluate guards against the named pre-state and effective definitions, stage the complete typed delta, validate family invariants, then commit one logical outcome and update projections atomically. For refused transitions, K and domain projections (B/C) remain unchanged; a durably recorded refusal advances outcome/audit history. A retry with the same authenticated key and digest resolves to the prior outcome/address, not a new domain event. These are source-derived constraints summarized from Plan 12, Notes 15/16 and BKL-06; exact address, storage and digest encodings remain open.

## Initialization-specific dependency result

The join is not presently instantiable as a fully accepted transcript. Genesis lacks an explicit amount/unit in its listed constructor shape; the later first-IS candidates require a non-circular typing rule and stable Kind/Unit identities; ordinary internal TO conserves each unit and cannot create the first nonzero total from an empty state. Therefore E4 must resolve through a Genesis initial balance, an explicit boundary issuance/source, or a seed-native typed balance (or another explicitly specified mechanism). E4a–E4c preserve the alternatives and their different prefix/address obligations. No source selects one.

Only after that branch and the active definition timing are specified can E5 be a valid first conserved TO. Workshop answer 001 and 002 differ on whether the first TO places a Genesis-sourced quantity or moves a Genesis-held balance; neither elaboration is adopted. Treating an untyped source as present, or treating TO as minting, would hide precisely the unresolved initialization dependency.

## Candidate conformance obligations before an end-to-end claim

1. Choose a seed/Genesis contract with canonical identity, authority, and exact prefix-effective activation behavior.
2. Define how kind-kind is typed before the first Register definition, then fix kind-cross identity separately from Unit identity.
3. Select and encode the initial-quantity branch, including the account/book, unit, exact amount, source authority, and projection at every prefix.
4. Specify fact/posting ordering and address allocation, including repeated equal occurrences.
5. Specify accepted/refused logical outcome positions, raw/canonical digest coverage, and hash/seal replay across Segment 0 and working-log Genesis.
6. Supply at least one trace with exact pre-state, guard and authority references, staged delta, post-state, receipt, and an independent replay result for every prefix.

Until those choices are resolved, a source-grounded partial contract is possible, but a conforming first-entry-to-first-TO trace is not established. This conclusion marks a missing composition contract, not a failure of any particular implementation.

## Limits

No runtime was executed and no tests were added or run. CSV structure is subject to parser validation and the repository lab check. This analysis does not prove the candidate plan is uniquely intended, select a physical journal, or change canonical design status.
