# Current Dispatch → Mach Run → Digest contract

## Scope and source versions

This is a current-source reconciliation of the Run/process attribution work,
not a live provider run or a Stream integration. The inspected sources are
MAKE `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c` and Mach
`c8f1e90217ca46e9056ca3554650118e9658758b`; after `git fetch origin`, both
local `main` refs matched `origin/main`. MAKE has two pre-existing local
documentation edits, but no service code was changed. Stream's `origin/main`
remains `0a26d6c25a8579cb57e16969f0564df8c49bc1f6`; the proposed 128-position
table remains the candidate baseline used by this lab.

## What the current source actually binds

| Boundary | Current source behavior | What it establishes |
|---|---|---|
| Frozen Dispatch and route | MAKE verifies the pinned `route.json` and frozen Dispatch hash. Route submission writes a pending marker, invokes `mach run`, then stores the actual returned Run ID, Dispatch ID, route hash and requested executor in `mach-receipt.json`. An existing receipt replays; an unresolved pending marker blocks blind resubmission. | The operation identity and requested assignment are stable across submission/recovery. |
| Before-run approval | `regional_route.approval` reads the actual Mach status for the receipt's Run ID and checks Dispatch/route hashes, machine, writer, selected and actual tool, work folder, brief, status `running`, approved `before-run` gate, and approval timestamp. It explicitly returns a current observation, not a distributed lease or persisted review record. | A strong current gate check tied to one Run and frozen route; not a durable Stream claim by itself. |
| Mach Run status | Prompt Runs pass through `queued`, possible `waiting-approval`, then `running` before tool availability is checked. They can fail or wait for outward/apply approval after the model call. MAKE handback maps `running` and `waiting-approval` to the same Assembly status. | The outer Run is a multi-stage workflow object; `running` is not proof that a provider process started, and handback is intentionally lossy. |
| Provider invocation | `exec_ai` sets `actual_tool` and `tool_command`, writes `agent_start`, then calls `tee_exec`; after it returns, it writes `agent_end`, elapsed time and transcript. `tee_exec` starts a subprocess with `Popen`, but catches `OSError` and returns 127 without a process. It does not persist the child PID or a unique invocation/activity ID. Flow Runs can call `exec_ai` for multiple AI steps, overwriting the same Run-level `agent_start`/`agent_end` keys. | Tool-attempt metadata and output transcript; not a durable process-instance identity or event stream. Even a timestamp pair can bracket a failed spawn attempt. |
| Return and Digest | `regional_route.receive` verifies the frozen Dispatch and returned manifest before durable copy. `pipeline.receive` binds the Digest to Dispatch ID/hash, result manifest/hash, status and output files; it may also verify a sealed execution report and temporal audit. MAKE `execution.validate_report` checks the canonical report, Dispatch hash, hash-chained task/action journal, linked artifacts and evidence limits, but the report does not contain a Mach Run ID or provider-process ID. Digest review separately pins `reviewed_sha256`. | Byte/integrity, task-action accountability and Dispatch binding, then review freshness. The current Digest does not bind the actual Mach Run ID, its approval observation, a child-process ID, or per-step Mach invocation evidence. The sealed execution report is valuable independent provenance and should remain distinct from Mach process attribution. |
| Handback | MAKE handback joins runs through an `as:<ID>` tag and copies the latest Run ID/status/machine/tool/actual-tool into the Assembly record. It does not connect that Run to the returned artifact manifest or Digest. | A useful status/result lookup, not end-to-end process provenance. |

Source paths: MAKE `assembly/regional_route.py`, `assembly/pipeline.py`,
`assembly/execution.py`, `assembly/handback.py`; Mach `lib/mach_exec.py` and
`lib/mach_runs.py`.

## Effect on the 128-position composition

The latest candidate positions still have these fixed natures:

| Position | Candidate interpretation | Fixed nature | Current assessment |
|---|---|---|---|
| c98 START | One provider invocation begins | `world/substance/fact/self/is/into` | Not earned by `Run.status=running` or `agent_start`; the source has no persisted process identity or successful-spawn event. A future mapping must name one invocation subject and establish its owner/actor. |
| c99 FINISH | That same provider invocation ends | `world/substance/fact/self/is/out of` | Candidate only. It may mean process termination with success or failure, never business success or Digest acceptance. It must pair with c98 on the same invocation and preserve outcome separately. |
| c64 CAPTURE | A returned artifact arrives at a boundary | `world/sign/fact/self/in/into` | Plausible for a verified arrival, but does not by itself attribute the bytes to a particular Run or process. The known v0.1b `records` polarity gap remains documented separately. |
| c2 CREATE | Digest's service-owned manifest identity | `frame/sign/fact/self/is/into` | Can identify the exact Digest manifest/hash; it does not prove provider provenance. |
| c66 JOURNAL | Reported fact about the Digest/manifest | `world/sign/fact/self/is/into` | A source-reported observation; it remains distinct from c2 and requires the service contract to bind its hash to the Digest. |
| c10 ATTEST | Review claim on the exact Digest revision | `frame/sign/fact/other/is/into` | The current MAKE review pins `reviewed_sha256` and is separate from factual truth or process attribution. |

c98 XOR c99 = 1, so D alone changes; their other five axes and subject must
remain constant. The current code does not yet supply enough per-invocation
evidence to assign those coordinates to the native Run or to a child process.
The old synthetic `run-digest-attribution-001` test uses Mach `ea804d6` event
shapes as a **future target contract**, not current Mach behavior. Its
`activity_ref` and process-event mutations remain useful requirements, but
must not be described as present telemetry.

## Operation-contract comparison

| Contract field | Current Run/Dispatch/Digest evidence | Remaining Genero requirement |
|---|---|---|
| Stable identity | Dispatch ID + frozen route hash; actual Mach Run ID in route receipt | Carry the Run ID and route hash into the Digest/provenance envelope instead of relying on nearby files or tags |
| Exact inputs | Frozen Dispatch, return manifest hash, result file hashes, optional execution-report and temporal-audit hashes | Bind those hashes to the same Run and invocation that produced the return |
| Actors and authority | Requested actor/tool/machine, Mach writer, native before-run approval timestamp; no persisted approver identity in inspected Mach code | Authenticate human approver, service recorder and executor separately; do not treat selected tool name as a process identity or Stream grant |
| Effect evidence | Mach calls a local tool subprocess; MAKE verifies returned bytes and execution report | Persist successful process creation, unique Run-step/invocation identity, terminal event, tool, outcome and trusted recorder; retain byte-verified-but-unattributed as a valid partial result |
| Receipt and recovery | Route submission receipt is idempotently replayed; receive is immutable per Dispatch attempt and refuses changed arrival under that attempt | Canonically bind invocation proof and returned hashes into the Digest; missing/corrupt process evidence must not become a fabricated c98/c99 pair |
| Review and downstream composition | Digest acceptance is separate and pins exact `reviewed_sha256`; Join proposal/release gates follow later | c10 review of a Digest must not upgrade its provenance grade; J1/S1 still need their own exact proposal/baseline/plan guards |

## Design consequence

Keep four subjects distinct: the frozen Dispatch, the outer Mach Run, each
provider invocation, and the returned artifact/Digest. The System operation
contract should carry explicit correlations across them. For a future
substance-level c98/c99 claim, Mach would need a unique invocation identity,
positive process-start evidence (not only a timestamp written before
`Popen`), terminal evidence for the same invocation, the actual tool, a
separate success/failure outcome, and a defensible owner/actor mapping for
O=self. Multi-step flows need per-step invocation records rather than shared
Run-level timestamps.

Until then, report the strongest supported state as **Dispatch-bound and
byte-verified; provider-process attribution unresolved**. The Digest may be
reviewed and accepted under its own content contract, but that does not prove
which process produced its bytes. A Lens can state that distinction from
recorded evidence; a View may separately show live Mach status with source and
observation time. Neither should synthesize a missing process event.

No new coordinate mapping is adopted here. Native Run lifecycle remains
unpositioned, c98/c99 remain candidates for a narrower observed invocation,
and Reader architecture remains deferred.

## Evidence references and limits

- Current MAKE source at `f670eb4`, Mach source at `c8f1e90`; both fetched
  `origin/main` refs matched those local revisions during this inspection.
- Existing source-grounded synthetic target-contract trace:
  `traces/run-digest-attribution-001/results.json`, pass
  `20261204T031733957992Z`; it tests future event-correlation requirements,
  not the current source implementation.
- Current candidate Run lifecycle assessment:
  `notes/run-lifecycle-position-assessment-001.md`.
- Current Digest/Join Reader composition:
  `notes/digest-join-reader-001.md`, pass
  `20261204T053936203859Z`.
- This reconciliation is source inspection only. No live Mach Run, provider
  process, returned artifact, or MAKE service was executed.
