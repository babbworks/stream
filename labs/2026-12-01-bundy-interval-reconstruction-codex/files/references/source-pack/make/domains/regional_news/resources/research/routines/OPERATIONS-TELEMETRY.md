# Native research operations observer

NA-366 / NA-367, 2026-11-05. Optional supervised local integration, not an autonomous scheduler or final Mach handoff.

Set `NA_OPERATIONS_CONNECTION` to an external credential-free connection JSON, then use native `harness init/reserve/finish/checkpoint/repair/close --apply` commands. Preview each action first. The post-command observer reconciles native WW attempts and source observations, six/task-count Taskwarrior mirrors, sparse jrnl checkpoints and owned live Timewarrior intervals. Source research and review semantics remain with MAKE.

Connections name `operations.command`, external `operations.store`, explicit organization/instance/profile scope, an actor label, optional `tools.command/base/profile`, coordination_root and timeout. The dedicated WW resource profile must already be configured; the observer must not borrow personal task/time/journal state. No credentials or real connection file belongs in this repo.

The run's parent needs `operations-binding.json` linking the actual delivered ABC work result, WW assignment, Dispatch ID and exact Dispatch manifest SHA256. Enrollment starts an actual WW attempt. Actions reserve before web work. Successful execution is an unreviewed return, not accepted evidence. Task completion reflects the terminal execution checkpoint; a separate review task reflects native digest status.

## Recovery

A native command can commit before its observer fails. Its output then says `pending-reconciliation` and retains telemetry/pending.json. Stop new source actions, reconcile using the same configuration and stable keys, and never repeat a committed research action:

```sh
regional-news telemetry sync RUN --connections CONNECTION.json --mode live
regional-news telemetry sync RUN --connections CONNECTION.json --mode live --apply
```

Observer config/mode are hash-pinned. Local receipt loss recovers original provider receipts. One timing profile refuses concurrent source actions or stopping another work item's timer. Direct Python harness API calls do not run the CLI observer automatically; use the native CLI or explicitly sync after a committed API operation.

Historical closed runs can be imported with `--mode reconstructed`: preserve original source event times and current import times; create no invented historical Timewarrior intervals. A completed run cannot first enroll as live. Simulation projections stay offline and cannot apply to the real store. Ledger/report tampering refuses projection. This increment attributes the supervised source actor as agent:codex; qualify configurable source actor attribution before using the bridge for another executor.

## Meaning of measurements

Queries/pages remain externally reported declarations. Harness minute charges are estimated effort. Timewarrior intervals and source boundary intervals measure elapsed time including waits, not proven attention or productive effort. Current source/native events retain distinct method identities.

Bundy `source-activity-intervals/v1`, Board `source-open-activities/v1`, Frick `source-state-transitions/v1` and Baldwin `source-snapshot-deltas/v1` explicitly project source observations. Other inventor methods retain their native meanings; generic synonyms do not replace them. `recorded_before` is an exclusive knowledge/import cutoff, separate from occurrence/as_of time. Source state never becomes native approval authority.

```sh
regional-news telemetry report --connections CONNECTION.json --out NEW-REPORT
regional-news telemetry report --connections CONNECTION.json --out NEW-REPORT --apply
```

Reports preserve methods and hashes; they do not independently certify mathematical validity or adopt method changes. Research outcome comparisons separately read source packets, exact review decisions, duplicate suggestions and usage. Different windows, allowances, source strategies or review stages prevent a controlled causal quality claim. No regional vitality or complete recall follows from event counts.

Actual qualification: historical DP-0013/14/15 imported reconstructed; live DP-0017 completed as unreviewed DG-0013 with six task mirrors, twenty-five real intervals and no orphan timer or pending observer. Final Mach contracts, cross-host leases, recurring execution and broader browser lens controls remain pending.
