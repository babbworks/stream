# Bundy window and open-time semantics (BQ-50)

This is an analysis of the current adapter and v0.1b vocabulary, not an
adopted Bundy rule. It separates three coordinates that have so far been
easy to conflate:

1. **Replay cutoff**: the accepted source prefix used to decide which
   boundaries exist and whether a begin is still open.
2. **Report window**: the half-open interval `[lo, hi)` to which a completed
   interval may be clipped.
3. **Evaluation instant `E`**: the instant at which an open span's age is
   stated. It is a query parameter, not evidence that work is live.

The prefix determines reconstructed state. The report window and evaluation
instant then project that state. They need independent identities in a
result basis, even if a particular view defaults `E` to the window end.

## Completed intervals

The current candidate clips `[s, f)` by computing `a = max(lo, s)` and
`b = min(hi, f)`, excluding only when `a > b`. This preserves a zero-length
result when `a == b`. For example, `[0,10)` against `[10,20)` can emit a
zero-length interval at 10, even though the two half-open ranges have no
positive overlap. A source interval `[10,10)` inside `[0,20)` is separately
tested and also remains a closed zero-length interval.

These are two distinct cases: a genuine zero-duration source interval, and
a positive-duration interval that only touches a report-window edge. The
current output makes them hard to distinguish unless it preserves both the
source endpoints and clipped endpoints. Candidate policies to compare:

- emit boundary-touching intervals with zero clipped duration;
- exclude them as having no half-open overlap;
- preserve them in interval detail but omit them from overlap-based
  summaries.

Any choice must say whether zero-length intervals affect counts, actor
unions, wall coverage, concurrency, and exclusion summaries. The adapter's
current behavior is evidence about code, not a decision.

## Open spans

An unmatched begin at the replay cutoff has no finish to clip. The candidate
reports its original begin and age `E - begin`, and excludes it from all four
completed-interval measures. It currently requires `E >= begin`; at equality
it reports age zero. It also tests whether `[begin, E)` overlaps the report
window, but positive-overlap logic creates a tension when `E == lo`: the
candidate's equality exception can report a zero-age span even though the
intersection has no positive duration. A begin exactly at `hi` similarly
has no overlap with `[lo,hi)` under half-open semantics.

The age may extend beyond the report window: the window answers which spans
are relevant to the view, while `E` answers how old an open span is. This
allows an earlier-window view to show a span still open at a later evaluation
instant, but should be an explicit control rather than an accidental result.
Candidate alternatives are: require positive overlap; include an explicit
zero-age state at the evaluation boundary; or define window membership by
the begin instant while keeping age independent. Each has different edge
behavior and should be specified with examples before selection.

## Replay and later evidence

An end arriving in a later prefix changes a span from open to closed on
re-query. A pinned earlier prefix must retain its prior answer. Therefore a
moving dashboard query is a new projection over a new prefix and evaluation
instant; it is not a mutation of a historical result. An evaluation instant
later than the latest accepted source time can be useful for reporting age,
but must not be presented as proof of liveness. The current adapter also
checks evaluation against the latest `Item.time`; round-14 time analysis
shows that `Item.time` may be an anchor coordinate rather than each entry's
occurrence time, so this guard is not yet a reliable general contract.

## Questions to resolve with small answer-key cases

1. For closed intervals, should edge-only contact produce a zero-length
   detail row, be excluded, or remain detail-only?
2. Are zero-duration source intervals semantically valid and how do they
   affect each measure and summary count?
3. Is an open span relevant at `E == begin`, at `E == lo`, or when begin is
   exactly `hi`? State whether relevance requires positive overlap.
4. Can `E` be later than the replay's latest occurrence time, and how is
   such age labeled without implying liveness?
5. Is a report window allowed to end before `E`, and should a span that
   began inside the window but remains open at `E` be included?
6. Does the public result preserve source and clipped endpoints, plus the
   exact reason for exclusion, so consumers can reproduce these choices?

Next useful experiment: a compact table of begins/ends at `lo`, `hi`, and
`E`, with `E` before/equal/after begin, comparing the three candidate
policies. Keep outputs hand-derived first; do not modify the adapter or
select a method rule in this pass.

## Hand calculation: four measures under window and open-span choices

Let the report window be `[10,20)` and `E = 20`. Consider completed spans
`A=[5,10)`, `B=[10,16)` by actor X, and `C=[14,20)` by actor Y. B and C
overlap for two seconds. Also consider an open begin by actor X at 12, an
open begin at 20, and a zero-duration source interval `[12,12)`.

| Evidence | Window relation | Current candidate disposition |
| --- | --- | --- |
| A `[5,10)` | touches `lo` only | zero-length clipped row at 10 (`a == b`) |
| B `[10,16)` | starts at `lo` | clipped duration 6 |
| C `[14,20)` | ends at `hi` | clipped duration 6 |
| zero `[12,12)` | lies inside | closed zero-length row |
| open X at 12 | overlaps `[10,20)` before E | open row, age 8; excluded from completed totals |
| open at 20 | starts at `hi` and equals E | equality/overlap rule needs decision |

Under the current closed-only arithmetic, `B + C` produce **12
run-seconds**. X's actor union is 6 seconds and Y's is 6, for **12
actor-seconds**. Their global union is `[10,20)`, or **10 wall-seconds**.
The sweep reaches a peak of **2** concurrent closed intervals during
`[14,16)`. A's clipped zero row and the source zero row do not change those
four numeric results, though they may change detail and row counts. The open
begin at 12 remains visible as age 8 but contributes to none of the four.

Changing C's actor from Y to X leaves run time 12, wall coverage 10 and peak
2, while actor time becomes the union `[10,16)`, or **6**, instead of 12.
This is why actor-time means per-actor union and then sum, not simply
attributing every run duration to its actor.

If a method instead includes the open X span as censored work through E, its
candidate clipped support is `[12,20)`. Then run time becomes 20; actor X's
union with B is `[10,20)` (10 seconds), actor Y contributes 6, so actor time
is 16; wall coverage stays 10; peak concurrency becomes 3 on `[14,16)`.
These numbers are only an illustration of the consequences of one possible
policy. They do not establish that open work should count as completed
duration. A safer result shape may always keep open support and age separate
and expose optional estimated or live-oriented measures under a distinct
metric/method identity.

For edge alternatives, excluding A for lack of positive half-open overlap
changes only the closed-row/disposition counts here; preserving it as a
zero row has the same four measure values. Treating the begin at 20 as
relevant at `E=20` would add a zero-age open row, but would not change any
measure unless the method defines open-span contribution. If `E` advances
to 21 and the window remains `[10,20)`, positive-overlap eligibility can
still show the span only if the query defines open relevance by the begin's
intersection with the report window independently of `E`; requiring
intersection of `[begin,E)` with `[lo,hi)` would still exclude a begin at
`hi`. That illustrates why “open at evaluation” and “relevant to this
window” need separately stated predicates.

| Measure | Closed-only candidate | If the open X span is included through E | Key semantic choice |
| --- | ---: | ---: | --- |
| Run time | 12 s | 20 s | Sum each clipped span, or exclude/censor open spans |
| Actor time | 12 s (different actors); 6 s (same actor) | 16 s (different actors); 10 s (same actor) | Union within actor before summing; define open attribution |
| Wall coverage | 10 s | 10 s | Global union; open span adds no new wall support here |
| Peak concurrency | 2 | 3 | Sweep endpoint tie order and whether open spans participate |

These examples confirm an important separation: a span can be selected for
display, have an age, and still be excluded from duration aggregates. UI
selection must not silently rewrite the metric population.

## Endpoint equality hand-check

Keep the report window fixed at `[10,20)`. The following cases separate the
three coordinates and show why a single phrase such as “current at time T”
does not fully describe the query:

| Case | Prefix evidence / begin | E | Window relation | Consequence under positive-overlap test |
| --- | --- | ---: | --- | --- |
| Pinned prefix ends after begin | open begin at 12 | 11 | evaluation precedes begin | invalid future begin for this evaluation; do not report a negative age |
| At begin | open begin at 12 | 12 | `[12,12)` is empty | age 0 is a point state, not positive elapsed overlap |
| Just after begin | open begin at 12 | 13 | `[12,13)` overlaps window | age 1; eligible if open work is shown by overlap |
| At window start | open begin at 10 | 10 | `[10,10)` is empty | equality exception can emit age 0; positive-overlap policy excludes |
| At window end | open begin at 20 | 20 | begins at excluded `hi` | age 0, but no overlap with `[10,20)` |
| After window end | open begin at 20 | 21 | `[20,21)` is outside window | positive-overlap policy still excludes; begin-in-window policy also excludes |
| Later evaluation, same prefix | open begin at 12 | 25 | `[12,25)` overlaps `[10,20)` | age 13; selection can be window-intersection based while age extends past `hi` |
| End arrives in later prefix | begin 12, later end 20 | 25 | completed `[12,20)` intersects window | earlier prefix remains open; later prefix is closed, with result basis changed |

The last row is the key replay distinction: `E` does not close a boundary;
only later accepted evidence in the replay prefix does. Conversely, a later
`E` can change open age without changing the prefix's open set. An API or
saved view should state whether `E` defaults to the wall clock, the report
window end, or an explicitly supplied instant. “Now” must be frozen into a
reproducible evaluation value in each result.

For a completed span `[10,20)` and the same window, clipping retains duration
10; for `[5,10)` or `[20,25)`, the current adapter's `a == b` rule emits a
zero-duration row at the touching edge. A positive-overlap policy excludes
both. Half-open interval algebra makes the touching spans contribute no
coverage under either policy, but output row counts and disposition differ.
At a shared internal endpoint, `[10,15)` followed by `[15,20)` has wall
coverage 10 and peak concurrency 1 when ends are processed before begins.
Thus the current end-before-begin convention is supported by the intended
half-open interpretation, while the emission of a zero row for boundary-only
contact remains a separate question.
