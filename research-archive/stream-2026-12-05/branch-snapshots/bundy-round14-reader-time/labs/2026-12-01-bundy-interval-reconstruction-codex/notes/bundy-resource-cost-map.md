# Bundy projection resource-cost map (BQ-20)

**Status:** code-path analysis plus interpretation of already recorded local
observations. No benchmark was run for this note, no production budget is
proposed, and no cache or algorithm was selected.

## Pipeline and likely growth

Let `N` be supplied source positions, `K` accepted selected closed
intervals, `O` selected open begins, `A` distinct actors, and `R` refusal or
exclusion detail rows. In the present experiment, `N` includes every
accepted item in `Reader.items`; `K` is much smaller than `N` in these
fixtures.

| Stage | Current operation | Likely time growth | Retained/temporary data |
|---|---|---|---|
| Read file | `LogFile.lines()` reads and splits the whole UTF-8 file. | O(bytes) | Text plus a list of line strings. |
| Replay | `Reader.open(lines)` replays all supplied lines and records outcomes/state. | At least O(N), plus kernel validation/link work. | Reader state and accepted items; the call also returns per-line results. |
| Time guard and selection | Scans `items` to make a `timed` list, checks every item for activity begins, then scans again for ends. | O(N) | Temporary timed values; `starts` and `ends` maps, up to O(K+O). |
| Pair and disposition | Iterates starts, checks cites target, actors/subjects, interval time/window, and fills output lists. | O(K+O) after maps, excluding output construction. | `closed`, `opens`, `excluded`, plus refusal rows; O(K+O+R). |
| Actor union | Groups each closed interval by actor and sorts each actor's endpoint ranges. | O(K log K) worst case; total sorts can be lower when K is spread across many actors. | Group lists total O(K). |
| Wall union | Sorts all closed ranges and merges them. | O(K log K). | Sorted copy O(K). |
| Peak concurrency | Builds two change points per closed interval and sorts them. | O(K log K). | 2K points plus sort workspace. |
| Return/serialize | Returns all closed interval rows, open rows, excluded rows and refusals; CLI JSON encodes the object. | O(K+O+R) output work. | Full result retained until consumed; response bytes grow with detail rows. |

Overall, the current full-detail path is approximately O(N + K log K) time
and O(N + K + O + R) additional state, with multiple overlapping lists/maps
and a potentially materialized response. This is a code-path estimate, not a
measured asymptotic fit. Reader internals may add state and costs not captured
by the adapter-level count.

The prefix path is also not bounded streaming: it builds `selected` lines,
replays them, and builds a joined string to hash the prefix. A compact result
could reduce response and retained-detail costs, but would still need to
examine the declared source population for exact replay and coverage unless
it can rely on a compatible index/projection. Paged output bounds the client
page size; it does not by itself bound replay, server aggregation, total
transfer for a full export, or cache memory.

## Existing local evidence (context, not a guarantee)

The recorded `baseline.py` observation
(`evidence/20261202T071103931450Z.stdout`, Python 3.12.3) reports:

| Fixture | Input bytes | Positions | Closed / open | Median of three warm runs | Python `tracemalloc` peak |
|---|---:|---:|---:|---:|---:|
| Answer key | 1,752 | 15 | 3 / 1 | 0.0023 s | 77,126 B |
| Handoffs | 221,300 | 2,327 | 600 / 0 | 0.2086 s | 10,554,620 B |
| Mixed | 851,157 | 9,108 | 1,107 / 93 | 0.8633 s | 41,408,719 B |

These values include the full Reader plus adapter work, come from three warm
same-process runs, and do not provide RSS, cold-I/O, concurrent-reader,
serialization/network, or per-stage attribution. `tracemalloc` measures
Python allocations, not total process memory. The earlier Python 3.11 run is
recorded separately; timings should not be blended across runtime versions.

The existing repeated-query observation
(`evidence/20261202T060943374103Z.stdout`) uses five handoff prefixes. It
reports one warm same-process run: incremental feed 0.3735 s and 10,034,269 B
traced peak; replaying the file separately for each prefix 0.8322 s and
11,546,992 B. Each sampled prefix's result fields and digest matched. This is
one restricted adapter workload, not proof of asymptotic improvement: the
incremental version still retains Reader state and recomputes unions and
concurrency for each snapshot. No concurrent use, cold I/O or production
query pattern was measured.

## What the observations do and do not say

- The 9,108-position experiment already has tens of megabytes of traced
  Python allocation for an under-1-MB input file on this local setup. That is
  a reason to keep memory accounting explicit; it is not a multiplier to
  extrapolate to hundreds of machines.
- The current pipeline retains source/replay state and then multiple
  interval-derived collections. Result rows are only one part of memory use.
- Aggregate-only output, streaming pages, shared replay state and incremental
  indexes each target different terms. None makes scan cost disappear by
  itself, and shared state introduces visibility, freshness and invalidation
  constraints.
- A trustworthy scale study still needs stage timings, process RSS, I/O,
  cold/warm runs, concurrent readers, varied actor/open-set distributions,
  and correctness comparison at pinned prefixes. The current synthetic
  workloads do not establish constrained-device or factory-floor capacity.

## Follow-up question

**BQ-20 remains open:** before a 100k or multi-machine run, choose workload
profiles and an independent correctness oracle, then separate replay, lens
projection, output transfer and retained-cache measurements. This note does
not authorize a new benchmark or recommend a specific resource policy.
