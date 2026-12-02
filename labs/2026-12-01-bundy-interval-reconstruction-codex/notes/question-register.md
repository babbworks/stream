# Bundy lab question register

This is the working queue for the lab. IDs stay stable as questions evolve. **Open** means unresolved; **Exploring** means an approach has been proposed or examined; **Resolved** requires an evidenced answer and, where it changes a version or state, the owner's decision. A finding or experiment does not by itself approve a method. Update the attempt/evidence and next step as work progresses; preserve superseded answers in notes.

## Meaning and evidence

| ID | Question | Status | Attempt or current understanding | Next step |
| --- | --- | --- | --- | --- |
| BQ-01 | Which STREAM acts and subjects qualify as work for a Bundy query? | Open | Selection must be explicit; begin/end alone does not establish the user's intended scope. | Trace real v0.1b records and propose selection semantics. |
| BQ-02 | How are begin and end paired and scoped for each supported spec? | Exploring | v0.1b says an end cites an in-progress begin. Reader mappings, rather than Workwarrior identity conventions, govern compatibility. | The hand-worked fixture pairs begin positions 4, 6 and 8 with reader-resolved ends 11, 13 and 10; see the projection experiment. Generalize the mapping beyond its `is`/`activity` selection. |
| BQ-03 | How do replay prefix, corrections, refusals and `retire` affect eligible boundaries? | Exploring | Fixed single-journal prefixes demonstrate open-to-closed behavior; the adapter excludes retired begins and refuses refusal framing or batches. | Specify corrections, safe batch boundaries and refusal evidence. |
| BQ-04 | Which clock, resolution and comparability rules apply? | Open | The result must identify its time basis; incomparable boundaries cannot produce an exact duration. | Specify clock mappings and failure cases. |
| BQ-05 | How is the actor chosen when `rec` and `for` differ, an actor is missing, or boundaries disagree? | Open | Recorder and actor are distinct in v0.1b. | Define attribution and unknown-actor outcomes. |
| BQ-06 | How do duplicate starts, orphan ends, negative and zero durations recover? | Exploring | The draft excludes ambiguous pairs; a Rust predecessor uses another recovery. Neither is a decision on the new method. | Specify recovery and address-level fixtures. |
| BQ-07 | How are open spans reported, including evaluation before begin and later arrival of an end? | Exploring | The draft separates open spans from completed totals; an evaluation instant is needed for age. | Specify time basis, result states and examples. |
| BQ-08 | How are incomplete logs, missing boundaries and unknown time presented without implying certainty? | Open | Exact arithmetic does not make recorded evidence complete. | Specify result status and provenance. |

## Live use, selection and composition

| ID | Question | Status | Attempt or current understanding | Next step |
| --- | --- | --- | --- | --- |
| BQ-09 | How can a dashboard show actors and agents with work underway at a chosen replay cutoff? | Exploring | Open begins can be displayed as recorded in-progress work, with cutoff and age; this does not by itself establish current liveness. | Define result shape, refresh and stale/unknown states. |
| BQ-10 | How should live refresh, historical prefixes, late evidence and explicit evaluation time interact? | Exploring | Prefixes 9, 11 and 15 produce distinct results with explicit evaluation and prefix digest. Late evidence and dynamic refresh are untested. | Specify late evidence, freshness and multi-journal cutoffs. |
| BQ-11 | Which common filters and Bundy-specific controls belong to the query? | Exploring | Candidate shared controls include prefix, window, actor and object; Bundy may add interval status or overlap. These are proposals, not an exhaustive set. | The experiment filters actor after pairing and clips to a window; distinguish further pre-pair eligibility, post-pair and display controls. |
| BQ-12 | How can a user save a narrowed lens and reproduce it? | Open | A saved view needs method identity, parameters and policy for fixed versus moving cutoffs; publication is a separate act. | Specify a portable saved-view descriptor and ownership. |
| BQ-13 | What would “intensity” measure, and does it require composition with another lens? | Exploring | A separate tool-call-rate example exposes alignment, attribution and missing-data decisions; event rate is not effort or productivity. | Define one signal and independently check time-alignment fixtures. |
| BQ-14 | How should lens dependencies and combined results identify methods, evidence, gaps and incompatible time bases? | Open | Composition should name exact upstream methods and their input basis; shared evidence is not independent confirmation. | Work a Bundy plus activity-signal example. |

## Scaling and operations

| ID | Question | Status | Attempt or current understanding | Next step |
| --- | --- | --- | --- | --- |
| BQ-15 | What are the time, memory and I/O costs as records, open intervals, actors, machines, windows and dashboard viewers grow? | Exploring | A recorded local full-replay observation measures warm latency and Python allocation peaks for three synthetic sizes, not RSS or a scale model. | Measure independent constrained workloads, RSS, I/O and concurrency. |
| BQ-16 | Which state can be updated incrementally and how do late data, corrections or a different prefix invalidate it? | Exploring | A restricted adapter matches full replay at every small-case position and sampled larger prefixes; unsupported transitions block output. Both paths share reader and aggregate code. | Extend to batch boundaries, corrections, late evidence and independent oracles. |
| BQ-17 | What may be cached, shared, evicted or recomputed without changing the answer? | Exploring | Candidate incremental state retains all reader data and recomputes aggregates; it is not yet a bounded cache. | Define immutable identity, safe invalidation, memory budgets and eviction tests. |
| BQ-18 | How should constrained readers bound memory and handle resource exhaustion or partial results? | Open | Budgets and explicit incomplete/unsupported states are candidates; silent truncation is not an exact result. | Design limits, spill/recompute choices and result signaling. |
| BQ-19 | How should multiple dashboards reuse work, throttle refresh and avoid contention without hiding staleness? | Open | Shared intermediate state and coalescing are candidates, subject to compatible bases and access boundaries. | Measure concurrent workloads and define freshness controls. |
| BQ-20 | What benchmark and correctness evidence are needed for one device through hundreds of machines? | Open | Use representative distributions and measure memory, CPU, I/O, latency and correctness; machine count alone is not a workload model. | Two synthetic workloads now exercise counts and invariants; establish independent oracles, resource budgets and representative benchmarks. |

## Reusable lens design practice

| ID | Question | Status | Attempt or current understanding | Next step |
| --- | --- | --- | --- | --- |
| BQ-21 | Which design questions and controls generalize across lenses, and which are method-specific? | Exploring | See [candidate lens design template](lens-design-template.md); it is a working checklist, not an adopted standard. | Apply it to Bundy and revise when a second lens tests its generality. |
| BQ-22 | How should a reader record method versions, dependencies, parameters, evidence and conformance? | Open | The lens register proposes explicit compatibility and versioned methods. | Connect a filled Bundy template to fixtures and a reader result. |
