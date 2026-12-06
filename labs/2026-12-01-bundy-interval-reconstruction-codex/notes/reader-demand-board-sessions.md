# Board and Sessions: Reader demand comparison

**Status:** research notes. This compares two families that can help someone
understand work that appears to be underway. It does not define either method,
add a heartbeat event to STREAM, or imply that Reader should implement either
lens's complete projection.

## The key distinction

Board and Sessions answer different questions even if both appear on a live
work dashboard:

- **Board:** Given replay basis *P*, which qualifying starts have no matching
  qualifying end in that basis? This is a historical state query at a declared
  prefix. “Open at P” is supported by recorded evidence. It does not show that
  an actor, machine, or agent is alive or doing productive work now.
- **Sessions:** Given a selected event population and grouping rule, which
  events are close enough in time to be assigned to the same inferred group?
  A session is a calculation over observations. It does not mean continuous
  work occurred during every gap in that group.

The STREAM recording Session (recorder/session context in the log format) is
also distinct from the Workwarrior-derived **Sessions lens** that partitions
activity by an inactivity gap. Reader must preserve the former's provenance;
the latter is an optional, versioned inference over events.

## Board demand

### Minimum evidence for “open at prefix”

A Board method would need a declared selector over begin/end records and the
Reader's replay result for each relevant position: accepted, refused, retired,
superseded, unresolved, or otherwise excluded under the named interpretation.
For each displayed open item, retain its start address, actor/object identity,
pairing/correlation evidence, occurrence-time coordinate when available, and
the exact per-log prefix digest. This resembles Bundy's need for boundary
history, but the output and eligibility are Board-specific. A Bundy result
must not automatically define Board.

The query has at least two clocks/instants:

1. **Replay cutoff:** which evidence positions participate in determining
   whether the item is open.
2. **Evaluation instant:** the instant at which a displayed age or freshness
   value is evaluated.

Changing the prefix can change the set of open items. Changing only evaluation
instant can change age while the open set remains identical. The result should
carry both values. A snapshot of current Register/Books alone may not preserve
enough start/end history to explain each open item or its source.

### Liveness is an independent evidence demand

Existing lab analysis notes that Operations `open-attempts/v2` includes
heartbeat age, but v0.1b has no defined heartbeat event. An open interval is
not a heartbeat. Any accepted actor event could be used as a weak “last seen”
signal only if a method explicitly chooses that interpretation; it still
would not prove process health, current work, or absence of work. No heartbeat
rule should be inferred by Reader as a convenience.

If later evidence supplies heartbeats, Board needs their actor/device identity,
event time, provenance, cadence expectations and sampling gaps. Report the
last observed heartbeat and its age; a stale threshold is a view/method
parameter, and “no heartbeat” is an evidence state rather than a numeric age
or a negative liveness claim. Whether heartbeat data belongs in STREAM, an
external telemetry source, or a Reader adapter is a separate design decision.

### Reader query and cost shape

The natural request is a point-in-time snapshot by prefix and selector, then
possibly a subscription/tail that produces a new version when the prefix
advances. A shared open-item projection could serve many dashboards if it
preserves the exact method selectors and replay basis. A rolling snapshot may
be cheaper than replaying full history on every refresh, but corrections,
refusals, retirement or a changed selector can remove an item or reopen
history. Therefore measure append updates and invalidation separately from
snapshot reads. Dashboard freshness should expose the last processed prefix,
not hide lag behind a “live” label.

For load planning, key costs include the number of simultaneously open items,
number of actors/objects requested, rate of prefix advancement, number of
subscribers, and whether all clients share an identical selector/basis. The
Reader might coalesce identical refreshes; it must not share a result across
different permissions, evidence parts or prefixes merely because the UI looks
similar.

## Sessions demand

### Grouping requires a declared population and order

A gap-based Sessions method must declare at least:

- which event classes count as activity and what source/time coordinate each
  event contributes;
- grouping key(s), such as actor, object, task, recorder, or a tuple;
- chronological ordering and deterministic tie-breaking for equal times;
- gap threshold, its units, and whether a gap equal to the threshold splits;
- what missing, incomparable or corrected event times do;
- whether the output returns event references, group boundaries, elapsed span,
  sum of declared quantities, or some combination.

This differs from Bundy: Bundy reconstructs an interval from boundary evidence;
Sessions may group discrete observations and infer a span from first to last
event. Those outputs should not be conflated. An inferred session span can
contain unobserved gaps and must not be presented as measured run time.

### Filters and time-window queries can change group membership

Suppose one actor has activity at 09:00, 09:12 and 09:31 and a 15-minute gap
threshold. The first two events group together and the third starts another
group under the ordinary adjacent-gap reading. Removing the middle event
before grouping changes the first-to-third gap and therefore changes the
grouping. An actor/time filter is not automatically safe to push down before
grouping.

A query limited to 09:10–09:20 may still need the prior event at 09:00 to
identify the group containing 09:12. It may also need the next event after the
window to know whether the group ends inside or outside the requested window.
The lens must declare whether it returns groups that intersect the window,
only groups whose start is inside it, or clipped display fragments. Reader
range pagination should support the necessary predecessor/successor context
without silently changing membership.

### Incremental state is small only under explicit assumptions

For an append-only stream whose chosen event-time order is monotonic per key,
an incremental grouper might retain each key's current group's first/last event
and references or aggregate state. This state grows with active grouping keys,
not just the number of newly arriving records. If late events can arrive with
earlier event times, a single new event may bridge two old groups and merge
them; an event correction or changed selector can split a group. A method that
claims append-only incremental behavior needs to define a lateness horizon or
recompute affected ranges, and prove its output against full replay.

The event list itself may be needed to show session contents or explain
membership; storing only aggregate counts is not equivalent. A cache basis
must include grouping keys, event population, threshold, time coordinate and
ordering rule. A changed gap threshold invalidates group boundaries even if
the source prefix is unchanged.

### Reader query and cost shape

Sessions is an ordered range/group-by query, usually over a chosen event
population and a partition key. It needs a stable event-time ordering service
or a declared alternative order, selectors, and access to adjacent context.
For full history it can be a scan/sort; for recurring dashboard queries, an
index by key/time or a lens-specific cached grouping may help. Large key
cardinality and retaining every event reference can dominate memory. The
appropriate test compares full replay with incremental updates, including
late arrivals and threshold changes.

## Shared support and safe separation

Possible shared Reader capabilities:

- exact prefix snapshots and source-linked ordered records;
- explicit occurrence/authority time fields and time-comparability status;
- selectors with declared stage semantics;
- history queries with predecessor/successor context;
- event subscriptions carrying basis/cursor and completeness/freshness;
- provenance and cache identity including selectors and evaluation instant.

Possible method-specific derivations:

- Board's meaning of an eligible open boundary, “age,” or heartbeat status;
- Sessions' activity population, grouping keys, gap rule and inferred interval;
- presentation policies for stale indicators and group/window clipping.

Do not add a universal Reader `is_live` field or generic `session_id` merely to
serve these lenses. Such fields assert semantics not currently supplied by
v0.1b. Reader can expose evidence and allow named projections while each lens
states its own derivation and limitations.

## Distinguishing cases for later lab work

These are test-design prompts, not answers:

| Case | What it distinguishes |
| --- | --- |
| Open begin, no further events | Recorded open state versus liveness claim |
| Open begin, then unrelated actor event | Actor “last seen” heuristic versus explicit heartbeat |
| Heartbeat with no open work / open work with no heartbeat | Independent state dimensions |
| Accepted end, refused end, retired begin, corrected boundary | Reader disposition and open-set update behavior |
| Prefix unchanged, evaluation instant advanced | Stable open set versus changing age |
| Two events exactly at threshold; one just below/above | Sessions gap comparison and equality rule |
| Same times under two grouping keys | Partition independence and key cardinality |
| Middle event filtered before grouping versus after | Filter-stage effect on inferred groups |
| Window begins inside a group | Pre-window context and group/window output policy |
| Late event bridges two prior groups | Incremental merge and invalidation requirement |
| Equal event times in different journal positions | Tie-breaking and deterministic replay |

The highest-value next step is to fill expected outputs for these cases using
the existing record model where possible, mark unsupported evidence honestly,
and keep any proposed heartbeat as an external/example input until its source
and semantics are chosen.
