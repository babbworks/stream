# Sessions

Dated notes recording a working session's state at a pause, pivot or
handover: what was decided, what is queued, what is parked, and what
starts next. Standing record, never normative; a session note records
decisions, it does not make them. Owner decisions recorded here still
live in their proper homes (Decisions log, registers, Backlog); this
folder is the chronological thread that ties a session's pieces together
so paused work is not lost between sessions.

## Why here

`design/` is the versioned, ongoing record of the whole standard, and
the registers (`outside-comparisons/`, `kernel-explorations/`,
`registers/`) already live here. Session notes are the same kind of
standing record. `docs/creation/process/` was considered and rejected
for this purpose: that folder records live investigation steps
(question, source, operation, result), not session state and queue
disposition. Labs ask a question; a session note is not a lab.

## Practice

- One file per session date: `YYYY-MM-DD-<slug>.md`.
- Record main commit and open-PR state at the pause, decisions made
  with their proper homes, queued work in order, parked work with its
  gate, and what starts next.
- Update the note when paused work resumes or is dispositioned; do not
  delete history.
- Cite register rows by bare id, never `@`-prefixed or as Markdown
  anchor links (concordance; see `design/MARKING.md`).
