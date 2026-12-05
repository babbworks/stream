# ASM-004 — authority boundary options

**Draft for owner review. No authority or topology is selected here.** This
note separates three roles a Stream log could play, using the owner-confirmed
P1 delivery and S1 Store promotion compositions and the ASM-003 failure study.
It is an architecture decision brief, not an adoption proposal.

## Source-grounded starting points

- Assemble assigns a sole native writer to each store. The architecture map
  records those responsibilities and its source references in
  `notes/architecture/components.csv`, `records.csv`, `exchanges.csv`, and
  `roles.csv`.
- For S1, the inspected Store implementation commits SQLite membership and
  promotion history before CSV/Git export work. The c72 report describes that
  result; it does not perform the Store write. See
  `notes/store-promotion-lifecycle-001.md` and
  `notes/log-topology-failure-001.md`.
- For P1, the destination receipt is still a draft contract. The Publish
  service does not currently perform the external delivery effect. Its
  proposed adapter guards and unresolved receipt fields are in
  `notes/publish-receipt-contract-001.md`.
- The 10-case comparison found the same positioned-event count under shared
  and owner-scoped layouts. It found visibility, coordination and read-index
  differences, but did not select a topology. No measured workflow sample,
  append-concurrency test, or production service effect exists.
- The Python r3 path validates a submitted batch in memory but writes file
  lines individually. That source finding informs recovery requirements; it
  is not a durability guarantee for other Stream implementations.

## Three authority roles

| Role | What the Stream record means | Authority that remains elsewhere | Main failure / recovery burden | What would have to be true |
|---|---|---|---|---|
| **Rebuildable derived index** | A searchable projection of native records, references, and provenance. Missing or stale Stream data may be rebuilt. | Each Assemble service remains the authority for its own records and effects, including Store membership. | Detect stale or missing source ranges; rebuild and compare against source revisions. A wrong projection must not be mistaken for a native effect. | Every projected row has source identity and revision/hash; readers expose freshness and source; source systems retain a supported export or query path. |
| **Coordination journal** | The ordered record of proposals, grants, stage decisions, acknowledgements, and cross-service progress. | The owning service remains authoritative for each external effect. For S1, Store DB membership remains authoritative; Stream records its grant and subsequent report. | Reconcile intent, external effect, and report after crashes; stable effect IDs; verify any partial report before filling missing entries; resolve scoped-log visibility. | Each service exposes idempotent effect lookup/retry, stable keys, and a contract for who may write each position. Readers distinguish “authorized/requested” from “effect committed.” |
| **Authoritative consolidated ledger** | Stream becomes the authoritative record for explicitly selected Assemble record classes; service databases become projections or adapters. | External effects (files, Git, delivery, deployments) still happen outside the log unless separately redesigned. | Prevent dual masters; reconcile external side effects; guarantee append durability, ordering, availability, and recovery. A projection cannot silently disagree with the ledger. | Owner assigns authority per record class; all writers use a validated path; migration, replay, rollback, access policy, durability, and operations are designed and tested. |

These are distinct authority roles. Any of them could use one shared log or
multiple owner-scoped logs; topology does not by itself transfer authority.

## What the two worked seams imply

| Seam | Current source-backed authority | Derived index | Coordination journal | Consolidated ledger |
|---|---|---|---|---|
| **S1 — Store promotion** | Store DB membership, with pending CSV/Git materialization and Store promotion history. | Rebuild c12/c72/c3 views from Stream plus Store history; Store still decides membership. | Stream carries grant and outcome; Store commits. Recovery checks promotion ID and plan/result, then records missing c72/c3 members. | Would move membership authority away from Store DB or define a new ledger-owned membership model. The current Store transaction cannot be made atomic with the Stream append by the present evidence. |
| **P1 — Publish delivery** | No Publish delivery effect is implemented in the inspected source. The proposed receipt contract is not adopted. | Index planned release and later external receipt once a delivery system exists. | Stream could coordinate release grant, delivery attempt and destination receipt; adapter still proves destination, bytes and delivery outcome. | Would make Stream authoritative for selected release/receipt records, but cannot make an external destination receive bytes. Delivery confirmation remains an external assertion with an evidence contract. |

The r3 reader does not close all domain checks: D1’s owner-confirmed c64 plus
`records(Dispatch)` is refused by current r3, and Q2/J1 hash binding remains a
service rule. The owner has decided to preserve the D1 record form and note
the reader gap. These are constraints on any adapter or consolidated design,
not grounds to silently change the confirmed composition.

## Decision criteria for the owner

1. **Authority per record class:** Which records, if any, should Stream own?
   Keep source content, approval, state transition, external effect, and
   receipt as separate classes where their current owners differ.
2. **Reader truth:** When Stream and a native store disagree or one is
   unavailable, what should each reader show: last source-confirmed state,
   pending intent, or an explicit conflict?
3. **Writer and identity boundary:** Which authenticated service or human may
   append each class? A name in a record is not proof of identity.
4. **Recovery contract:** What stable ID resolves a lost report? Can a reader
   verify present records and complete a missing suffix without replaying the
   external effect?
5. **Access model:** Must a destination or worker read only its owner's log,
   or must every relevant reader see a causally complete shared sequence?
6. **Operational evidence:** What measured workflow volume, storage durability,
   concurrency, retention, restore and availability evidence is required
   before changing an authoritative writer?

## Open evidence and decision boundary

- No representative workflow has been counted from actual immutable
  artifacts. The volume formula gives positioned-record counts, not byte
  size, request rate, latency or storage cost.
- The Stream Python file append path is not a substitute for a durability
  contract for a deployed Stream store. A candidate must specify crash
  consistency, append concurrency, replay and backup/restore behavior.
- Store needs an explicitly supported history lookup for promotion ID and
  matching plan/result before S1 reconciliation can be implemented.
- The Publish effect and receipt remain unimplemented; P1’s receipt contract
  and some of its fields remain for owner adoption.
- The current evidence does not justify moving native authority or choosing
  shared versus owner-scoped logs. A future bounded pilot would need a named
  record class, reversible authority boundary, reconciliation, and a rollback
  test before it could change a writer.

## Sources

- `notes/architecture/components.csv`, `records.csv`, `exchanges.csv`,
  `roles.csv` — Assemble’s mapped component, store, exchange and role claims.
- `notes/store-promotion-lifecycle-001.md` — Store source inspection and
  synthetic recovery model.
- `notes/publish-receipt-contract-001.md` — draft P1 effect/receipt contract.
- `notes/log-topology-failure-001.md` — paired failure cases and topology
  consequences.
- `notes/log-boundaries-and-volume-001.md` — candidate boundaries and formula.
- `notes/gaps-001.md` and `notes/pack-rules-review-001.md` — owner decisions,
  confirmed position relationships, reader gaps and remaining Pack questions.
