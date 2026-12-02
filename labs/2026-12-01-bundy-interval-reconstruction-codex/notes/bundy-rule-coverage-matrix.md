# Bundy rule coverage: exercised behavior versus open method questions

**Status:** audit of existing experimental adapter and lab evidence. “Exercised”
means a fixture currently pins behavior. It does not mean the behavior is
approved as a Bundy method. “Observed in code” is weaker than an independent
answer key and remains provisional.

## Current evidence map

| Topic | Evidence in this lab | Current experimental behavior | Still open before a method is reproducible |
| --- | --- | --- | --- |
| Reader time | Round-14 compatibility run: reader vectors and unit tests pass, but 15/25 Bundy assertions fail; [occurrence trace](occurrence-time-trace.md) decodes one fixture | Adapter reads `Item.time`; under r3 it is authority-anchor time, so duration/open-age values collapse | Exact occurrence-time state at anchors, ordinary entries, refusal positions, failed batches, overflows, and cross-log comparability; possible anchor reset below prior derived occurrence |
| Pairing | Duplicate-begin test; starts and ends are decoded from the Reader's resolved citation target | End maps to the exact cited begin position; duplicate begins remain separate | Is cites-only the v0.1b method? Any fallback for older/unlinked logs? Which profiles/relations qualify? What if an end is unresolved or cites a non-begin? |
| Boundary population | Hand fixtures cover activity starts/ends; register and BQ-01 record the current selector | Only relation `is` with object `activity` is selected | Whether reported/observed, authoritative, `in`, `to`, `may`, machine, resource or other activities qualify; empty/non-activity selector behavior |
| Actor identity | `for` versus recorder test; mismatched actor/subject pair excluded | Actor is Reader-resolved `for` (default recorder where absent); interval identity uses actor and subject consistency after cites pairing | Can actor change within one run? Is actor attribution a boundary property, a run property, or a report grouping? What if a cited end has changed delegation/identity context? |
| Retire/correction | Retired-begin test; late-end full result versus prior prefix | A retired begin is excluded; an appended accepted end changes later full replay but not the earlier prefix | `AMEND`/supersession, observed-to-authoritative `records` promotion, corrected end, corrected begin, and effect on old results/caches |
| Refusals | Refused-begin, refused-end, failed-batch and prefix-with-refusal tests | Refused positions are listed; a refused begin is not a selected begin; refused end leaves begin open; failed batch refuses each row | Durable reason is absent; refused rows have no stored delta; whether incomplete time breaks only that position or the following timeline; whether a refused close should leave an open span or an explicit unresolved boundary |
| Prefix | Prefix 9/11/15 cases; suffix-only framing does not change prefix digest/result | Single-journal entry-position prefix; framing does not count; atomic-batch interior prefix is refused | Multiple logs/per-log cuts, partial batch state, authority/replay interpretation changes, snapshots and reopen/reconnect behavior |
| Clipping and filters | Actor filter plus clipping test; windowed hand case | Pairs using full selected history, then clips closed intervals to the requested `[lo, hi]` values; actor selector is applied to the begin | Whether the window itself is half-open/closed, whether exact edge-touching zero spans are shown, which filters may safely precede pairing, actor/object filter composition |
| Zero and negative duration | Zero-length fixture; code excludes finish-before-start | Zero-length closed interval is returned with zero contribution; negative duration is excluded | Is zero evidence meaningful or anomalous? How are incomparable times handled? Is zero retained in all output formats and counts? |
| Run time | Hand answer key and multi-workload invariants | Sum of clipped closed interval durations; open spans are not added | Whether “run time” means sum of attempts, union per run, union per actor or another unit; open-time policy; simultaneous same-run boundaries |
| Actor time | Same-actor overlapping/consecutive fixture | Union of closed intervals grouped by the actor attributed to each begin | Actor change within interval; resources/teams; whether to report actor-level breakdown or only total; open spans and multiple logs |
| Wall coverage | Overlap hand fixture | Union of all clipped closed intervals across actors | Whether open intervals contribute to “coverage” as-of an evaluation instant; missing/unavailable timelines; merge semantics across clock domains |
| Peak concurrency | Hand fixture with overlaps; algorithm sorts end before start at equal time | Maximum active count among closed intervals using half-open sweep behavior | Does concurrency count open spans? What unit (runs/actors/resources)? How are endpoint ties and zero-length intervals presented? |
| Open spans / evaluation | Prefix test and outside-window disposition test | Open only when Reader state is live; report age at explicit evaluation; report excluded when no overlap with window | How does an evaluation instant relate to latest event time versus authority time? Are opens included in run/actor/wall/concurrency outputs? What happens with unknown time or stale liveness? |
| Multiple logs / zones | No conformance fixture | Explicitly unsupported by this adapter profile | Per-log identity/prefix, cross-log time comparability, actor identity collisions, timezone conversion and uncertain clocks |
| Arithmetic/profile | Integer-second adapter and hand key | Exact Python integers; one log; only selected activity boundaries | Decimal/fractional time, subsecond precision, overflow, large totals, rounding, calendars and reproducible arithmetic across implementations |
| Output provenance | Hand fixture asserts source begin/end positions and result basis | Output identifies log/prefix digest, method placeholder, spec/reader IDs, window/evaluation/actors/time unit | Stable method version; interpretation and evidence-part identity; coverage/exclusion reasons; result-to-source lineage for aggregates |

## The present four numbers use different populations

Under the adapter as written:

- `run_time` sums each **closed clipped interval** independently;
- `actor_time` unions closed clipped intervals by attributed actor, then sums
  actor unions;
- `wall_coverage` unions all closed clipped intervals across actors;
- `peak_concurrency` sweeps closed clipped intervals only.

Open spans are reported separately with age and do not contribute to any of
those four totals. This is a coherent experimental output distinction, but
users can read “run time” or “concurrency” to include currently open activity.
The method needs explicit definitions and small examples for both inclusion
choices. These numbers also presuppose comparable occurrence times, which is
the current v0.1b compatibility blocker.

## Observed code behavior that should not be mistaken for decisions

The adapter currently includes reported (`F=1`) activity boundaries because
its selector checks `is`/activity but does not select authoritative versus
observed evidence. It raises on multiple ends for one begin. It filters an
actor based on the begin actor. It uses the same actor attribution for the
whole interval. Its open interval path reports age but excludes non-overlapping
open spans. Each of these has a present implementation behavior; none is a
general Bundy method decision unless a later owner review says so.

## Recommended study order from this matrix

1. Complete the occurrence-time/anchor/refusal contract (BQ-04, BQ-27).
2. Decide evidence part and boundary population; confirm exact cites identity
   and treatment of observed/reported entries (BQ-01–03).
3. Define interval status and time-window endpoints: zero, negative, unmatched,
   retired, open and clipped cases.
4. Define each measure with open spans included/excluded and overlap grouping
   examples. Keep run, actor and wall measures separate.
5. Specify corrections/promotion and multi-log support as distinct
   compatibility extensions, with invalidation rules.
6. Only after method semantics are stable, compare full replay to incremental
   index/cache behavior and resource measurements.

The 25-test suite is useful for regression of the candidate code. It does not
cover every row above, use an independent oracle for every rule, or establish
which output users want. Keep its scope visible while expanding the question
register.
