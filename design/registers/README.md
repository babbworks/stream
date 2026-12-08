# Registers

Living workbooks for the Stream standard. Each is kept as `.ods` (master) and
`.xlsx` (counterpart, kept in step by converting with LibreOffice).

| Workbook | Holds |
|---|---|
| `stream-init-ledger` | The model and its math: coordinates, moves, derivations, paths, evidence, questions, verb candidates, stems, self/other pairs |
| `stream-spec-register` | Engineering and spec tracking: goals and approaches, decisions, kernel rules, links, runtime moments, operation adjustments, Reader design, representation profiles, packs, heuristics, documents, backlog |
| `stream-research-register` | Outside sources, lineage and adoption status |
| `stream-accounting-pairs` | The 28 account-category pairs and 56 directional phrases |
| `stream-test-results` | Test runs, vectors and benchmarks |
| `stream-implementations` | Kernel construction across languages |
| `stream-concordance` | Generated, not edited: where every tracked id and topic (for example v0.1c C9) is defined and referenced across spec, decisions, registers, prose, code, vectors, labs and docs. Rebuild with `python3 design/tools/concordance.py build`, then write the `.ods` with LibreOffice |

`stream-init-ledger` and `stream-research-register` were first produced by the
lab `labs/2026-12-05-initialization-synthesis-and-session-robotics-codex/`;
that lab keeps its original copies in `artifacts/` as its record. Edit the
copies here.

Work status values: Backlog, In progress, In review, Blocked, Paused,
Complete, Canceled. Nothing here is adopted unless the owner has decided it.
