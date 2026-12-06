# Bundy interval reconstruction

Draft for review. Family ID `bundy`. Candidate method `interval-union`.
The STREAM [kernel descriptor](../../kernel.descriptor) and [v0.1b
draft](../../versions/v0.1b.md) are evidence for the input contract.
Each supported spec needs a reader mapping and its own fixtures before a
compatibility claim. The [Rust span fold](../../../crates/stream-books/src/lib.rs)
and the [Operations interval method](https://github.com/babbworks/workwarrior/blob/master/dev/schemas/lens-mathematics-v1.md)
are separate precedents.

## Inputs and computation

The reader supplies a journal prefix and eligible interval boundaries with
source addresses, occurrence times and comparable clock basis, actor and a
scoped run identity. The query supplies a half-open window and, for reporting
open spans, an evaluation instant. The reader mapping defines target identity
and eligibility, including how accepted corrections at the prefix affect a
boundary. The method consumes the complete eligible prefix before clipping,
so a start before the reporting window can still contribute.

Pair begin and end on scoped run identity. A complete interval is
`[begin, end)`. Report duplicate begins, orphan ends, negative durations,
and incomparable clocks as anomalies. Exclude ambiguous pairs from completed
totals and retain their addresses. An open span is reported with its begin
address and, where clocks are comparable, age at the evaluation instant.
Report open durations separately from completed totals.

Clip completed intervals to the reporting window and calculate:

- **Run time:** sum the lengths of the clipped intervals.
- **Actor time:** union the clipped intervals per actor and sum those lengths.
- **Wall coverage:** length of the union across all actors.
- **Peak concurrency:** maximum number of clipped runs active at once, with an
  end and a begin at the same instant treated according to half-open semantics.

Return intervals and anomalies with their source addresses, the four
measures, the input basis and time unit. Use exact duration arithmetic in
the declared time resolution. For complete comparable intervals,
wall coverage is at most actor time, which is at most run time.

## Initial expected results

All times below are integer seconds on one comparable clock. Each row is
an independent case. These are method examples for review.

| Input | Window | Run time | Actor time | Wall coverage | Peak |
| --- | --- | ---: | ---: | ---: | ---: |
| Same actor, runs `[0,60)` and `[30,90)` | `[0,90)` | 120 s | 90 s | 90 s | 2 |
| Different actors, runs `[0,60)` and `[30,90)` | `[0,90)` | 120 s | 120 s | 90 s | 2 |
| One run `[0,60)` | `[10,50)` | 40 s | 40 s | 40 s | 1 |
| Same actor, consecutive runs `[0,30)` and `[30,60)` | `[0,60)` | 60 s | 60 s | 60 s | 1 |
| One begin at 10 with no end in the prefix | `[0,60)` at evaluation 60 | 0 s | 0 s | 0 s | 0 |

In the last case an open run with age 50 s is returned separately. An end
beyond the prefix does not close that run. A recorded observation may still
be incomplete even when the computed measures are exact.
