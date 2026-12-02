# Bundy projection experiment

A narrow experiment over the pinned Python v0.1b lab reader; **not a versioned Bundy method, a production implementation, or a general v0.1b compatibility claim**. It exercises the synthetic-data lab's hand-worked and larger fixtures. It does not use Workwarrior as a compatibility target.

## How the trace works

1. The reader replays the selected prefix (or whole supplied log) with its policy and resolves accepted items, actor, subject, time and end targets. The full log digest, selected position and (when selected) prefix digest identify this experiment's input. The optional `--prefix` selects a supported earlier single-journal position.
2. The adapter selects `is` begin items with body property `activity`; it pairs accepted ends by the reader's resolved target position. The activity property is a synthetic-fixture convention, not a universal mapping of STREAM work.
3. Completed intervals are clipped to a required half-open window. A caller may filter actors **after pairing**. Completed totals sum runs, union per actor, union globally and sweep endpoints for peak. Endpoints at the same instant sort end before begin.
4. Live unmatched begins are reported separately with their age at an explicit evaluation instant. Non-live unclosed begins, mismatched actors or subjects, and negative durations are excluded with a reason. Open work does not establish process liveness, effort or productivity.

For partial replay the adapter rejects batches and refusal framing, and excludes framing after the selected position. The adapter reports integer-second times and rejects missing/non-integral times. Evaluation must not precede any accepted evidence in the selected prefix; this guard prevents presenting future knowledge as a historical result. It refuses logs containing journaled refusals rather than silently including or hiding them. It does not model multiple journals, corrections, unavailable actors, general clock compatibility, failures as anomalies, or dynamic refresh. It loads the whole file and replays the selected prefix; no cache, resource budget, incremental state or benchmark is claimed. A retired open is excluded, not treated as a successful end.

## Run

From this STREAM lab working tree (times are Unix seconds):

```sh
python3 experiments/bundy-projection/bundy.py experiments/bundy-projection/fixtures/answer-key/case.stream --from 1767225600 --until 1767225720 --evaluation 1767225720
```

Optional `--actor actor:agent` narrows results; it can be repeated. The JSON output includes intervals, open spans, exclusions, measures and basis. A saved filter, output schema and user-facing dashboard are still design questions.

## Evidence and limits

The hand-worked fixture yields run time **130 s**, actor time **130 s**, wall coverage **90 s**, peak **3**, and the open machine span age **40 s**. Tests verify its source positions, window clipping, actor filtering, same-actor overlap, and adjacent interval endpoints. They also replay the mixed workload (1,107 completed, 93 open) and handoff workload (600 completed); those tests check counts and basic inequalities, not every derived duration against an independent oracle. On the mixed dataset the experimental totals are 2,011,805 run-seconds, 1,762,860 actor-seconds, 287,858 wall-seconds and peak 18. These values describe only this fictional generated selection.

The fixture copies originate from the synthetic-data lab `2026-12-01-mixed-synthetic-stream-workload-codex`; source and copy log SHA-256 values are shown below. The hand-worked answer and public-data provenance remain in that lab. The data lab and Bundy lab are both uncommitted drafts on the same local branch; the data lab is not a published base dependency.
bd3418f9d492a9d39ff84ba303a05f36d2c8745f65cd2c75510a23878c96b46a  experiments/bundy-projection/fixtures/answer-key/case.stream
af17098c01fbf2d7d5c9b0cf0525f51eb099fe7687cab761ac3d61699c84a6f6  experiments/bundy-projection/fixtures/mixed/workshop.stream
76a31832e566fc7923037b3e9e5311190cfc23545941607fc2eb32c199681bc6  experiments/bundy-projection/fixtures/handoffs/case.stream

## Design analysis

See [reader contract, prefix evidence and composition](design-notes.md). Run the optional local exploratory resource observation with `python3 experiments/bundy-projection/baseline.py`; this is not a benchmark.

## Incremental experiment

See [incremental notes](incremental-notes.md) for the restricted update path, supported inputs, equivalence checks and limits. `compare_incremental.py` records one local repeated-query cost observation; neither this experiment nor its output is a production performance claim.
