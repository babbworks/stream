# Registers

Living workbooks for the Stream standard. Each is kept as `.ods` (master) and
`.xlsx` (counterpart, kept in step by converting with LibreOffice).

| Workbook | Holds |
|---|---|
| `stream-init-ledger` | The model and its math: coordinates, moves, derivations, paths, evidence, questions, verb candidates, stems, self/other pairs |
| `stream-organization-unfolding` | Proposed research crosswalk: organizational seed choices, concerns, patterns, traces, findings, packs, sources, and generated phase and move projections |
| `stream-spec-register` | Engineering and spec tracking: goals and approaches, decisions, kernel rules, links, runtime moments, operation adjustments, Reader design, representation profiles, packs, heuristics, documents, backlog |
| `stream-research-register` | Outside sources, lineage and adoption status |
| `stream-accounting-pairs` | The 28 account-category pairs and 56 directional phrases |
| `stream-test-results` | Test runs, vectors and benchmarks |
| `stream-implementations` | Kernel construction across languages |
| `stream-concordance` | Generated, not edited: every marked element (glossary terms, spec marks, design prose elements, decisions, register rows, vectors), where it is defined by file and line, every explicit reference to it, declared dependencies, and problems. Built from marks, never from word matching (`design/MARKING.md`). Rebuild with `python3 design/tools/concordance.py build`, then write the `.ods` with LibreOffice |

Imported material compared with Stream is tracked in
[`design/outside-comparisons/`](../outside-comparisons/README.md), the
Outside Comparisons Register: CSV tables of sources, tagged observations
and deduplicated suggested work, with the comparison documents behind
them. It is distinct from `stream-research-register` above, which holds
outside sources, lineage and adoption status. The comparisons register
cross-references sources and records what comparisons observed and
suggested; the research register records where outside material came from
and whether any of it was adopted. Neither adopts anything: adoption is an
owner decision in the Decisions log, and the spec-register Backlog remains
the one action backlog. Parked suggested-work rows in the comparisons
register are not tasks and do not enter the Backlog until the owner queues
or promotes them.

`stream-init-ledger` and `stream-research-register` were first produced by the
lab `labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/`;
that lab keeps its original copies in `artifacts/` as its record. Edit the
copies here.

Minute findings, unprobed areas, corrections and design questions from any
investigation are captured uniformly in [`findings.csv`](findings.md)
(`FND-NNN`), the capture layer between discovery and disposition. It is a
CSV beside the workbooks, not a workbook: one row per finding, pointing
back to its source document. It neither schedules nor decides; work status
stays in the spec-register Backlog and choices in the Decisions log.

Work status values: Backlog, In progress, In review, Blocked, Paused,
Complete, Canceled. Nothing here is adopted unless the owner has decided it.

The organization-unfolding workbook is a research snapshot, not a replacement
for the other registers. Its **Overlap and refresh** sheet identifies copied or
derived material, the authoritative source, and refresh limitations. Its phase
and move projections are not live links: regenerate and verify them when the
initialization ledger changes. Source document links and IDs are references,
not automatic synchronization of decisions or status. Its question and finding
IDs were renamed on 2026-12-12 to resolve d-088 short-id collisions with
`stream-init-ledger`: `Q01`–`Q14` → `OU-Q01`–`OU-Q14`, `F01`–`F21` →
`OU-F01`–`OU-F21`, and choice IDs likewise (`Q01-O01` → `OU-Q01-O01`).
References in this workbook and in `stream-test-results` use the new labels;
`stream-init-ledger` IDs are unchanged.
