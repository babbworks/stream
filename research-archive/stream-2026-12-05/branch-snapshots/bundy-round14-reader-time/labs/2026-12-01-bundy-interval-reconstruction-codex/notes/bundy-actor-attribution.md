# Bundy actor attribution and handoff filters (BQ-51)

This note examines actor meaning in the current v0.1b target and the candidate
Bundy projection. It does not choose a method rule. `actor = for, else rec`
is a Reader-derived actor field (§5.2); a recorder writing for another actor
needs the relevant `record` grant. This establishes who the entry is
attributed to by the Reader. It does not by itself establish how a lens
should attribute an interval whose two boundaries have different actors.

## What the current adapter does

The adapter pairs by the resolved begin citation, then checks boundary actor
and subject equality. If either differs, it emits an exclusion. For a
same-actor pair, the interval is attributed to the **begin actor**. Its actor
filter runs after pairing and tests that begin actor, so selecting an actor
returns intervals attributed to that actor, regardless of the end recorder.
These are current implementation choices, not adopted Bundy semantics.

The ordinary adapter tests verify `for`-instead-of-`rec` attribution when
both boundaries carry the same `for` actor. The question register records a
cross-actor close as not yet exhibited. The v0.1b text requires matching
position classification for a cited close, and actor mismatches are usually
refused; the remaining possible case involves separate actors with authority
over a shared subject. The current synthetic logs do not furnish a validated
example of that case.

## What the handoff workload can and cannot show

In its first generated episode (relative seconds), the workload records:

| Actor | Subject | Begin | End | Duration |
| --- | --- | ---: | ---: | ---: |
| human | human case subject | 10 | 70 | 60 s |
| agent | agent case subject | 40 | 100 | 60 s |
| tool | tool case subject | 50 | 60 | 10 s |
| machine | machine case subject | 80 | 110 | 30 s |

Each end cites its own actor's begin. The four subjects differ. Their
assignment, parent and handoff labels are text properties, not formal
delegation, a shared interval, or validated causal links. For this one
episode, the candidate measures are **160 run-seconds**, **160 actor-seconds**
(each actor has one span), **100 wall-seconds**, and peak **3 simultaneous
runs**. Peak 3 occurs in two ranges: 50–60 (human, agent, tool) and 80–100
(human, agent, machine). This is a numerical overlap illustration, not
evidence that those relationships mean a real-world handoff.

The handoff fixture therefore demonstrates concurrency among distinct
actor/subject pairs. It does **not** establish how to treat an interval
begun by one actor and ended by another, a task that passes between workers,
or two agents sharing the same subject under delegated authority. Do not
infer transfer from matching text labels or adjacent timestamps.

## Attribution alternatives that change results

For a valid pair whose begin actor is A and end actor is B, candidate rules
include:

| Rule | Interval actor / filter behavior | Interpretation and cost |
| --- | --- | --- |
| Begin attribution | Attribute full interval to A; actor filter tests A | Measures the actor who opened the interval; simple and matches current adapter, but may misstate a later handoff |
| End attribution | Attribute full interval to B; filter tests B | Measures the actor who closed it; closure may be an observer or supervisor, not the worker |
| Require same actor | Exclude or mark cross-actor pairs | Keeps actor-time unambiguous; cannot represent a legitimate close by another authority without a separate result state |
| Shared/participatory | Attribute a segment or full span to both | Requires explicit split/transfer evidence and risks double counting actor-time |
| Separate boundary roles | Preserve opener and closer as distinct facts; no single worker attribution | More faithful evidence shape, while a downstream metric must declare a mapping |

No current v0.1b field in this experiment marks the moment one worker stopped
and another started within a single cites-paired interval. A lens must not
invent that segment boundary. A sequence of separate cited intervals on the
same subject can represent successive recorded spans, but whether they are
one task's wall elapsed span is a distinct grouping question.

## Filtering and aggregate semantics

With an actor selection, apply the filter to a declared interval attribution
after pairing. Filtering raw entries first can remove one boundary and turn
a closed interval into an apparently open one. Under begin attribution,
selecting A includes the full A–B pair; under end attribution, selecting B
does. If the method rejects cross-actor pairs, neither selection includes a
closed interval, though the begin could be reported in a separate anomaly or
open-evidence list. Keep “not selected” separate from “excluded by method.”

Four controls often get conflated:

- **Actor selection** chooses which attributed intervals enter this query.
- **Grouping** chooses how selected intervals are presented (by actor,
  subject, recorder, or a tuple) and should not change totals unless the
  metric says otherwise.
- **Attribution** determines the actor-time partition and therefore can
  change actor-time values.
- **Concurrency definition** determines what peak means. Counting active
  intervals can report two overlapping runs for one actor; counting distinct
  actors would report one in that case. The candidate's `peak_concurrency`
  counts intervals, not distinct actors.

For the first synthetic episode, selecting all four actors keeps the values
160 run-s, 160 actor-s, 100 wall-s and peak 3. Selecting human and agent
alone yields run-s 120, actor-s 120, wall-s 90 and peak 2. Selecting only
human yields 60, 60, 60 and 1. If two overlapping intervals are assigned to
the same actor, run time still sums both, actor time unions their support,
wall coverage unions support across every selected actor, and interval peak
can exceed distinct-actor peak. These are candidate arithmetic descriptions,
not method selection.

An existing adapter test pins the arithmetic for one actor with overlapping
and adjacent runs: `[0,60)`, `[30,90)` and `[90,120)`. Run time is 150
seconds; the actor's union is `[0,120)`, so actor time and wall coverage are
120 seconds; peak interval concurrency is 2 during `[30,60)`. The distinct
actor count is 1 throughout. This is useful implementation evidence for the
current definition of `actor_time` and `peak_concurrency`, but does not
answer whether user-facing labels should call the latter “runs” or
“activities,” or whether another method should expose peak distinct actors.

## Distinguishing cases for later evidence

1. Same shared subject, begin attributed to A, cited end attributed to B;
   record the exact v0.1b Reader result and whether both actors had authority.
2. A and B both have valid cited intervals on one subject with an explicit
   event marking transfer; determine whether STREAM carries a usable
   transfer link or only descriptive metadata.
3. Same actor has two overlapping intervals on distinct subjects; compare
   interval concurrency to distinct-actor concurrency.
4. Change only the actor filter; verify pairing is invariant and only
   selected output changes.
5. Begin at A and close at B, then query by A, B, both, and neither under
   each attribution alternative; record run, actor, wall and peak values.
6. Compare actor identity (`for`/`rec`) with recorder identity; filters for
   a recorder and for an attributed actor answer different questions.

Priorities: first obtain a reader-supported shared-subject cross-actor pair
or document that the current rules refuse it; then define what the actor
filter names (attributed actor versus recorder); only after that decide
whether a task-handoff view needs a separate segmentation lens. No synthetic
record or Reader behavior was changed in this analysis.
