# Reader demand survey across the lens register

**Status:** preliminary analysis for Reader design. The family descriptions
come from `spec/lenses/README.md`; this survey infers likely evidence and query
demands from those descriptions. It is not a method specification, an API
contract, or a commitment that Reader should implement every projection.

## Why survey the register now

Reader design can be informed by the shapes of likely questions before every
lens has a finished method. The useful outcome is a small set of general
capabilities that many methods can use, plus a clear record of what should stay
optional or lens-specific. A shallow inventory alone misses that some lenses
need a short event window while others need a whole prefix, two snapshots, a
join between data sources, or measurements that STREAM may not record at all.

An important constraint: Reader can establish and expose evidence and
reproducible replay interpretations. It cannot manufacture a missing
heartbeat, plan, measurement, control baseline, resource price, or causal
observation. Methods that require such data need a declared supplemental input
or must report the result as unavailable/incomplete. This is distinct from
asking Reader to index or cache evidence already present.

## Family-by-family demand analysis

“Likely reusable support” names a capability that may help multiple lenses; it
does not mean the Reader must eagerly precompute it. Resource pressure is a
qualitative hypothesis to guide experiments, not a benchmark result.

| Family | Likely query and evidence shape | Possible reusable Reader support | Main pressure or failure mode | Questions for that lens's deeper study |
| --- | --- | --- | --- | --- |
| **Burroughs** | Ordered list of selected records with source facts, address, actor/object and disposition; may page through a prefix or time range | Stable source-address lookup, cursor/prefix pagination, declared journal/occurrence ordering | Sorting or scanning large histories; paging can skip/duplicate when append or ordering changes | Which records count, which order is authoritative, how are refusal/receipt/retry and pagination represented? |
| **Bundy** | Reconstruct eligible begin/end pairs across a prefix; derive durations, actor time, wall union and concurrency; commonly query by actor/object/window | Validated boundary stream and occurrence-time trace; possibly a replay-checked open-interval/index projection | Pre-window begins cannot be discarded; open-set size, overlaps and correction invalidation can grow; inaccurate timestamp semantics corrupt every measure | See the detailed open mechanics in `reader-lens-operating-model.md` and BQ-27; pairing, time, correction, clipping, attribution and incremental behavior remain unresolved. |
| **Board** | Point-in-time query for currently open items, with age/freshness or liveness display | Snapshot at a named prefix plus optional bounded heartbeat history and evaluation instant | Frequent refresh across many dashboards; stale snapshot can be mistaken for current state | What constitutes “open”; which event proves liveness; freshness SLA; how should absence of heartbeat be shown? |
| **Frick** | Per-object ordered transition history, before/after state, and possibly links among versions/branches | State snapshots at selected prefixes; transition index by object; source links and base-version references | To show prior state for arbitrary points may need replay/checkpoints; graph joins may be expensive or ambiguous | Are transitions explicit or reconstructed; how to resolve concurrent branches and missing bases; what is a conflict versus a sequence? |
| **Hollerith** | Matrix or index from time bins × objects (and potentially actors), with cells containing IDs, counts or values | Selective event index by object/time and sparse grouped iteration | Dense matrix allocation is wasteful; high-cardinality axes, timezone bins, and retaining every event ID can dominate memory | Are bins fixed or calendar-based; should cells be references or aggregates; how to page sparse cells and preserve ordering? |
| **Pacioli** | Balance/quantity by book, account and unit at a prefix; potentially compare balance history | Canonical Books fold or snapshot, account/unit indexes, contribution provenance | Current balance is compact but erases path; arbitrary historical balances require checkpoints plus replay; mixed units can be invalid | Which evidence part/verbs contribute; how are opening value, unit conversions, remainders, and count-based legacy methods distinguished? |
| **Felt** | Bucketed event count, first difference, or a rate/quantity series over a selected time range | Time-bucket aggregation over validated events; reusable sparse histogram only for declared bucket semantics | Resolution increases bucket count; retaining all resolutions is costly; first differences amplify missing or shifted buckets | What is the bucket origin/zone; which denominator and unit define rate; how are empty buckets, partial buckets and recording gaps represented? |
| **Dey** | Windowed signal features (rate, richness, entropy or other declared feature) over event categories/samples | Windowed event/category stream and possibly reusable histograms or sufficient statistics | Feature windows can overlap; storing feature values for every window can multiply memory; entropy depends on classification | What are the sample and event categories; window and gap rules; normalization, entropy basis, finite-difference edges and missing data? |
| **Cooper** | Project a Dey-like intensity series onto a radial or cyclic time axis | Time conversion support with explicit timezone/calendar plus series bins from Felt/Dey | Local time has repeated/skipped hours; DST and timezone changes can alter mapping; UTC and local-time methods are not interchangeable | Is projection over event time or wall-clock bins; what happens to repeated local times, unknown zones and cross-zone actors? |
| **Sessions** | Partition ordered events into groups when gaps exceed a threshold, grouped by actor/task/object or other key | Ordered event cursor by grouping key; a bounded gap state for incremental tailing | Unbounded history if users request every session; late events can merge/split old sessions; parallel keys grow open state | Which key defines a session; threshold equality; inactivity versus explicit end; how late records revise prior groups? |
| **Baldwin** | Compare two versions/snapshots and produce field-level structural differences, including concurrent edits | Snapshot-at-prefix API, shared-base/version index, provenance for each field | Materializing large object trees twice; comparing version graph can fan out; a “reverse” display may be confused with an external inverse action | Which versions are comparable; semantics of absent/null; conflict and shared-base rules; how are non-state events handled? |
| **Grant** | Aggregate a selected source series onto a declared grid, then compute finite/second differences | Reusable aggregation for a named grid and input series; neighboring-point access | Boundary neighbors, irregular cadence, and sparse series complicate incremental updates; cached grids may proliferate | Which input series, units, grid and gap policy; exact formula and edge/missing-value behavior? |
| **Erlang** | Match arrivals to service/start/exit evidence; derive queue length and wait/service distributions, including censored open waits | Event stream keyed by queue/customer/job plus indexed open arrivals and point-in-time queue state | Queue cardinality/open waits; multi-queue joins; uncensored completed-only reports bias results | What records define arrival/service/completion; correlation key and retries; treatment of abandoned, open and refused jobs? |
| **Gantt** | Join versioned planned commitments and milestones with actual events/outcomes | Snapshot/version retrieval for plans and actual event links; date-range join index | Cross-domain joins, plan revisions, and unmatched actual work can be large; stale plan basis invalidates comparison | Where plans live; how actual work is linked; whether schedule changes rewrite expectations or create new plan versions? |
| **Shewhart** | Compare a time-ordered measurement series against a declared baseline and statistical rule | Validated measurement stream with units, stable sequence, missingness and baseline identity | Recomputing long baselines; changing baselines breaks comparability; high-frequency data may exceed memory | What process and subgroup define observations; baseline window/authority; limits, phase changes, outliers and missing values? |
| **Regeneration** | Long-horizon repeated-pattern analysis and changes in a declared state over time | Longitudinal snapshots/aggregates with coverage metadata and reproducible cohort selection | Very long retention and multi-resolution aggregation; selection bias; apparent feedback may invite unsupported causality | What is “regeneration”; what observable state and exposure are measured; what time horizon, comparison group and evidence qualify claims? |

## Cross-cutting implications for Reader design

### 1. Plan around query shapes, not lens names

The inventory collapses into a few access patterns:

- **Scan/list:** Burroughs; also the input stage for many other methods.
- **Point-in-time state:** Board, Pacioli, Baldwin, and parts of Frick/Gantt.
- **Ordered history and reconstruction:** Bundy, Frick, Sessions, Erlang.
- **Grouped/time-bucket series:** Hollerith, Felt, Dey, Cooper, Grant,
  Shewhart.
- **Cross-source or cross-version joins:** Baldwin, Gantt, Erlang and possibly
  Regeneration.

An access planner could ask a lens to name its query shape, exact basis, range,
ordering, and update behavior. It can then select among replay, a state
snapshot, an index, or a projection, and refuse unsafe reuse. The same family
may require different shapes for different methods or views.

### 2. Share elementary capabilities; keep semantic projections named

Likely useful general capabilities are stable source references, bounded
ordered iteration, explicit per-log prefix/snapshot, time-coordinate access,
selectors, coverage/status reporting, and access to named supplemental
datasets. These preserve options for future lenses without making Reader
understand Bundy's intervals, Dey's entropy, or Shewhart's control limits.

An index on object/time can be a generic access aid. A “session,” “queue,”
“interval,” or “control-chart point” is already a semantic derivation and
should have a named method/basis if shared. Reader can host or cache such a
projection only where a stable contract and equivalence check exist; otherwise
the lens can own its derivation and disposable cache.

### 3. Expose evidence coverage and absence

For every selected range, consumers need to distinguish: evidence found;
no matching evidence; evidence unavailable; evidence refused; input not
recorded; and calculation not supported. This matters especially for Board
(missing heartbeat is not proof of inactivity), Gantt (no linked outcome is
not proof of failure), Shewhart (missing samples are not zero), and
Regeneration (absence of observed change is not evidence of no change).

The Reader should preserve missingness and provenance, but a lens owns the
meaning of absence in its formula. Likewise, external plans, baselines,
measurements or annotations should be explicit inputs with identity, version,
coverage and provenance, not silently mixed into the STREAM log.

### 4. Treat cost as a property of a request and its reuse

The survey suggests materially different cost drivers: repeated scans and
sorting; historical snapshots; large object/version graphs; dense versus
sparse bins; open-key cardinality; overlapping windows; and long-range joins.
One global “precompute lenses” switch cannot address these. A demand should
state expected reuse and freshness as well as its range and shape. Reader can
prioritize shared parse/index work, coalesce identical requests, and decline or
defer expensive preparation under a budget. Lens caches should state their
retention and invalidation rules and remain evictable.

Benchmark one query shape at a time, then test contention and shared reuse.
Compare each optimized answer with its replay oracle and measure CPU, memory,
I/O and latency separately. A fast result with uncertain coverage or semantic
basis is not a successful optimization.

## Proposed sequence for deeper lens passes

1. Finish Bundy's occurrence-time trace and method-specific edge cases; this
   is already active in the Bundy lab.
2. Take **Board and Sessions** next: both expose a “current/inferred work” use
   case, but one is snapshot/heartbeat state and the other is gap-based history.
3. Study **Frick and Baldwin** together around versions, transitions and
   concurrency, without merging their method identities.
4. Study **Pacioli, Felt, Dey, Cooper and Grant** as a series/projection group;
   keep quantities, rates, features, and time-coordinate transformations
   distinct.
5. Cover **Burroughs and Hollerith** for event access, indexing and grouping.
6. Cover **Erlang, Gantt and Shewhart** for evidence joins and external
   baselines; qualify what must be recorded versus supplied as another source.
7. Keep **Regeneration** as research until its constructs and observation
   model are qualified.

Each pass should produce: a one-sentence question; candidate method inputs and
outputs; evidence the STREAM record can supply; external data needs; replay
cutoff and ordering; filter/dial stages; cost and reuse hypothesis; at least
one distinguishing example; and an open-question list. This will improve the
Reader design incrementally without forcing premature lens specifications.
