# Spine: component names, layers and naming collisions

Built 2026-12-01 from `reference/foundation/build/GENERAL-SPEC.md` (component operating accounts), `docs/VISION-AND-SERVICES.md`, `reference/work/docs/service-boundaries.md` and `service-hierarchy.json`. `components.csv` holds 32 components with ids `C-<NAME>`; `glossary.csv` is seeded with the 159 terms the general specification defines. Both are starting points. Readers add rows they find and correct rows they can show are wrong.

## Layers

| Layer | Components |
|---|---|
| system | Assemble |
| intent and identity | ABC |
| preparation and production | MAKE, Preparation Bundles, Dispatch |
| domain execution | News Researcher, Regional News, Sector Research, Geospatial processors |
| review and integration | Digest and record review, Join |
| coordination | WORK, Tasktivity, Issues, Repos |
| execution and operations | Mach, Workwarrior, Operations, Workwarrior stream, Operations telemetry |
| records and data | Records, Service Data, Operator Index |
| publication | Publish |
| projection and interaction | Operator, Explore, Sitesical, Reader (proposed) |
| setup and configuration | Autos, Machine Flows, Assemble Specs, Assemble Extension |

## Naming collisions to respect

- **"Stream"** inside Assemble's own documents means Workwarrior's append-only actor activity stream (`C-WW-STREAM`). The Stream standard appears only in the Stream study documents. In the map, use the Assemble meaning; if a file means the standard, say "the Stream standard".
- **Operations** is a Workwarrior microservice whose contract and (in progress) source ownership move to WORK. Use `C-OPERATIONS` and record the move as a dependency and an overlap, not as two components.
- **Records** is not the Operator Index. Records-named schemas and paths are implementation aliases until a migration. Record both names.
- **Review** and **Join** sit under MAKE in the hierarchy (`make.review`, `make.join`); file them under their own ids, with MAKE as parent.
- **Bay** belongs to Join (the isolated staging area) and is used by Publish (the shared Bay for issue packages). Record each use, and any difference, as an overlap.
- **Desk** (worksheet, cards, baseline site) appears in review and in Publish. Do not guess which component owns it: add it to `overlaps.csv` with the evidence.
- A component that is not in `components.csv` goes into `components-additions-<BATCH>.csv` with a proposed `C-<NAME>` id.
