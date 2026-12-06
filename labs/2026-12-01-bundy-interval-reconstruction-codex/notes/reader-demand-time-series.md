# Pacioli, Felt, Dey, Cooper and Grant: Reader demand for quantities and series

**Status:** preliminary cross-family analysis. The register draws on several
Workwarrior Operations methods and STREAM design directions. The calculations
below are candidate inputs/outputs for reader planning; they do not adopt
formulas or claim that every quantity or signal is present in v0.1b.

## The family resemblance is about data shape, not shared meaning

These lenses can consume quantities or values arranged over time, but their
outputs are not interchangeable:

- **Pacioli** accumulates signed quantities by book/account/unit (with a
  legacy event-count method kept separate).
- **Felt** summarizes activity or a measured quantity across time buckets;
  a count, first difference and physical rate are distinct methods.
- **Dey** derives features from samples/events, including rate, richness and
  an entropy feature in one Operations method.
- **Cooper** maps an intensity series onto a radial/cyclic time coordinate;
  STREAM's design direction calls for declared local time, while a documented
  Operations method uses UTC.
- **Grant** aggregates metrics and computes differences, including a second
  difference in one Operations method.

The possible common Reader support is stable access to ordered values,
quantities, units, event times and provenance. It should not turn all of these
into one generic “time series” with implicit units, bucket rules or feature
meaning.

## Pacioli: balance queries

### Evidence and query

A balance query needs the selected book/account and quantity unit, eligible
postings through an exact prefix, and the sign/side of each posting. To explain
the balance, it also needs contributing source references and dispositions.
If a method exposes balances at multiple prefixes, it needs replay or
prefix-keyed balance snapshots. A current ending balance cannot answer what
the balance was before a correction or at an earlier prefix without that
history or a rebuildable checkpoint.

STREAM-related lineage treats quantities as conserved postings and records
unit distinctions; the lens register separately notes an unsigned legacy
event-count method and a STREAM direction for signed balances. Preserve these
as separate method identities. A record count is not a balance, and a unit
conversion is not pricing or an automatic permission to add unlike units.

### Reader implications and pressure

Balances are natural candidates for a shared fold/snapshot if their semantics
are stable and multiple consumers request them. Keep account/unit keys and
per-prefix provenance. Large books make full-history replay expensive, while
compact snapshots save repeated work; but arbitrary historical queries need
more checkpoints or replay. An index should retain source positions or a way
to explain its total. Multi-actor capacity and overlapping allocations are
additional semantics, not a free consequence of a balance table.

Questions: Which entry classes and relation parts post quantities? How are
opening balances, corrections, remainders and unknown units handled? Does the
method display authoritative, observed or both? Can one posting split across
accounts? What exact version of a Book fold does a cached snapshot cite?

## Felt and Dey: bucketed activity and feature series

### Separate the calculation stages

A plausible pipeline might be:

1. select source events or measured samples;
2. assign each to a declared time coordinate and bucket;
3. calculate base statistics (for example count, quantity or category
   histogram);
4. derive a rate, first difference, entropy or other feature;
5. optionally send a chosen series to another projection such as Cooper.

Every stage can change meaning. A bucket count depends on bucket width and
origin; a first difference depends on adjacent bucket order and missing-bucket
policy; a rate divides a declared quantity by a declared time interval; an
entropy value depends on the category alphabet and distribution. A sparse
empty bucket, absent measurement and observed numeric zero must remain
distinguishable when the method gives them different meanings.

### Reader query and cost shape

An event-level ordered scan is the general fallback. Repeated group-by queries
may justify a sparse index of `(time bucket, category/key) -> references or
sufficient statistics`, but only for fixed declared bucket semantics. Many
bucket resolutions or overlapping windows can multiply cache size. Feature
windows also need predecessor/successor samples and gap markers. If derived
series compose (e.g. Dey feature into Cooper), record the exact upstream
method/version and parameters so recomputation and provenance are possible.

Questions: Is the source an event stream, explicit `MEASURE` sample, quantity
balance, or a mix? Is cadence regular or event-driven? What denominator makes
a rate meaningful? Which categories count toward richness/entropy? How are
empty buckets and long collection gaps handled? Does a new event revise only
one bucket or multiple rolling windows? How are first/last differences
defined? These belong to each method, while Reader can provide ordered data,
unit/time metadata and queryable ranges.

## Cooper: time-coordinate projection

Cooper is a good example of why presentation coordinates must be explicit.
The inventory records a documented UTC Operations method and a STREAM design
direction using declared local time. A projection over the same event set can
move values between radial sectors when the chosen zone changes; UTC versus
local-time design is a method difference, not a harmless UI formatting choice.

Reader should preserve source occurrence/authority time and its clock
provenance. Time-zone conversion and calendar binning need a declared zone,
calendar rules, resolution, evaluation date/range and policy for unknown
zones. Repeated local hours at daylight-saving fall-back and skipped hours at
spring-forward make a local-hour bin different from a simple 24-sector UTC
circle. If actors/logs have different zones, the lens must say whose zone
controls the projection. A timezone-rule database update can also change a
conversion, so any cached local bucket series must key to the conversion
rules/version as well as the source prefix and lens parameters.

Potential cost is modest for one small series but can become material when
many actors, zones, resolutions and historical ranges are cached. Convert on
request unless repeated use justifies a reproducible reusable index; never
overwrite the original time with a local display coordinate.

Questions: Is the coordinate event-local, actor-local, site-local or user
selected? What does “local noon” mean across actors? Are repeated hours
separate folds, merged, or labeled with offset? How is unknown timezone shown?
Does Cooper accept only one exact Dey method or any compatible series?

## Grant: derived metrics and finite differences

A metric difference requires an ordered input series, aligned grid or explicit
irregular-time formula, units, enough predecessor values, and a boundary/missing
data policy. A second difference ordinarily depends on three consecutive
values; if intervals are irregular, the unscaled difference does not have the
same interpretation as an acceleration-like second derivative. The method
must define which it computes, the time denominator and units.

Reader can support this with point/range retrieval and alignment metadata, but
should not silently resample or fill missing values. If a measurement is
corrected, its neighboring first and second differences may also change. An
incremental projection therefore needs dependency tracking around changed
points, not only append-at-tail logic. Cache keys include the input method,
grid, alignment, unit conversion and formula version.

Questions: Which source aggregate is differenced? Is the grid fixed, calendar,
or derived from samples? Are missing values skipped, imputed or boundaries?
Are differences raw finite differences or time-normalized derivatives? Which
output units result? Are negative quantities valid? What happens at a stream
boundary or a correction?

## Shared Reader support and limits

Candidate general capabilities for this family group:

- typed quantities and unit identities, not only rendered numeric values;
- ordered source-linked records/samples with explicit occurrence and
  authority time coordinates;
- replay state and balance snapshots at exact prefixes;
- sparse range/group queries with coverage and missingness markers;
- explicit alignment/bucket metadata when a named projection provides it;
- versioned dependency/provenance links for composed methods.

Potentially lens-specific derivations include balances, event density,
physical rates, Shannon entropy, local-time radial projection, and finite
differences. A reusable low-level event index can support all of them without
claiming they share a formula. A named aggregate may be promoted to shared
Reader output only after its inputs, units, missingness, version and equivalence
to replay are precise.

## Distinguishing examples for later work

| Example | Distinction to preserve |
| --- | --- |
| Ten events in 10 minutes versus ten events in 30 minutes | Same count, different density/rate |
| Same event count but category shares 10/0 versus 5/5 | Same volume, different entropy |
| Balance 5 kg plus balance 5 L | Numerically equal, semantically non-additive units |
| Series 2, 5, 9 with a missing middle sample alternative | Difference behavior depends on missingness and cadence |
| Local 01:30 in a DST fall-back repeated hour | Same wall label, distinct instants/offsets |
| Event-time ordering differs from journal order | Bucketing and finite differences need an explicit order |
| Correction to a middle series point | Derived neighbors/windows require invalidation |
| Same input with two Dey methods | Cooper must identify which feature series it projects |

Suggested experiments should first define tiny answer-key series with values,
units, times, and source IDs. Then compare full replay with a sparse bucket or
snapshot cache, checking both the number and the provenance of each result.
