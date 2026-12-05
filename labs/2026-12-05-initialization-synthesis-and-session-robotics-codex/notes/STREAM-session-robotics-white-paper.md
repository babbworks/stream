# Stream as a temporary operating world for machines

**Speculative white paper | 5 December 2026**  
**Assumption for this paper:** a future Stream release has a complete, interoperable kernel, reader, relation model, 128-position vocabulary, authority model, and lens ecosystem. The present research has not established all of those capabilities. This paper explores what could be built if they were realized.

## An invitation to imagine

Imagine a machine that wakes into a fresh stream. It receives a small identity, a task, a current description of its surroundings, and a set of boundaries within which it may act. As the task proceeds, it records observations, proposals, decisions, outcomes, and measurements. From that accumulating stream it constructs the world it needs for the task: what is present, what has happened, what remains possible, and what a human operator has allowed.

When the session ends, the task stream and its derived views can disappear. The next session begins without relying on that session's history. The machine still has a way to execute rules and interact with its body, but its working narrative is freshly established. Rather than asking a large model to continually rediscover every constraint, a compact, explicit system could provide a shared set of relationships and operations within which a modest perception or language component works.

This is a vision of **local, bounded intelligence with legible human control**. A machine's apparent competence would come from the combination of a physical body, a known action repertoire, fresh observations, explicit rules, a session-local log, and computations over that log. Stream would be the common architecture for expressing and inspecting their relationships. Whether it improves cost, safety, or performance is an empirical question; the aim is to design experiments that could answer it.

## 1. The proposition

The proposal is to use a Stream session as a **temporary operating world**: a bounded history from which a device derives the state and decisions needed during one activation. The log records the information the system chooses to preserve during the session. A reader applies defined operations and lenses to obtain views that guide authorized action. At termination the session data, working views, and task-specific state are discarded according to a declared lifecycle.

The machine is not literally without memory. It needs working registers and buffers; sensors, control loops, and communication interfaces have state; and some execution substrate must provide the kernel or access to it. The relevant engineering target is **minimal local retained task history and minimal durable local storage**, with working memory and computation measured explicitly.

The proposal has two families:

1. **A machine with a pre-programmed repertoire.** Stream organizes existing actions, records their outcomes, and lets session lenses adjust bounded choices to improve the current run.
2. **A sensor-equipped machine with a small learned model.** A model translates uncertain observations or language into candidate structured descriptions and actions. Stream constrains and evaluates those candidates against the session's rules, references, observations, and authority before a separate controller acts.

The aspiration is not to claim that 128 addresses alone know how to move a joint, understand a room, verify a sensor, or establish authority. The vocabulary would organize explicitly defined operations; the machine still needs the implementations, capabilities, and information appropriate to its task.

## 2. What survives between sessions?

“Nothing retained” needs an exact scope. Session-specific data can be discarded, while some prior structure must remain available to start the next session. A clear contract would list every persistence domain rather than use the single word *stateless*.

| Layer | Needed during a session | Possible after the session |
|---|---|---|
| Kernel, decoder, verifier | Rules for reading and applying the declared protocol | Firmware, a loaded image, or a trusted host may retain it |
| Device description and safety limits | Physical capabilities, calibration, safe control boundaries | May persist locally or be supplied and verified at startup |
| Learned model, if used | Perception or language inference | Weights may persist locally or reside on a host; they embody prior training |
| Active Stream log | Task inputs, observations, decisions and outcomes | Volatile local or host-resident; removed at session end under the contract |
| Baskets, sidecars and lens views | Working summaries, live state, counters and references | Rebuilt or discarded; not carried into the next session |
| External systems and physical world | Tools, people, objects, actuator position | Can change during a session and do not reset simply because a log disappears |

A session that forgets its log does **not** erase model training, firmware, environmental traces, other devices' copies, sensor infrastructure, network logs, or physical effects. A strict “no prior session memory” profile must identify and govern those other copies too. Depending on storage technology, verified destruction or cryptographic erasure may require dedicated mechanisms; merely deleting a file or dropping a reference is not proof of physical erasure.

### Three placement patterns

```text
A. Volatile on-device session
   [read-only kernel + device controller] <-> [RAM session log + views]

B. Host-carried session
   [device: controller + small adapter] <-wire/Wi-Fi->
   [trusted nearby host: kernel + volatile log + lenses]

C. Hybrid session
   [device: local safety/control + small working basket] <->
   [host: model, complete session log, higher-level lenses]
```

Pattern A has no network dependency during the session but consumes local volatile storage. Pattern B can minimize the device's own task-history storage but moves the memory, computation, and availability requirements to the host. Pattern C supports immediate local limits and richer session analysis, at the cost of a more complex synchronization contract. In all three, the log must physically reside somewhere while it is available; a remote log does not make the system as a whole memoryless.

## 3. From activation to a bounded operating loop

```text
┌─ 1. ACTIVATE ────────────────────────────────────────────────────┐
│ Load or reach a compatible kernel; verify the device profile,   │
│ safety controller, authority root, and selected session rules.  │
└────────────────────────────────┬────────────────────────────────┘
                                 ↓
┌─ 2. ESTABLISH A FRESH SESSION ───────────────────────────────────┐
│ Create a session ID and empty session log; introduce the task,  │
│ permitted actions, limits, clock source and evidence profile.   │
└────────────────────────────────┬────────────────────────────────┘
                                 ↓
┌─ 3. OBSERVE AND FORM A LOCAL VIEW ───────────────────────────────┐
│ Capture current observations; record their source and uncertainty│
│ as needed; fold the session prefix or update an equivalent view.│
└────────────────────────────────┬────────────────────────────────┘
                                 ↓
┌─ 4. PROPOSE, CHECK, DISPATCH, OBSERVE ───────────────────────────┐
│ Generate bounded candidates; check authority and preconditions; │
│ dispatch through a controller; record receipts and outcomes.    │
└────────────────────────────────┬────────────────────────────────┘
                                 ↓
┌─ 5. REVIEW, ADJUST, OR STOP ─────────────────────────────────────┐
│ Lenses calculate stated measures; operators can narrow authority │
│ or stop; a constrained rule may select a new in-session choice. │
└────────────────────────────────┬────────────────────────────────┘
                                 ↓
┌─ 6. END AND DISCARD ─────────────────────────────────────────────┐
│ Bring the machine to its defined safe state; resolve or mark    │
│ outstanding effects; dispose of session data under its policy.  │
└─────────────────────────────────────────────────────────────────┘
```

The exact order of log commit, dispatch, receipt, and observation must be defined by the implementation. There is a real crash window between a physical action and learning or recording its result. A reader rebuilding state must not dispatch the physical action again. A command identifier, device-side duplicate handling where available, explicit `unknown` outcomes, and fresh observation can help reconcile the window; none alone proves exactly-once physical execution.

The repository's agent design already distinguishes proposal, authorization, dispatch, receipt and observed outcome, and states that replay must not repeat effects. Those distinctions are especially important for devices. The experience of event-sourced systems similarly shows why replay and external side effects need to be separated. [Stream agent design](https://github.com/babbworks/stream/blob/main/design/stream/people-and-agents.md); [Martin Fowler, Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html).

## 4. Baskets, sidecars, and the session fold

A complete session history can be viewed as:

```text
Lₙ = [e₁, e₂, ..., eₙ]

Sₙ = fold(stepᵥ, S₀, Lₙ)
```

Here `Sₙ` is a modeled view of the session under exact rule version `v`. A basket carries what a subsequent operation needs, while sidecar calculations provide selected summaries or references. For example:

```text
basket = (current task, relevant object IDs, active grant,
          last accepted outcome, latest sensor freshness)

sidecar = (successful cycles, elapsed time, bounded tuning choice)
```

The next step might combine a new observation with that basket, evaluate one or more lenses, and produce an action candidate. These are examples, not mandatory payloads. Every sidecar must have a defined update and evidence basis; it may be derived on demand or maintained as a volatile incremental view.

### Full replay versus incremental carry

| Approach | Session memory | Processing cost | Behavior |
|---|---|---|---|
| Full prefix replay for each decision | Small streaming accumulator plus access to the log | Potentially grows with the prefix | Recomputes the required view from scratch |
| Incremental view | A bounded current summary plus access to the log as required | Processes each new entry into the summary | Can be checked against replay where sufficient evidence remains |
| Bounded window | Storage bounded by a chosen window or aggregate | Bounded only for supported queries | Earlier distinctions may become unrecoverable |
| Remote log and view | Small device-side buffer | Network and host computation | Depends on link, host, freshness, and their retention policy |

For `N` decisions, if each decision scans a growing prefix of roughly one new entry, full replay examines about `1+2+...+N = N(N+1)/2` entry instances. With an exact incremental fold and constant work per entry, the corresponding update work can be linear in `N`, although memory depends on the view. Real workloads, indexing, non-constant operations, and sampling rates change the result. A lens over an unbounded number of distinct objects may itself require growing state. The session cannot be both arbitrarily long and guaranteed to fit finite storage without dropping information, compressing under a defined rule, or stopping.

The project's [relativity-of-data design](https://github.com/babbworks/stream/blob/main/design/stream/relativity-of-data.md) expresses state as a fold over an ordered log and treats checkpoints and views as alternative computations that must agree with the defined result. The [lens register](https://github.com/babbworks/stream/blob/main/spec/lenses/README.md) asks a lens to name its method, inputs, scope, clock, units, outputs and version. Those are design foundations for this proposal; the robotics architecture itself is speculative.

## 5. Machine family I: a fixed-repertoire device

Consider a tabletop sorting machine with pre-programmed actions: wait, observe, route an item along one of two enclosed paths, verify a sensor, pause, and stop. A separate local controller executes the physical motions and enforces its machine limits. Stream does not need to synthesize motor trajectories for this device. It coordinates the conditions under which existing actions are selected and records their results.

### Start-up

At activation the machine:

1. Loads or contacts the session reader and verifies a compatible device profile.
2. Checks its safety controller and obtains fresh position and sensor conditions.
3. Creates a new session with a stated task and permitted action set.
4. Starts with an empty task history and no carried-over tuning from the last session.

A machine with no stored task history cannot assume that the physical machine or environment returned to a known state when a prior session ended. Fresh observation, homing, human setup, or a verified safe starting condition must establish what is needed.

### A worked, invented session

The following entries are illustrative semantic descriptions, **not actual Stream wire syntax or a confirmed verb mapping**:

```text
01 SESSION_START   task=sort profile=two-path-v1
02 OBSERVE         item=A sensor=entry confidence=valid
03 PROPOSE         action=route-A item=A parameter=setting-1
04 CHECK           grant=active preconditions=pass
05 DISPATCH        command=id-1 action=route-A
06 RECEIPT         command=id-1 status=accepted-by-controller
07 OBSERVE         item=A outcome=completed duration=7 seconds
08 OBSERVE         item=B sensor=entry confidence=valid
09 PROPOSE         action=route-B item=B parameter=setting-1
10 DISPATCH        command=id-2 action=route-B
11 OBSERVE         item=B outcome=completed duration=8 seconds
12 LENS_RESULT     completed=2 elapsed=15 seconds
```

For this illustrative completed-cycle window:

```text
throughput = completed cycles / measured cycle time
           = 2 / (7 + 8)
           = 0.133 cycles per second, approximately
```

This is invented arithmetic, not measured performance. A real throughput lens must define its time interval, overlapping work, missing outcomes and units; elapsed wall time is not always the sum of individual cycle durations.

### In-session adjustment

Give the session a bounded goal, such as increasing completed cycles per unit time **subject to** independent safety and quality limits. Suppose the machine has two manufacturer-approved settings, A and B. A candidate session rule could:

```text
1. Accumulate completed outcomes for the current setting.
2. If a declared minimum sample and quality condition are met,
   calculate the stated throughput lens.
3. Select the next setting only from {A, B} under the declared rule.
4. Record the decision and its supporting lens inputs.
5. Stop adjustment if evidence is insufficient or a limit is reached.
```

This is **session adaptation within a pre-approved action set**. It does not require modifying the kernel, rewriting controller code, or changing firmware. If the session is discarded, the next session starts without its tuning results unless the operator explicitly authorizes some separate persistence mechanism. Calling this recursive improvement is plausible only in the limited sense of repeatedly evaluating and adjusting during the session; improvement must be measured, not assumed.

## 6. Machine family II: sensing and a small learned world model

Now imagine a mobile manipulator or humanoid given a constrained task in a prepared space. It has sensors and a library of verified low-level skills. A small learned model may interpret speech or classify observations, but it is not granted unconstrained actuator authority.

```text
human task + current sensor input
                ↓
small perception / language model
                ↓
candidate objects, relations, uncertainty, and action proposals
                ↓
Stream session: identity, references, grants, state and lenses
                ↓
typed checks and a bounded skill request
                ↓
independent low-level and safety controllers
                ↓
new observation and attributed outcome
```

The model's output is a **proposal or observation**, not an automatically established fact. A candidate may say “object A is in region B” or “request skill C”; the system can record the model identity, confidence or uncertainty, timestamp, and supporting sensor reference where the profile requires them. A separate rule decides whether the evidence is adequate to act. An uncertain, stale, missing or conflicting observation is not equivalent to a confirmed negative.

The “world” reconstructed from a session is a **task-specific working model**: for example, a few known regions, objects, relationships, active skills, and outstanding uncertainties. It is not a complete model of the world. Sensor samples or summaries must be current enough for the proposed action, and physical feedback loops must operate at the rates their controllers require.

### How Stream might reduce the model's burden

The proposed division of work is:

- **Learned component:** interpret ambiguous language or sensor patterns and propose a limited set of structured candidates.
- **Stream rules and views:** maintain the session's known relations, declared constraints, prior outcomes, and operator commands; evaluate defined checks.
- **Controllers:** execute an authorized skill within physical limits and return feedback.
- **Human operator:** choose the mission, scope, available skills, interruption conditions, and escalation path.

This could reduce repeated high-level reasoning if structured rules and session views replace some model calls. It could also increase overhead: parsing, logging, replay, cross-checks, network transfer, and additional model calls may outweigh the savings. Whether the combined system uses less compute or energy, reacts faster, or performs more reliably than a strong baseline requires measurement on the same task and hardware.

Research such as [RT-2](https://proceedings.mlr.press/v229/zitkovich23a.html) explores vision-language-action models that translate learned knowledge into robot actions. [TinyVLA](https://arxiv.org/abs/2409.12514) explores smaller and faster manipulation models. Those works motivate comparison; they do not establish that Stream reduces the resources those systems require or replaces their capabilities.

## 7. A bounded “force identity” and what it can select

Assume a released Stream defines a stable 128-position coordinate and compatible operation contracts. A seven-bit position could select one of 128 categories; a complete command may also need phase, subject, object, kind, parameters, units, limits, authority and references.

One possible decision interface is:

```text
candidate = (position, device, target, parameters, evidence)

enabled(candidate, session) =
    recognized(position)
    AND authorized(actor, candidate, session)
    AND preconditions(candidate, current_view)
    AND evidence_is_adequate(candidate)
    AND within_declared_limits(candidate)
```

Each predicate must be defined by the chosen profile. A compact mask can accelerate some checks after the applicable masks and contexts are available. It does not establish that a sensor is correct, a person is out of harm's way, or a command is authorized in every scope. Nor is a valid coordinate a motor-control law.

The phrase **force identity** is a candidate name for an address that selects a relationship or act category. Its meaning must be bound to a versioned implementation and explicit operands; the number alone is not self-interpreting.

## 8. Human direction and operational boundaries

The proposed advantage for a human operator is that control can be expressed at several finite, inspectable levels:

| Control | Example of an operational effect |
|---|---|
| Goal | Set a bounded task and measurable outcome |
| Scope | Restrict regions, devices, objects or time window |
| Skill availability | Enable only a declared set of device skills |
| Limits | Set approved parameter bounds within the controller's certified limits |
| Authority | Grant, narrow or revoke who may request which action |
| Evidence | Require particular observations or freshness before action |
| Intervention | Pause or stop the machine and inspect the last known state |

For control to be meaningful, a change must reach the enforcement point in time. A human-facing “stop” in a log or network interface is not a substitute for a locally available protective stop where the hazard assessment requires one. Local control must define how it behaves on stale observations, log-capacity exhaustion, network loss, power loss, or an uncertain command outcome. NASA's guidance discusses protective measures including mechanical constraints, automatic shutoffs and emergency stops; applicability depends on the machine and environment. [NASA crew interfaces and robotics guidance](https://www.nasa.gov/reference/10-0-crew-interfaces-vol-2/).

## 9. What a session lens could do

A lens is a defined computation over a stated scope of evidence. It can produce a result for a person or for a bounded selection rule. It does not gain authority merely because it outputs a recommendation.

| Candidate session lens | Inputs | Output | Design issue |
|---|---|---|---|
| Activity | Ordered accepted/observed entries | Counts and transitions | Must separate command, receipt and actual outcome |
| Duration | Matched start/end observations and clock | Intervals, idle time | Open spans and clock quality need rules |
| Quality | Outcome measurements and expected criteria | Success and error rates | A missing observation is not a success |
| Resource | Energy or resource evidence with units | Consumption per outcome | Estimates and measurements must be distinguished |
| Grant | Current authorized scope and candidate action | Allowed, refused or unresolved | A mask alone cannot replace all context |
| Adaptation | Versioned goal, outcomes, bounds and evidence | Next bounded setting or no recommendation | Feedback must not silently widen authority |

These lens families are illustrative applications of Stream's lens methodology. The project register names families such as Burroughs, Bundy, Frick and Pacioli, but does not claim that every robotics lens above has already been implemented. The proposed Regeneration family is expressly research-stage in that register.

## 10. What “forgetting” gives and takes away

Session disposal could reduce retained task history and make each run's scope easier to understand. It also gives up useful information. A machine that does not retain prior task histories cannot learn from them during a future run unless something else retains and supplies that information.

It also cannot reconstruct an unrecorded condition from a log that has been discarded. Persistent maintenance records, calibration changes, cumulative wear, audit requirements, unresolved incidents, and obligations to other systems therefore need explicit treatment. An operator may choose strict session forgetting for some tasks and authorize a separately governed maintenance or incident record for others. Those are different retention policies and should not be conflated.

A model with fixed weights can still embody prior training, even if its session-specific context is erased. A robot can also encounter physical changes caused by earlier activity. Thus a machine may begin with **no prior session log** while still operating in a world and on hardware shaped by the past.

## 11. Engineering limits and comparison to alternatives

An honest assessment compares the complete system, not just the size of one field:

```text
total cost = kernel and controller
           + active log storage or host service
           + working baskets and lens state
           + sensor processing and any model inference
           + communication, checks and human intervention
```

Measure at least:

- Peak and average device RAM; nonvolatile storage and firmware footprint; host memory and storage if used.
- Log bytes per observation, decision and outcome, including shared declarations and references.
- Worst-case and percentile decision latency; low-level control-loop deadlines; data freshness.
- Energy per accepted outcome, including host and communication energy when measurable.
- Task completion, quality failures, missed or unsafe conditions, false refusals, and recovery time.
- Operator interventions, time to narrow or revoke authority, and behavior on lost connectivity.
- Session-end data remaining on every participating device and service, with a stated verification method.

Compare the same physical task, hardware, sensors and safety envelope across: a conventional controller; Stream with the same fixed repertoire; a model-led system; and a small-model-plus-Stream system. Separately measure a full-replay implementation and an incremental-view implementation. Session length and number of distinct objects must vary, or memory and replay costs can be hidden by a short demonstration.

Lower model call counts, shorter messages, or fewer database queries are intermediate measures. They do not alone show lower total compute, stronger control, or improved task performance.

## 12. A research program

**Experiment 1 — deterministic simulator.** Implement a small simulated fixed-repertoire machine with a volatile session log, a replay-only reader, an incremental basket, a throughput lens, and bounded two-setting adaptation. Check that replay and incremental views agree; replay dispatches no effects; capacity and missing-observation cases have explicit outcomes.

**Experiment 2 — session destruction and restart.** End a session, clear the declared volatile state, and start another with different simulated environmental conditions. Confirm that the new task state does not depend on the prior log, and identify every component that retains data. Simulate interruption between intent, dispatch, receipt and observation.

**Experiment 3 — small-model proposal layer.** Add a small perception or language component that emits structured candidates with uncertainty. Compare model calls, latency, energy, task success and refusals against a model-led baseline. Feed ambiguous and stale observations and check that the rule layer returns unresolved or requests new evidence where defined.

**Experiment 4 — hardware-in-the-loop.** Replace only the simulated controller with a supervised, bounded device or digital twin interface. Test protective limits independently, link loss, sensor dropouts, repeated command IDs, and operator stop. Advance to physical deployment only under the applicable device-specific engineering and risk process.

**Experiment 5 — controlled scale study.** Increase session duration, entry rate, and number of active references. Compare prefix replay, incremental views, bounded windows and host-carried sessions. Report the complete system cost and any loss of reconstructibility.

## 13. Closing hypothesis

A future Stream implementation could provide a machine with a temporary, inspectable operating world: a current session of observations, relationships, permissions, actions, results, and measurements, interpreted by a small set of shared operations. Pre-programmed machines could use it to coordinate and adapt their existing capabilities. Sensor-equipped machines could use it to connect uncertain learned proposals to explicit human-directed rules and bounded control.

The possibility is compelling because it puts the **relationships around an action** into a form that can be calculated and inspected. Its practical value depends on the details: the kernel and device contracts, the completeness and freshness of evidence, the cost of views, the treatment of physical effects, and the discipline of session termination. Those details are the work of the proposed research program.

## Appendix A. Relevant Stream source map

- [Stream initialization white paper](STREAM-initialization-white-paper.md): candidate seed, relation positions, baskets, sidecars, act directions and context axes.
- [Master initialization workbook](../artifacts/stream-init-ledger.ods): especially Synthesis lineage, Relation calculator, Fields and acts, Frame fold paths, Context construction, and Baskets and sidecars.
- [Lens register](https://github.com/babbworks/stream/blob/main/spec/lenses/README.md): lens families, inputs, method identity and evidence requirements.
- [Relativity of data](https://github.com/babbworks/stream/blob/main/design/stream/relativity-of-data.md): log, fold, views and computational costs.
- [People and agents](https://github.com/babbworks/stream/blob/main/design/stream/people-and-agents.md): proposal, approval, dispatch, receipt, observation, acceptance, and replay without external effects.
- [Unfolding kernel](https://github.com/babbworks/stream/blob/main/design/stream/unfolding-kernel.md): guarded transitions and declared prerequisites; research proposal, not a released implementation.
- [Relations and matrix](https://github.com/babbworks/stream/blob/main/design/stream/relations-and-matrix.md): candidate in/is/may/to contracts and 128-coordinate proposal.

## Appendix B. External research and provenance

- Zitkovich and colleagues, [“RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control”](https://proceedings.mlr.press/v229/zitkovich23a.html), 2023: an example of the end-to-end model-led approach used here as a comparison.
- Wen and colleagues, [“TinyVLA: Towards Fast, Data-Efficient Vision-Language-Action Models for Robotic Manipulation”](https://arxiv.org/abs/2409.12514), 2024: research into a more compact model family, not evidence of the proposed Stream integration.
- Fowler, [“Event Sourcing”](https://martinfowler.com/eaaDev/EventSourcing.html), 2005: reconstruction and the challenge of replay with external effects.
- NASA, [“Crew Interfaces: Automated and Robotic Systems”](https://www.nasa.gov/reference/10-0-crew-interfaces-vol-2/): examples of protective measures for robotic systems, not a substitute for a device-specific assessment.
- Lamport and Merz, [“Auxiliary Variables in TLA+”](https://arxiv.org/abs/1703.05121): a formal comparison for adding tracked state to a specification, not a claim that Stream sidecars are identical.

Sources and claims were consulted for this speculative paper on 5 December 2026. No experiment in this paper has been run, and the worked session numbers are invented for explanation.
