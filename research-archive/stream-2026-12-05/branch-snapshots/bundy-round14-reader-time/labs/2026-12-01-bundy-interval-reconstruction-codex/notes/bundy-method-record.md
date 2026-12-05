# Bundy method record (first filled instance, BQ-22)

A proposal, not an adopted method. This fills the lens design template
(`notes/lens-design-template.md`) with the Bundy experiment as it stands
after round 2, so the template's §9 (verification and decisions) has one
worked instance to point at.

This record is a historical round-2 snapshot. Its reader citation, test
count, and compatibility status are superseded by
[`round14-reader-compatibility.md`](round14-reader-compatibility.md); the
current experiment remains unversioned and is not adopted.

## 1. Purpose and scope

Reconstruct and report selected work intervals, open recorded work,
overlap, and duration measures from a STREAM log. It does not infer
productivity, effort, quality, liveness, or health from time alone.
Representative uses: the hand-worked case (15 entries, 3 closed runs, 1
open run), the mixed synthetic workload (9,108 entries), the handoff
workload (2,327 entries).

## 2. Compatibility and evidence

- Spec: v0.1b draft at base `2e8acae` (the lab's base; the branch predates
  the Decisions log on main).
- Reader: `reader/python` at the same base; the reader passes the 24
  v0.1b conformance vectors (reference-reader lab). No reader version tag
  exists yet — the method cites the reader by commit.
- Input profile: one journal, one prefix, `is` entries with body property
  `activity`, integer-second times, accepted entries only.
- Not supported (the adapter refuses or excludes): atomic batches,
  refusal framing anywhere in the log, non-integer times, prefixes with
  no anchor, reported (F=1) boundaries are currently included without
  distinction — see open decisions below.

## 3. Time and identity

- Time coordinate: absolute seconds from the log's anchors; GENESIS
  `time-unit` is the resolution (the experiment supports `1s` only).
- Clocks: one comparable clock per log; incomparable clocks produce no
  exact duration.
- Identity: pairing is by the reader-resolved `cites` target (an end
  cites its begin by position). Actor is the kernel-derived actor (`for`,
  else `rec`), authority-backed by the 706 grant check. Subject is the
  `is` bearer (`s`).

## 4. Selection and controls

- Eligibility (before reconstruction): the selector (`is`/activity), the
  prefix, the time basis.
- Selection (after pairing): actor filter, subject, window (half-open,
  clipped after pairing), status.
- Presentation (no effect on the result): grouping, order.
- Bundy-specific candidates, proposed not implemented: status filter,
  minimum overlap.

## 5. Method

Pair eligible begins and ends by cites target. Clip completed intervals
to the window. Report run time (sum of clipped lengths), actor time
(per-actor union), wall coverage (global union), peak concurrency
(half-open sweep, end before begin at one instant). Open spans are
reported with begin address and age at the evaluation instant, separate
from completed totals. Anomalies and ineligible begins are excluded with
a reason; zero-length intervals are closed with length 0 (round 2).
Every begin that passes the actor filter lands in exactly one of
`intervals`, `open_spans`, `excluded`. Output carries its basis (log
sha, prefix sha, last position, method, time unit, evaluation) and a
summary of closed/open/excluded counts.

## 6. Saved and live views

See `notes/saved-view-example.json`: method id, spec and reader,
input (log sha, prefix digest), window, evaluation policy (fixed or
moving), filters. A moving "now" re-queries; it never reuses a stale
open-age result. A saved view is not a publication.

## 7. Interpretation

Observed vs derived vs estimated vs incomplete vs unsupported are
separate: the result is exact over the replayed prefix and says nothing
about unrecorded work. Open work is not liveness. Event rate is not
effort. A `records` link promoting observed into authoritative state is
not yet honored by the experiment.

## 8. Resources and scale

Full replay loads the whole log. Refreshed baseline (round 2, warm,
tracemalloc peak): 15 positions 0.0023 s / 77 KB; 2,327 positions 0.21 s
/ 10.6 MB; 9,108 positions 0.86 s / 41 MB. The incremental adapter
matches full replay at sampled prefixes but retains full reader state —
not bounded memory. No budgets, RSS, cold I/O, or concurrency numbers
exist yet.

## 9. Verification and decisions

- Fixtures: hand answer key (130/130/90/3, open age 40), mixed counts
  (1,107 closed, 93 open), handoff counts (600 closed, 0 open).
- Tests: 21 in `experiments/bundy-projection` (7 added round 2), all
  passing; lab check 0 failures.
- Open decisions: the selector set (BQ-01); the basis part — auth by
  default, obs under its own identity (BQ-03); the zero-length rule
  (BQ-06); the saved-view descriptor fields (BQ-12); the
  method-versioning path — a `spec/lenses/bundy/` record vs lab notes
  (BQ-22). The owner decides each; this record proposes.
