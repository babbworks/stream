# Assemble architecture: preliminary native readout

This is a review aid, not the completed architecture map. It summarizes selected statements in Assemble at `0de5399`; it does not verify running installations. Phase 2 reader batches are incomplete and much of the source is a sanitized, dated import. The tables and their sources remain the evidence. No Stream model or redesign is proposed here.

## The organization of work

Assemble's account runs from intention to accountable result. ABC holds intentions, organizational entities, commitments and adopted decisions. MAKE prepares and coordinates work; workers execute it and return artifacts. Review judges returned packages and candidate records; Join proposes exact changes and stages approved work. Owning stores retain substantive state. WORK and Tasktivity coordinate work; Operations records execution attempts and activity; Publish builds outputs; Autos handles setup and reconstruction. The boundaries are distinct even when one repository contains several packages. Sources: `docs/VISION-AND-SERVICES.md`; `reference/make-specs/specs/assemble/component.json`.

The source's distinctions are consequential: an intention is not an adopted contract; a prepared bundle is not an authorization to run; a successful process is not factual acceptance; accepting a digest does not accept every record; a reviewed Join is not itself a production promotion; and a draft is not a release. Sources: `docs/VISION-AND-SERVICES.md`; `reference/make/docs/local-pipeline.md`; `reference/make/docs/regional-routing.md`.

## Contracts and handoffs examined

| Boundary | What the source describes | Limit |
|---|---|---|
| Preparation → Dispatch | Reviewed question snapshots, composition, recipe, period and attempt are bound into a frozen assignment. | Question and bundle reviews are independent; finalization checks additional execution requirements. |
| Dispatch → News Researcher | A frozen Dispatch carries scope, native identifiers and a return contract to an assigned worker. | Assignment is separate from Mach's before-run approval; an ambiguous submission must be reconciled. |
| Worker → MAKE review | A typed return is checked against Dispatch identity, hashes and declared execution contracts; receipt creates a digest for review. | Integrity and accountability checks do not prove source truth or complete coverage. |
| Review → Join | Accepted digest and granular decisions support an exact proposal; review authorizes exact proposal bytes. | Digest acceptance does not approve individual facts; changed inputs require renewed decisions. |
| Operator → MAKE | Request and preparation transports carry exact content and stable retry identity; native receipts support recovery. | Operator presents and transports intent; MAKE retains native writing and validation authority. |
| MAKE → Operator Index | A bounded export provides native projections and an artifact index. | A projection is not a second approval or business-data writer. |

Sources: `reference/make/docs/preparation-bundles.md`; `reference/make/docs/regional-routing.md`; `reference/make/docs/returns-console.md`; `reference/make/docs/native-question-requests.md`; `reference/make/docs/operator-preparation.md`; `reference/make/docs/operator-export.md`; the `exchanges-C1.csv` rows.

## Records and authority

The inspected sources describe multiple record forms: revisioned MAKE profiles and external composition artifacts; immutable frozen Dispatch and return artifacts; native receipts; append-only, hash-linked JSONL journals for Bay lifecycle and question context; and separate SQLite assets for gaps and the performance ledger. Not all records have the same reconstruction rule: gap sightings are derived from digests, while closure and parking decisions live in the gap register. Sources: `reference/make/docs/preparation-bundles.md`; `reference/make/docs/bay-event-log.md`; `reference/make/docs/question-adjustment-context.md`; `reference/make/docs/gaps.md`; `reference/make/docs/ledger.md`.

Exact content binding and recovery recur throughout. A changed bundle needs renewed review; a request key reused with different content is refused; an interrupted request can recover its original receipt; and a Bay event append checks the chain head and reuses the original event for an identical retry. Actor attribution alone is not always authentication. The local review interface binds its decisions to an enrolled operating-system account and a short-lived session, while acknowledging that a shared account does not establish an individual human identity. Sources: `reference/make/docs/operator-review.md`; `reference/make/docs/native-question-requests.md`; `reference/make/docs/bay-event-log.md`.

## Issues to reconcile

- **Interface description:** MAKE's README calls the service interface read-only, while its detailed contract says native records are read-only and the export operation writes a bounded projection. `OVL-C1-002` records both.
- **Bay and editorial decisions:** the sources distinguish isolated Join staging, shared Bay membership, and issue-local choices. The component with sole authority over the issue-item decision needs confirmation across Join and Publish; `OVL-C1-001` remains open.
- **Operations transfer:** the consolidation cites a later source-transfer receipt while older assessments report a missing receipt. The consolidation says installation and live correlation remain unqualified; neither historical claim should be generalized beyond its date and scope. `OVL-A-001`.
- **Tracking:** the current owner decision makes WORK/Tasktivity and repository registers authoritative and Linear optional. Imported tracker decisions are historical snapshots and are not automatically current. `OVL-A-002`.
- **Coverage:** most of B, C2, D1, D2 and E has partial reader tables but no completion report; A is incomplete. C1 has a coverage log for all assigned files, including six skims, but its extraction and reconciliation are incomplete. The apparent absence of a table is not evidence that a contract or lifecycle is absent.

The detailed batch status and next actions are in `RECOVERY.md`. This readout is a starting point for review, not a declaration that the map is complete or ready for Stream modelling.
