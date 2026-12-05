# Bundy owner-review worksheet

**Status:** decision-neutral. Every choice below is intentionally unselected.
The worksheet turns the lab's open questions into a reviewable set of options
with evidence, consequences and dependencies; it does not change the public
draft or authorize implementation.

## First: separate the Reader prerequisite

### Reader time coordinate (BQ-04)

Round-14 Reader r3 exposes authority-anchor time as `Item.time`; entry deltas
do not advance it. The current adapter consequently reports zero duration
totals and an open age of 120 seconds for the 15-position fixture, while the
historical Reader base reports the hand-answer values and 40-second age.

This is not a choice between two Bundy formulas. Before a time-based method
can be validated against round 14, the Reader/spec work must define how
per-entry occurrence time is available, and what happens across refusals,
batches, anchors, overflow and incomparable journals. Until then, numeric
time results must be tied to the historical basis or marked unsupported.

## Owner decisions with result consequences

### 1. What evidence qualifies as work? (BQ-01, BQ-03)

| Candidate | Evidence and consequence | Still needed |
|---|---|---|
| Keep the current selector: accepted `is` begins with `o=activity`, paired to a cited end. | Precisely describes the current adapter and the 15-position count of 4 begins / 3 closes / 1 open. Other accepted queue, assignment, parent and resource records stay outside that calculation. | Decide evidence parts/sources, missing property behavior, and whether reported or promoted observations count. |
| Broaden eligibility to other declared activity-like relations or event classes. | Could include additional records and change interval counts/aggregates; current examples do not provide an agreed cross-class mapping. | Name the included classes and require distinguishing fixtures for each. |
| Keep activity selection lens-specific and provide explicit user controls. | Eligibility remains stable while user selection narrows the result after pairing. A saved view must identify the selected class/controls. | Decide which controls are common and which belong to Bundy. |

No counts for the broadened candidates have been asserted. They are not
implicit behavior of the current method.

### 2. What makes a valid pair, and who receives its actor time? (BQ-02, BQ-05, BQ-51–53)

| Candidate | Evidence and consequence | Still needed |
|---|---|---|
| Pair only by the Reader-resolved exact cite; require same actor and subject. | Current adapter rule. Existing hand case passes. A handoff between actors on one cited pair would be excluded. | Decide whether actor/subject equality is a Bundy rule or only current adapter behavior; specify disposition. |
| Pair by cite and retain mismatched boundaries as a distinct pair state. | Preserves the STREAM relationship without attributing it as one actor's duration. Actor-time then requires an attribution or exclusion rule. | Define whether a cross-actor span contributes to run/wall time, actor time, peak and actor filtering. No discriminating authorized cross-actor fixture is pinned. |
| Use a fallback match where cite is absent. | Could serve incomplete/legacy records, but can be ambiguous with duplicate starts and is a distinct matching method. | Define key, ambiguity handling and separate method identity; current tests do not justify a fallback. |

For a same-actor overlap fixture with spans `[0,60)`, `[30,90)` and
`[90,120)`, run time is 150 seconds, actor/wall union is 120 seconds, and
interval peak is 2 while distinct-actor peak is 1. This makes a second choice
visible: should peak count concurrent intervals or concurrent actors?
Neither label is adopted here.

### 3. What is the status and measure contribution of open spans? (BQ-07, BQ-09, BQ-50)

| Candidate | Consequence in the existing hand example | Still needed |
|---|---|---|
| Show open spans with age, but exclude them from completed totals. | Current candidate arithmetic: 12 run-s, 12 actor-s (6 if the two spans share an actor), 10 wall-s, peak 2; one open span is shown separately. | Define window relevance, zero-age display and whether age uses E beyond window end. |
| Include open support through evaluation E in a separately identified result. | In the worked example, values become 20 run-s, 16 actor-s (10 if same actor), 10 wall-s, peak 3. | Decide whether a live/censored measure is wanted and how users distinguish it from completed duration. |
| Treat open rows as state only; do not derive a duration contribution. | Keeps recorded status and measured duration separate. | Still requires age/display semantics for dashboards and a definition of “open at prefix.” |

Endpoint policy remains separate: zero-length closed rows, contact at `lo` or
`hi`, and exact equality with E can change row counts even when numeric totals
stay the same. See the BQ-50 equality table; no general rule is selected.

### 4. What do actor time and peak mean? (BQ-05, BQ-51)

| Candidate | Consequence | Still needed |
|---|---|---|
| Actor time = sum of each actor's union; peak = active interval count. | Avoids double-counting overlap in actor time while peak can exceed distinct actor count. This is the current adapter arithmetic. | Confirm attribution and endpoint tie rules; add independent expected values. |
| Actor time = sum of run durations assigned to actors; peak = distinct active actors. | Overlap counts repeatedly in actor time; simultaneous tasks for one actor contribute one to peak. | State interpretation in names/units and calculate same-actor overlap cases. |
| Preserve interval support and expose multiple measures. | Keeps alternatives visible for different consumers, but multiplies output/selection semantics and potentially compute. | Decide whether multiple outputs belong in one method or separate method versions. |

### 5. When are controls applied? (BQ-11, BQ-12)

- Filtering raw boundary entries before pairing may remove one side of a pair and
  make a closed activity look open.
- Applying actor/subject selection after pairing preserves pair state but
  changes the interval population and measures.
- Moving E changes open age but not source prefix or cite pairing.
- A new accepted end changes prefix, pair state and closed/open counts.
- A new window changes clipping/selection; it does not change replay or
  citation counts.

The dashboard walkthrough has a small numerical example for all four changes.
The owner still needs to choose which controls define eligibility versus
selection and which are saved-view identity.

## Result/status decisions (BQ-45, BQ-54, BQ-55, BQ-57)

Keep these review decisions separate from method formulas:

- What does “exact” mean: exact over supplied bytes, scanned prefix,
  authorized scope, eligible boundaries, pairs, or measures?
- Which counts may be exposed when the caller cannot see every source row?
- How does a visible begin whose close is outside access scope differ from an
  open begin at a fully replayed cutoff?
- Can structural counts be shown while time measures are unsupported?
- How are stale-to-target, partial-scan, hidden-scope and unsupported-time
  states distinguished in a saved view/dashboard?

The local experiment has no caller-visibility layer. These questions remain
design requirements, not observed guarantees.

## Review sequence

1. Resolve the Reader occurrence-time contract or explicitly scope the first
   method to a historical reader basis.
2. Select the evidence population, pair-consistency/actor attribution, open
   treatment and measure definitions.
3. Specify endpoint and selection behavior with hand-checkable cases.
4. Establish an independent oracle before implementation compatibility work.
5. Review coverage/status and resource needs on the chosen method basis.
6. Only then decide which findings to promote to a versioned Bundy draft and
   implementation queue.

Every row above is a question for review; no default is implied by its order.
