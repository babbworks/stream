# Assemble on Stream: sequence

Revised 2026-12-01 after the owner's redirect: the aim is a complete picture and architecture of Assemble (ABC down to Publish, with Autos as the means of install and setup), recorded first in Assemble's own words, then modelled in Stream. Everything Assemble has become is raw material for a new, stronger Assemble that keeps its microservices and responsibility boundaries and gains a more unified approach to records and event logging.

## Pins and rules

| Pin | Value |
|---|---|
| Assemble | `babbworks/assemble` (public since 2026-12-01), local clone `~/github/babbworks/assemble`; read at `0de5399` (branch `study/stream-reader`, over `6582fd6` on `main`) |
| Stream | `2e8acae` (reader r2, v0.1b with v0.1c hardening), plus lab `reader-time-header` and the unmerged `lab/evidence-contracts` |
| Size | 380 files, about 380,000 words, about 90% in `reference/` (imported copies of the services) |

- This lab is meant to be **published**. Assemble documents may be copied in, altered and evolved. Copies carry their source path and commit; an altered copy says what changed. Until the owner publishes the lab it stays local.
- Each phase ends with named outputs in this folder and a `lab note`. A phase without its output is not done.
- **Assemble's words first.** The architecture map uses Assemble's own terms, ids and names. Stream terms (positions, verbs, `in`, `is`, `may`, `to`) do not appear in it. Translation happens only in phase 3.
- The lab ends at phase 6. Anything larger becomes a new lab.

## Phases

| # | Phase | Output | State |
|---|---|---|---|
| 0 | Frame: lab, pins, folders, lab room | this file; `lab.json`; inventory rows | done |
| 1 | Read every file once for state changes | `phase1/catalogue.csv` (932 rows), `read-log.csv`, `state-change-families.md` | done |
| 2 | **Assemble-native architecture map.** 2a: a spine (canonical component names, layers, vocabulary) built from Assemble's top-level documents. 2b: seven readers fill the tables in `architecture/TABLES.md` from the same file batches, using the spine's ids. 2c: merge, reconcile, derive the matrices, list overlaps and conflicts. 2d: review with the owner. | `architecture/*.csv`; derived matrices; `overlaps.csv` | proposed |
| 3 | **Model in Stream.** From the map, not from the catalogue: take each component, record, contract and exchange and model it on Stream. Mark each **fits**, **needs an interpreter** or **strains the kernel**. Run the two worked paths (monthly release note; manufacturer reporting) as synthetic logs on reader r2. | `mapping.csv`; `traces/*.jsonl`; recorded runs | proposed |
| 4 | **Shape and volume.** Lines per day per component, line size, gap distribution, log count; replay synthetic logs of 10^4, 10^5 and 10^6 lines on r2. | `volume.csv`; benchmark runs; limits found | proposed |
| 5 | **Redesign.** One unified record and event-logging design for Assemble that keeps the microservice and responsibility boundaries: what each service records, ids and request ids, authority, time roles, artifact references, log topology. One short page per service. | `redesign.md`; `services/<name>.md`; `adjustments.csv` | proposed |
| 6 | **Hand back.** Promote Stream findings through `lab promote`; offer Assemble changes on a branch in Assemble's repository for its owner to accept; set the lab's status and what was learned. | proposals; one Assemble branch; status row | proposed |

What phase 1 is still good for: seeding the exchange and lifecycle tables, volume classes for phase 4, and 85 recorded repeats and five recorded file disagreements for the overlap list. It is not the map, because it is organised around changes and not around structure.

## Phase 2 in steps

| Step | Who | Output |
|---|---|---|
| 2a Spine | One reader (the lead), from `docs/VISION-AND-SERVICES.md`, the foundation `GENERAL-SPEC`, service boundaries and the phase 1 catalogue | `architecture/components.csv`, `glossary.csv` seed, component ids `C-<NAME>` |
| 2b Fill | Seven readers on the phase 1 batches, each filling the tables for its files with spine ids | `architecture/<table>-<batch>.csv` |
| 2c Merge | Lead | one file per table; `overlaps.csv`; matrices (component by component exchanges, component by record writes and reads, role by component, contract coverage) |
| 2d Review | Owner | corrections folded in; the map declared stable enough to model |

## Layers to cover

ABC (intentions, entities, commitments, adopted decisions) · MAKE (questions, preparation, dispatch, production coordination) · research and domain workers · Review and Join (decisions, exact change proposals, bays) · WORK and Tasktivity (coordination, tasks) · Operations (attempts, activity) · records and domain stores · Explore · Publish (editions, release, delivery) · Foundation · Workwarrior · Sitesical and the Reader (projection and interaction, noted but not studied in depth) · Autos (setup, install, reconstruction, treated as a cross-cutting layer).
