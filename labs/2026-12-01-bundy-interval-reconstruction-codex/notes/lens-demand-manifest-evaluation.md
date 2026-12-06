# Evaluating the lens-demand manifest sketch

**Status:** research exercise only. This evaluates the sketch against Bundy,
Board, Sessions and Shewhart; it does not turn the YAML-like outline into a
schema or require a particular Reader API.

## Field classification across four unlike requests

| Manifest field | Bundy | Board | Sessions | Shewhart | Assessment |
| --- | --- | --- | --- | --- | --- |
| Family/method/version | Required | Required | Required | Required | Common semantic identity; draft method may remain explicitly unresolved |
| STREAM spec / Reader interpretation | Required | Required | Required | Required when STREAM supplies measurements | Common compatibility basis; external sources need their own versions too |
| Evidence sources/parts/fields | Boundaries, pairing, actor/object, time, disposition | Open boundaries plus optional separate heartbeat source | Activity population, key, time, source refs | Measurements plus baseline and possibly engineering spec | Common declaration shape; contents are method-specific and may include external sources |
| Logs/prefix/cursor | Per-log exact replay prefix | Prefix defines “open”; tail may update later | Prefix bounds input population | Prefix bounds STREAM measurements | Prefix is common; multi-source methods need a vector of source cuts, not one global scalar |
| Time coordinate/evaluation instant | Occurrence time for durations; cutoff for open state | Prefix and evaluation instant separate | Event-time order and threshold | Sample order, measurement time, baseline validity | Time is conditional but must be explicit when used; “time” cannot be one generic field |
| Visibility/access policy | Which source records caller may read | Same, including heartbeat source | Same | Same, including baseline | Common security basis; distinct from actor/object filters and presentation |
| Eligibility/selection stages | Eligible boundaries before pairing; post-result selectors where safe | Open-state selector; liveness evidence remains separate | Event selector before grouping can alter groups | Process/sample selector before statistics | Common staged description; safe pushdown is lens-specific |
| Method controls | Pairing/overlap/clipping rules (open) | heartbeat/stale threshold if ever specified | gap/grouping keys | chart formula/subgroup/baseline selection | Method-specific controls must be versioned or parameterized in result basis |
| Result shape | Intervals plus separate measures | Open-item snapshot and optional activity/age | Inferred groups with member references | Ordered measurements plus calculated limits/signals | Common output metadata, not a common structure |
| External dependencies | None presumed | Optional telemetry source | None presumed | Baseline required for many methods | Declare version, validity, mapping, retrieval basis and coverage when present |
| Update/correction behavior | Append/open set plus replay for changes (unresolved) | Prefix advances; corrections can close/reopen | Late events can merge/split groups | Corrected sample changes local/rolling calculations | Must be declared by each method before cache sharing/incremental claims |
| Resource preference | Prefix length, open intervals, repeated filters | Refresh rate, active entries, subscribers | key cardinality, range and lateness | sample count, windows, baselines, concurrent charts | One common budget vocabulary may help planning; limits never alter semantic answer silently |
| Result coverage/status | Unmatched/refused/incomplete boundaries | Hidden/missing heartbeat vs no open work | Missing event/time population | Missing sample vs zero; absent baseline | Common requirement: distinguish no match, unavailable, hidden, refused and incomplete |

The exercise suggests a common envelope plus a lens-owned request payload. It
does not justify flattening every lens into one universal evidence schema.

## Candidate always-present result basis

For any result that can be cached or replayed, a compact common basis should
identify:

- input source identities and per-source prefix/cursor or immutable version;
- STREAM spec/Reader interpretation where relevant;
- lens method and every result-changing control/selector;
- effective visibility/authorization scope, so restricted results are not
  reused outside their allowed domain;
- coverage and result status (exact, partial, stale, unavailable or
  unsupported).

Additional fields are conditional: evaluation instant for moving ages/live
state; time-zone/calendar rules for civil-time projections; baseline/plan
identity for external reference data; units for quantities; dependency method
versions for composed calculations. These can be absent only when not used,
not when unknown but silently assumed.

Source references may be returned inline or via a stable queryable provenance
handle. The contract is recoverability and scope safety, not necessarily a
large dependency graph in every UI response.

## Cache-key and invalidation exercise

Candidate semantic cache identity:

```text
input source(s) + per-source cut/version
+ spec/Reader interpretation
+ lens family/method version
+ evidence part + selectors + method controls
+ relevant time coordinate/zone/evaluation instant
+ external input version/mapping/validity
+ visibility/authorization scope
```

Display layout, color and playback speed do not belong in the calculation key.
Latency target, memory budget and cache retention are service policy, although
they determine whether the result is exact or partial. If an access filter is
applied after calculation for safety, the result basis must still constrain
which evidence the caller was allowed to use; authorization is not a UI filter.

| Change | Typical action to investigate |
| --- | --- |
| Compatible append | Incrementally extend only after equivalence is demonstrated; otherwise replay |
| Refusal, correction, retirement, authority change | Recompute every affected projection range; a digest/prefix change alone may not identify the exact dependency |
| Method/version or selector change | New semantic cache identity |
| Time-zone rules or event-time interpretation change | Rebuild affected converted buckets/intervals |
| Evaluation instant advances | Refresh only outputs that depend on “now,” such as age/freshness |
| External plan/baseline revision | Recompute joins/statistics using the selected source version |
| Grant/revocation or visibility change | Re-check scope and evict/repartition any result that could expose newly hidden data |
| Budget truncation | Return explicit partial status and covered input range; never reuse as exact |

These are candidate invalidation classes. Exact incremental boundaries still
depend on each lens's dependencies and must be tested against full replay.

## What appears genuinely common

The pass supports a small Reader foundation:

1. source identity, source addresses and stable per-source replay cuts;
2. named interpretation of records, status and time coordinates;
3. queryable history/snapshots with coverage and provenance;
4. explicit visibility scope and safe shared-cache boundaries;
5. a way for a lens to declare required evidence, ordering, selectors,
   controls and external dependencies;
6. a result basis and explicit partial/stale/unavailable states.

It does **not** establish a shared interval table, session grouper, queue
engine, process chart, bucket resolution, general external-source connector,
or eager projection service. Those remain lens- or deployment-specific until
multiple methods demonstrate a common contract and measured benefit.

## Questions remaining after the exercise

- Can a reader-demand declaration refer to evidence parts and relations
  without copying the entire STREAM schema into each lens file?
- How are multi-log prefixes and external source versions selected
  consistently for one result?
- Is authorization scope a Reader session context, a query field, or both,
  and how are its identifiers represented in caches without leaking sensitive
  policy details?
- Which partial results are useful for each lens, and what exact coverage
  tuple must accompany them?
- What level of provenance should be returned by default versus fetched on
  demand?
- What workload evidence is sufficient to justify Reader precomputation over
  lens-local replay/indexing?

The best next action is to preserve these as design questions and use the
manifest as a review checklist during the next lens pass. It is premature to
freeze field names or implement a planner.
