# Phase 2 recovery audit

2026-12-02. The phase 2 readers were interrupted by the Claude API rate limit. None reported completion; existing rows are unverified working material, not coverage evidence. The phase 1 manifests remain the assignment lists. A transcript mentioning a file or issuing a read command does not establish that the entire file was successfully read.

| Batch | Manifest files | Surviving phase 2 tables | Recovery state |
|---|---:|---|---|
| A | 29 | overlaps 2, decisions 8 | All files have coverage entries: 13 full and 16 skimmed. Large crosswalks, assessment indexes, provenance inventories and implementation code have not been fully analyzed. |
| B | 122 | capabilities 61, contracts 25, records 37 | Partial; continue reading and fill remaining tables. |
| C1 | 70 | capabilities 4, contracts 13, decisions 31, dependencies 4, exchanges 15, glossary 28, lifecycles 14, records 13, roles 2, overlaps 3 | Recovery has logged all 70: 64 read in full, 6 skimmed. Extraction is incomplete; issue-item decision ownership remains open. |
| C2 | 36 | capabilities 70, components 8, contracts 16, records 45 | Partial; continue reading and fill remaining tables. |
| D1 | 50 | capabilities 30, contracts 34, exchanges 29, records 28, roles 17; dependencies header only | Partial; generation of dependencies failed. |
| D2 | 9 | capabilities 45, components 10, contracts 23, dependencies 41, exchanges 31, records 39, roles 15 | Partial; no completion report, and missing tables must not be assumed empty. |
| E | 64 | capabilities 61, contracts 20, exchanges 37, records 46 | Partial; generation scripts encountered errors. |

CSV row widths and headers were checked against the merge script's schemas; the surviving files have consistent widths and expected headers. This does not verify their evidence, completeness, or correctness. Preserve these files while reconciling them with the sources and avoid duplicate rows on resumption.

The original parent and reader transcripts survive in Claude's local session storage. Temporary scratch scripts also survive at the time of this audit; they may contain draft material but are not durable or validated outputs. Do not run them against the original tables without inspection.

The merge script was changed to write `glossary.merged.csv` and include the spine seed instead of overwriting `glossary.csv`. Recorded test `20261202T052304536958Z` ran it on a temporary copy of the incomplete inputs and verified that the seed stayed byte-for-byte unchanged and the merged file was created. This does not validate the map or the correctness of its matrices. Its contract coverage and storage summaries need review for completeness and interpretation before the final merge.

Next: establish file-by-file phase 2 coverage with explicit evidence, read all unconfirmed sources, check surviving rows against their citations, then reconcile and derive the matrices. The owner reviews the native map before Stream modelling.

Recovery checkpoint: `read-log-recovery-C1.csv` lists all 70 C1 files and distinguishes full reads from six skims. The C1 tables capture selected findings, not every relevant fact; reconciliation remains. The 31 tracker decisions describe a dated historical snapshot, not current owner decisions. A temporary-copy merge check (`20261202T053203389443Z`) found no C1 component or source-path warnings except the deliberately unassigned owner in `REC-C1-004`, tracked in `OVL-C1-001`. An earlier test (`20261202T052837576140Z`) failed on that same open question. Neither test checks semantic accuracy or completeness. `NATIVE-READOUT.md` is a concise, preliminary source-backed review aid, not a completed map.
