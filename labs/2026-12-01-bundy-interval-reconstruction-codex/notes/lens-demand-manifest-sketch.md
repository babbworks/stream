# Lens demand manifest sketch

**Status:** discussion aid inside the lab. This YAML-like shape is not a
schema, API, Reader implementation contract or approved lens method. It tests
whether one compact declaration can describe what a lens means and what the
Reader may optimize without confusing those concerns.

## Separate semantic requirements from service preferences

A lens declaration should distinguish:

- **Required meaning:** evidence, order, time coordinate, prefix, selector
  stages, external inputs and calculation identity needed for a correct result.
- **Acceptable serving paths:** replay, bounded event stream, exact snapshot,
  compatible shared index or method-owned cache, provided they return the
  same meaning and provenance.
- **Preferences/budget:** latency, freshness, memory/work ceiling, likely
  reuse, and whether partial results are useful. These guide planning but
  cannot silently relax semantic requirements.
- **Presentation:** chart/table arrangement, label truncation, color and
  animation. These should not alter the calculated result unless the user
  explicitly selects a lens control that changes its method.

The Reader may ignore a preference or return an explicit partial/unavailable
status. It may not answer a different question simply because a faster cache
exists.

## Candidate declaration outline

```yaml
family: <stable family id>
method:
  id: <stable method id>
  version: <explicit version or draft marker>
compatibility:
  stream_spec: <spec revision/fingerprint set>
  reader_interpretations: <required semantics, not implementation build alone>
evidence:
  sources: [stream-log, <declared supplemental sources>]
  parts: [<accepted, refused, observed, authoritative, etc.>]
  fields_and_links: [<fields, citations, keys, quantities>]
  required: [<required evidence>]
  optional: [<optional evidence and its effect>]
scope:
  logs: <set or saved selection>
  prefix: <per-log cutoff or explicit live tail>
  time: <coordinate, range, zone/calendar, evaluation instant>
  visibility: <authorized source scope and authority/policy basis>
selection:
  eligibility: <before reconstruction>
  reconstruction: <history needed to derive correct outputs>
  result: <filters safe after calculation>
controls:
  shared: [<actor/object/log/time scopes with lens-specific stage rules>]
  method_specific: [<gap, bin, threshold, formula, baseline, etc.>]
result:
  shape: <events, intervals, snapshot, groups, series, comparison>
  fields: [<value, unit, source references, status>]
  completeness: <coverage and partial/stale/unsupported behavior>
dependencies:
  methods: [<exact upstream method identities>]
  external_inputs: [<source/version/validity/provenance>]
update:
  append: <exact incremental rule or replay-required>
  corrections_and_refusals: <affected results/invalidation>
  evaluation_time: <values that change with now>
service_hint:
  accepted_paths: [replay, event-stream, snapshot, index, lens-cache]
  freshness: <preference>
  work_budget: <preference/limit and partial-result behavior>
  memory_budget: <preference/limit and eviction behavior>
  reuse: <expected consumers/reuse horizon>
```

The named fields are a prompt for analysis. Some may collapse, split, or be
unnecessary after several lenses are worked. The especially important
distinction is that `accepted_paths` and budgets are planning hints; evidence,
ordering, filter stage and formula are result semantics.

## Partial examples expose the unknowns

### Bundy draft

```yaml
family: bundy
method:
  id: bundy.interval-reconstruction
  version: draft
evidence:
  sources: [stream-log]
  parts: [<method decision pending>]
  fields_and_links: [begin/end phase, resolved pairing link, actor, object,
                     occurrence-time trace, disposition, source address]
  required: [<relation/part selectors remain open>]
scope:
  prefix: per-log exact accepted replay prefix
  time: occurrence time for duration; authority time remains separately
selection:
  eligibility: <method decision pending>
  reconstruction: retain all candidate begins that could pair with a selected end
  result: actor/object/time selectors only at a proven-safe stage
result:
  shape: intervals plus open/excluded dispositions and measures
  fields: [run-time, actor-time, wall-coverage, peak-concurrency]
update:
  append: <not established; compare with full replay>
  corrections_and_refusals: <open>
service_hint:
  accepted_paths: [replay, event-stream, compatible-index]
```

This illustrates why a declared visible time window cannot automatically
become the Reader input range: an older begin can pair with an end inside the
window. It also makes unresolved semantics visible instead of filling them
with convenient defaults.

### Sessions draft

```yaml
family: sessions
method:
  id: sessions.gap-grouping
  version: draft
evidence:
  sources: [stream-log]
  fields_and_links: [selected activity events, grouping key, occurrence time]
scope:
  prefix: per-log exact prefix
  time: <declared order coordinate and tie rule pending>
selection:
  eligibility: <activity population pending>
  reconstruction: predecessor/successor context around the displayed range
  result: <safe post-group filters pending>
controls:
  method_specific: [gap-threshold, grouping-keys]
result:
  shape: inferred event groups
  fields: [group start/end, member references, coverage; inferred status]
update:
  append: <requires ordering/lateness assumptions>
  corrections_and_refusals: <may merge/split groups>
```

The `inferred status` label prevents a group from being presented as an
explicitly recorded continuous work interval. A UI date window is not the
same thing as the history needed to decide group membership.

### Shewhart with an external baseline

```yaml
family: shewhart
method:
  id: shewhart.<chart-method>
  version: draft
evidence:
  sources: [stream-log, external-baseline]
  fields_and_links: [measurement, unit, process key, sample order,
                     baseline identity/version]
dependencies:
  external_inputs:
    - source: <baseline registry>
      version: <immutable baseline revision>
      validity: <time span>
      mapping: <process IDs>
selection:
  reconstruction: baseline window plus requested measurement range
result:
  shape: ordered measurement series with limits and source references
  completeness: expose missing samples and unavailable baseline mappings
```

The sketch shows that an external baseline is a declared dependency, not a
value that Reader can infer or silently fetch. A different baseline version
changes the result even when the STREAM prefix is unchanged.

## Filter stages and shared controls

“Common filters” should mean a common vocabulary and user experience, not a
promise that every filter can be applied at the same computation stage.

| Control class | Examples | Shared behavior | Lens responsibility |
| --- | --- | --- | --- |
| Source scope | logs, prefix, actor, object, source | Stable identity and selector syntax | Declare whether filtering before calculation preserves meaning |
| Time scope | range, timezone, resolution | Clear time coordinate and interval boundary convention | Request history outside visible range when reconstruction needs it |
| Evidence scope | accepted/refused, observed/authoritative, profile/part | Explicit status, not default suppression | Declare which parts are eligible and how exclusions appear |
| Method dial | gap threshold, bin width, baseline, feature formula | No universal semantics assumed | Version/parameter identity; explain which outputs change |
| Presentation control | ordering of panels, color, collapsed groups | Does not change numeric result | Must not invalidate calculation cache unless it changes selection |

The lens demand can identify shared controls and the stage at which each is
safe. A saved view can bind scope plus method parameters and labels to a
method version. It should not make those filters look like properties of the
source records.

## Result basis and cache identity

A candidate result basis includes:

1. each input source and exact per-log prefix/cursor;
2. STREAM spec and Reader interpretation identity;
3. lens method identity/version and all result-changing parameters;
4. evidence parts, selection and ordering rules;
5. time coordinate, timezone/calendar rules and evaluation instant if used;
6. supplemental source identity/version/validity/mapping;
7. result coverage and whether it is exact, partial, stale or unsupported.
8. authorization/visibility scope and policy basis; a view filter is not an
   access-control boundary.

The cache key need not expose every field as a string, but reuse must respect
them. Any field that changes the answer belongs in result basis. Memory/work
budgets generally affect completeness rather than exact mathematical identity;
when a budget truncates work, it must be reported with covered prefix/range.
Result provenance can be compact by default and expandable to source
references, avoiding an eager giant dependency graph.

## What to test next

Try to fill the same declaration for Bundy, Board, Sessions and Shewhart. Mark
each field as **semantic**, **service preference**, **presentation**, or
**unknown**. A successful sketch would give Reader designers a concrete way
to ask what a lens needs while retaining freedom in how to serve it. If a field
cannot be shared without hiding semantics, split it or keep it lens-specific.
The current lab deliberately stops before defining a schema or production
manifest.
