# Reader–Lens operating model (working proposal)

**Status:** lab analysis only. This is implementation-neutral and does not
change STREAM, Reader code, or any lens method. The current lens register is an
inventory of families and design directions; the data demands below are
hypotheses to validate, not adopted APIs or requirements.

## Purpose and boundary

A Reader should let consumers ask questions of STREAM evidence without
silently changing what that evidence says. A lens defines a calculation over
declared evidence and returns a result whose basis can be inspected. A view or
interface chooses how to present and interact with that result. One lens can
have batch, interactive, dashboard, or other consumers without changing its
calculation.

The source log remains the evidence authority. Reader replay is a named,
reproducible interpretation of that source under a spec and Reader identity.
It may expose raw source records, validated events, replay state and snapshots
as distinct access modes. A projection is a derived structure with an explicit
meaning and source provenance. A cache is disposable acceleration. None
replaces the source, and no consumer should mistake a current-state snapshot
for the full history that produced it.

For every derived value, retain or be able to recover its source addresses,
log identity and covered prefix. Keep authority time separate from occurrence
time, and accepted, refused, incomplete and unsupported evidence distinguishable.
An interpretation must name the spec/Reader basis that produced it. In
particular, the v0.1b round-14 check shows why a generic `time` field is not a
sufficient contract for Bundy: Reader r3 exposes anchor authority time as
`Item.time`, while Bundy duration needs per-entry occurrence time. Refusal
records without a delta leave a further continuity rule to specify.

## Candidate Reader access modes

These modes can coexist over the same replay. They do not prescribe a Rust,
Python, CLI, or UI design.

| Mode | What a consumer can ask for | Good fit | Main limitation |
| --- | --- | --- | --- |
| Source access | Original record bytes/fields, address, journal position and ingest identity | Audit, novel research, provenance | Consumer still needs named validated interpretation; repeated scans cost time and I/O |
| Validated event stream | Ordered replay outcomes with source reference, resolved fields, time coordinates and disposition | Burroughs, incremental folds, batch consumers | A stream alone cannot answer arbitrary backward-looking queries without retention or replay |
| Replay state / snapshot | Register, Books, grants and other state at a named per-log prefix | Current-state and point-in-time lenses | Loses transition history unless the snapshot carries it |
| Shared projection / index | Reusable, named derived view with a defined semantic basis | Repeated common queries across consumers | Must be proven equivalent to replay and correctly refreshed or invalidated |
| Lens-owned cache | Method-specific acceleration with exact cache basis | Repeated expensive Bundy or signal queries | Adds memory and invalidation complexity; must be disposable and verifiable |
| Tail / live feed | Newly accepted or refused replay outcomes after a cursor | In-progress dashboards | Freshness, reconnect, duplicate delivery and late/corrected evidence need explicit states |

“Direct log access” should mean that a lens may request source evidence or the
canonical validated event stream when its declared calculation needs it. It
should not mean each lens independently invents validation, acceptance, actor,
time or correction semantics by decoding bytes on its own.

## What a lens can declare

A future lens description could name the following demand, leaving the Reader
free to plan how to serve it:

1. **Evidence:** record parts, fields, source references, relations and
   acceptance/refusal dispositions required; explicitly note any optional or
   unsupported evidence.
2. **Scope:** log set, actor/object/resource selectors, replay prefix or range,
   and whether the calculation needs pre-window history.
3. **Time:** required coordinates (occurrence, authority, local display),
   timezone/calendar basis, resolution, evaluation instant and missing-time
   policy.
4. **Shape:** event stream, point-in-time snapshot, ordered transitions,
   time series, or a join between named evidence sets.
5. **Filter stages:** eligibility before reconstruction, query selection after
   reconstruction, and presentation-only filtering. Each stage states which
   calculations it may safely precede.
6. **Reuse and update:** whether a full replay is acceptable, append-only
   extension is possible, corrections force replay, and what intermediate
   results may be shared.
7. **Cost and completeness:** expected history/window, open-set or cardinality
   pressure, preferred freshness, allowed work/memory budget, and how partial,
   stale, unavailable or unsupported results are reported.
8. **Result provenance:** method identity, input log/prefix digests, Reader and
   spec identity, parameters, evaluation time, coverage, and references back
   to contributing source evidence.
9. **Access boundary:** authorized source/log scope and the policy/authority
   basis under which the result was produced. This is distinct from the lens's
   selectable actor/object filters.

This is a design checklist, not a proposed wire format. General user filters
and lens-specific dials belong to consumers of the same semantic controls;
the lens must declare where those controls affect its calculation. A saved
view should bind chosen parameters and selectors to the method identity, not
rewrite the underlying evidence.

## Projection, cache reuse and invalidation

Use the least costly access path that preserves the requested meaning. Full
replay is the comparison result while a faster path is unproven. Reuse is safe
only when the relevant identity matches: source log(s), per-log prefix,
spec/Reader interpretation, evidence part, method version, selectors and
parameters, time basis, and any moving evaluation instant. Record the actual
basis on each result so callers can see what was calculated.

An append can extend a projection only when the new prefix is compatible and
the update rule has been checked against replay. Corrections, changed
authority/acceptance, changed interpretation, altered selectors, or a change
to any input that affects the result require recomputation of the affected
portion. A moving “now” changes open-age or live status even when the source
prefix does not change. If a budget stops work, return an explicit partial
result and covered prefix; never label an incomplete cache exact. Cache entries
may be evicted at any time, and consumers should be able to recompute them.

Authorization scope is separate from a user's lens filters. A view filter may
choose which authorized records contribute to a result; it must not serve as
the security boundary. In multi-log or multi-machine use, shared projections
and cache entries can be reused only across compatible visibility scopes.
Grant/revocation or redaction changes may require invalidation even when the
log prefix is unchanged. If an access boundary hides evidence needed by a
lens, report limited coverage rather than treating hidden records as absent.

Potential Reader preparation should be demand-led. Replaying once to build
small shared, commonly useful structures can avoid repeating parsing and
folding; eagerly materializing every registered lens could multiply CPU and
memory cost for views nobody opens. A planner might prioritize declared demand
by reuse, latency/freshness target and cost estimate, subject to memory/work
budgets and backpressure. Shared work should coalesce only for identical
semantic bases. Keep state required for correctness distinct from caches that
can be shed. Treat precomputation as a hypothesis to measure, not an assumed
optimization.

## Lens-family demand map

This first pass maps the current register at a conceptual level. It says what
evidence shape each family appears to need, not that the register already
defines a Reader contract or that any method is selected.

| Family | Candidate Reader demand | Notable unresolved boundary |
| --- | --- | --- |
| Burroughs | Validated ordered event stream, source addresses and selectable disposition/ordering | Journal order versus occurrence order; receipts and refusal visibility |
| Bundy | Eligible begin/end boundaries, resolved cites, actor/subject, occurrence-time trace, dispositions, and enough pre-window history to pair | Pairing scope/fallback; relation and basis selectors; time/correction/refusal semantics; clipping, open-span cutoff, zero lengths and anomalies (details below) |
| Board | Snapshot of currently open attempts plus evidence time and optional heartbeat history | What counts as live; heartbeat definition and stale threshold |
| Frick | Ordered transitions with before/after state, base/version links and source provenance | Transition semantics, concurrency graph and unverified historical attribution |
| Hollerith | Event references grouped by declared time bins and object axis | Bin origin/zone, cell contents versus counts, sparse/high-cardinality behavior |
| Pacioli | Books/balance projection at a prefix, with account, quantity, unit and source contributions | Distinguish legacy event count from signed balance method; opening/closing basis |
| Felt | Time-bucketed events or measured quantity series, plus cadence and missing-sample markers | Count, first difference and rate are separate methods; units and bucket boundaries |
| Dey | Ordered samples/features with cadence, gaps and window context | Feature formula, normalization, gaps, entropy input and finite-difference boundaries |
| Cooper | Dey-derived intensity series plus time-zone/calendar projection | UTC versus declared local time; repeated/skipped local hours; unknown zone |
| Sessions | Ordered activity events by grouping key, event time and configurable gap | Which keys define a session; threshold inclusivity; inferred versus recorded spans |
| Baldwin | Two versioned state snapshots or event-derived versions with field provenance | Version comparison basis, recursive delta and concurrent changes |
| Grant | Aligned aggregate series with units, cadence and enough neighboring values | Grid, missing points, edge handling and exact second-difference formula |
| Erlang | Queue arrival/service/exit events with matching keys and open-wait state | Queue identity, censoring and distinction between waiting and service |
| Gantt | Plan/schedule versions joined to actual events or outcomes | Link evidence, revisions, deadlines and unmatched outcomes |
| Shewhart | Ordered process measurements, declared baseline and method parameters | Baseline authority, control-limit method and changing process definition |
| Regeneration | Longitudinal observations and repeated-pattern aggregates over a declared horizon | Constructs, measures, sampling coverage and causal claims remain unqualified |

These demands suggest common Reader capabilities—source provenance, ordered
events, snapshots, time coordinates, selectors, bounded replay and reusable
indexes—but they do not imply that all families can use one universal
projection. A proposed shared structure needs a demonstrated common meaning.

## Bundy: the detailed work remains open

The register and current experiments establish a useful starting point:
round-2 tests observed cites-based pairing in one reader path, explicitly
scoped fallback identity in another candidate, and disposition accounting for
begins; round 14 exposed the missing per-entry occurrence-time interface. The
lab has also exercised clipping, overlaps, actor attribution, wall unions,
peak concurrency, open spans and refusal reporting in fixtures. This is
evidence that these topics matter, not a complete or approved Bundy contract.

The following mechanics still need individual investigation before a robust
method can be specified:

- **Boundary eligibility and identity:** which record parts/relations qualify;
  whether identity is only the resolved cites target or when any fallback is
  allowed; actor/object scope; duplicates, retries and multiple logs.
- **Ordering and time:** journal versus occurrence order; delta accumulation
  across anchors, batches and refused positions; negative, absent or
  incomparable time; resolution/rounding; clock resets and multiple sources.
- **Corrections and authority:** retirement, supersession, `records`
  promotion, per-entry versus batch refusal, evidence accepted later, and
  what changes to an earlier interval when the accepted prefix advances.
- **Interval semantics:** zero duration; reversed boundaries; simultaneous
  starts/ends; unmatched ends; repeated ends; open spans at a prefix; exact
  cutoff instant; half-open/closed endpoints; clipping before/after pairing.
- **Measures and attribution:** run seconds versus actor time versus wall
  union; actor changes within a run; same actor with overlapping runs; global
  versus per-actor concurrency; units, precision and aggregation across logs.
- **Selection and interaction:** which filters are safe before pairing; how
  actor/object/time filters compose; whether dials change method parameters or
  only presentation; how a saved view records its basis and parameters.
- **Incremental operation:** which append cases can update open sets and
  measures; when a correction forces replay; memory bound for open intervals
  and indexes; freshness/partial states for live dashboards.

For each rule, the lab should keep a distinguishing fixture and a plain-language
expected result. Compare optimized/incremental answers with an independent
full-replay oracle at sampled prefixes. A successful fixture resolves only
that question; adopting the combined method remains a later review decision.

## Playback, live service and performance evidence

These are separate operating modes over the same evidence semantics:

| Mode | Purpose | Time and load interpretation |
| --- | --- | --- |
| Deterministic replay | Reproduce a result at a fixed source prefix | Event times come from the recorded evidence and do not change |
| Paced playback | Let a person observe records and evolving lens output | A speed multiplier changes screen cadence only; it does not simulate machine throughput or resource load |
| Live/tail | Show newly arriving replay outcomes and current projection freshness | Report cursor/prefix and lag; reconnect and correction semantics must be visible |
| Unpaced benchmark | Measure a specified workload path (cold replay, warm query, update, invalidation, multi-consumer) | Control input, hardware/runtime, cache state and concurrency; measure wall/CPU time, peak memory and I/O, plus equivalence to replay |

An actual opt-in task trace can save the labor of hand-constructing a natural
activity sequence and expose authentic diversity. It is not automatically
representative, controlled or suitable as a benchmark; use sanitized traces
alongside explicit edge-case fixtures and independently specified workloads.
Do not record hidden reasoning. The lab has not started activity recording.

## Prioritized work that can proceed now

1. **Resolve the Reader time trace (highest priority).** Specify a table from
   source position to occurrence time, authority time, acceptance/disposition
   and source reference for anchors, deltas, batches and refusals. Compare it
   with round-14 reader output and state exactly which rows are unavailable.
2. **Make Bundy mechanics examinable one at a time.** Start with cites identity
   and relation eligibility; then correction/refusal effects; then open-span
   cutoff and endpoint/clipping rules; then actor-time and concurrency
   definitions. For each, add minimal contrasting fixtures and a written
   expected answer. Do not combine a passing test with method adoption.
3. **Complete the demand manifest sketch.** Apply the checklist above to
   Bundy and Board, identify truly common fields versus lens-specific needs,
   and test the same Bundy request as a headless query and a paced display.
4. **Compare access paths for Bundy.** Establish full replay as reference;
   prototype only as a lab experiment whether a prefix-keyed interval index
   helps repeated actor/time-window queries. Include append, correction,
   refusal, changed time basis, and stale evaluation-time cases.
5. **Measure costs only after equivalence.** Run cold/warm and update cases at
   documented data tiers; record CPU, wall time, peak RSS, I/O, interval/open
   counts and output agreement. Add concurrent consumers only after single
   query behavior is understood. UI pacing is never the benchmark driver.
6. **Use natural traces selectively.** If later approved, capture a minimized
   opt-in task lifecycle trace as one real-world case study. Preserve
   synthetic/hand fixtures for rare conditions and controlled workload sizes.

The most useful immediate next artifact is the occurrence-time trace table,
because every duration, ordering, clipping and live-age experiment depends on
knowing which time coordinate a boundary actually carries. The rest of the
Bundy questions remain visible and prioritized rather than hidden by a broad
Reader architecture.
