# Mixed synthetic workshop workload

A deterministic **fictional** workload for STREAM reader and lens research, not real telemetry and not a conformance suite. The checked-in `data/workshop.stream` is a v0.1b log with a companion policy and manifest. It was generated and replayed with the Python lab reader in this checkout; that reader targets its own pinned draft copy, so acceptance does not establish conformance to later spec revisions or other implementations.

## Scenario

A seven-day mixed workshop has six human operators, twelve agents and eight machines; each is a fictional root principal under a deliberately permissive profile. Jobs represent inspection, planning, machining, review, debugging, testing, delivery or reconciliation. Independent randomly selected actors and bursty day-shift times give overlapping work and quiet periods. Each job gets queue entry and exit, a begin, an optional end, a tool label, a progress-like value and a status. Some jobs also include synthetic credit flows. Every thirteenth begin remains open. A small fraction of ended jobs report failure.

The labels are scenario metadata recorded through `is` relations; they do not prove real tool execution, agent intelligence, machine activity, productive intensity, queue causality or physical units. The simulated progress values and credits are not calibrated measurements. The actors do not yet delegate or communicate, and all are roots: this is not a realistic permissions or authority workload. The timing distributions are illustrative, not inferred from external traces. “Open” here is relative to the end of this generated log, not necessarily open at every intermediate prefix.

The queue records model entry into and withdrawal from a queue: the withdrawal cites the entry. Activity ends cite their begin. The file contains unrelated state and resource records as well as activity boundaries. There are no intentionally invalid/refusal lines, late arrivals, multi-journal clocks, corrections, nested spans or sampled resource quantities in this version. Those need separately declared scenarios, not invented claims.

## Reproduce

From the STREAM checkout root:

```sh
python3 experiments/mixed-workload/generate.py --out experiments/mixed-workload/data --seed 20261201 --jobs 1200
```

The seed and job count may be changed to generate another instance. The generator uses the Python reference reader to encode and submit each entry, stops on any refusal, and then reopens the written file with a fresh reader and its companion policy. The manifest reports the count, SHA-256, scenario parameters and replay result. The genesis references the reader's own kernel descriptor; do not silently substitute another implementation or policy. For a lab evidence run, invoke the generator through `record.py lab test`.

## Lens coverage and boundaries

| Lens or family | What the artifact can support | What it does not establish |
| --- | --- | --- |
| Burroughs, Hollerith | Ordered entries, timestamps, actors, subjects and address references | Production ingest ordering or multi-recorder order |
| Bundy, Board | Linked begin/end, overlap and intentionally open begins | A normative Bundy mapping, liveness or real work intensity |
| Frick, Baldwin | State and property changes on subjects | General versioned snapshots or recursive field deltas |
| Pacioli | Synthetic credit movements | Real financial transactions or externally grounded valuation |
| Felt, Dey, Cooper, Sessions | Event-time distributions and time gaps | True resource rates, signal ground truth, timezone transitions or empirically realistic human schedules |
| Erlang | Queue membership entry and linked withdrawal | Complete real queue/scheduler semantics or known distributions |
| Grant, Shewhart | Candidate derived series and variation experiments | A declared metric, control baseline or statistical ground truth |
| Gantt, Regeneration | Only speculative exploratory inputs | Commitments, outcomes, adaptive-state measurements or valid method evidence |

## Next extensions

Develop independently checked expected results and known small cases; diversify modelled roles and delegation; add tool/machine telemetry with declared units, human handoffs, corrections, malformed and refusal fixtures, multi-journal order and late evidence, realistic queue contention, calendar transitions, and scale tiers. Keep incompatible or intentionally invalid scenarios separate. External observations can inform distributions only with explicit provenance, access, licensing, privacy and mapping review.

## Hand-worked and handoff cases

See [fixture suite](cases/README.md), including the [hand-worked answer key](cases/answer-key/answer-key.md). The separate `cases/handoffs/case.stream` models 150 linked-in-the-narrative human/agent/tool/machine episodes (2,327 accepted entries), including failure outcomes and paused/resumed status labels. Parent and assignment properties are text assertions, not validated delegation. `verify_edges.py` probes a refused end and a retire on separate in-memory copies; multiple journals and late records remain unimplemented scenarios. See [public-sample](public-sample/README.md) for a small MIT-licensed external process-event example and its comparison; no external events were converted or used for calibration.
