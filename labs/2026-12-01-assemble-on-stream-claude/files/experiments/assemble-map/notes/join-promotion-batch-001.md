# Join and promotion when a batch stops partway

**Question:** What does the Stream composition need to preserve when an
approved Store promotion plan contains several Joins and one effect commits
before the batch stops?

**Source basis:** MAKE `f670eb4`, especially `assembly/promote.py`'s
`build_plan`, `apply_plan`, `record`, and transaction loop. This is a
source-grounded synthetic target-contract probe; no Store, Join service,
Stream, or live data ran.

## Source boundary

MAKE builds a plan over a snapshot of the Store. The plan hash includes the
starting Store state and ordered Join proposals. Apply rebuilds and compares
that hash, requires a verified review and a rehearsal/live authority, then
locks the Store. It applies each Join inside its own `BEGIN IMMEDIATE` /
`COMMIT` transaction, checking that the actual Store state still equals that
Join's planned `base_state`. After each per-Join database commit, it exports
and commits the CSV/Git projection before continuing to the next Join.

Consequences:

- A Store change after review makes the plan stale and must refuse before
  effect. A further state check inside each Join transaction guards the
  preview/apply window.
- A multi-Join plan is ordered, but not all-or-nothing. A crash can leave a
  committed prefix and an uncommitted suffix.
- The `_promotions` row is created inside the database transaction and its
  integer `promotion_id` comes from SQLite `lastrowid`. A permission granted
  before apply cannot bind that generated ID. A Stream permission can instead
  bind the reviewed plan, Join, proposal hash, and expected per-Join baseline;
  the generated promotion ID is evidence of the result.
- Re-submitting the full batch after its first Join committed is refused as
  “already promoted.” Continuing the suffix requires a new plan against the
  new Store state. The owner-approved scope must define whether a prior grant
  can authorize that exact remainder or a fresh grant is required.

## Candidate composition exercised

For each committed Join, the candidate sequence is c72 JOIN then c3
SUPERSEDE. c12 GRANT binds the authorized Join/proposal/baseline/plan. All
three preserve their full candidate nature:

- c12 GRANT: `frame · sign · fact · other · may · into`
- c72 JOIN: `world · sign · fact · other · in · into`
- c3 SUPERSEDE: `frame · sign · fact · self · is · out of`

Phase remains a separate proposed field. The two-Join fixture checks a stale
baseline refusal with no c72/c3, commits Join A and crashes before its report,
repairs A from Store history without duplication, refuses replay of the full
batch, refuses the old batch-scoped grant for a changed B-only plan, then
resumes B with a new exact remainder plan and a per-Join c12. It also repairs
a log prefix containing c72 but missing c3.

The c12 granularity comparison is a Genero design option, not current MAKE
behavior or an owner decision. A plan-wide permission can be simpler but may
require renewed authority after partial completion. Per-Join permissions can
support a safe remainder if they bind the exact expected predecessor state;
they create more authorization records and require explicit sequencing.

## Export synchronization is a separate concern

The Store transaction commits before CSV/Git export. A later `store sync`
changes export status without changing Store membership. c72/c3 should report
the immutable membership/standing effect; they should not be rewritten or
duplicated when exports finish. The exact position or service projection for
export-sync status remains open.

The earlier single-Join lifecycle fixture included `export_state=pending` in
its c72 evidence. That value is valid only as commit-time context; current
Store metadata later changes it to `done`, and the source row does not retain
an immutable “at commit” field. The batch probe therefore omits mutable export
status from c72 and keeps export synchronization separate.

The single-Join fixture is aligned on the generated-ID boundary: the Store-
generated promotion ID appears only in post-commit c72/c3 evidence. Its earlier
stage-receipt scope was a stricter Genero candidate, not a MAKE requirement.
Later source review established that `store promote` consumes the accepted
Join proposal and Store plan directly; c12 should bind that exact plan,
baseline, and ordered proposal set. See
`promotion-stage-independence-001.md` and `stage-promotion-composition-001.md`.
Corrected lifecycle rerun: `20261204T033453051048Z`.

Evidence: initial pass `20261204T032906381219Z`; separate stale-plan and
in-transaction baseline checks rerun `20261204T033442211940Z`. The prior failed fixture attempts are
retained: `20261204T032821871756Z` (grant entries were included in a count of
effect rows) and `20261204T032848098429Z` (same filter mistake in the partial
prefix assertion). `20261204T033027213340Z` failed after making the earlier
single-Join fixture explicit about commit-time export state; its partial-row
fixture still used the old field name. Corrected rerun:
`20261204T033048416580Z`.
