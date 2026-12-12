# A-053 — IS claims, direction and phase

## Question

What is established for IS direction × phase, and can STREAM v1 Register amendments or seed-language fact retirement fill the open cells?

## Evidence

- Plan 12 §4 gives IS `(subject, kind, measure)`: `into` asserts; `out` supersedes/withdraws a named prior assertion. Claims are appended immutably; the Register resolves active claims under kind conflict rules; every supersession names its target. §4.1 says phase is temporal shape, `sample` is an observation at a point in an ongoing series, and requires a legality matrix for every relation × direction × modality × phase.
- Plan 12's proposed resolution states distinguish `Active`, `Superseded`, `Withdrawn`, `Conflicted`, and `Unknown`; it rejects arrival-order winner selection for single-valued kinds and requires replay invariance under concurrent, late, duplicate, withdrawn and superseding claims.
- Note 19 §§4–5 says IS+ asserts and IS− withdraws or supersedes a named assertion according to kind policy. Plus/minus are not generally inverses; an AMEND may replace a claim rather than assert its negation. Note 19 §7 also says actual records can concern future events, so effective time and modality must remain separate.
- Note 15 §8.4 proposes attributed `says` occurrences with distinct occurrence IDs, no automatic promotion to a trusted predicate, and later kind-specific evidence/adoption rules. Note 15 also permits retiring a named live base occurrence, but says domain-specific supersession may be preferable for some relations. It does not specify IS direction/phase mappings.
- STREAM v1 `relativity-of-data.md` §“Later entries revise earlier ones” describes AMEND as a later entry naming an earlier entry by address and reason. The 24 November Rust build replaces the target's postings when AMEND carries legs and reverses them without legs; only the latest version can be amended. That is a Books posting correction rule. It demonstrates append-only history with a revised fold, but does not define typed IS claims, evidence, kind conflict resolution, or IS phase.
- The current matrix has four provisional `IS/into/instant` cells (actual/possible) and twelve `unsupported-open` IS cells for begin/end/sample. The prototype implements only IS/into/instant and expressly leaves `IS.out` unimplemented.

## Decision

Keep the cross-product open except for the already-scoped `into/instant` candidate. Do not equate generic fact retirement, v1 posting AMEND, IS withdrawal, and IS supersession. Treat withdrawal and supersession as distinct candidate effects with named targets; their legality, effect on the active Register, temporal scope, evidence, and behavior under conflict require kind policy. Treat `sample` as temporal observation shape only; it does not define a claim's evidential quality or automatically mean IS. Begin/end require an explicit validity-interval/lifecycle contract before mapping to claim onset or cessation.

## Considerations retained

1. A withdrawal could remove a claim from a current active projection while preserving it historically; supersession could close one claim's applicability in favor of another. The reviewed source names both but does not fully define whether these are separate constructors or policy-selected interpretations of `out`.
2. A claim can describe a future-effective fact while being recorded now. This is distinct from a possible/planning claim.
3. A sample could be a point observation of a continuously varying measure, but sample identity, series key, time basis, and aggregation/interpolation rules are unspecified.
4. Late and concurrent claims require deterministic resolution independent of arrival-order shortcuts; conflict behavior cannot be filled by a last-write-wins assumption.
5. Reusing v1 AMEND would risk importing posting-specific reversal/replacement rules into claim semantics without source support.

## Limits / next obligation

This is a source audit and matrix crosswalk, not a selected policy or executable conformance suite. The eight rows in `experiments/context_probe/is_phase_crossproduct.csv` are review prompts, not norms. A complete Stage A IS contract still needs per-cell role signatures, guards, effects, refusals, evidence handling, effective-time behavior, actual/possible projection rules, and distinguishing replay vectors.
