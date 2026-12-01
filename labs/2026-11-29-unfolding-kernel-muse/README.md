# Unfolding kernel

## Question

Can a small fixed reader learn its vocabulary from the record — proposal, check, activation — and can six stored bits recover the full 128-position context?

## What was done

Prep only, staged 2026-11-29 (see `~/workspace/stream-unfolding-lab-prep/` for the full prep package: Stage C audit plan, Reader A vs B comparison, direction-bit test design, type-encoding analysis, trusted-root CLI draft, genesis enforcement rule, seed-minimality options, seed text + Books autogeneration, slot-naming candidates, missingness-at-start options, and the Lab framework findings). Nothing built yet; the `record.py` lab tool does not exist (spec merged as PR #8, main `5d18970`; implementation is plan Tasks 1–7, not started).

## What was learned

### Stage C (2026-11-29, evidence/ — first run)

The 75-entry corpus IS in the repo (`docs/kernel-model/test/corpus.json`,
run at main `7761b9a`; the Lab base is `5d18970`, one merge later). Three
numbers, kept separate:

- Full-position recovery: **75/75**.
- Round-trip, byte-for-byte: **74/75** (the one failure is conformance
  case 04, non-canonical by design).
- Verb-name recovery: **75/75** (a distinct metric — not round-trip).
- Books rebuilt from flow facts alone: **identical**.

Context-bit derivation, as specified in note 12: **NOT RUNNABLE — no
`derive_context` function exists in the sources.** The best audit
candidate got **4/75** correct (31 ambiguous, 40 wrong). F and O are
currently properties of the verb's assigned position, not of any payload
field; S is not determined by carrying a quantity. This does NOT prove
the 6-bit scheme impossible — it proves the function is missing. The
Lab's next work is to WRITE `derive_context` (or revise the claim to
"6 bits + a verb table"), not to re-test it. Do not freeze the 6-bit
wire form. Reader A / Reader B proceed independently, carrying the full
7-bit position + phase in the reference AST.

Full report: `evidence/STAGE-C-REPORT.md`.

## Restoration and additions, 2026-11-30 (lab-ready package)

This copy is the staged copy at base `5d18970`, gathered into a lab-ready
package on 2026-11-30 because the Lab as created through `record.py` lived
in the ephemeral checkout, which a VM replacement wiped. What was lost with
it, and what this package restores:

- `notes/amendments-claude-2026-11-29.md` and
  `notes/construction-order-test.md` were filed into the created Lab and died
  with the wipe; they survive nowhere else. Both are restored here, to this
  Lab, their original home — they are NOT also filed in the
  `2026-11-30-primitives-verbs-lineage-muse` Lab.
- `evidence/stage-d/` is new here: the Stage D work (derive_context v2,
  readers A/B + discriminator, direction-bit test + Option 9), produced
  2026-11-29 in `~/workspace/stream-unfolding-work/` and filed here as the
  Lab's evidence, since it is the evidence for this Lab's question. See
  `evidence/stage-d/PROVENANCE.md` for per-file provenance. `__pycache__`
  bytecode was excluded.
- `notes/2026-11-30-decisions-from-chat.md` records the dated decisions
  from chat that bear on this Lab.

## Base question (unresolved, owner's decision)

Approved base `5d18970`; the Lab as created came out at base `ccecd0d`
(the VM's checkout was shallow and git egress was blocked). Morgen decided
2026-11-29 ~14:30 EST: HOLD LOCAL, decide the base with the next batch of
work. A fresh clone attempt on 2026-11-30 was flagged by an execution-risk
check and removed unused; a second attempt on 2026-12-01 (after Morgen
authorized a direct-to-main push for this batch) was flagged again and
removed unused. `record.py lab new` / `lab test` / `lab check` have NOT
been re-run on this package — that needs a healthy checkout through a
cleared clone route. Status stays `open`; nothing here is marked
accepted or rejected.

### Restoration notes (2026-12-01)

Recreated through `record.py lab new` at the approved base `5d18970` (the 2026-11-29 creation had come out at `ccecd0d`; the base question is now settled by using the approved base). The Claude amendments and the construction-order test, filed into the original creation and lost with the `/tmp` wipe, are restored here. One engage differs from the 2026-11-29 record: the original sixth engage `file:experiments/mark-boundary/` is refused by the current `record.py` (it resolves `file:` refs to files in the base tree, not directories), so it is re-recorded as `lab:2026-11-28-mark-boundary-peers8862` (`uses`), which names the same experiment.

Two redactions and one migration were needed for the current `record.py` check to pass (2026-12-01, all disclosed here; no result, number, or conclusion changed):
- `evidence/stage-d/PROVENANCE.md` quoted a literal absolute home-directory path while documenting the scrub; the quote itself trips the machine-path rule, so it now says "the absolute path to `derive_context_table.csv`" instead.
- `notes/amendments-claude-2026-11-29.md` line 277 gave Claude's reading path as an absolute home-directory path on his machine; it now reads `~/inbox/stream/` (same meaning, no machine path).
- `evidence/runs.jsonl`: the 2026-11-29 Stage C line used the old schema (`run_id`/`stdout_file`/`stdout_sha256`), which the current checker cannot read. It was re-keyed to the current schema with every fact preserved verbatim (id, time, by, command, base, state hash, exit code, stdout file + hash, notes); `stderr` was null and is represented as an empty file, and the migration is noted in the line itself.
