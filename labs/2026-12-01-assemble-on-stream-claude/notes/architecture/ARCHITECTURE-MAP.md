# Assemble architecture map

Working map of the documents at Assemble `0de5399`, prepared for review on 2026-12-02. It describes source claims and proposals, not an audit of installed services. The imported documents are dated and sanitized; their implementation claims have not been requalified. This map is sufficient to discuss the architecture and identify modelling questions, but is not an exhaustive inventory.

## System and service boundaries

```mermaid
flowchart LR
  Owner[Owner / authorized actors] --> ABC[ABC: intentions, entities, contracts]
  Owner --> WORK[WORK / Tasktivity: coordination and tasks]
  ABC -->|work request and context| MAKE[MAKE: preparation and coordination]
  WORK -->|selected work and context| MAKE
  MAKE --> Prep[Preparation: questions and bundles]
  Prep -->|reviewed inputs| Dispatch[Dispatch: frozen assignment]
  Dispatch -->|assignment| Worker[Workers / Mach execution]
  Worker -->|sealed return| Review[Digest and granular review]
  Review -->|exact proposal and authorization| Join[Join: integration and staging]
  Join -->|authorized promotion| Store[Owning domain stores]
  Join -->|staged inputs| Publish[Publish: draft products]
  Store -->|eligible exports| Publish
  MAKE -->|observations| Ops[Operations: attempts and activity]
  Worker -->|observations| Ops
  ABC -->|projection| Operator[Operator / Index / Explore]
  MAKE -->|projection| Operator
  Publish -->|separate release and delivery| Destination[Destinations / readers]
  Autos[Autos: installation and reconstruction] -.->|install and configure| MAKE
  Autos -.->|install and configure| Worker
```

Arrows indicate documented or described relationships, not a claim of a single transport or a live integration. Cross-service records keep native identity and authority. The Mermaid diagram is a simplified view; the exchange register and matrices contain finer distinctions and unresolved links.

| Component | Responsibility and ownership boundary |
|---|---|
| ABC | Captures original intentions, company objects, relationships and adopted decisions. A drafted contract is not adopted merely because it is complete. |
| WORK / Tasktivity | Coordinates scope, assignments, tasks, revisions and commitments. It does not become the native writer for each service's records. |
| MAKE | Owns questions, preparation and production coordination. Preparation, freezing, execution and acceptance are separate. |
| Dispatch / workers / Mach | A Dispatch freezes identity, scope and return requirements. Workers and Mach perform bounded execution under their own approval and receipt boundaries. |
| Review / Join | Digest and granular review are separate. Join binds authorization to an exact proposal; isolated stage and production promotion are separate actions. |
| Operations | Records assignments, attempts and observations. A later source receipt says its source moved to WORK on local branches; installation and live correlation were not qualified by that receipt. |
| Domain stores | Keep accepted substantive information and native correction rules; consumers and projections do not automatically acquire write authority. |
| Publish | Reads reviewed/eligible inputs and renders products. Building, sending, deployment and release are distinct. |
| Autos | Installs exact reviewed code and orchestrates declared transfer and reconstruction. Installing a replica does not confer native writer or decision authority. |
| Operator / Index / Explore | Present native records and bounded interactions. A projection is not an independent decision maker. |

Source basis: `docs/VISION-AND-SERVICES.md`; `reference/abc/specs/assemble/component.json`; `reference/make-specs/specs/assemble/component.json`; `reference/publish/specs/assemble/component.json`; `reference/autos/specs/assemble/component.json`; `reference/work/docs/operations-transfer-receipt.md`.

## Agreements and records

The common specification resource format `assemble-specs/resource/v1` describes components, terms, interfaces, commands, layout, reconstruction and evidence. It is a catalogue, not authority to execute. The MAKE process interface `make-service/v1` provides bounded native reads, Dispatch inspection and export: the export writes a projection outside the native store. The question and preparation request contracts use request keys, exact hashes and receipts to support replay and recovery. `tasktivity-basics-handoff/v1` preserves selected task revision and selection hashes; it does not authenticate the caller or execute an assessment. See `contracts.csv` and `exchanges.csv` for candidate agreements and handoffs.

Records are not all stored or revised alike. The sources describe MAKE profiles and external immutable artifacts; request and review receipts; hash-linked Bay and question-context JSONL journals; SQLite gap and performance ledgers; git-backed materials; and derived exports. Some inputs are rebuildable while decisions alongside them are not: the gap register has derived sightings as well as recorded closure and parking decisions. Storage and ownership need to be read at record level in `records.csv` and `matrices/records-by-component.csv`, not inferred from a component name.

Source basis: `reference/make/docs/service-interface.md`; `reference/make/docs/native-question-requests.md`; `reference/make/docs/preparation-bundles.md`; `reference/make/docs/bay-event-log.md`; `reference/make/docs/gaps.md`; `reference/make/docs/ledger.md`.

## Working map files

- `components.merged.csv` and the ten other merged table files preserve the reader rows and their source references. `glossary.csv` remains the spine seed; `glossary.merged.csv` adds reader terms.
- `matrices/exchanges-long.csv` and `exchanges-by-component.csv` show recorded handoffs; `records-by-component.csv`, `roles-by-component.csv`, `contract-coverage.csv` and `storage-formats.csv` provide other generated views.
- `NATIVE-READOUT.md` gives the detailed MAKE path and `RECOVERY.md` records reader coverage and limitations.

The current merge contains 49 component rows, 208 record rows, 131 contract rows and 112 exchange rows. These are **unreconciled row counts**: duplicates and partial coverage mean they are not counts of distinct real entities. Of 112 exchange rows, 35 have no contract text; that may mean missing documentation or incomplete extraction. There are 67 automated warnings in `problems.csv`, including unresolved component identifiers, missing or unnormalized source paths, roles without component IDs, and a duplicated component addition. These need resolution before the generated matrices can be treated as complete or authoritative. The storage-format summary groups free-text labels, so it is not a normalized count of stores.

## Owner review questions

1. Do the service boundaries and the distinction between review, staging, promotion and publication match the intended architecture?
2. Who owns the issue-item decision recorded in the shared Bay journal: MAKE, Join, Publish, or a separately named editorial authority? The documents inspected so far do not settle sole ownership.
3. Which open or stale claims in `overlaps.csv` matter to the redesign? In particular, distinguish the historical Operations source transfer from installation and live qualification.

This is the review boundary. Mapping the architecture into Stream comes after the owner has had a chance to correct it; no new topology or standard behavior is assumed here.
