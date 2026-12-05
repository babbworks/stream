# Kernel and reader design: what is open going in

Written 2026-12-02 for the kernel and reader design session. Sources: `kernel/v0.1c/HARDENING.md`,
`spec/versions/proposals.csv`, the lab `lab/evidence-contracts` (stream, 614ac7d, unmerged), and the
Assemble study `study/stream-reader` (babbworks/assemble, 0de5399, document
`docs/STREAM-APPLICABILITY-AND-READER.md`). "Verified" means reproduced on reader r2 in this session.

## A. Already identified as incomplete

| Item | State |
|---|---|
| F3: a recorder's own deltas move the clock that grant windows read | Owner decision. Options in HARDENING.md. The 18-bit extended delta (p-011) raises the per-line step from 4.55 h to 72.8 h at a 1 s unit |
| F4: an other-side line posts again | Owner decision |
| Evidence contracts as one table, and the overlap check | Built in `lab/evidence-contracts`, unmerged. Two overlaps remain by design (a reported settlement as continuation and evidence; a grant as continuation and `under`); needs a rule decision |
| Associativity tests for the register override maps | Needs segment summaries the reader lacks |
| Checkpoints at seals; `ownership.for-without-grant = offer` | Not started |
| Time header: 12 + parity, extended +1 symbol (p-011, p-012, p-013); item 18, a time field in the body | Proposed; item 18 not designed |
| Adoption of p-001 to p-010 | Owner |
| Spec revision snapshots | Design proposed on `docs/lab-revisions` |

## B. New from the Assemble study

| Finding | Status | Pointer |
|---|---|---|
| Containment cycles are accepted, and so is a thing placed inside itself, against the irreflexive, transitive law in spec §5.4 | **Verified.** Needs a failing test, then a decision on the rule | `in` effect in `kernel.py` |
| The same transfer recorded twice is applied twice; nothing carries a request identity | **Verified.** Related to F4 but separate | |
| An accepted decision bound to a stale baseline is accepted | Reported, not re-run. Domain gateway, not kernel | |
| Setting a property to r1, then r2, then undoing r2 leaves it unset, not r1 | Reported, not re-run. `is` keeps one value, no history | |
| Recorder names are asserted, not authenticated | Reported. Identity binding is outside the kernel | |
| `is` keeps one value per bearer and property, so a relationship needs an identified assertion | Reported | |
| A position number means different things in different logs; references need a log id and an entry digest | Reported. Affects any multi-log reference | |
| Seals give integrity, not who authorised; checkpoints are not seals | Reported | |
| Absence codes classify a slot; they do not prove a search was complete | Reported | |
| Four times matter: effective, observed, recorded, measured duration | Reported. Bears directly on item 18 | |

## C. Reading for the design session

See the session summary: the header delta is a recording-order tool, not a place for time meaning, so
the extra bits are better spent on the cheap checks and the time field than on resolution.
