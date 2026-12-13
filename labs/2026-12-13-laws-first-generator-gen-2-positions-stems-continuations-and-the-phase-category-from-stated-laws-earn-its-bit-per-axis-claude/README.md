# Laws-first generator gen-2: positions, stems, continuations and the phase category from stated laws; earn-its-bit per axis

Research guidance, never normative; registration is not adoption and nothing here is adopted. Every number comes from
`files/experiments/generator-phase/generator-phase-results.json` (written by `report.py`, recorded through `record.py lab test`; the 12
tests of `test_generator_phase.py` pass, run recorded in evidence/). The scripts find the kernel by a path relative to `experiments/`,
so they run from the repository root in this lab's working folder, not from the saved copy.

## Question

From stated laws, with no verb-table lookup, can an executable construction derive the 128 positions, the stems, the continuations and
the phase partial monoid and category? How many stipulations remain, what is derived and what assumed? Does each axis earn its bit,
including the remaining O pairs and the stored F check? Does the output equal the draft table exactly?

## Method in one paragraph

Seed A1 (`kernel/v0.1c2/seed/a1`) is an executable laws-first generator with 9 stipulations; it types in its generators (ST07) and its axis
order (ST05) and gives phase no relation of its own. gen-2 (`gen2.py`) builds the same objects from positions and a SEARCH over all 21
candidate moves, selected by stated laws; the axis order is tested as a label. `phase_laws.py` derives the phase relation from eight laws over
four flags, where stage 1 typed it. A1 and the draft table are read only to compare, as sets; `gen2.py` never reads the verb table.

## Part 1: the generator

**Derived, not typed:** the 128 positions (product of the axis widths, R = the four (direction, comparison) pairs); the generator set; the
monoid (8 elements); 768 continuations; 8 roots of 16; 16 stems of 8. **Result: equal to A1 as sets in every table** (positions, monoid elements,
continuations, stems, roots).

**Generators chosen by law.** Candidates are 3 one-bit functions (toggle, clear, set) on each of 7 bit-axes (F S M O R1 R0 D): 21, and
2^21 sets. Laws: LM1 a correction never changes F, S or R; LM3 a move on M must send everything to committed (a correction never makes an entry
pending); LM4 every other move is a bijection (the log is memory); LM5 every axis LM1 does not fix is moved; LM6 no axis has two generators.
They select exactly one set: toggle D, toggle O, clear M, which is A1's.

| laws active | sets surviving | is A1's set among them |
|---|---|---|
| all five | 1 | yes |
| all but LM1 | 1 | **no** (seven generators, one on every axis) |
| all but LM3 | 3 | yes |
| all but LM4 | 9 | yes |
| all but LM5 | 7 | yes |
| all but LM6 | 1 | yes: LM6 is implied by LM3 and LM4 |

So four laws do the work (LM1, LM3, LM4, LM5); LM6 is redundant and not counted.

**Axis order and relation order are labels.** The construction is re-run under all 720 axis orders; the label-free content (continuations as
pairs of axis-value vectors, stems as sets of vectors, monoid size) is identical in every one. Only the integer c depends on the order.

**Stipulation ledger.** A1 has 9; gen-2 has 7.

| A1 | status in gen-2 |
|---|---|
| ST01 machine | kept |
| ST03 two states read as 0 and 1 | kept |
| ST04 each axis a two-state distinction (and the list F S M O R D with roles) | kept, named: the one thing that cannot be derived |
| ST05 axis order | label only (720 orders) |
| ST06 relation order | label only |
| ST07 generators | replaced by four laws (LM1, LM3, LM4, LM5) |
| ST02 SHA-256 seal, ST08 byte format, ST09 direction table | not needed: the generator compares content as sets |

7 = 3 kept + 4 laws. That is two fewer than A1, not a large saving, and the four laws name axis roles (pending, direction, viewpoint, frame), so
they are readings of the model, not derivations from nothing. Their gain is that each is a statement that can be checked and dropped
(table above), where ST07 was a choice.

**Dead positions.** The monoid reaches positions with M=1 and D=1 (a pending reversal). **320 of the 768 continuations touch one**, 64 run
from a live position into one, and only 448 run between positions that can be acts. See Part 4.

## Part 2: the phase relation from laws (item 3)

Eight laws (PL1 to PL8 in `phase_laws.py`) over four flags (effect applied, reserve held, interval none/open/ended, live/retired/undone), with an
event given by (phase, M, D, reference) where the reference is fresh, cites or retire. Reachability from the empty chain gives **8 states and
29 coordinate rows, equal to stage 1's typed table** (13 typed transitions, 8 sample self-loops, 8 fresh samples; nothing on either side of
the difference). Names (N E P B PB PI Rt U) are attached afterwards by matching. **37 of the 48 coordinate combinations are admitted by no law**:
the illegal pairings of coordinates, whatever the state.

**Composition.** Ten events; 100 ordered pairs; 30 compose on at least one state, 70 have an empty composite (no state admits both in that
order). The table is `phase-composition.csv`. **Category.** 8 objects, 29 ordered pairs of objects with an arrow, longest path 3, and no pair of
objects has two arrows of different effect.

**Sample identity.** In the derived relation a sample is defined on every state, is the identity there with effect 0, and `s;e = e = e;s` for
all ten events: proved exhaustively (the three checks in `phase_laws.py`). It is the identity morphism at every object.

**Against the kernel it is not.** "Sample posts nothing" is tested as: no change to balances, reserves, grants, membership, properties, clock,
evidence used or closed items (the log's own record of the reading, a new item and a cites edge, is history, not an effect). Of 442 samples
accepted by v0.1c across the vectors, probes and corpora, **254 changed effect state**:
- 174 are declared breaks that Legal() refuses: D=1 samples (110, alpha rule 3) and samples carrying a retire link (64, rule 6).
- 30 are move records in the sample phase, which Legal() does not model.
- **50 are samples Legal() allows and v0.1c accepts, so the earlier verdict-level classification counted them "same"**: 17 on a pending item (P) and
  32 on a pending in-progress item (PB), where v0.1c settles the pending (`pending live` becomes `pending settled`), and 1 that consumed a grant
  use. This is FND-092 and FND-024 seen from the effect side; the classification could not see it because it compares verdicts, not state.

**Illegal pairings against the 822 declared breaks.** The phase-probe candidates are the earlier lab's 3,192; their 822 declared breaks tie out
exactly, by rule and by pairing:

| alpha rule | breaks | pairing | what it is |
|---|---|---|---|
| 8.3 r4 | 304 | coordinates | a same-act citation of a live item |
| 8.3 r6 | 192 | coordinates | retire in a phase other than instant |
| 8.3 r3 | 94 | coordinates | a sample with D=1, or a begin undo |
| 8.1 | 64 | N.rt | retire with nothing to retire |
| 8.3 r2 | 64 | PB.st | settlement of a pending begin |
| 8.3 r5 | 48 | T.s | **see the correction below** |
| 8.3 r1 | 28 | refused before the phase step | a continuation naming a different role |
| 8.3 r7 | 28 | coordinates | M=1 with D=1, and mu with sigma |

The derived relation leaves 59 of its 80 (state, event) pairings undefined; the probes exercise 10 of them and never exercise 49. 794 of the 822
sit on pairings the derived relation refuses; 28 are refused earlier. I did not check the "coordinates" rows one by one against the 37 unadmitted
coordinate combinations (the probe rows do not record M and D); the correspondence is in kind, not verified per coordinate.

**Correction found by this derivation: Legal() over-refuses a sample of a closed item.** Legal() collapses every closed item (settled,
retired, undone) into one state T, which the automaton does not have, and refuses every event from T including a sample. Alpha 8.3 rule 5
says sample readings may cite terminal items with no transition. With that corrected (a switch in this lab's copy, off by default so earlier
numbers reproduce), the probe buckets move: declared breaks 822 to **774**, same 1,984 to 2,000, and **32 new undeclared divergences**, where v0.1c
refuses 602 and alpha allows. So the register's rule-5 row (v0.1c "accepted") is incomplete: v0.1c both accepts and refuses sample readings of terminal items.

## Part 3: earn-its-bit (item 2)

**O over all 64 pairs** (F, S, M, R, D with O removed; non-root actor; unchanged v0.1c kernel; twins O=0, O=1 with no grant, O=1 under a grant). Earlier
slices measured 28 (16 + 12); this lab ran the other 36 and restated the 28. "Earned at the act" means the twins differ without a grant.

| source | pairs | earned at the act | no consequence at the act | no valid comparison |
|---|---|---|---|---|
| slice 1 (in, is at D=0) | 16 | 2 | 14 | 0 |
| slice 2 (may, to at D=0; undo F=0 S=0 M=0) | 12 | 6 | 6 | 0 |
| this lab | 36 | 12 | 8 | 16 |
| **all** | **64** | **20** | **28** | **16** |

By relation: in 4/8/4, is 4/8/4, may 4/8/4, to 8/4/4 (earned / none / no valid). The 16 with no valid comparison are exactly the M=1, D=1 pairs: both
twins refused 602 (undo of a pending). Where O does not earn at the act (28), the consequence, if any, is deferred (settlement, reported facts
bypass authority) and is not shown here. I first built the S=1 may and to scaffolds wrongly (stored S forced onto a principal or book, refused 500)
and read them as dead positions; testing a real item-class subject showed S=1 is reachable for both (an item can be funded and moved), and the table above is the corrected run.

**Per axis, at the act**, across twin positions that differ in that axis only (comparable pairs, act-level verdict triple differs):
F 4 of 24, S **0 of 24**, M 6 of 16, D 12 of 16, R (bit 1) 10 of 24, R (bit 0) 8 of 24. S earns nothing on a single act; **its consequence is across two acts**, executed
here: a second placement of a resource (an item) in another boundary is refused 702, of a record (a thing) accepted. F's act-level difference is small
(reported facts bypass authority), and its stronger evidence is the stored check: FND-115, and d-111 keeps it stored and checked.

## Part 4: dead positions

The phase laws admit no event with M=1 and D=1. The kernel refused both twins in **16 of 16** such pairs and in no others: prediction and measurement agree,
with no pair measured dead and not predicted. **32 of the 128 positions can be occupied by no accepted entry.** The generator is not wrong to include them
(they are the product and the monoid reaches them); it means "128 positions" and "768 continuations" over-state the legal space (96 positions are acts; 448 continuations run between them).

## Part 5: settling (item 4)

**The generator output equals the draft table exactly.** For all 128 rows of `design/verb-table/verb-table-draft.csv`: the coordinates (bits string)
equal the generator's position vector (0 differ); `continuation_neighbours` equals the generator's reachable set (0 differ); the draft's 16 stem names partition the 128 as the generator's 16 stems do
(equal as a partition). Names were not compared: naming is not blocking, and c117 and c125 are label questions.

## Findings registered

FND-118 to FND-121 in `design/registers/findings.csv`.

## Failed attempts and corrections

- First sample-identity search counted every accepted sample as a change (it is a new log item citing something): history is now excluded and said so.
- First tie-out counted 730 then 794, not 822: it dropped candidates with no phase step and used log prefixes, not the 3,192 probe rows; it now uses the probe rows.
- S=1 may and to were first read as underivable (see above); a real item-class subject corrected it.
- The scaffold for `in` S=1 undo failed 702 because the shared item was already placed; items are now born by `is`.

## Limits

- The four generator laws and the eight phase laws are stipulated; they restate alpha 8 and the move byte of v0.1c in checkable form. The axis list and roles are not derived.
- Earn-its-bit at the act is coarse: deferred consequences are not counted, S's is shown only by one two-act witness, and the kernel is v0.1c, not the adopted in-rule C (which changes `in`, FND-114).
- The 128 rows of the draft table were read only to compare; agreement with the draft is agreement with the draft as of main, not with the successor spec.
- Per-coordinate correspondence of the 37 unadmitted combinations with the probe breaks is not verified.
