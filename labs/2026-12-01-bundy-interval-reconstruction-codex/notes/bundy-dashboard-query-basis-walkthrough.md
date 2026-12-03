# Bundy dashboard: fixed and moving query bases (BQ-10/12/50)

**Status:** hypothetical hand calculation to separate source-prefix refresh,
evaluation refresh and control changes. It is not a new fixture, API, or
selected Bundy method.

## Scenario

Use candidate occurrence times, a fixed half-open report window `[0,30)`,
and two actors:

- At prefix `P50`, actor A has a live begin at `t=10` and no accepted cited
  end. Actor B has one completed interval `[15,25)`.
- At prefix `P51`, one new accepted entry cites A's begin and closes it at
  `t=35`.

The closed-only measures below use the lab's existing candidate arithmetic:
run time sums clipped interval durations; actor time unions within each
selected actor; wall coverage unions all selected support; peak counts
simultaneous selected intervals. The values illustrate dependency, not
method selection.

## What changes when one control moves

| Query | Source prefix / window / evaluation / filter | Closed / open rows | Run / actor / wall / peak | What changed |
|---|---|---:|---:|---|
| Q1 | P50 / `[0,30)` / E=20 / all actors | 1 / 1 (A age 10) | 10 / 10 / 10 / 1 | Baseline: B is closed; A remains open and is separate from completed totals. |
| Q2 | P50 / `[0,30)` / E=30 / all actors | 1 / 1 (A age 20) | 10 / 10 / 10 / 1 | Only E moved. Prefix, accepted/replay counts, pair state, closed measures and window stay fixed. Open age and result basis change. |
| Q3 | P51 / `[0,30)` / E=35 / all actors | 2 / 0 | 30 / 30 / 20 / 2 | New cited end changes prefix/digest and moves A from open to closed. Window clipping limits A to 20 seconds; B contributes 10. |
| Q4 | P51 / `[0,40)` / E=35 / all actors | 2 / 0 | 35 / 35 / 25 / 2 | Same source/pair state; wider window includes A's full 25 seconds. Source/replay/eligibility counts do not change. |
| Q5 | P51 / `[0,40)` / E=35 / actor A | 1 / 0 | 25 / 25 / 25 / 1 | Same replay and pairs; post-pair actor selection removes B. |

At Q3, A contributes `[10,30)` and B contributes `[15,25)`. Their run and
actor totals sum to 30; their global union is `[10,30)` (20 seconds), with
peak 2. At Q4, A expands to `[10,35)` while B remains `[15,25)`, so run and
actor time are 35, wall coverage 25 and peak 2.

## Fixed view versus live dashboard

A **pinned result** keeps its source prefix, window, evaluation instant,
selection controls and Reader/spec/method interpretation fixed. Q1 remains
the Q1 answer; it does not silently turn into Q2 or Q3. Re-querying at a
later evaluation creates Q2. Appending the close creates Q3 with a new
prefix. Moving the window creates Q4. Selecting actor A creates Q5. Each can
be useful on a dashboard, but they answer different questions and should not
share a result basis as though only presentation changed.

The dependency distinctions are:

- **New accepted close:** changes source cut, cite-pair disposition, open vs
  closed counts, selected interval detail and potentially all four measures.
- **Evaluation advances, prefix fixed:** changes open ages and any output
  defined relative to E; it does not create a close or change replay/pair
  counts.
- **Window changes, prefix and E fixed:** changes clipping, window-selected
  interval population and measures; it does not change source/replay counts
  or cite pairing.
- **Actor filter changes after pairing:** changes selected intervals and
  actor/wall/run/peak values; it should not make the unselected interval look
  unmatched or open.
- **Detail request changes:** can change returned row count/bytes without
  changing the aggregate, provided it uses the same pinned basis and
  visibility scope.

## Occurrence-time limitation

The example uses candidate occurrence coordinates to make the effects
readable. Under current round-14 Reader r3, the adapter's `Item.time` is the
authority anchor. Q1–Q5 therefore cannot be claimed as exact round-14
duration results until the Reader exposes supported per-entry occurrence
time. The structural change from one prefix to the next may still be
countable, but zero-duration outputs from the current coordinate do not
represent these candidate measures.

## Questions still open

- Is dashboard “live” evaluation frozen at refresh, tied to window end, or
  explicitly selected? BQ-10/12 track this.
- Which filters are selection controls after pairing, and which are
  eligibility controls before it? BQ-11 remains open.
- Does a dashboard refresh the pinned result or create a new basis at each
  prefix/E/control change? The interface must make that distinction clear;
  no update or cache behavior is adopted here.
