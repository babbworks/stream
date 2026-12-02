# Reader–Lens goal checkpoint

**Goal:** develop the implementation-neutral Reader–Lens model and use the
current lens register to guide Reader design, while keeping lens methods
unadopted and avoiding Reader/kernel code changes or activity recording.

## Current state

- Goal remains active in the Codex thread.
- The Reader–Lens operating model and all-family demand survey are committed
  on `docs/bundy-round14-reader-time` at `366b1db` and pushed to origin.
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

## Next slice

Develop a comparative Frick and Baldwin analysis around transitions, versions
and concurrent changes, while preserving separate family/method identities.
Examine the difference between replay-derived before/after state and explicit
base/version links, what evidence Reader must retain for historical lookup,
and the cost of comparing large object/version graphs. Add findings and
questions to the lab, run the lab check, commit and push to the existing
branch. Then proceed through the remaining families in the sequence in
`notes/reader-demand-survey.md` unless user steering changes the priority.

## Continuity and limits

No further approval is needed for local research, note edits, the lab check,
commits, or pushing this branch under the existing authorization. This
checkpoint supports resuming from the next slice; it does not guarantee the
host can run continuously while the user is away, or that a quota reset will
automatically start a new execution. Resume from this file if execution stops.
