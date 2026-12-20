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
  [`design/outside-comparisons/METHOD.md`](design/outside-comparisons/METHOD.md)
  and [`design/outside-comparisons/README.md`](design/outside-comparisons/README.md):
  the uniform outside-comparison/method-adoption protocol, the Outside
  Comparisons Register, and its two postures (compare as-is and revisionary).
  Research guidance, not a normative specification. No outside concept
  enters a spec, profile, Reader, or method without a
  `design/synthesis/fuse-tracking.csv` row naming its law, principle/patch
  classification, recurring costs, settling test, falsifier, and owner gate.

## Project documents

Living workbooks are in [`design/registers/`](design/registers/README.md).
Read its README first.

| Need | Look in |
|---|---|
| The model and its math, verb candidates, stems, self/other pairs | `design/registers/stream-init-ledger` |
| Decisions, kernel rules, links, runtime moments, operation adjustments, Reader design, representation profiles, packs, heuristics, documents | `design/registers/stream-spec-register` |
| The design backlog (Backlog sheet; work status lives there) | `design/registers/stream-spec-register` |
| Outside sources and adoption status | `design/registers/stream-research-register` |
| Imported material compared with Stream: tagged observations, suggested tests, two postures | [`design/outside-comparisons/`](design/outside-comparisons/README.md); uniform method [`METHOD.md`](design/outside-comparisons/METHOD.md) |
| Outside concepts joined to laws, fuse verdicts, costs, tests, owner decisions | [`design/synthesis/fuse-tracking.csv`](design/synthesis/fuse-tracking.csv) |
| Pure statements: English laws/rules as points/subpoints with standing markers | [`design/synthesis/statements.csv`](design/synthesis/statements.csv); generated story [`statements.md`](design/synthesis/statements.md) |
| Structural kernel questions not yet a lab or decision: options, invariants, settling tests | [`design/kernel-explorations/`](design/kernel-explorations/README.md) |
| Mathematical spaces baseline: mapped/incomplete spaces, primitive computations | [`design/mathematical-atlas/`](design/mathematical-atlas/README.md) |
| Draft Verb Table 128 working table toward affirmed Verb Table v1 | [`design/verb-table/`](design/verb-table/README.md) |
| Frame fence isolation: reported vs authoritative partitions, leaks, options | [`design/frame-fence/`](design/frame-fence/README.md) |
| State and authority map: state objects, transitions, invariants, authority, refusals, gaps | [`design/state-authority-map/`](design/state-authority-map/README.md) |
| Phase pairing: begin/end/sample/instant, pending, direction, frame | [`design/phase-pairing/`](design/phase-pairing/README.md) |
| Wire and time analysis: header check proposal, encoding census, seal limits, anchor/validity/cadence probes | [`design/wire-time-analysis/`](design/wire-time-analysis/README.md) |
| Session state at a pause or pivot: decisions, queued and parked work | [`design/sessions/`](design/sessions/README.md) |
| Minute findings, unprobed areas, corrections, design questions from any investigation | [`design/registers/findings.csv`](design/registers/findings.md) |
| Findings inventory and analysis: amendment batches, clusters, decisions queued | [`design/findings-inventory/`](design/findings-inventory/README.md) |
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
Read [`METHOD.md`](design/outside-comparisons/METHOD.md), that README, and
its `comparison-template.md` before starting. METHOD.md is the uniform
protocol for intake, analogy discipline, concept extraction, principle-vs-
patch classification, recurring-cost accounting, fuse decisions, file
updates by stage, and falsification. The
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

### Philosophical, historical and conceptual material

Adopted by the owner on 2026-12-12 (EXT-WORK-036), supplementing — not
replacing — the protocol above and the two postures. Full guidance:
[`design/outside-comparisons/comparisons/philosophical-ingestion-guidance-draft.md`](design/outside-comparisons/comparisons/philosophical-ingestion-guidance-draft.md)
(filename retained from its draft stage). For philosophical, historical
or other layered conceptual material:

- **Type every load-bearing claim by source layer** before any Stream
  mapping: `fragment`, `doxography`, `reconstruction`, `interpretation`,
  or `editorial` (edition, translation, OCR). An observation must not
  state a stronger claim than its layer supports; where layers conflict,
  record the conflict rather than silently picking a winner, and note
  the transmitter chain for fragments where the source gives it.
- **Keep a term glossary with translation variance:** original term,
  chosen and rejected translations, the work the term does in its
  system, the nearest Stream term if any, and the explicit non-identity.
  Never map an imported term onto a Stream term by name alone.
- **Classify analogy before tagging it:** structural contact (same
  relation pattern, statable without either vocabulary) may be
  `confirmed_resonance` or `open_question`; verbal resemblance is
  `amusing_only` unless structurally restated; inversion on a named
  axis is `divergence_break`. Test: delete both vocabularies and state
  the relation in plain words — if nothing survives, it was verbal.
- **Philosophy cannot settle a mathematical or spec question.** It may
  supply candidate distinctions, name a design axis, suggest a view or
  derived quantity, or expose an unstated assumption. Every Posture B
  candidate from such material carries a settling test in Stream terms
  (vector, probe, lab or scenario) that does not depend on the
  philosophy being true; without one it stays inspiration. Name Stream
  stipulations as stipulations where the source leaves a point
  qualitative.
- **Kernel-formation and combination sources** are asked, in order:
  principle elements (finite/infinite, divisible/atomic, qualitative/
  quantitative); initial condition (state, act or stipulation); what
  orders or differentiates, inside or outside the system; combination
  and its inverse; how identity/appearance arises; what is conserved,
  created, or refused. Each answer gets a layer tag on the source side
  and a spec citation on the Stream side; unanswered is recorded.
- **Copyright, editions and OCR:** record edition, publisher, year,
  digitisation source/identifier, file hash and licence state on the
  source row. Copyrighted texts are not committed and not reproduced
  beyond short attributed quotation. OCR texts carry the caveat;
  original-script, formulas, footnotes and indexes are unreliable until
  verified, and OCR output is never quoted as the author's words
  unchecked.
- **Check modern standing** where feasible: where the source is
  mainstream, idiosyncratic, or superseded. Bibliographic only; it does
  not silently override the supplied source.
- **Register practice:** observations carry layer tags where the claim
  depends on them; suggested work defaults parked, names its settling
  test or is an owner framing note, and is deduplicated against
  existing rows. The owner gate and Posture A/B guardrails above apply
  unchanged.

## Kernel explorations — structural questions

Owner- or agent-posed structural kernel questions that are not yet a lab,
not yet a spec decision, and not an imported-material comparison go through
the Kernel Explorations Register in
[`design/kernel-explorations/`](design/kernel-explorations/README.md).
Read that README before logging one. The register is research guidance,
never normative: registration is not adoption, a question is not a
direction, and an option row is not a design.

- Log the question first (`questions.csv`, `KEX-QNNN`), in the poser's
  terms, with who posed it, its layer, invariants at stake, and a settling
  test. Standing defaults to `parked` after triage: recorded, not
  scheduled, not lost.
- Record options (`options.csv`, `KEX-ONNN`) including the status quo, each
  with posture, fundamental touched, change scale, reversibility,
  invariants, and settling test — or mark it inspiration-only.
- Proposed treatments of the 128, the moves, or the table must state
  generators and relations and how every extension traces back to base
  positions or entries, checked mechanically. An untraceable extension is
  a new stipulation and is named as one.
- Boundaries: imported source to Outside Comparisons, work that runs to a
  lab, disposition to the Decisions log or Backlog through the owner gate.
  This register never holds the decision itself.
- Cite rows by bare id (`KEX-Q001`), never `@`-prefixed or as Markdown
  anchor links, for the same concordance reason as EXT rows.

## Findings — uniform capture

Minute findings, unprobed areas, corrections and design questions from any
lab, atlas batch, comparison, review or probe go in the Findings Register
([`design/registers/findings.md`](design/registers/findings.md),
`findings.csv`, `FND-NNN`) in the same pass that finds them, deduplicated.
No finding lives only in its source document. The register captures; the
Backlog holds work status and the Decisions log holds choices, both through
the owner gate.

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

## kernel/v0.1c Python tests

- Run one test file at a time, the way its own docstring says:
  `python3 -m unittest discover -s kernel/v0.1c/tests -p '<file>.py'`.
  Never run `-p 'test_*.py'` across the whole `tests/` directory in a
  single process — several files `sys.path.insert` different
  directories that both define a same-named helper module (e.g.
  `support`); whichever one a prior file imported first wins for the
  rest of that process, so later files see the wrong module and fail
  with a misleading `AttributeError` that has nothing to do with the
  code under test.
- For a real full-suite run, loop over `tests/test_*.py` and invoke
  each file in its own subprocess (one `unittest discover -p`
  invocation per file). It takes a few minutes, one canvas/UI test
  dominating; run it in the background and check back once rather
  than polling.
- While iterating, run only the test files that exercise the code
  you changed; save the full per-file loop for before a commit/push.
