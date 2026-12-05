# Run, process, return, and Digest attribution

**Question:** Can the current Assemble handoff substantiate a source claim from
the exact provider child process through the returned artifact and Digest?

**Source basis:** MAKE `f670eb4` (`assembly/regional_route.py`,
`assembly/pipeline.py`, `assembly/handoff.py`, `assembly/execution.py`); Mach
`ea804d6` (`lib/mach_exec.py`, `tests/test_run_records.py`). This compares
source contracts; it is not a live run, integration test, or Stream
implementation.

## What the source currently binds

MAKE freezes a Dispatch and route. The route names an executor `tool`,
`machine`, and `actor` (`agent:<tool>`). Mach submission stores the actual Run
ID, Dispatch ID, route hash, and requested executor. Before work starts,
`regional_route.approval` re-reads native Mach status and checks the exact Run,
machine, writer, requested and actual tool, work folder, source brief, and
active before-run approval. This is a substantial execution gate, but it is a
pre-execution observation of the native Run.

Mach then emits child-process activity with a Run reference, unique activity
reference, `provider_cli` tool identity, and `system_observed` basis. START
and terminal events share those references. A launch failure has no started
child process. Activity append failure sets capture unavailable but does not
change the provider result.

MAKE's later route `receive` validates the returned result against the frozen
Dispatch and verifies hashes of the referenced files. `pipeline.receive`
creates a Digest bound to the Dispatch and result-manifest hash. Its Digest
does not carry the Mach Run ID, activity reference, or process-event IDs, and
`receive` does not re-read the Mach activity log or reconcile the event's
`run_ref`/`activity_ref` against the return. The existing chain therefore
proves assignment and returned-byte integrity, but does not prove which child
process produced those bytes. The handoff asks the operator to report the Run
ID and worker report hash; that prompt instruction is not itself a persisted,
validated event-to-artifact binding.

The current Digest remains useful as an integrity receipt. Its limits should
not be hidden by a c98/c99 pair or a `src` label. A returned, hash-valid
artifact may be recorded while its child-process attribution remains unknown.

## Candidate c98/c99 interpretation and its open assumption

The published candidate rows are:

- c98 START: `world · substance · fact · self · is · into`; “the work itself
  begins.”
- c99 FINISH: `world · substance · fact · self · is · out of`; “the work
  itself ends.”

They differ only in D. Any mapping must retain all six facets and keep phase
separate. A process lifecycle can fit only if the subject is the particular
work item and its owner is the same `agent:<tool>` actor established by the
frozen route. The process `activity_ref` can identify the execution instance;
the parent Run remains a separate operand. The code currently names the
provider CLI as the event actor, while the activity ID names the child
process. The route connects the tool label to assigned work, but the sources do
not yet declare an ownership relation between that work subject and the actor
in Stream's sense of O=self. Thus c98/c99 remain a plausible candidate
composition with an explicit ownership assumption, not a proven semantic fit.

FINISH means the child process ended, whether its exit outcome is success or
failure. It cannot stand for business completion, accepted evidence, or a
finished MAKE Run. `agent.process.launch_failed` cannot produce this pair:
there is no observed started process. Missing activity rows after recorder
failure are unknown state, not evidence of no start or successful completion.

## Required cross-boundary contract for stronger attribution

A future Genero Pack/service composition would need to verify and preserve,
under one immutable correlation object:

1. frozen Dispatch ID and hash;
2. frozen route hash and executor actor/tool/machine;
3. actual native Mach Run ID and its exact Dispatch/route/executor match;
4. the child `activity_ref`, START event ID, and terminal event ID, with both
   events bound to that Run and provider tool;
5. the exact returned manifest hash and each artifact hash;
6. the trust state of the activity recorder and the separate process outcome.

The service should label the return as byte-verified but process-unattributed
when any required activity evidence is absent, corrupt, ambiguous, or
`recorder-unavailable`. A nonzero terminal exit may still support FINISH; it
must not imply success. A launch failure yields no c98 START/FINISH claim.

This proposed link does not authorize a writer, prove an individual human,
attest source truth, or turn the Digest review into factual acceptance. Keep
`rec`, `for`, subject owner, executor actor, process observation, and content
source as distinct roles. Any mapped verb must continue to satisfy every bit
of its exact coordinate.

## Consequence for the next experiment

Test the cross-boundary correlation envelope and its refusal cases, then
revisit c98/c99's O=self earning rule using the explicit work-owner mapping.
Do not claim existing MAKE provides this joined provenance, and do not
interpret missing process telemetry as a business-state transition. Reader
and View questions remain deferred.
