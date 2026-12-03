# Measured shapes in the existing synthetic fixtures

**Status:** descriptive replay of authored fictional data, not a real-world
timing study, method decision, new test, or benchmark.

## Why measure these fixtures

The 15-position answer-key example is intentionally small and round. It
exists for hand checking; it is not the only data available. The Bundy lab
also carries a 9,108-position mixed workload and a 2,327-position handoff
workload. This note summarizes what the existing larger files actually
produce under the historical pre-round-14 reader used by the experiment.

## Results

Replay used the bundled Bundy projection unchanged, with the historical
reader from STREAM commit `f748097` (the pre-round-14 time behavior), a full
window covering each fixture, and an evaluation instant after its final
record. The mixed file digest is `af17098c…a6f6`; the handoff digest is
`76a31832…1bc6`.

| Fixture | Closed | Open | Distinct actors with closed spans | Run seconds | Actor seconds | Wall seconds | Peak simultaneous closed spans |
|---|---:|---:|---:|---:|---:|---:|---:|
| Mixed workshop | 1,107 | 93 | 26 | 2,011,805 | 1,762,860 | 287,858 | 18 |
| Handoffs | 600 | 0 | 4 | 24,000 | 23,882 | 14,595 | 5 |

Closed-span duration shapes:

| Fixture | Min | Median | Max | 1–30 s | 31–120 s | 121–900 s | 901–3,600 s | Over 3,600 s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Mixed workshop (1,107) | 10 | 903 | 7,230 | 94 | 300 | 145 | 293 | 275 |
| Handoffs (600) | 10 | 45 | 60 | 300 | 300 | 0 | 0 | 0 |

The handoff result is still strongly patterned: half of its intervals are
10 seconds and half 60 seconds, as specified by its role template. Its
non-round aggregate totals come from overlap and staggered case starts, not
from empirical duration inputs. The mixed fixture has substantial duration
range and overlap, but the generator selected from fixed duration classes
with small jitter. Those shapes characterize this seed and scenario only.

## Reader-time caveat

Replaying the same fixtures against the current round-14 Reader makes all
reported interval durations zero because its `Item.time` is the authority
anchor and does not expose occurrence time advanced by entry deltas. The
large totals above therefore document historical experiment behavior, not
round-14-compatible Bundy results. See `round14-reader-compatibility.md` and
`synthetic-timing-assumption-audit.md`. The time-model mismatch is a contract
gap; this replay does not select how it should be resolved.

## Interpretation

- The 15-position case is appropriate for paper arithmetic and edge
  reasoning; 1,107 closed intervals are available for broader descriptive
  shape checks.
- The larger files support workload-specific checks of sorting, actor union,
  global union, concurrency, long durations and many open spans.
- Their duration classes, rates, actor mix, open rate and correlation are
  generated assumptions. Even exact counts from a deterministic seed are not
  evidence of typical operations.
- Current large-fixture assertions check counts and basic inequalities, not
  every duration against an independent oracle. This note reports a replay
  output and must not be treated as independent validation.
- Coverage, replay validity and time-coordinate support remain separate: the
  current Reader can replay the records while the duration basis remains
  unsupported by this adapter.

## Question

**BQ-56:** Keep the small answer key for hand calculations and qualify the
large fixtures by their authored profiles. Before calling them resource or
realism evidence, decide which named profiles, independent expected values,
and clock-lag/open-span stresses are needed. No data was modified here.
