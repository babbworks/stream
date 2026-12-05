# Brief 001 — Standing owner decisions

**Status: brief, issued by the owner 2026-12-03.** The decisions that
frame this operation. Both agents start from these; everything else is
open. Each entry names who decided, when, and what it constrains. Do not
re-decide them; analyse what follows from them. If a decision's
consequences contradict another decision, that contradiction is a finding,
not a licence to pick a side.

## Decisions that frame this operation

- **Case sensitivity dropped (2026-12-03, Morgen).** Names must not be
  case-sensitive — "it's a trap". N01 is the vector to remove or rework;
  names fold to a canonical case (fold-at-parse vs compare-folded is open,
  issue CS-1). The header alphabet's case distinction is unaffected — it
  is the code (64 symbols), not names. Needs a Decisions-log entry (d-039
  candidate) and a spec-round proposal (issue CS-4). Not yet implemented.
- **The exhaustive full-replay default is pricey and better as an option
  or secondary setting (2026-12-03, Morgen).** The v0.1b reader replays
  every line through the full pipeline on every command. That stays
  available; it stops being the only opening. The profiles (Track C) are
  the work.
- **The math path holds pride of place (2026-12-03, Morgen, and the lab's
  question).** The derivation from the mark to the 128 positions runs at
  construction (768-comparison law check) before any log line is read.
  The launch design is built around it, not the other way round.
- **D1: keep c64 + `records` as the record form and note the reader gap
  (2026-12-02, Morgen).** D1 is not r3-compatible (the reader refuses it
  610). The D1 Pack rule is written as a record-form rule, not a reader
  rule. (Issue V-C3 asks for the vector that covers this.)
- **The six Assemble compositions are confirmed readings, not an adopted
  Verb Pack (2026-12-02, Morgen, "Looks correct").** Approval = ATTEST
  c10 + GRANT c12; hash binding = CREATE c2 + ADMIT c8 + SUPERSEDE c3
  (hash of the full canonical bundle document); transport = CAPTURE c64 +
  `records`; promotion = GRANT c12 + JOIN c72 + SUPERSEDE c3; delivery =
  GRANT c12 + CAPTURE c64 + `acknowledges`. Each still needs its Pack rule
  written. X1 (identical retry) is a confirmed gap.
- **F3 (a) anchors-only + an anchor-authority rule; F4 the
  `acknowledges` form (2026-12-02, Morgen).** Implemented as spec round
  14 (v0.1b@14, reader r3). d-038 (who may write an anchor) is open.
- **F/S/O stored+checked, Option 9 direction, ACT end D=0 phase end,
  book key (boundary, unit) (2026-12-01, Morgen, direction lab §14–15).**
  D-03 answered honestly: no verb-table lookup. The 6-bit form survives
  only as a compact profile.
- **Spec v0.1b is a draft (owner's state, recorded in
  `spec/versions/index.json`).** The §10 choices are `provisional`,
  revisit at the freeze. Nothing in this operation freezes or adopts the
  spec.

## Draft positions (not decisions — do not treat them as decided)

- The lab's ten principles (P1–P10, `notes/principles-001.md`): draft,
  proposed, nothing adopted.
- The P1 minimum receipt contract (c10 carrier proposed, destination-owner
  tightening proposed): drafted, for owner review, not adopted.
- The F3/F4 probe lab's hooks: inert unless used, lab-only.
- The Lenses lab's BQ-03 per-position refusal handling: tentatively
  accepted by Morgen ("we may change it").
- The zone map's Z4.0 (derive probe as a zone): a candidate sub-zone, not
  decided.
- The launch profiles (exhaustive / verified / fast / minimal): proposed
  names, not adopted profiles.

## Standing rules that bind this operation

- GitHub: reads are free; writes need per-action approval (babbworks/stream
  exception: when the owner indicates a push for a batch, branch + PR,
  owner merges, no direct pushes to main). This operation involves no
  pushes.
- Public Board/news copy: general-interest framing, no incorporation
  status. (Not relevant to this lab's files, stated so it is not
  forgotten.)
- The Decisions log is the authority for decisions; this file is a
  snapshot for the operation, not the log. If this snapshot and the log
  disagree, the log wins — and the disagreement is a finding.
