# Genero workflow signatures: records, operands, and effects

## Purpose and status

This note turns the current Assemble study into typed workflow signatures. It
uses the published 128-position candidate table as Genero's primary calculus,
while preserving every position's six-bit nature. The proposed verb labels are
mnemonics under review; they do not define or alter the bits. Phase, operands,
evidence, authority, and service effects are separate dimensions.

The coordinate is decoded as
`c = 64F + 32S + 16M + 8O + 2R + D`, where `R` selects one of four relations
(`in`, `is`, `may`, `to`) and `D` is into/out-of. Every signature below names
the full nature of each positioned record so a composition cannot silently
reinterpret a coordinate.

These are analysis signatures, not adopted Pack syntax or an implementation
claim. Q2, B1, D1, J1, S1, and P1 retain their existing owner-confirmed
composition status. Other positioned steps are source-grounded study
candidates. An unpositioned effect deliberately has no invented verb.

## Signature notation

`Input -> (Stream records; service effect; guards)` describes a typed boundary.
An input may be an identity, evidence object, authority, or previous service
result. A Stream record is an append/projection fact; it does not itself run
the corresponding service. Hashes, subject owners, action scopes, and
idempotency keys are operands or service checks unless the record format
explicitly carries them.

## Composed workflow

| Boundary | Typed input | Positioned Stream record(s) | Service effect outside the record | Required guard / unresolved point |
| --- | --- | --- | --- | --- |
| Prepare a bundle (B1) | Owner-created question identities; ordered member snapshots; canonical bundle bytes | c2 CREATE = frame/sign/fact/self/is/into; c8 ADMIT per member = frame/sign/fact/other/in/into; on replacement c3 SUPERSEDE = frame/sign/fact/self/is/out-of | Persist or revise the Preparation bundle | Hash the full canonical document and order; reject duplicate members; bind review to exact snapshot; group c3+c2 as one domain operation. Group atomicity is not a kernel guarantee. |
| Approve an exact question (Q2) | Exact question revision hash; reviewer claim; selector/action and owner | c10 ATTEST = frame/sign/fact/other/is/into; c12 GRANT = frame/sign/fact/other/may/into | Permit selection of that exact revision | Pack binds both records to exact revision, action, boundary, and actor. Generic Reader accepts mismatched labels. |
| Assign and authorize a Dispatch | Frozen Dispatch identity and manifest hash; assignment target; execution authority | c8 ADMIT = frame/sign/fact/other/in/into; c12 GRANT = frame/sign/fact/other/may/into; c124 candidate ASSIGN = world/substance/possible/other/may/into | Queue and route work | Assignment is membership/invitation; it does not itself authorize or start execution. The grant must match the exact active Run, Dispatch, tool, machine, actor, and action. c124 remains a candidate mapping. |
| Start a provider process (candidate) | Exact active Run and approved route; provider tool and process identity | c98 candidate START = world/substance/fact/self/is/into | Spawn child process | Preserve the fact that Mach marks the Run running before provider availability is checked. c98/c99 only describe a specifically evidenced provider-call interval, not the outer Run. O=self requires the assigned work instance to be owned by the route actor. |
| Finish provider call and capture return (candidate + D1 form) | Same process identity; exit outcome; returned bytes and digest; frozen Dispatch | c99 candidate FINISH = world/substance/fact/self/is/out-of; c64 CAPTURE = world/sign/fact/self/in/into; confirmed D1 provenance form includes `records(Dispatch)` | Receive/validate returned bytes; no implied truth claim | Keep outcome separate from the position. Verify Dispatch and bytes before capture. v0.1b refuses c64 carrying `records` (610); preserve D1's confirmed form and the Reader gap. Process attribution remains unproven by byte integrity alone. |
| Establish Digest identity and facts (candidate) | Captured return; exact manifest/Dispatch; source-backed Digest content hash | c2 CREATE = frame/sign/fact/self/is/into; c66 JOURNAL = world/sign/fact/self/is/into | Persist immutable Digest/report content | c64/c66 differ only on R; c2/c66 differ only on F. Bind exact hashes and source provenance in the service/Pack. c66 self requires the report actor to own the subject; owner mapping is open. |
| Review exact Digest (candidate) | Digest identity and hash; authenticated reviewer; review outcome | c10 ATTEST = frame/sign/fact/other/is/into; setup c12 GRANTs = frame/sign/fact/other/may/into | Mark proposal eligible for proposal-mode Join | Bind the claim to the Digest hash and reviewer identity. Acceptance is not factual truth and gives no S1 promotion authority. Current Stream Pack declarations do not supply the needed writer grants. |
| Approve and stage Join proposal (J1) | Exact proposal hash and baseline; accepted review; stage boundary | c10 ATTEST = frame/sign/fact/other/is/into; c12 GRANT = frame/sign/fact/other/may/into; optional c80 STAGE = world/sign/possible/self/in/into | Build and atomically expose an isolated staging bay | Recheck exact proposal and baseline at commit; stage grant must match action/boundary. c80 remains pending and changes no membership projection. The stage receipt is not an input to S1. |
| Promote accepted Join(s) to Store (S1) | Verified ordered plan, predecessor state, reviewed authority, Join IDs and proposal hashes | c12 GRANT = frame/sign/fact/other/may/into; per committed Join c72 JOIN = world/sign/fact/other/in/into; c3 SUPERSEDE = frame/sign/fact/self/is/out-of; c2 CREATE replacement = frame/sign/fact/self/is/into | Commit Store transaction(s); later synchronize CSV/Git exports | Bind reviewer and grant to exact plan hash/order/baseline in Pack/service. Recover report rows from durable Store history. Partial batch commits require a newly reviewed remainder plan; one c12 may authorize the verified ordered plan. c72 reports observed membership, not the database write. |
| Publish and acknowledge (P1) | Release grant; artifact bytes/hash; destination; provider receipt/idempotency identity | c12 GRANT = frame/sign/fact/other/may/into; c64 CAPTURE = world/sign/fact/self/in/into; c10 ATTEST = frame/sign/fact/other/is/into with `acknowledges` evidence kind | Deliver artifact to destination and recover receipt after restart | Verify recipient, bytes, hash, release scope, receipt and source before c64. The `acknowledges` kind is not a verb position. Retry protocol and provider guarantees remain outside the positioned composition. |

## Invariants this makes visible

1. **A position has one fixed header nature.** For example, changing c64 to
   c80 changes only M from fact to possible; the controlled Reader probe shows
   actual `obs` membership versus a pending item. It does not permit c80 to be
   treated as c64 with a different workflow label.
2. **Composition is typed by operands and links.** c10 and c12 differ only in
   R (`is` versus `may`); claim and permission are not interchangeable.
   c8/c12 likewise differ only in R; assignment membership is not permission.
3. **Records describe or constrain effects; they do not execute them.** c72
   records observed Store membership after a database action. c64 records an
   arrival after delivery/validation. Provider calls, database commits, file
   exports, and staging filesystem exposure are service effects.
4. **Phase is not an axis bit.** Use a phase only where a record's temporal
   status is supported; do not use it to repair a mismatched coordinate.
5. **Evidence pointers are typed.** A `records` link cannot be substituted
   with `acknowledges`, and the existing D1 c64+`records` owner decision stays
   visible despite v0.1b's polarity refusal.
6. **Authority is a distinct input.** A position that looks like permission
   does not by itself prove the exact actor, target, plan, boundary, or use
   count required by a Pack/service contract.

## Evidence and limits

- Six-composition Reader/Pack/service audit:
  `notes/composition-enforcement-audit-001.md`.
- Exact per-axis effects, including the controlled M comparison:
  `notes/six-axis-earning-audit-001.md` and
  `notes/fact-possible-projection-001.md`.
- Digest → proposal → stage → promotion Reader composition:
  `notes/digest-join-reader-001.md`.
- Process attribution and Run boundaries:
  `notes/run-lifecycle-position-assessment-001.md` and
  `notes/run-digest-attribution-001.md`.
- Partial promotion and recovery:
  `notes/join-promotion-batch-001.md` and
  `notes/plan-bound-promotion-recovery-001.md`.

The examples combine owner-confirmed relationship forms with synthetic
Reader/service probes and source inspection. They do not prove live Genero
Pack behavior, production Stream integration, truth of returned content, or
exactly-once external effects. The candidate 128 table remains open for
owner review.

## Next experiment

Use these signatures to generate invalid-composition mutations: wrong M,
wrong subject owner/O, wrong relation/R, stale evidence identity, mismatched
authority scope, missing process evidence, and a partial Store commit. For
each refusal, identify whether it is enforced by Stream's generic Reader, a
Pack contract, or the service transaction/recovery protocol. Keep the full
six-bit nature printed beside every mutated coordinate.
