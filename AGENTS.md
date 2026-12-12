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
- For imported material compared against Stream — outside papers, theorems
  and ideas, and what they suggest — read
  [`design/outside-comparisons/README.md`](design/outside-comparisons/README.md):
  the Outside Comparisons Register, its two postures (compare as-is and
  revisionary), and the ingestion protocol. Research guidance, not a
  normative specification.

## Project documents

Living workbooks are in [`design/registers/`](design/registers/README.md).
Read its README first.

| Need | Look in |
|---|---|
| The model and its math, verb candidates, stems, self/other pairs | `design/registers/stream-init-ledger` |
| Decisions, kernel rules, links, runtime moments, operation adjustments, Reader design, representation profiles, packs, heuristics, documents | `design/registers/stream-spec-register` |
| The design backlog (Backlog sheet; work status lives there) | `design/registers/stream-spec-register` |
| Outside sources and adoption status | `design/registers/stream-research-register` |
| Imported material compared with Stream: tagged observations, suggested tests, two postures | [`design/outside-comparisons/`](design/outside-comparisons/README.md) |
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

## Outside comparisons — imported material

When the owner (or anyone) introduces imported mathematical, scientific or
philosophical material for conceptual or technical comparison with Stream —
a paper, a theorem, a design tradition, a philosophical idea — it goes
through the Outside Comparisons Register in
[`design/outside-comparisons/`](design/outside-comparisons/README.md).
Read that README and its `comparison-template.md` before starting. The
register is research guidance and inspiration tracking, never normative:
registration is not adoption, an analogy is not a claim about Stream, and no
spec change flows directly from a comparison.

- Log a source row first (`sources.csv`, `EXT-SRC-NNN`), even if the
  comparison itself is pending. Record honestly how much was read:
  `read_in_full`, `mapped_from_note`, `bibliographic_only`, or
  `abstract_only`. Never claim a full read that did not happen.
- Read the source in its own terms before mapping it onto Stream. Compare
  against the master-overview baseline named in the register README, pinned
  to a commit, and record that baseline on the source row.
- Tag every observation (`observations.csv`, `EXT-OBS-NNN`):
  `confirmed_resonance`, `open_question`, `amusing_only`, or
  `divergence_break`, with its layer and the Stream contact point. No
  observation states a stronger claim than the comparison document behind it.
- Declare the posture. **Posture A, compare as-is** (`compare_as_is`, the
  default): the imported idea is assessed against the spec and fundamentals
  as they stand. **Posture B, revisionary** (`revisionary_candidate`): the
  idea proposes adjusting the spec or a fundamental, minor or major, toward a
  more powerful universal system of logging activities. A revisionary
  candidate is a proposal, never a disposition: its row must state the
  fundamental touched, invariants preserved or broken, layer, minor-vs-major
  classification, reversibility, and the test or vector that would settle it.
  Disposition is the owner's, through the spec-register Backlog or the
  Decisions log.
- Extract register rows in the same pass as the comparison document —
  source, observations, suggested work (`suggested-work.csv`,
  `EXT-WORK-NNN`) — deduplicating against existing rows. Suggested work
  defaults to `parked`: recorded, not scheduled, not lost. Only work the
  owner has actually queued is `queued`.
- Promotion follows the standing rules below: a suggested test that runs
  becomes a lab; a result that bears on the spec enters the Backlog or
  Decisions log only through the owner gate. Only the owner changes a
  version or a state, and only the owner records a decision or an adoption.
- Cite register rows by their bare id (`EXT-WORK-001`). Do not prefix them with
  `@` or write them as Markdown anchor links: concordance treats those
  forms as explicit references to marked elements, and register rows are not
  marked elements (see `design/MARKING.md`).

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
