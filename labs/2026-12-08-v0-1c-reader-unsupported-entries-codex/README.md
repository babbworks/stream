# v0.1c reader unsupported entries

## Question

How should the Reader identify entries whose clock-based authority no longer
passes after a time anchor reversal, while preserving the kernel verdicts?

## Capture note (2026-12-12)

This lab was preserved as an empty skeleton (8 files, 0 engagements) on the
research-preservation branch. The substantive work had already landed in the
main tree. At the owner's direction on 2026-12-12 the lab was captured rather
than closed as superseded: this README records, with provenance, where the
work lives and what it established. Preservation and capture are not adoption;
the lab remains open.

## What was done

The question was decided and implemented in the main tree, not in this lab:

- **Owner decision d-092 (2026-12-08):** the Reader marks entries after a
  reversed time anchor as unsupported when it builds a view. The kernel
  rewinds the clock and keeps its verdicts; it does not re-check later
  entries. The alternative — kernel re-checks every later entry and keeps an
  unsupported list — was set aside so the kernel stays simpler
  (`spec/decisions/decisions.csv`, `spec/decisions/options.csv`).
- **Spec text:** v0.1c section 6, anchor limit and correction plus the
  reversal reading: a move record with mu alone citing a live time anchor
  reverses it; second reversal refused 602; only a root or the anchor
  grant's granter may reverse (705 otherwise); other bookkeeping
  continuations refused 601; whether a bind or pin can be reversed remains
  open as d-093 (`spec/versions/v0.1c.md`).
- **Reader assessment:** `kernel/v0.1c/reader/support.py` rechecks each
  affected accepted entry from its original pre-entry state, with the latest
  live anchor at its own position excluding the subsequently reversed
  anchor. An entry is assessed unsupported only when the revised submission
  fails with a clock-authority code (610, 705, 706, 707, 709 or 715).
  Kernel verdicts and effects are retained.
- **View marking:** `kernel/v0.1c/reader/view.py` adds `support:
  unsupported` and `support_details` (anchor, reversal, rewound clock, code,
  reason) to the first fact record of an assessed entry, alongside the
  original verdict. The CLI state report lists `unsupported_positions` with
  the basis stated: original kernel replay; unsupported entries retain their
  recorded effects (`kernel/v0.1c/cli/stream.py`).
- **Vectors and tests:** KM03 exercises anchor reversal authority and clock
  return (`kernel/v0.1c/vectors/kernel-v0.1c-moves.jsonl`).
  `kernel/v0.1c/tests/test_support.py` covers rewound-clock grant authority
  (705), anchor limit (715), alternative fallback grant, later live anchor
  at entry position, batches and compound entries, repeated and multiple
  reversals jointly removing the authority clock, CLI reporting without
  changing verdict or log bytes, and state keeping original effects while
  flagging unsupported. Verified at capture, 2026-12-12: 9 tests pass.
- **App standing:** the v0.1c app marks clock-dependent entries unsupported
  after an anchor reversal without changing original verdicts; the
  assessment is experimental, has targeted coverage, and has not been
  proven for every possible history (`kernel/v0.1c/app/README.md`).

## What was learned

- Refusal is a one-time verdict at an entry's position; a later clock
  correction marks, never retroactively refuses (d-073, P3).
- Support is a Reader-side, view-time assessment, not a kernel state:
  original effects stand, and the unsupported marking carries its own
  evidence (anchor, reversal position, rewound clock, failing code).
- Rechecking from the original pre-entry state with the live-anchor clock
  at that position handles fallback grants and later live anchors
  correctly in the tested cases: an entry with another authority path, or
  a later live anchor restoring the clock, is not marked.
- Multiple reversals compose: assessments accumulate per reversal, and
  jointly removing every live anchor yields a null clock assessment.

## Limits and open items

- Coverage is targeted, not exhaustive: not proven for every possible
  history (app README). Compound entries are marked on the first fact
  record only.
- d-093 remains open: whether a pack bind or peer pin can ever be
  reversed; refusal 601 stands meanwhile.
- Graded or distance-based unsupported marking in Reader views was later
  parked as a register candidate from the Aaronson-Watrous comparison;
  it is not part of this lab's decided behaviour.
