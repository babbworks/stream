# Lab approval and open decisions — 2026-11-29

## Approved

- **Lab approved by Morgen (peers8862), 2026-11-29 ~03:19 EST:** Lab
  `2026-11-29-unfolding-kernel-muse`, base main `5d18970`
  (full `5d18970655d14a4bf67394345e377c7a763c73f0`), kind `changes`,
  author `muse`. Question: "Can a small fixed reader learn its vocabulary
  from the record — proposal, check, activation — and can six stored bits
  recover the full 128-position context?"
- **Lab build staged locally** (this folder), 2026-11-29. Not pushed, no PR,
  not merged, not published. The push as a PR is a separate step Morgen
  approves; he merges.
- **Stage C run** (evidence/): the 75-entry corpus audit. Recorded honestly —
  see "What was learned" in the Lab README.

## Still open (not decided by the Lab approval)

- **Option E + Stage A** (from the deep dive: publish seed text v0.1 +
  transcript as Open design prose, then the operator-cell workbook). The Lab
  approval covers the Lab itself, not E/Stage A as a design-document decision.
- **Book key:** (boundary, unit) or (boundary, unit, kind)?
- **Cross-boundary `to` legs:** refuse, or a provisional rule?
- **Minimal-first or generous-first** for the Books?
- **Missingness M-A vs M-B:** absence kinds first-class in the seed from
  line one (M-A, recommended narrow scope in prep file 09) vs a later
  activated extension (M-B).
- **Direction-bit decision:** the five-observable test is designed (prep
  file 02); it has not been run.
- **Type encoding:** Morgen's leaning is E3 (six stored bits + 3 derived
  context bits). A leaning, not a decision — and Stage C now shows the
  context derivation has no function to test, so E3 is gated on *writing*
  `derive_context`, not on re-testing it.
- **"New"/relabelling decisions, the 15 draft GitHub issues, and the
  Discussions proposal** — prepared in `~/workspace/stream-harmonization-round/`,
  still outstanding; separate from this Lab.
- **Lab framework gaps (spec §14, plan Tasks 1–7):** `record.py` + `recordlib/`
  do not exist on remote; the element index (`design/register/elements.csv`)
  does not exist; no `labs/` folder exists on main yet. This Lab was built
  by hand following the spec, not through the tool — see STAGING-NOTES.md.
