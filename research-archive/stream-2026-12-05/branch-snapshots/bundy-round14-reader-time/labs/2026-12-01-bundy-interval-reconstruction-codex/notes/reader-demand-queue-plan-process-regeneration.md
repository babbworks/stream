# Erlang, Gantt, Shewhart and Regeneration: joins, baselines and long horizons

**Status:** preliminary Reader demand analysis. Erlang, Gantt and Shewhart are
proposed STREAM families; Regeneration is an upstream research candidate.
These notes identify evidence shapes and reader costs. They do not define
queue, schedule, quality-control or adaptation methods.

## Shared issue: evidence often crosses domains

These families need more than a convenient time-series API. They need
relationships between events and other evidence:

- Erlang joins queue arrivals to service/completion outcomes.
- Gantt joins a declared plan revision to actual events or results.
- Shewhart joins observations to a declared process and baseline/method.
- Regeneration would relate repeated exposures to a longer-term state or
  outcome model.

Reader can preserve source identity, replay basis, versioned auxiliary inputs
and provenance for joins. It cannot infer a queue key, commitment, quality
baseline, fatigue observation or causal relationship just because timestamps
are nearby. If those are not recorded in STREAM, the lens needs a declared
supplemental dataset or must expose the missing evidence.

## Erlang: queue and waiting analysis

### Required evidence shape

A queue calculation needs a declared queue identity, an entity/job/request
correlation key, and event meanings such as arrival, service start, service
end, cancellation or departure. A method may use fewer or different events,
but it must name them. The essential distinctions are:

- **queue waiting:** arrival to service start;
- **service duration:** service start to completion;
- **system residence:** arrival to departure/completion;
- **queue occupancy:** the count of waiting entities at an instant under a
  specified endpoint/order rule.

These are separate measurements. One start/end interval cannot establish all
of them. An open arrival at replay prefix P may be still waiting, abandoned,
refused later, or simply not yet recorded as served; do not convert it to zero
wait or a completed observation. It is a censored/incomplete case until a
method classifies it.

### Reader query and cost

The request is a keyed multi-event join plus an event-time sweep or grouped
duration calculation. Reader support may include source-linked events by
queue/key, prefix state, ordered time ranges and explicit missing/late-event
status. Incremental service can retain the open-arrival set and queue counts,
but memory grows with unresolved entities and distinct queues. A late arrival
or corrected service time can revise durations and historical occupancy.

Potential shared indexes by queue, key and time can speed recurring reports;
they need matching scope and prefix. If keys are not explicit, a method must
not guess pairs from similar timestamps or actors. Multi-log aggregation also
requires duplicate/replica identity and consistent time bases.

Questions: What is the queue and entity key? What marks start of waiting and
service? Does a retry represent the same arrival or a new one? What are the
rules for abandonment, open waits, multiple servers, priority and simultaneous
events? Which population defines percentiles and throughput? Which claims are
permitted if only arrival and completion are recorded?

## Gantt: commitments versus outcomes

### Required evidence shape

A comparison requires an identified, versioned commitment/schedule with
planned start/due/milestone information and explicit links from actual work or
outcomes to that plan. Plan revisions must remain distinguishable: comparing
actual completion with the latest revised due date is not the same result as
comparing with the original commitment. Unmatched actual work and unfulfilled
plans are separate states.

STREAM may be able to record scheduling facts when a method and record
vocabulary specify them, but the current Gantt proposal explicitly requires
plan versions, milestones/due times and evidence linking actual work. If a
team's plan exists in a project tracker or a calendar, it is an auxiliary
input: identify its source, version, extraction time, timezone and mapping to
STREAM object IDs. Reader should not silently copy it into log semantics.

### Reader query and cost

The request is a temporal join between a plan version and actual event/state
history. It needs stable commitment IDs, plan revision IDs, actual evidence
links, calendar/zone rules and prefix cutoffs for both sources. For large
programs, this can become a high-cardinality join with repeated updates as
plans and outcomes change. A cached comparison must key both plan version and
log prefix, as well as mapping and method parameters.

Potential Reader support includes versioned external-input references,
cross-source selectors/joins and an auditable coverage report. It should show
which actual records support a displayed outcome and which plan/version was
used. A displayed “late” or “on schedule” label is a lens formula, not an
intrinsic event property.

Questions: Where is the plan authoritative? How are plan revisions and
commitments identified? Which actual events fulfill a milestone? Can one event
fulfill multiple plan items? What calendars and working-hour rules apply?
How are canceled/replanned obligations shown? Does comparison use original or
current plan by default, and how is that selection made visible?

## Shewhart: process variation and a declared baseline

### Required evidence shape

A process-control method needs measurements, unit, process/stream identity,
sample ordering and possibly subgroup size/frequency, plus a baseline and a
specified statistical rule. “Shewhart” does not itself identify one chart
family or control-limit formula. A center line and limits depend on the
chosen inputs and method. An engineering acceptance limit (what a product
must meet) is distinct from a statistical control limit (what the observed
process variation predicts under a declared method); the register explicitly
keeps them separate.

Missing samples, irregular cadence, calibration changes, process changes and
multiple measurement sources must be visible. Treating a missing sample as
zero can create a false signal. Replacing a historical baseline with a new
baseline changes interpretation without changing the observed process data.

### Reader query and cost

The request is a time-ordered measurement series joined to an identified
baseline/method and process scope. Reader can expose measurements and
provenance; the lens computes control statistics. Repeated charts over many
machines may benefit from partitioned ranges or precomputed subgroup
aggregates, but baseline changes invalidate derived limits. Memory can be
bounded for some rolling calculations, while long-term drift/rebaseline
studies require historical retention or checkpoints. Whether incremental
control-chart updates are exact depends on the selected statistical method.

Questions: Which sample populations and subgrouping rules apply? How are
baseline periods chosen and approved? Which control-chart formula and
false-alarm interpretation? How are missing/estimated values and calibration
revisions handled? What triggers a new process/baseline version? Is the
separately declared engineering specification available and versioned?

## Regeneration: qualify the observations before building a lens

The upstream [Workwarrior technical synthesis](https://github.com/babbworks/ww-standard/blob/main/times-research/times-synthesis-one.md#regeneration--long-term-adaptive-state)
proposes a long-horizon state with fields named fatigue, elasticity,
crystallization by task and fracture memory. It gives illustrative update
rules using averages of fragmentation, interruption rate and sustained
blocks, and describes optional system snapshots. The page is an explanatory
architecture synthesis; it supplies vocabulary and examples but no units,
validated measurement model, conformance evidence or scientific support for
those updates. It also sketches a separate opcode/stream format, so those
details cannot be assumed compatible with STREAM v0.1b.

This should remain an upstream candidate rather than a Reader feature or
selected method. To evaluate it, first identify observable inputs and
falsifiable outputs:

- what is the unit of analysis (person, agent, machine, team, task type)?
- which source observations represent exposure (fragmentation, interruption,
  sustained work) and at what measurement basis?
- which independently observable outcome is the state meant to predict or
  summarize (recovery, error, throughput, return-to-task, or something else)?
- what is the time horizon, reset/recovery behavior, and minimum coverage?
- how are task changes, role changes, missing telemetry and sensor/agent
  identity shifts handled?
- what comparison can distinguish a useful state model from a running
  accumulator of correlated proxies?

Without independent outcome evidence, a computed “fatigue” value would be a
named score, not evidence that a person or agent is fatigued. A Reader can
provide long-range replay, checkpoints and coverage, but should not embed this
model as hidden system state. Any later method needs its own exact version,
input provenance, update law, reset semantics, validation and retention
budget. A cache may store a checkpoint for reproducibility; the source
observations and method remain the basis.

## Cross-family Reader implications

| Capability candidate | Why these families need it | Guardrail |
| --- | --- | --- |
| Explicit event/source joins | Erlang matches lifecycle stages; Gantt maps actual work to commitments | Require stable keys or report unmatched; do not infer causal links by proximity |
| Versioned auxiliary inputs | Gantt plans, Shewhart baselines/spec limits, possible Regeneration outcomes | Include source/version/fetch basis; external values do not become STREAM facts silently |
| Prefix and time-range replay | Queue state, actual outcomes and measurement history | Carry per-log cut and time coordinate; keep event time distinct from authority time |
| Coverage/missingness | Open queue jobs, absent plans/outcomes, missing measurements, long-term gaps | Missing is a named state, not zero or proof of inactivity |
| Partitioned projections/checkpoints | Many queues, plan IDs, processes/machines and longitudinal subjects | Exact semantic key, eviction and rebuild path; no universal eager materialization |
| Result lineage | Explain wait, lateness, control signal or modeled state | Result identifies all source records, auxiliary inputs, methods and versions |

These use cases argue for Reader contracts that can reference more than one
source and report coverage. They do not yet prove that every lens should run
inside Reader. Keep a transparent read/replay boundary and allow the lens
method to own its joins and calculations where no shared semantic projection
has been justified.

## Distinguishing cases for future exploration

| Case | Distinction |
| --- | --- |
| Arrival with no service start at cutoff | Open/censored wait, not completed wait of zero |
| Two requests with same timestamp but different queue keys | Queue partitioning must preserve both |
| Plan revised after a milestone is missed | Original commitment versus revised commitment |
| One actual outcome with no explicit plan link | Unmatched evidence, not automatically fulfilled work |
| Same measurements under two baseline versions | Control signal depends on declared baseline |
| Measurement absent versus measured zero | Missingness versus actual zero |
| Same process measurement with new calibration | Source/method basis changed |
| Longitudinal proxy score rises without independent outcome | Score calculation is not validation of fatigue/recovery |
| Snapshot checkpoint versus full replay | Cache equivalence and coverage at historical prefix |

The first practical experiment should be a small record-and-input inventory,
not an implementation: list which event fields, plan sources, measurements,
baseline versions and outcomes exist in a representative workload. Then
write answer keys for one queue, one revised plan and one measurement series.
Regeneration remains research until its observation/validation model is
qualified.
