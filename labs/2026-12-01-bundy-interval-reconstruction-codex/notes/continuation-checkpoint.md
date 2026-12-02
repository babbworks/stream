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

## Next slice

Review the full family map and detailed notes together for omissions or
overclaims, then fill/classify the manifest for Board and Shewhart alongside
the partial Bundy/Sessions examples. Resolve which fields are genuinely
cross-cutting and which are lens-specific; do not turn the sketch into a
schema. Maintain the active question register, lab-check, commit and push each
bounded slice. Leave the detailed Bundy method work queued in BQ-27 until the
occurrence-time trace and distinguishing fixtures are next on priority.

## Continuity and limits

No further approval is needed for local research, note edits, the lab check,
commits, or pushing this branch under the existing authorization. This
checkpoint supports resuming from the next slice; it does not guarantee the
host can run continuously while the user is away, or that a quota reset will
automatically start a new execution. Resume from this file if execution stops.
