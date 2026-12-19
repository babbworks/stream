# Stream design languages — inventory and alternate views

Retained at Morgen's direction, 2026-12-19 ("this is good work, retain it,
but lets draw in other design languages we already have pioneered for
stream ie unicode characters, braille etc").

Principle, kept from the shape-variables meditation: **the bits are the
record; every rendering is a view of the record.** No view below is the
act itself, and the status of each language — adopted draft, proposal,
lab, meditation — is stated, never blurred.

## What we already have

| language | what it is | status | best as |
|---|---|---|---|
| Tablet (this generator) | dense compartments, token glyphs v2, pit-field payload | exploration, 2026-12-19 | physical/interface surface; clay→scan hybrid |
| STREAM in Clay — Unicode primitives | relation glyphs (in ◯/⬡, is ⊕/⨁, may △/▲, to ▷/▶), axis modifiers, bulla enclosure ⟦ ⟧, coordinate line `[ F S \| M O \| R D ]` | proposal 2026-11-30; v2 record grammar 2026-12-01, not adopted | terminal/log-line view, zero-dependency text |
| Braille Set B | U+2800+byte cells; code-point offset IS the dot mask; laws as dot toggles (undo dot 1, other-side dot 4, settling removes dot 5) | direction-lab proposal, round 9 | densest honest text encoding; bitwise, no lookup |
| Compact bitpack header v0.1 | 5/10 chars, 30/60 bits, 64-symbol alphabet, filterable without decoding payload, typed absence in extended form | **adopted working draft**, 2026-11-27 (not frozen) | log-line header |
| Caps header lab | case as a designed bit (31 ASCII pairs differing by bit 5) | lab, 2026-11-27 | alternate header encoding |
| Grammar header lab | parser-read numbers, #-marked header, variable-length delta | lab, 2026-11-27/28; direction not confirmed | alternate header encoding |
| Coordinate explainer / matrix of each bit | c = 64F+32S+16M+8O+2R+D decomposition, 128 grid, axis flips | spaces, 2026-11-29/30 | teaching/inspection of position |
| Verb Table (128, editable) | position, verb, verdict, s/o/k/m signature | space; Verb Table v1 affirmed in gen-spec-2 Appendix B | reference row for any act |
| Pure statements / premier notes | axiomatic English statements of laws and acts | ongoing tracker from 2026-12-17 | human-legible law view |
| Pulse Loop | zero-memory log: pulses circulating on a copper ring, bits in flight | space / meditation, 2026-12-05 | wire/time view |
| Shape variables | one glyph, independent visual variables per field (direction, fill, size…) | meditation, 2026-12-04 | glanceable icon; ~7–8 bit ceiling, header is 9 bits |
| Geometric Shapes repurposing | Unicode shapes as bitwise encoding | checked and found wanting, 2026-12-04 | cautionary: taxonomic catalogue, not bitwise; lookup table = naming |
| Meditation Board primitives | Mark, Cycle, Thing, Container/Seal, Place, Picture, Body; four kinds of time | meditation, 2026-12-04 | sensibility layer, not encoding |
| Tabloid splashsheets | clean NASA-style dense one-sheet explainers | 2026-12-18, gen-spec-2 sheets | presentation language for whole systems |
| Accounting pairs / books fold | legs keyed (boundary, kind), categories, A = L + E + I − X | adopted direction, 2026-12-17 | derived-books view of `to` acts |
| Monoid board addresses | computed path words, ε identity, prefix = ancestor | gen-spec-2 §2.6 | placement/authority view |
| Reader lenses / topology | coordinate neighbours, phase graph, derived views over a log | gen-spec-2 §13, labs | inspection over a whole log |

## Alternate views, implemented

`views.py` renders one act in ten of these languages; `views.html` is the
generated page. For the running example (DISBURSE c15, 24 kg steel-bar-4140,
north-workshop → ada-machining-cell, instant, enacted, grant G-17):

- **Tablet hybrid** — compartments + pit-field (payload v1, decodable).
- **Unicode clay** — `⟦ ▶ · ⟦⟧ ▱ ● ⇄ ⟧` and `[ 0 0 | 0 1 | to 1 ]`.
  Known risk: rarer glyphs (⬢ ⦾ ◬) can render as tofu; safer subsets noted.
- **Braille** — header `⢏⠁` (header9 = 399); whole payload in 12 cells.
  Flipping D toggles dot 1 — tested.
- **Bitpack v0.1 layout** — `H74AA` for this act (position 15, phase instant,
  presence 1111, delta 0). Layout-faithful; the draft text we hold does not
  publish its phase-code assignment, so the exact string is not claimed
  canonical.
- **Coordinate** — `c = 64·0 + 32·0 + 16·0 + 8·1 + 2·3 + 1·1 = 15`;
  neighbours flip D → c14 CREDIT, flip O → c7 SPEND, flip M → c31 ALLOT
  (secondary — the possible-twin is not initiable, which the view shows).
- **Verb row** — c15 DISBURSE, F0 S0 M0 O1 to D1, live, s/o/k req, m req-qty.
- **Statement** — axiomatic English, premier-note style.
- **Pulse** — header bits as `▅▅▅▅▁▁▁▅▅` on the wire.
- **Shape glyph** — `▶` (shape = relation, fill = D); phase would ride on
  size in a real font. Meditation limits stated on the card.
- **Books** — `(north-workshop, steel-bar-4140) −24 kg ·
  (ada-machining-cell, steel-bar-4140) +24 kg · sum 0`.

## How the languages compose

- **Text line:** bitpack header (filter) + Unicode clay (human glance) +
  payload. Braille where density matters and fonts are controlled.
- **Interface:** tablet clay surface, with Unicode/statement/verb-row as
  hover-and-inspect views; coordinate neighbours as navigation.
- **Print/scan:** tablet scan form; pit-field is the machine channel,
  glyphs the human channel, Braille the tactile channel if embossed.
- **Teaching:** coordinate ladder → verb row → tablet → statement, in that
  order: arithmetic, name, object, law.
- **Whole-system:** tabloid splashsheet presentation over any of the above.

## Remaining languages, brought in 2026-12-19

- **Caps header** — `equiA` for the running example: only the last character
  is capital, because its case bit is the direction flag and D=1. Capacity
  finding: 31 pairs, not 32, so pair identities are base-31 digits and
  31^5 < 2^25 — the caps header cannot carry every 25-bit field combination;
  out-of-capacity values refuse rather than clamp.
- **Grammar header** — `#H7486400` / `#H74z1uo0` / `#H74t1d` for a one-day
  delta: decimal, base-36 and factored readings of the same run.
- **Monoid address** — `g[north-workshop·…]·g[steel-store·…]`, ancestors by
  prefix, ε identity, no inverses, address confers no authority.
- **Reader fold + lenses** — a seven-act log folded live: kind created,
  boundary admitted, grant opened at 100 kg, 24 + 30 committed, a reported
  sample posting nothing, and a third disburse of 60 **refused** beyond the
  grant limit with no state changed. Books derive to −54/+54, grant
  remaining 46. Core lens set named (card 12).
- **Meditation Board primitives** — Mark/Thing/Container-Seal/Cycle/Place/
  Picture/Body mapped onto the tablet as a sensibility check.

Still not brought in: tabloid splashsheet presentation over the views page,
and Reader topology over a large log (the fold here is miniature by design).

## Boards: nature and scope (2026-12-19)

Morgen's point: the design-language approach is a creative exercise with
major significance for Views and other Stream usage — Boards, for example,
can detail their natures and scopes the same way. Implemented in
`boards.py` / `boards.html`: three example boards (north-workshop,
steel-store child, questions) × ten views. Ancient board-forms are real:
kudurru boundary stone (grant + curse = scope edge with teeth), bronze ding
(grant cast to outlast memory), Maya stela (dedication + horizon), Palermo
annals (nature told through year compartments), Roman terminus (scope edge
only, neighbours named), codex place glyph (board as place, tribute paths
in). Ours: tablet card, Unicode clay sections, monoid path, Reader
purpose-tree. Board facts carried: purpose, horizon, pace, sector profile,
owner, members, kinds, grants, derived books, lifecycle, scope note.
