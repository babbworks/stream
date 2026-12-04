# Six Assemble compositions: Stream Reader vs Pack and service rules

## Scope

This audit compares the six owner-confirmed compositions with the latest
published 128-position proposal and the Python v0.1b reference Reader at the
current Stream checkout. The proposed verb label never changes a coordinate's
six-bit nature. Phase remains a separate field. The Rust implementation and a
live Genero Pack are not exercised here.

## Audit

| Composition | Proposed positions and natures | Reference Reader evidence | Required outside the generic Reader |
| --- | --- | --- | --- |
| Q2 exact question approval | c10 ATTEST — `frame · sign · fact · other · is · into`; c12 GRANT — `frame · sign · fact · other · may · into` | Both matching and mismatched c10/c12 revision labels are accepted. A hash in c12 `m` is refused (710), because it is a quantity slot. | Preparation/Pack must bind the c10 claim, c12 grant, exact revision hash, permitted selection action, and owner. A grant for R must not authorize R+1. |
| B1 bind bundle members | c2 CREATE — `frame · sign · fact · self · is · into`; c8 ADMIT per member — `frame · sign · fact · other · in · into`; c3 SUPERSEDE on change — `frame · sign · fact · self · is · out of` | Generic c2/c8/c3 entries are accepted; c8 needs a boundary grant. c3 removes current standing and retains the historical record. | Composer/Pack must hash the canonical full document and ordered snapshots, reject duplicate members, bind review freshness, and treat c3+c2 replacement as one domain operation. |
| D1 receive frozen Dispatch | c64 CAPTURE — `world · sign · fact · self · in · into`; owner-confirmed `records` provenance link has no coordinate | c64 + `ev.records(Dispatch)` is refused 610. v0.1b `records` points from a frame-side entry to a world-side entry with the same R and S. The proposed c64 row is world-side, so it has the wrong polarity for the row carrying the link. c64 + `acknowledges` is accepted syntax, but it means acknowledgement and is not equivalent provenance. | The user-confirmed c64+records form remains the record-form decision. It is not Reader-compatible with this v0.1b rule. Preserve the gap explicitly for a Stream/link revision or a later owner decision; do not substitute `acknowledges`. Hash-match-before-capture is also a service rule. |
| J1 approve proposal against baseline | c10 ATTEST — `frame · sign · fact · other · is · into`; c12 GRANT — `frame · sign · fact · other · may · into`; optional c80 STAGE — `world · sign · possible · self · in · into` | Matching and mismatched c10/c12 proposal/baseline labels both pass. c80 under a live grant also passes with a different boundary and without action 80; it remains possible and changes no membership. | Join/Pack must bind c10 to the exact proposal, c12 to that proposal and baseline, require the correct stage action/boundary, and recheck baseline atomically at commit. J1 staging remains separate from S1 production. |
| S1 promote to owning Store | c12 GRANT — `frame · sign · fact · other · may · into`; c72 JOIN — `world · sign · fact · other · in · into`; c3 SUPERSEDE — `frame · sign · fact · self · is · out of`; c2 replacement standing — `frame · sign · fact · self · is · into` | The integrated reference-Reader trace accepts exact-plan c2→c10→c12, c72 under c12, then c3/c2 standing replacement. c12 uses count is consumed by c72. A two-Join partial commit leaves one use; the Reader accepts a stale B c72 under it if the Pack guard is bypassed. c13 REVOKE — `frame · sign · fact · other · may · out of` — closes the residual grant; a fresh remainder plan then passes. c72 updates the observed projection, not Store's external database. | Pack/Store must recompute and match plan hash, Join IDs/order, proposal and baseline hashes; reconcile c72/c3/c2 from durable Store history; revoke stale remaining authority on partial commit; issue a new reviewed grant for the changed remainder; and keep DB/export/Git recovery coherent. The coordinates describe resulting records; they do not perform the Store transaction. |
| P1 release, deliver, acknowledge | c12 GRANT — `frame · sign · fact · other · may · into`; c64 CAPTURE — `world · sign · fact · self · in · into`; c10 ATTEST — `frame · sign · fact · other · is · into`; `acknowledges` is an evidence kind, not a coordinate | Reader accepts c64 and one party c10 acknowledgement; a duplicate is refused 611 and a non-party is refused 610. It also accepts an unapproved destination and wrong artifact hash on c64. | Publish adapter must verify release scope, recipient, bytes, receipt identity and source before c64. Provider idempotency and lost-ack reconciliation remain X1/domain protocol rules. |

The six exact nature tuples come from the coordinate table. In the reader
probes, the accepted c10/c12/c64/c72/c80/c2/c3 entries were checked against
the v0.1b header derivation. The names are candidate vocabulary from the
published lab, not adopted Stream definitions. The older C-S1 composition
listed only c12+c72+c3; the new c2 is necessary to establish the replacement
standing because c3 removes the old value and does not write the new one.

## D1 finding in detail

The refusal is a polarity mismatch, not a typo or a bad hash. Reader
`spec-v0.1b.md` §5 links and `kernel.py`'s `records` guard require the row
carrying the link to be frame-side and its target to be world-side, with the
same relation and subject class. The confirmed c64 transfer is world-side;
it cannot itself carry a valid `records` link under that rule. The Reader
reports 610 before service-specific hash behavior can help. The accepted P1
`acknowledges` link cannot fill that gap because it
records that a party acknowledged an entry, not that the captured artifact
came from the frozen Dispatch.

The prior owner decision stands: keep c64 + `records` as D1's domain record
form, flag the v0.1b incompatibility, and do not disguise it as a successful
Reader mapping. If Stream changes its `records` link semantics, it must
preserve the coordinate nature of both entries and add conformance cases for
same-relation polarity, mismatched relation, owner, and replay. A separate
domain pointer could also carry provenance outside `records`, but it would be
a changed D1 composition and needs owner review before adoption.

## Evidence index

- Q2/J1: `traces/r3-approval-stage-001/results.json`
- B1/P1/D1: `traces/r3-publish-ack-001/results.json`
- S1 plan binding and multi-Join recovery: `traces/plan-bound-promotion-recovery-001/results.json`
- Digest→J1→S1: `traces/digest-join-reader-001/results.json`
- Domain rules and full matrix: `traces/contract-enforcement-001.csv`,
  `traces/assemble-128-compositions.csv`, and `notes/gaps-001.md`

This is a synthesis of synthetic Reader and service probes. It is not evidence
that Assemble has been integrated with Stream, that every Pack rule is
implemented, or that all proposed 128 earning rules are settled.
