# Notes for agents working on STREAM

## Where things are

- `design/` is the versioned, ongoing record of the whole standard: elements,
  relationships, status, attribution and earlier designs. Read
  [`design/README.md`](design/README.md) before changing anything about the
  standard's content or status.
- `spec/`, `docs/`, `crates/`, `packs/`, `web/` and `experiments/` hold the
  source material that `design/` points to.
- `babbworks/babb-home` renders copies of `design/` on the website. Edit here,
  never in those copies.
- For unfolding, Lean and organizational research, read
  [`design/RESEARCH-METHOD.md`](design/RESEARCH-METHOD.md): the owner's working
  method, layered evidence boundaries and shared scenario indexes. It is
  research guidance, not a normative specification.

## Project documents

Living workbooks are in [`design/registers/`](design/registers/README.md).
Read its README first.

| Need | Look in |
|---|---|
| The model and its math, verb candidates, stems, self/other pairs | `design/registers/stream-init-ledger` |
| Decisions, kernel rules, links, runtime moments, operation adjustments, Reader design, representation profiles, packs, heuristics, documents | `design/registers/stream-spec-register` |
| The design backlog (Backlog sheet; work status lives there) | `design/registers/stream-spec-register` |
| Outside sources and adoption status | `design/registers/stream-research-register` |
| Account-category pairs and their phrases | `design/registers/stream-accounting-pairs` |
| Test runs, vectors, benchmarks | `design/registers/stream-test-results` |
| Kernel construction by language | `design/registers/stream-implementations` |
| Where any element is defined and referenced, and what depends on it | `design/registers/stream-concordance` (generated: `python3 design/tools/concordance.py build`; `where`, `impact`, `check`, `new`); marking rules in `design/MARKING.md` |
| Open decisions written as prose, with defaults | `design/stream/persistent-questions.md` |
| Tasks for contributors to pick up | `stream-spec-register` Backlog; `design/work-queue/` retains recovered-file review details (CSV source; rebuild with `mach sheets build design/work-queue`) |

Working with the workbooks:

- The `.ods` file is the master. After editing, write the `.xlsx` counterpart
  from it with LibreOffice (`soffice --headless --convert-to xlsx`) so both
  match, and check that formulas still compute.
- Add rows; do not delete history. Mark anything you propose as proposed, with
  your name and the date. Only the owner records a decision or an adoption.
- Work status values: Backlog, In progress, In review, Blocked, Paused,
  Complete, Canceled.
- Taskwarrior, if used, is a working copy rebuilt from the Backlog sheet; write
  status changes back to the sheet.
- A lab keeps its own copies of what it produced. Do not edit a lab's
  `artifacts/`; edit the living copy in `design/registers/`.

## Labs

Work that tries something out goes in a lab: `python3 design/tools/record.py lab
new …`, then follow the `AGENTS.md` it writes. See the Labs section of
`design/README.md`.

## Rules

- Only the owner changes a version or a state.
- Do not remove or hide earlier designs.
- A build or experiment is not a design version.
- Do not mark anything as approved by the owner unless the owner approved that
  item.
- Link to files on the default branch unless the owner asks for a fixed commit.
- Element ids are public link targets on the website. Do not rename them.

## Checks

```sh
python3 -m unittest design.tests.test_design design.tests.test_inventory \
  design.tests.test_elements design.tests.test_labs design.tests.test_working \
  design.tests.test_engage design.tests.test_evidence design.tests.test_status \
  design.tests.test_publish
python3 design/tools/record.py elements check
python3 design/tools/record.py lab check
python3 design/tools/concordance.py check
cargo test
```
