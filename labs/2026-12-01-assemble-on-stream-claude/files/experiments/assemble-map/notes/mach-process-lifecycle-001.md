# Mach child-process lifecycle and the c98/c99 candidate

**Source basis:** locally inspected Mach source revision `ea804d6`, branch
`codex/assemble-agent-activity-capture`; files `lib/mach_exec.py` and
`tests/test_run_records.py`. This is a source inspection, not a test run in the
Mach repository and not an observed production trace.

The source creates a UUID for each provider child process nested under a Mach
Run. Its local activity events distinguish `agent.process.started`,
`agent.process.completed`, `agent.process.failed`, and
`agent.process.launch_failed`. The actor is the provider CLI tool. The event
also carries the Run reference, activity reference, observation basis, timing,
exit code and output-capture limits. These fields describe collector
observations; they do not authenticate the individual human who initiated the
Run or prove what the provider did beyond the observed process boundary.

The existing c98 START / c99 FINISH candidate remains plausible only for this
child process: both preserve their complete encoded nature, `world · substance
· fact · self · is`, and differ only in D (`into` / `out of`). The subject is
the process itself; the parent Run is a separate operand. A launch failure has
no observed started process, so it cannot be represented as c98 followed by
c99. A started process that exits nonzero can still reach c99: FINISH says the
process ended, while exit outcome remains separate. Neither verb can stand for
business success, accepted evidence, or the outer Run's lifecycle.

The implementation makes activity capture best-effort. If appending either
event fails, provider execution still returns its observed result and Run
metadata marks activity capture unavailable. Therefore absence of c98/c99
records is not evidence that the process did not start, is still running, or
completed successfully. These records alone cannot serve as an authoritative
execution gate or complete audit. Any stronger contract needs a durable
recorder result that participates in Run completion semantics.

### Genero implications

- Keep native Run state, child-process lifecycle, Digest receipt, and review as
  distinct subjects and contracts.
- Preserve all six bit facets on every positioned record. The useful labels
  `START` and `FINISH` do not license changing their coordinates or treating
  D as phase. Phase stays separately represented.
- Keep source/tool attribution distinct from authenticated `for` identity,
  `rec` authority, and Register ownership.
- Model missing activity capture as an explicit uncertainty or recorder-health
  fact through a separately earned position; do not infer it from absent
  START/FINISH rows.

The source's local activity JSONL is Mach's local telemetry store, not a Stream
log or an existing Genero Pack. The study does not recommend migrating it
without deciding recorder durability, ownership, authority, and recovery.
