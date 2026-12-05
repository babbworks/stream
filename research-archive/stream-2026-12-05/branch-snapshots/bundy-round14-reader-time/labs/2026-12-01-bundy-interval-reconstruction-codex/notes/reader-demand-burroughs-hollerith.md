# Burroughs and Hollerith: event retrieval and matrix demands

**Status:** preliminary Reader-design analysis, based on the lens register and
project lineage notes. It does not adopt a lens method or require Reader to
materialize a matrix. The historical evidence informs failure cases; current
STREAM replay and lens semantics remain separately versioned.

## Different output contracts

- **Burroughs** is an event listing. Its core result should be selected source
  records in a declared order, with stable references to the recorded facts.
  The main design concern is preserving evidence identity and query order.
- **Hollerith** groups selected events on at least two axes, historically time
  and object. Its cells may contain event references or aggregates, but those
  are different output contracts. The main design concern is grouping,
  sparsity and the ability to trace a cell back to its records.

Hollerith can consume the same source selection as Burroughs, but it is not
merely a differently drawn list. If a cell contains only a count, the lens
cannot drill down to its events unless it retains references or can re-query
the exact source basis.

## Burroughs: source-addressed listing

### Evidence and ordering

A listing needs each selected record's source address, log identity, journal
position, recorded fields, replay disposition and the interpretation basis.
If the lens also offers resolved actor/object labels, it should identify the
register/codebook position used to resolve them while preserving the raw
identifiers. Refused/receipt records may explain why an attempted submission
did not become accepted evidence, but whether they appear in the main listing
or a separate evidence view is a method choice.

Journal order gives a natural cursor over an append-only source. Occurrence
time order can be useful for chronology but may not match journal order,
especially with multiple clocks, late entries, ties or missing deltas; sorting
may require a time index or a full selected-set sort. The method must specify
order and deterministic tie-breaking. A page cursor should bind to the
selection and prefix so appends do not silently move records between pages.

### Identity and retries

The project lineage records a prior failure from deduplicating records by a
tuple such as timestamp, operation, action and object: that can erase a
distinct actor's occurrence. It describes retry identity as a recorder plus
producer sequence/retry key and distinguishes an actual retry from two
otherwise identical events. This is a useful identity lesson, but retry
handling belongs to ingestion/replay rules; a listing lens should not invent
another deduplication rule. Show distinct source records unless the selected
method explicitly groups them, and retain the grouping basis.

The STREAM v0.1b framing includes accepted/refused outcomes and source
positions. The listing must distinguish “record exists and was refused” from
“no such accepted event,” and avoid implying it can list submissions that
never reached the log. Coverage should say which logs/prefixes and evidence
classes were searched.

### Reader cost and interface

A sequential journal-order scan can stream results with bounded working
memory, aside from the reader's own replay needs. Exact address lookup or
object/time filtering may need indexes. Keeping a full in-memory address map
is a tradeoff, not a requirement of the listing lens. Stable pagination
through a multi-log set requires per-log prefix/address cursors and a declared
merge order; do not imply a single global chronology without a clock/order
contract.

Useful Reader primitives may include a source cursor, address lookup, bounded
filtering, and time/object indexes as optional accelerators. The lens owns
which record parts and dispositions it selects, and the presentation owns
column layout or truncation. Truncating a displayed field must not alter the
underlying result or its exportable source reference.

## Hollerith: time-by-object matrix

### Axes, bins and cell meaning

A matrix method must declare the event population, object identity resolution,
time coordinate, bin origin/width/calendar, timezone, interval endpoints and
cell content. A cell containing event IDs answers “which records?”; a count
answers “how many?”; a sum answers “how much?” Each needs a different
aggregation and provenance contract. If users can click through an aggregate
cell, Reader must either retain contributing addresses or repeat the query
against the exact prefix and selector.

Object labels can change over replay as register facts are added or amended.
The matrix needs a stable object key and an explicit label-resolution basis;
using a current name for an old prefix can misdescribe historical identity.
Likewise, a local calendar bin can depend on timezone data and DST rules, not
just a numeric timestamp.

### Sparse and dense representations

If there are `B` time buckets and `O` objects, a dense grid may allocate
`B × O` cells even when only `E` records exist. A sparse representation keyed
by observed `(bucket, object)` cells is closer to `O(E)` before deduplicated
references/aggregate state, and may be far smaller for sparse activity. Dense
layouts can still be appropriate for small bounded domains or rendering, but
should be produced as a view/export choice rather than the only Reader form.

Three output tiers should be treated distinctly:

1. **Event-reference cells:** highest explainability and drill-down ability,
   highest retained-reference cost.
2. **Aggregate cells:** lower result size, but provenance must identify the
   source population and exact aggregate method; individual event lookup may
   require a second query.
3. **Rendered matrix:** display-oriented coordinates, labels and empty cells;
   not a substitute for the structured result or source evidence.

Filters and bucket changes can change cell membership. A cached matrix basis
therefore includes prefix, event selection, object/key resolution, time basis,
timezone/calendar rules, bin width/origin and aggregation. Changing resolution
may invalidate every cell; appending events may affect only the new time
range if time is monotonic and the binning basis is unchanged, but a late
event can update an earlier bucket.

### Reader cost and query

An index by object/time can support repeated sparse-cell lookups, but building
it costs a scan and memory proportional to indexed records. Aggregates can be
folded while scanning if the query is known; retaining every cell's event IDs
requires additional memory or an index into source records. A user filtering
from the UI should not cause the Reader to build a dense cross-product for
all possible objects and times in advance.

For many dashboards, a shared sparse index can be valuable when selectors,
time basis and prefix match. For one-off queries, a bounded scan may cost less
than index construction and retention. Measure query frequency, object
cardinality, bucket resolution, event density, drill-down rate and index
rebuild frequency before promoting a projection to a reusable Reader output.

## Shared support versus lens-specific work

Potentially shared capabilities:

- source-addressed iteration and address lookup;
- stable per-log cursor/prefix and explicit multi-log merge order;
- selector pushdown only when its stage is declared safe;
- optional sparse grouping/indexes with exact basis and source references;
- object metadata resolved as of an identified replay point;
- query coverage and pagination status.

Lens-specific meaning:

- Burroughs record population, displayed dispositions, ordering and whether
  exact duplicate-looking records remain separate;
- Hollerith axes, binning, cell contents, aggregation and empty-cell meaning.

One general event index may support both lenses. The listing should not be
forced into matrix-shaped output, and the Reader should not precompute a
matrix for every possible selector.

## Distinguishing cases for future study

| Case | What to verify |
| --- | --- |
| Two byte-identical occurrences from different actors | Listing preserves both source records |
| Retry with same declared retry identity | Ingest/replay retry behavior is not an extra lens dedupe |
| Refused record and absent record | Refused evidence is not reported as an accepted event; absence is scoped by coverage |
| Journal order differs from event-time order | Method declares which sequence is listed and tie-breaking |
| Append between page requests | Cursor remains tied to a prefix/snapshot |
| Object label amended after an old prefix | Historical label resolution is explicit |
| Empty object/time combinations | Sparse result and rendered empty grid are distinct |
| One cell holds three IDs versus aggregate `3` | Drill-down and provenance requirements are explicit |
| Late record lands in an earlier bucket | Cached cell update/invalidation is correct |
| DST transition in local-time bins | Repeated/skipped bins follow declared calendar rules |

The next useful step is to write small answer-key queries against an existing
fixture: one listing with duplicate-looking distinct records and refusals,
and one sparse time/object matrix with references plus an aggregate variant.
Compare bounded replay with any proposed index and check both values and
source-address provenance.
