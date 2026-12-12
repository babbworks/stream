# Findings register

Uniform capture layer between discovery and disposition. Owner direction
2026-12-12: minute findings, unprobed areas and design questions must not
live only in the document that found them, and tracking must not spread
across new files per investigation.

One row per finding in [`findings.csv`](findings.csv):
`id,date,source,kind,finding,status,owner_gate,next_check`.

## Boundaries

- This register captures. It does not decide, schedule or adopt.
- Work status lives in the spec-register Backlog sheet. A finding becomes
  work only when the owner queues or promotes it there.
- Choices live in the Decisions log (`spec/decisions/`). A finding that
  needs a choice names that gate in `owner_gate`; it is not the choice.
- Imported-material observations stay in
  [`design/outside-comparisons/`](../outside-comparisons/README.md);
  structural kernel questions stay in
  [`design/kernel-explorations/`](../kernel-explorations/README.md);
  session state stays in [`design/sessions/`](../sessions/README.md).
  A finding row may point at those registers; it does not duplicate them.
- No finding lives only in its source document. Any lab, atlas batch,
  comparison, review or probe that turns up a minute finding, an unprobed
  area, a correction or a design question adds or updates a row here in
  the same pass, deduplicating against existing rows.

## Practice

- Ids are `FND-NNN`, assigned in order, never reused. Cite rows by bare
  id (`FND-001`), never `@`-prefixed or as Markdown anchor links
  (concordance; see `design/MARKING.md`).
- `source` names the document and section that found it, so the row is a
  pointer back to evidence, not a replacement for it.
- `kind` is one of: `measured_result`, `design_question`, `unprobed`,
  `correction`, `naming`, `identity_concern`, `staged_work`.
- `status` is one of:
  - `open` — recorded, needs owner disposition or a next check;
  - `staged` — next check defined, awaiting owner queueing;
  - `parked` — recorded deliberately, gated on freeze, Reader design or
    an owner decision; parked is first-class, not lost;
  - `done` — measured, corrected or dispositioned; baseline recorded, no
    action owed beyond the stated `next_check` discipline;
  - `set_aside` — owner set aside without rejecting; history retained.
- `owner_gate` states who or what disposition waits on. Only the owner
  changes a finding to a decision or adoption.
- Update status in place; do not delete history. When a finding is
  dispositioned into Backlog or Decisions, say so in `next_check`.
