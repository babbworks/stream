# Bundy result status and freshness (BQ-57)

**Status:** decision-neutral status analysis for saved views and refreshing
dashboards. It does not define a UI label set, result schema or cache policy.

## One “stale” flag cannot describe every problem

The dashboard walkthrough separates source prefix, evaluation instant,
report window and post-pair selection. The coverage analysis separates
visibility from replay and semantic support. These produce different status
questions:

| Dimension | What it answers | Example state |
|---|---|---|
| Freshness / target alignment | Does this result match the source cut and evaluation instant the consumer asked for? | A cached result at prefix P50/E20 is behind a request for P51/E30. A saved view explicitly pinned to P50/E20 still matches its own target. |
| Scope completeness | Were all positions in the declared, permitted query scope examined? | Full local file scanned; or only a visible subset / bounded prefix scanned. |
| Visibility | Which records and details may this caller use or retrieve now? | Exact within current visible scope, while log-wide totals are unknown; a previously allowed detail page may become unauthorized after revocation. |
| Semantic support | Does the named Reader/method interpretation support the calculation? | Round-14 replay accepts the full fixture, but occurrence time is not exposed, so duration and window calculations are unsupported. |
| Data disposition | What happened at each examined position or interval? | Accepted, refused, retired, eligible, paired, open at the actual replay cut, excluded, or selected. |

These dimensions can coexist. A just-refreshed query can be fresh for its
requested prefix and evaluation, complete for the permitted input scope, and
still unsupported for duration because the time coordinate does not match
Bundy's need. Calling that simply “fresh” or “complete” overstates what the
numbers mean.

## Saved view versus live dashboard

- A **saved, pinned view** names a fixed input cut, interpretation, controls,
  report window and evaluation instant. Appending a later log entry does not
  make the saved result wrong for its pin; it makes the result historical
  relative to the new head. Reproduction means replaying the same basis when
  still authorized and semantically supported.
- A **live dashboard** has a target that moves by a declared rule, such as
  latest available prefix and refresh-time evaluation. A delayed cache can be
  behind that target. Advancing evaluation alone affects open ages; a later
  accepted end changes pair state and source cut; changing window or actor
  changes selection. Those are different reasons to refresh.
- A **partial query** has not fully covered its declared scope. It should
  state the cut/range actually examined and why work stopped. A hidden record
  is not a work-budget truncation and should not be described as one.
- An **unsupported calculation** cannot become valid merely by refreshing
  faster or replaying the same incompatible time coordinate. It needs a
  supported interpretation or a separately named method basis.
- A **visibility change** can require permission re-check even when the
  underlying prefix and arithmetic are unchanged. Cached detailed rows must
  not remain accessible through an old cursor after access is narrowed.

## Existing saved-view example

`notes/saved-view-example.json` is explicitly a proposal, but its expected
four measures use the historical pre-round-14 time behavior. It pins source
position 15 and a fixed evaluation, yet its `prefix_sha256` is a placeholder
(`see project() basis.prefix_sha256`) rather than a reproducibility value.
Under current round-14 r3, those duration expectations are unsupported even
if replay coverage is complete. The example also has no caller visibility
basis. These are known limitations to revisit before treating it as an
accepted descriptor; this note does not edit the example or freeze its
fields.

## Review checklist, not a schema

For a live result, a consumer needs to distinguish:

1. **What target was requested?** Source cut, evaluation instant, window,
   controls and interpretation.
2. **What basis was actually used?** Actual cut/evaluation, visible scope,
   completed scan range, and whether the result is pinned or moving.
3. **What is supported?** Per-output status for interval counts, open ages,
   duration measures and detail retrieval—not one blanket status for the
   whole lens.
4. **Why might it differ from the prior display?** New prefix, new E, changed
   selection, scope revocation, partial work, stale cache or semantic
   incompatibility.

Exact terms and whether some combinations should block numeric display remain
product and owner decisions.
