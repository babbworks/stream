# Process attribution evidence grades

## Purpose

Give Genero precise language for how much a returned artifact is linked to its
content hash, Dispatch, outer Run, provider invocation, and (optionally) the
provider's own request/response identifiers. Grades describe evidence for a
particular return; they do not assign truth, authority, quality, or business
success.

## Grades

| Grade | Minimum evidence | Permitted statement | Does not establish |
|---|---|---|---|
| G0 byte-verified | Artifact bytes match the declared manifest/file hashes. | “These bytes match this manifest.” | Dispatch, Run, process, source truth, review, success. |
| G1 Dispatch-bound | G0 plus frozen Dispatch identity/hash and a return manifest bound to that Dispatch. | “This verified return is for this frozen Dispatch.” | Which Mach Run or process produced it. |
| G2 Run-bound | G1 plus the actual native Run ID, exact Dispatch/route/executor match, and that correlation persisted with the return. | “This return is correlated to this Mach Run.” | That a provider process started, or which invocation produced bytes. |
| G3 process-attributed | G2 plus a unique invocation ID, observed successful process start, terminal event for that same Run/invocation, actual tool match, trusted recorder state, and exact return-manifest-to-invocation binding. | “This return is attributed to this observed process invocation.” | Provider-internal request identity, content truth, human identity, or business success. |
| G4 provider-correlated | G3 plus provider request and response identifiers bound to the invocation. | “This process invocation is correlated to these provider-side request/response IDs.” | Correctness or truth of the generated content. |

The grades are cumulative. Failure to meet a higher grade preserves the
strongest lower one. Grade each artifact; a multi-file Digest may therefore
carry a vector of grades. A hash-valid return with no correlation can remain
G0 or G1. A c98/c99 invocation pair is not inferred from a timestamp written
before process creation, a `running` Run status, or an untrusted/missing
activity log.

The composed trace now makes this distinction executable: one accepted Digest
contains `packets/packet.json` (role `packet`) at G3 and `mapping.json` (role
`mapping`) at G1. A tampered mapping hash is unverified while the packet grade
remains G3. The candidate Join Pack rule applies its G3 threshold to the
`packet` input role, passes for this vector, and refuses if the packet is
downgraded to G1. Digest review and the synthetic Join/Store flow preserve the
vector; neither silently assigns one grade to the bundle or upgrades the
weaker file. This is a Genero policy prototype. Current MAKE verifies every
file hash and selects packet-role inputs for Join, but has no process-grade
gate. No blanket G3 requirement is inferred.
The downstream continuity test, including packet-stage references, row
lineage, the c66/c2 proposal hash, and S1's transitive plan hash, is recorded
in `join-store-provenance-continuity-001.md`.

The exact Stream composition is tested in
`notes/process-invocation-evidence-envelope-001.md`: c98 instantaneously
establishes the process resource's `underway` property; c99 is an instant
fact that cites and undoes that c98, with only D changing. Run and process
details live in a canonical external evidence envelope because the v0.1b body
rejects arbitrary keys. Its hash is carried by c66 and c2, whose
`ev.records` relation changes only F; a Pack/service checks the envelope's
links to c98, c99, and c64. If a process exits nonzero, c99 may still withdraw
`underway`; the failed outcome remains separate. A launch failure earns no
c98/c99 pair.

Digest review and business acceptance are independent dimensions. Reviewing a
Digest pins a reviewed content revision; it cannot raise the provenance grade.
Business acceptance likewise cannot create missing process evidence. A View
may display a current native status observation separately from the durable
grade; a Lens may report only what the durable evidence supports.

## Fit to Stream coordinates

These grades are evidence predicates, not new verbs. In particular, c98 START
and c99 FINISH retain their candidate fixed nature
`world/substance/fact/self/is/into` and `world/substance/fact/self/is/out of`;
they differ only in D. They can represent one specific observed invocation
only when the owner/actor mapping for O=self is separately justified. G0–G2
do not earn those coordinates. G3 supplies the minimum observation/correlation
bundle for considering them, subject to that ownership contract. Phase remains
outside the seven-bit position.

CAPTURE c64, Digest identity c2, report c66, and review claim c10 keep their
own exact coordinate nature and subjects. None substitutes for an invocation
event or changes the meaning of these grades.

## Current-source assessment

The inspected current MAKE/Mach reconciliation is MAKE
`f670eb493f848a8aa4b121b7f294b97a4cc2cc9c` and Mach
`c8f1e90217ca46e9056ca3554650118e9658758b` (both matched `origin/main` at
inspection). MAKE verifies the frozen Dispatch and returned manifest/files;
the actual Mach Run ID is held in a separate route receipt, but the Digest does
not persist its link to that Run or to a process invocation. Thus today's
source supports a G1 Dispatch-bound, byte-verified return, but not a durable
G2 Run-bound Digest claim. Mach's `agent_start` is written before `Popen`,
spawn failure can return 127, no child PID/unique invocation ID is persisted,
and Flow steps overwrite Run-level timestamps. Those fields cannot earn G3 or
c98/c99. No current source supports G4.

The grade probe is synthetic and checks the claim thresholds and refusals; it
also checks the fixed bit nature of all 128 positions, including c98/c99
differing only in D. It does not execute current MAKE/Mach services. Its results are in
`traces/attribution-grades-001/results.json`. Existing
`run-digest-attribution-001` remains a synthetic target-contract probe based
on older Mach event shapes; it is not current telemetry.

## Genero action implied

Store the evidence envelope and the grade basis with the returned artifact and
Digest. Make every transition explicit and monotonic in evidence, not in
confidence: adding a valid correlation can raise a grade, while missing or
contradictory evidence must cap or reject the higher claim. Keep service
execution outcome, content review, and downstream business acceptance as
separate records/operands. The highest-value source change is a per-invocation
Mach identity and successful-spawn/terminal event pair, followed by MAKE
persisting exact Run, invocation, and per-artifact manifest links into its
immutable return receipt. Reader design remains deferred.
