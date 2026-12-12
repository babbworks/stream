# Worked path: monthly release note

This synthetic first pass maps one path from question to publication draft. It uses the preliminary Assemble architecture map and Python reader r2 at Stream `2e8acae`. The owner agreed to start this exercise; that does not mean every architecture-map row has been approved. Source claims remain dated, not independently qualified implementations.

| Step | Assemble owns and decides | Candidate Stream representation | Assessment |
|---|---|---|
| Capture question | MAKE stores original wording and a native question identity. | `is`: question → content and revision. | **Needs interpreter:** preserve original bytes and native identity. |
| Review question | An authorized reviewer decides on exact question content. | Separate question review record with decision and content hash. | **Needs interpreter:** authenticate reviewer, check hash and revision, and enforce decision scope. |
| Compose bundle | MAKE binds question snapshots, framing and references. | Bundle composition and revision as structured data. | **Needs interpreter:** validate membership, hashes, source availability and stale inputs. |
| Review bundle | Reviewer approves the exact composition, separately from question review. | Separate review record bound to the composition hash. | **Needs interpreter:** enforce independent reviews and current bindings. |
| Freeze Dispatch | MAKE freezes work, recipe, scope and attempt. | Dispatch record containing references and exact hashes. | **Needs interpreter:** verify readiness, occurrence identity and immutable artifacts. |
| Execute | Mach and the worker record an attempt; actual approval and execution are separate. | Attempt outcome and evidence references; reports may be kept distinct from enacted facts. | **Needs interpreter:** gate execution, bind actual actor and distinguish reported from verified outcomes. |
| Receive and review digest | MAKE verifies the return and records a separate package review. | Digest receipt and review records. | **Needs interpreter:** verify file bytes and typed return; distinguish valid receipt from accepted facts. |
| Propose and review Join | Join proposes exact changes against a baseline; a reviewer approves the exact proposal. | Proposal and separate review records with proposal and baseline hashes. | **Strains kernel:** the pinned reader accepts an asserted stale-baseline decision; atomic baseline validation must be supplied elsewhere. |
| Stage and build draft | Join stages approved material; Publish renders a draft. | Separate stage and draft records with artifact references. | **Needs interpreter:** check authorization and create isolated state; rendering and delivery are external effects. Draft is not release. |

## What was actually tested

`experiments/assemble-map/traces/release_note.py` appended 12 structured `is` records to a temporary synthetic log, then replayed it and checked each resulting value. All 12 were accepted and the values replayed. Recorded lab test: `20261202T060558242105Z`. The hashes are illustrative strings, not verified artifacts. All writes used one asserted root actor: this test does not validate authentication, delegation, review permissions, artifact integrity, domain transitions, an actual worker, a Join or publication.

Earlier independent probes are documented in Assemble `docs/STREAM-READER-PROBES.md`: a stale baseline was accepted by the kernel; an enacted write by an unauthorized worker was refused while a reported claim remained distinct; and repeating the same synthetic transfer applied it twice. Those findings support investigating an Assemble-side gateway for exact baseline checks, trusted identity, idempotent request receipts and effect reconciliation. They are not proof of production behavior.

## Decisions still open

- What component owns each domain check and atomically couples it to the accepted record?
- How are authenticated actors and exact source artifacts bound to the asserted identity and hashes?
- How are retries and uncertain effects reconciled without replaying an external action?
- Which records are authoritative, and how are separate service histories and their cross-references combined?

The other planned manufacturer-reporting path, volume experiments and redesign remain future work.
