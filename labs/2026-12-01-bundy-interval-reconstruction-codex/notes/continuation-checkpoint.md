# Reader–Lens goal checkpoint

**Goal:** develop the implementation-neutral Reader–Lens model and use the
current lens register to guide Reader design, while keeping lens methods
unadopted and avoiding Reader/kernel code changes or activity recording.

## Current state

- Goal remains active in the Codex thread.
- The Reader–Lens operating model, all-family demand survey, and follow-on
  lens-family analyses are being committed and pushed on
  `docs/bundy-round14-reader-time` as each slice completes.
- The lab check passes with zero failures. It reports 21 existing warnings
  because earlier evidence runs tested earlier states; retain those runs.
- Existing round-14 Bundy compatibility evidence still shows the occurrence
  time interface gap. Bundy's detailed pairing, time, correction, interval,
  attribution, filtering and incremental rules remain open.
- The user asked to continue a semithorough lens-by-lens review to inform
  Reader design; this extends the work beyond the initial survey.
- The Board/Sessions comparison is now documented in
  `notes/reader-demand-board-sessions.md`, with BQ-28 and BQ-29 tracking the
  remaining rules. It distinguishes open-at-prefix state from liveness, and
  gap-inferred grouping from STREAM's recorder Session context and Bundy's
  explicit intervals.
- The Frick/Baldwin comparison is documented in
  `notes/reader-demand-frick-baldwin.md`, with BQ-30 and BQ-31. It separates
  transition history from snapshot delta/concurrency claims and flags which
  historical constructs are not established by v0.1b.
- The Pacioli/Felt/Dey/Cooper/Grant time-series comparison is documented in
  `notes/reader-demand-time-series.md`, with BQ-32 through BQ-34. It separates
  balance, density/rate, signal feature, timezone mapping and finite-difference
  demands and cache dependencies.
- The Burroughs/Hollerith comparison is documented in
  `notes/reader-demand-burroughs-hollerith.md`, with BQ-35 and BQ-36. It
  separates event listing from matrix grouping and covers identity, order,
  pagination, sparse storage and drill-down provenance.
- The Erlang/Gantt/Shewhart/Regeneration pass is documented in
  `notes/reader-demand-queue-plan-process-regeneration.md`, with BQ-37 through
  BQ-40. It identifies cross-source join and baseline needs and keeps
  Regeneration unqualified. The cited upstream synthesis was inspected through
  GitHub on 2026-12-02; its formulas are treated as illustrative claims, not
  validated measurement rules.
- Adjacent candidates are classified in
  `notes/reader-demand-adjacent-candidates.md`, tracked by BQ-41 and BQ-42.
  It separates potential user-facing calculations (e.g. coverage analysis or
  valuation) from the provenance/coverage/authority basis that every result
  should expose, and from primitives like entropy and ordering.
- A research-only manifest sketch is in
  `notes/lens-demand-manifest-sketch.md`, with BQ-43/BQ-44. It separates
  semantic requirements from service preferences and presentation, and
  demonstrates filter stages for Bundy, Sessions and an external-baseline case.
- BQ-45 now tracks access scope separately from user filters: shared caches
  must respect authorization/policy basis, and hidden evidence must not be
  mistaken for absent evidence.
- `notes/lens-demand-manifest-evaluation.md` compares the draft fields across
  Bundy, Board, Sessions and Shewhart, with BQ-46/BQ-47 for the remaining
  common-envelope and invalidation questions. It recommends a compact shared
  basis and lens-owned demand details, without freezing a schema.
- `notes/occurrence-time-trace.md` now works through the round-14 answer-key
  fixture and multi-day anchors, and lists the still-unknown reset, refusal,
  batch and overflow rules. BQ-04 and BQ-27 point to those findings; this is
  hand analysis, not a reader test or a selected spec rule.
- `notes/bundy-rule-coverage-matrix.md` audits the existing candidate code and
  25 tests by design topic, tracked under BQ-48. It separates fixture-pinned
  behavior from provisional implementation choices and uncovered cases.
- `notes/bundy-boundary-evidence-pairing.md` details the first priority layer:
  Reader acceptance, Bundy eligibility and user selection are separate; cites
  pairing is tested, but the authoritative/observed population and promotion
  rule remain open. BQ-01 through BQ-03 were refreshed with this evidence.
- `notes/bundy-window-open-time-semantics.md` separates replay cutoff,
  half-open report window and evaluation instant. BQ-50 now tracks endpoint
  contact, zero-duration source intervals, open age beyond the window, and the
  time-coordinate guard. A hand case shows closed-only values 12 run-s, 12
  actor-s (or 6 for one actor), 10 wall-s, peak 2; counting one open span
  through E instead yields 20, 16 (or 10), 10 and 3. Endpoint equality cases
  are hand-checked in a separate table; no rule was selected.
- `notes/bundy-actor-attribution.md` analyzes BQ-51. Reader's derived actor
  differs from recorder; the adapter attributes a pair to its begin actor and
  filters after pairing. The handoff workload has overlapping spans on
  distinct actor-specific subjects, not validated delegation or a cross-actor
  close. Its first case is hand-calculated for all actors and human+agent.
  The existing one-actor overlap fixture further distinguishes 150 run-s,
  120 actor/wall-s, peak 2 simultaneous intervals versus one distinct actor.
- `notes/bundy-cross-actor-citation-audit.md` analyzes v0.1b §5.2/§5.5 and
  the round-14 Python end path. Same `c` does not imply same actor; two
  authorized non-owner actors can share O=1 and close a cited begin. The end
  path appears not to require equal subject slots, despite Bundy's additional
  mismatch exclusion. No vector/test was found; BQ-05, BQ-51 and new BQ-52
  track the distinction and the need to settle Reader validity versus lens
  eligibility.
- `notes/bundy-boundary-slot-matrix.md` extends the audit to `s/o/k/m`,
  recorder versus derived actor, source/evidence, end metadata and time. It
  finds the current adapter checks actor and subject after exact citation but
  does not compare end property/value/source; the property selector itself is
  applied to begins. BQ-53 now asks for a field-by-field boundary identity and
  filter-stage declaration. This is static source analysis, not a new test.
- `notes/bundy-boundary-predicate-sketch.md` consolidates the staged model:
  source access, Reader replay, Bundy eligibility, exact cite pairing,
  boundary consistency, post-pair selection, measures and presentation. It
  distinguishes accepted-but-ineligible, not-selected, open, refused, retired
  and inaccessible states and proposes a compact result-basis inventory.
  BQ-54 tracks whether the predicates and provenance are complete; no API or
  method is adopted. A working addendum to `notes/lens-design-template.md`
  makes these cross-cutting source-to-result questions explicit for review
  across future lens families.
- `notes/bundy-boundary-predicate-walkthrough.md` applies the stages to the
  existing 15-position hand answer key. It accounts for 3 closed and 1 open
  activity starts, plus 7 accepted records outside the `is/activity` selector.
  The current result omits those ineligible records and lacks per-boundary
  actor/recorder, slot, source and original-time detail; the saved-view example
  also lacks the concrete prefix digest. BQ-54 was sharpened and BQ-55 tracks
  full-position accounting versus a compact queryable provenance service.
- `notes/bundy-disposition-delivery-tradeoff.md` compares full ledger,
  compact result, paged stream and compact-plus-queryable provenance. It maps
  response/retained memory, scan cost, access scope, auditability and
  reproducibility across Bundy, Burroughs, Hollerith, Board, Sessions and
  summary lenses. The candidate is summary + exact basis/coverage/counts and
  contributing refs inline, with paged detail on demand; no API/cache contract
  was adopted.
- `notes/bundy-coverage-denominators.md` turns the hand-case into an
  illustrative coverage vector: 15 positions incl. GENESIS, 14 ordinary
  entries, 7 `is/activity` boundary records, 4 begins, 3 closes + 1 open.
  It separates source/visibility, Reader replay, method eligibility,
  pairing, post-pair selection, measure population and semantic validity.
  Exact replay coverage does not repair an unsupported occurrence-time basis.
  Scope clarification from the user: this 15-position hand fixture is only the
  arithmetic example. The larger synthetic fixtures remain included and are
  exercised by the Bundy suite: mixed 9,108 positions (1,107 closed/93 open)
  and handoffs 2,327 positions (600 closed). Current large-fixture assertions
  check counts/invariants rather than independent duration oracles.
- User asked why times such as 60, 90 and 120 are so rounded. The answer is
  recorded in `notes/synthetic-timing-assumption-audit.md`: hand-answer
  durations and windows are selected for easy arithmetic; the handoff
  generator uses fixed role durations; the larger generator uses authored
  duration classes plus jitter, explicitly not fitted to measured traces.
  BQ-56 now tracks timing representativeness/provenance. Existing data was
  not altered.
- `notes/synthetic-fixture-measured-shapes.md` measures the two existing
  large fixtures using the historical pre-round-14 reader: mixed duration
  median 903 s (range 10–7,230; 1,107 closed / 93 open), handoff median 45 s
  (range 10–60; 600 closed). The resulting mixed totals match the experiment
  README; handoffs yield 24,000 run-s, 23,882 actor-s, 14,595 wall-s, peak 5.
  These are fixture descriptions, not independent or empirical validation.
  Running the current round-14 reader instead yields zero durations because
  its authority `Item.time` does not expose occurrence time. BQ-56 now
  captures this constraint explicitly.
- `notes/bundy-coverage-contract-status.md` carries the coverage ladder into
  the Reader contract. Structural source/replay/eligibility/pairing counts
  can be exact for a complete supplied fixture and pinned interpretation;
  per-entry time-window selection and duration measures are unsupported on
  round-14 r3, and caller-global counts remain unknown without a visibility
  basis. Its visibility-limited thought experiment distinguishes a visible
  begin with hidden close from confirmed open-at-prefix; compact summaries
  and detail pages must bind to a permitted scope. BQ-45/BQ-55 capture the
  split; no result API or cache policy chosen.
- `notes/bundy-resource-cost-map.md` statically maps current pipeline cost:
  approximately O(N + K log K) time and O(N + K + O + R) retained/temporary
  data, with full-file read/replay and full-detail output. It interprets the
  existing 15 / 2,327 / 9,108 baseline runs and five-prefix handoff
  observation; no new benchmark was run. The local 9,108-position run shows
  about 41.4 MB Python `tracemalloc` peak for an 851 KB input, explicitly not
  RSS or a scale forecast. BQ-20 remains open for profiles, independent
  oracles and stage-specific constrained-machine evidence.
- `notes/bundy-incremental-dependency-map.md` distinguishes append-only pair
  updates from wider dependencies of actor/wall unions, peak concurrency,
  open ages, filters and coverage. Moving windows, evaluation time, changed
  Reader/method interpretation, corrections and access changes are separate
  invalidation causes. No incremental structure or cache policy is selected.
- `notes/bundy-dashboard-query-basis-walkthrough.md` hand-calculates a fixed
  prefix with an open actor span, then changes evaluation, appends its cited
  end, widens the window and narrows actor selection. E changes age; a new
  prefix changes pair state; window/filter change measure selection. Current
  round-14 r3 still cannot support the illustrated durations. BQ-10/11/12/50
  link the result-basis distinctions; no method/API/cache choice is made.
- `notes/bundy-result-status-and-freshness.md` separates target freshness,
  scope completeness, visibility, semantic support and per-record disposition.
  It audits the saved-view example: the prefix digest is still a placeholder,
  expected durations use a historical time basis, and caller visibility is
  not represented. A fresh result may remain unsupported. BQ-57 tracks the
  open status vocabulary and numeric-display implications.
- `notes/bundy-reader-status-responsibility.md` maps current Reader evidence
  (`n`, accepted items, item state, targets and refusals) to Reader-owned
  replay claims and Bundy-owned eligibility, pairing, selection and measures.
  Visibility and consumer target freshness are not exposed by current Reader
  output; occurrence time is unsupported under round 14. BQ-57 captures this
  division without choosing an API boundary.
- `notes/bundy-saved-view-audit.md` replays saved-view prefix 15 against its
  historical Reader commit: expected 130/130/90/3, open age 40 s, and a
  prefix digest equal to the full-file digest. Current round-14 r3 preserves
  counts but gives zero duration totals/peak and open age 120 s. The
  descriptor lacks an immutable spec digest/visibility basis and mixes
  `candidate 0.1` with `unversioned`; its JSON was not changed. BQ-12/57 now
  track these gaps.
- `notes/bundy-lab-synthesis-checklist.md` groups descriptive facts,
  method/owner decisions, Reader/system dependencies and possible later
  implementation/verification work. It recommends occurrence time first,
  then method decisions, independent oracle, implementation and resource
  study. This is not a method adoption, public-draft change or external task
  queue.
- `notes/bundy-owner-review-worksheet.md` turns BQ-01/02/03/05/06/07/11/12,
  BQ-45/50–53/54–57 into an owner-facing set of unselected alternatives,
  evidence, consequences and dependencies. The Reader occurrence-time gap is
  explicitly a prerequisite, not a Bundy formula choice. No method, public
  draft or implementation task was selected.

## Next slice

Next, review the owner worksheet and select which method questions to decide
first. Until those choices are made, keep the worked method and public-draft
promotion pending; occurrence-time support remains a separate Reader
prerequisite.

## Continuity and limits

No further approval is needed for local research, note edits, the lab check or
commits. The branch has been pushed through the latest completed slice. The
restricted sandbox may still require a network escalation for a future push;
batch local commits and push at review boundaries to avoid interrupting each
slice. This checkpoint supports resuming from the next slice; it does not
guarantee the host can run continuously while the user is away, or that a
quota reset will automatically start a new execution. Resume from this file
if execution stops.
