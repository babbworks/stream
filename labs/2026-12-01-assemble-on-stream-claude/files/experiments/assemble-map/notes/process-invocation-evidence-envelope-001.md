# Process invocation evidence envelope

## Status

Candidate Genero adapter/Pack contract, checked with the v0.1b reference Reader
inside the existing Digest → review → Join → Store composition. This is not a
current MAKE/Mach integration or an adopted Stream verb assignment. Source
reconciliation uses MAKE `f670eb493f848a8aa4b121b7f294b97a4cc2cc9c` and Mach
`c8f1e90217ca46e9056ca3554650118e9658758b`; both matched `origin/main` during
inspection.

## Distinct identities

Never collapse these into the outer Run ID:

| Identity | Scope | What it distinguishes |
|---|---|---|
| Dispatch ID + frozen hash | One assigned work request | Exact assignment, inputs, and route basis. |
| Route hash | One frozen execution plan | Executor actor, tool, machine, paths, and command contract. |
| Mach Run ID | One outer orchestration | Parent workflow and approval/status record. |
| Step ID | One named activity within a Flow | Which invocation slot is being executed. |
| Invocation ID | One provider launch attempt | A unique attempt, never reused by a retry. |
| Process instance | One OS process | Enrolled host ID + boot ID + PID + process start ticks; PID alone is reusable. |
| Artifact identity | One returned file | Canonical path/name plus exact content hash and producing step(s). |

One Mach Run may contain multiple steps and multiple provider invocations. A
retry after an ambiguous launch must first reconcile the old invocation. If a
new launch is justified, it gets a new invocation ID and process subject. A
workflow that combines outputs from several steps needs an artifact provenance
DAG: each file hash names its producing invocation or transform and the input
hashes it consumed. Grade each file; expose a per-file grade vector and use the
weakest grade only when a downstream contract explicitly requires one scalar
for the whole bundle.

## Recorder events and Stream composition

The machine-side event envelope carries details that the current v0.1b entry
body cannot carry as arbitrary keys. Its canonical, hashed content should
include:

- frozen Dispatch ID/hash and route hash;
- actual Mach Run ID, Flow step ID, unique invocation ID, and requested/actual
  tool identity;
- enrolled host identity, boot ID, PID, process start ticks, executable path
  and hash, and normalized argv hash;
- start and terminal event IDs, per-invocation sequence numbers, monotonic and
  wall-clock times, previous-event hashes, event hashes, exit code or signal,
  and outcome;
- each returned artifact path/hash and the producing invocation or transform
  edge;
- the exact Stream entry coordinates and record positions for c98, c99 and
  c64, plus the final returned manifest hash;
- recorder principal, enrollment/key identifier, verified hash-chain head,
  and host signature verification result.

The enrollment, chain and signature fields are verifier results, not values a
caller can self-assert. They make the observation attributable to the enrolled
machine recorder; they do not make the process output true or prove provider
internals. The synthetic fixture models these checks as inputs; it does not
implement cryptographic signing.

For the candidate c98/c99 relationship, the Stream entries themselves carry
only standard body fields:

```json
{"R":"is","D":0,"M":0,"phase":"instant","rec":"service:mach-process-monitor","for":"agent:researcher","s":"item:<invocation-id>","o":"thing:underway","m":"true","src":"service:mach-process-monitor"}
{"R":"is","D":1,"M":0,"phase":"instant","rec":"service:mach-process-monitor","for":"agent:researcher","s":"item:<invocation-id>","o":"thing:underway","src":"service:mach-process-monitor","cites":<c98-record-position>,"outcome":"succeeded"}
```

The Reader derives c98 as
`world/substance/fact/self/is/into` and c99 as
`world/substance/fact/self/is/out of`. `src` supplies F=world; `item:` supplies
the resource class; and `for` supplies the actor whose ownership of the
invocation resource makes O=self. The monitor needs log-write and record-for
authority (709 and 706). c99 cites the live c98 and undoes its `underway`
property. `98 XOR 99 = 1`: only D changes. Both entries are `instant` facts;
they do not use the begin/end phase pair. Exit success/failure is a separate
outcome, so a failed process can still leave the underway state. If another
actor owns or ends the process, O may differ and c99 no longer fits.

The attempt to put `run_id`, `pid`, or `event_id` directly into the Stream
body was refused by the reference Reader as unknown body key 101. The correct
boundary is a separate canonical correlation envelope whose hash is recorded
twice:

1. c66 reports the envelope hash on the Digest subject;
2. c2 asserts the same hash and uses `ev.records` to relate the world-side c66
   report to the frame-side c2 fact (same S and R, with F alone changing);
3. c10 reviews the exact manifest c2 and may `ev.records`-link the c66 report.

The c66/c2 structural relation is accepted by the Reader and preserves their
different F natures. c66 cannot `records`-link to c64: both are world-side and
their relation axes differ. Therefore the correlation envelope's Pack/service
predicate must compare its c64 entry reference, c98/c99 positions, Dispatch,
Run, invocation, and per-file hashes. A `src` string or a label alone is not
that predicate.

## Ordering, failures and retries

| Condition | Evidence rule |
|---|---|
| `Popen` fails before a process exists | No c98/c99. A launch-attempt/error receipt may be retained outside the process lifecycle. |
| `Popen` succeeds and monitor durably observes the process | Emit c98 once for that invocation, after successful creation evidence exists. |
| Process exits 0 | Emit c99 citing that c98, with outcome `succeeded`; this is not business success or Digest acceptance. |
| Process exits nonzero or by signal | Emit c99 citing that c98, with outcome `failed` or `terminated`; ending the underway property does not erase outcome. |
| Start exists, terminal evidence is missing | Leave the invocation unresolved. Do not fabricate c99 or start a duplicate retry; reconcile by process instance and Run first. |
| Event capture/signature verification fails | Do not claim G3. Preserve available bytes/Dispatch/Run grades and report recorder evidence as unresolved. |
| Same return is received again | Replay the same immutable receipt for the same Dispatch/hash. Changed bytes under that attempt conflict and require a new attempt. |

The current Mach `exec_ai` writes Run-level `agent_start` before `Popen`,
`tee_exec` can return 127 after catching spawn `OSError`, the child PID and a
unique invocation ID are not persisted, and Flow steps can overwrite the same
Run-level timestamps. Those fields earn no c98/c99. MAKE's current Digest
binds the Dispatch and result manifest (G1) but does not persist the actual Run
or invocation link (G2); current source therefore cannot claim G3.

## Digest review and Join boundary

The integrated fixture records c98/c99, then c64 return arrival, c66/c2
correlation-hash records, c2 manifest identity, c10 review, and the existing
J1 c10/c12/c80 isolated-stage contract. Its return manifest contains two
files: `packets/packet.json` (role `packet`) is tied to the observed
invocation and receives G3; `mapping.json` (role `mapping`) is hash-checked and
Dispatch-bound but has no Run/invocation link, so it remains G1. A tampered
`mapping.json` hash becomes unverified without changing the packet's grade.
The candidate Genero Digest projection retains this per-file vector; review
and downstream acceptance do not upgrade either file. Current MAKE persists
a file manifest but has no grade-vector field.

The source-grounded role boundary matters for Join: MAKE's
`pipeline.verify_result` requires a mapping artifact and verifies each result
file hash. `services.join.integration.verify_request` also verifies every
listed file but selects only role `packet` into the Join workspace. Therefore
a Genero operation contract can declare consumed artifact roles and apply a
grade threshold to the actual inputs. The trace's candidate Join Pack requires
G3 for role `packet`: it passes with the G3 packet even though the mapping is
G1, and refuses if the packet is downgraded to G1. Current MAKE has no
process-grade gate and proceeds from accepted Digest state plus packet hash
checks; a stricter Genero threshold is a proposed policy, not current service
behavior.
It demonstrates that:

- a fully populated candidate G3 envelope can be carried beside the standard
  Stream entries and rechecked by the Genero Pack/service guard;
- Digest review still cites the exact manifest hash and does not create
  process evidence or raise a grade;
- accepted Digest still permits only a proposal-only Join request;
- exact proposal/baseline review and the c12 staging grant remain separate;
- c80 remains possible isolated staging, not production membership; S1 keeps
  its independent plan, review, grant, and recovery contract.

Attribution grade belongs to each artifact, not to an entire Run. A consumer
may require G3 for a particular artifact or operation; the policy must state
that threshold explicitly. Existing MAKE review and Join requirements do not
currently require G3, and the grade does not imply authorization or success.

## Evidence and limits

The updated trace is `traces/digest-join-reader-001/` and its final lab run is
recorded in the lab README. The v0.1b Reader executed the c98/c99 undo, refused
c99 without a c98 citation, checked the c66/c2 F-only relation, and then
executed the Digest-review and Join composition. Dispatch, provider events,
recorder attestation and Store/Join artifacts are synthetic. No MAKE command,
Mach invocation, provider, cryptographic signature, or live Pack ran.
