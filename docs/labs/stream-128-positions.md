# STREAM — The 128 Positions: A Fresh Table

Source: `docs/kernel-model/DIGEST.md` §2 and `design/stream/relations-and-matrix.md`, read at babbworks/stream main 525c084.

Coordinate: `c = 64F + 32S + 16M + 8O + 2R + D`, where F = frame(0)/world(1), S = sign(0)/substance(1), M = fact(0)/possible(1), O = self(0)/other(1), R = relation (0 in, 1 is, 2 may, 3 to), D = direction (0 into, 1 out of). The bit assignments for F/S/M/O/R/D and the relation names are the naming map, applied *after* the relations are built — see the note at the end. They are stipulated conventions, not derived from the numbers.

Identity: each position's identity is its 7-bit coordinate `c` (0–127), i.e. the history of the seven binary choices that produced it. It is **not** a byte. In v1 the type byte is different: `phase << 6 | code`, 6 bits of verb + 2 bits of phase. In the unfolding model the proposed stored fact type is 6 bits — relation 2 | direction 1 | modality 1 | phase 2 — with frame, sign and self/other recovered as 3 derived context bits. That context derivation is **untested**.

## Groups — how the count grows

| Step | Operation | Group | Count | Cumulative |
|---|---|---|---|---|
| 0 | — | unmarked state | 1 | 1 |
| 1 | given | marked / unmarked | 2 | 2 |
| 2 | cross | direction: into / out of | 2 | 2 |
| 3 | call | assertion: is / is not | 2 | 2 |
| 4 | combine | relations: in / is / may / to | 4 | 4 |
| 5 | cross | acts: each relation into or out of | 8 | 8 |
| 6 | call | modality: fact / possible | 16 | 16 |
| 7 | re-enter | frame / world | 32 | 32 |
| 8 | call | sign / substance | 64 | 64 |
| 9 | call `same` | self / other | 128 | 128 |
| 10 | re-enter | phase: instant / begin / end / sample | ×4 | 512 fact-forms |
| 11 | cross | crossings between rows: sensing, actuating, realising, anticipating, recording | +5 kinds | — |
| 12 | combine inside a fact | roles: subject / object / kind / measure | 4 per fact | — |
| 13 | call, repeated | kind trees | as deep as needed | — |

Grading (DIGEST): steps 1–5 and 10 forced; 6–8, 11, 12 strong; 9 promising but newest; the step-4 naming interpretive.

## The 128 positions

| c (decimal) | c (7-bit) | F | S | M | O | R | D | Position |
|---|---|---|---|---|---|---|---|---|
| 0 | 0000000 | 0 | 0 | 0 | 0 | in | into | frame · sign · fact · self · in · into |
| 1 | 0000001 | 0 | 0 | 0 | 0 | in | out | frame · sign · fact · self · in · out of |
| 2 | 0000010 | 0 | 0 | 0 | 0 | is | into | frame · sign · fact · self · is · into |
| 3 | 0000011 | 0 | 0 | 0 | 0 | is | out | frame · sign · fact · self · is · out of |
| 4 | 0000100 | 0 | 0 | 0 | 0 | may | into | frame · sign · fact · self · may · into |
| 5 | 0000101 | 0 | 0 | 0 | 0 | may | out | frame · sign · fact · self · may · out of |
| 6 | 0000110 | 0 | 0 | 0 | 0 | to | into | frame · sign · fact · self · to · into |
| 7 | 0000111 | 0 | 0 | 0 | 0 | to | out | frame · sign · fact · self · to · out of |
| 8 | 0001000 | 0 | 0 | 0 | 1 | in | into | frame · sign · fact · other · in · into |
| 9 | 0001001 | 0 | 0 | 0 | 1 | in | out | frame · sign · fact · other · in · out of |
| 10 | 0001010 | 0 | 0 | 0 | 1 | is | into | frame · sign · fact · other · is · into |
| 11 | 0001011 | 0 | 0 | 0 | 1 | is | out | frame · sign · fact · other · is · out of |
| 12 | 0001100 | 0 | 0 | 0 | 1 | may | into | frame · sign · fact · other · may · into |
| 13 | 0001101 | 0 | 0 | 0 | 1 | may | out | frame · sign · fact · other · may · out of |
| 14 | 0001110 | 0 | 0 | 0 | 1 | to | into | frame · sign · fact · other · to · into |
| 15 | 0001111 | 0 | 0 | 0 | 1 | to | out | frame · sign · fact · other · to · out of |
| 16 | 0010000 | 0 | 0 | 1 | 0 | in | into | frame · sign · possible · self · in · into |
| 17 | 0010001 | 0 | 0 | 1 | 0 | in | out | frame · sign · possible · self · in · out of |
| 18 | 0010010 | 0 | 0 | 1 | 0 | is | into | frame · sign · possible · self · is · into |
| 19 | 0010011 | 0 | 0 | 1 | 0 | is | out | frame · sign · possible · self · is · out of |
| 20 | 0010100 | 0 | 0 | 1 | 0 | may | into | frame · sign · possible · self · may · into |
| 21 | 0010101 | 0 | 0 | 1 | 0 | may | out | frame · sign · possible · self · may · out of |
| 22 | 0010110 | 0 | 0 | 1 | 0 | to | into | frame · sign · possible · self · to · into |
| 23 | 0010111 | 0 | 0 | 1 | 0 | to | out | frame · sign · possible · self · to · out of |
| 24 | 0011000 | 0 | 0 | 1 | 1 | in | into | frame · sign · possible · other · in · into |
| 25 | 0011001 | 0 | 0 | 1 | 1 | in | out | frame · sign · possible · other · in · out of |
| 26 | 0011010 | 0 | 0 | 1 | 1 | is | into | frame · sign · possible · other · is · into |
| 27 | 0011011 | 0 | 0 | 1 | 1 | is | out | frame · sign · possible · other · is · out of |
| 28 | 0011100 | 0 | 0 | 1 | 1 | may | into | frame · sign · possible · other · may · into |
| 29 | 0011101 | 0 | 0 | 1 | 1 | may | out | frame · sign · possible · other · may · out of |
| 30 | 0011110 | 0 | 0 | 1 | 1 | to | into | frame · sign · possible · other · to · into |
| 31 | 0011111 | 0 | 0 | 1 | 1 | to | out | frame · sign · possible · other · to · out of |
| 32 | 0100000 | 0 | 1 | 0 | 0 | in | into | frame · substance · fact · self · in · into |
| 33 | 0100001 | 0 | 1 | 0 | 0 | in | out | frame · substance · fact · self · in · out of |
| 34 | 0100010 | 0 | 1 | 0 | 0 | is | into | frame · substance · fact · self · is · into |
| 35 | 0100011 | 0 | 1 | 0 | 0 | is | out | frame · substance · fact · self · is · out of |
| 36 | 0100100 | 0 | 1 | 0 | 0 | may | into | frame · substance · fact · self · may · into |
| 37 | 0100101 | 0 | 1 | 0 | 0 | may | out | frame · substance · fact · self · may · out of |
| 38 | 0100110 | 0 | 1 | 0 | 0 | to | into | frame · substance · fact · self · to · into |
| 39 | 0100111 | 0 | 1 | 0 | 0 | to | out | frame · substance · fact · self · to · out of |
| 40 | 0101000 | 0 | 1 | 0 | 1 | in | into | frame · substance · fact · other · in · into |
| 41 | 0101001 | 0 | 1 | 0 | 1 | in | out | frame · substance · fact · other · in · out of |
| 42 | 0101010 | 0 | 1 | 0 | 1 | is | into | frame · substance · fact · other · is · into |
| 43 | 0101011 | 0 | 1 | 0 | 1 | is | out | frame · substance · fact · other · is · out of |
| 44 | 0101100 | 0 | 1 | 0 | 1 | may | into | frame · substance · fact · other · may · into |
| 45 | 0101101 | 0 | 1 | 0 | 1 | may | out | frame · substance · fact · other · may · out of |
| 46 | 0101110 | 0 | 1 | 0 | 1 | to | into | frame · substance · fact · other · to · into |
| 47 | 0101111 | 0 | 1 | 0 | 1 | to | out | frame · substance · fact · other · to · out of |
| 48 | 0110000 | 0 | 1 | 1 | 0 | in | into | frame · substance · possible · self · in · into |
| 49 | 0110001 | 0 | 1 | 1 | 0 | in | out | frame · substance · possible · self · in · out of |
| 50 | 0110010 | 0 | 1 | 1 | 0 | is | into | frame · substance · possible · self · is · into |
| 51 | 0110011 | 0 | 1 | 1 | 0 | is | out | frame · substance · possible · self · is · out of |
| 52 | 0110100 | 0 | 1 | 1 | 0 | may | into | frame · substance · possible · self · may · into |
| 53 | 0110101 | 0 | 1 | 1 | 0 | may | out | frame · substance · possible · self · may · out of |
| 54 | 0110110 | 0 | 1 | 1 | 0 | to | into | frame · substance · possible · self · to · into |
| 55 | 0110111 | 0 | 1 | 1 | 0 | to | out | frame · substance · possible · self · to · out of |
| 56 | 0111000 | 0 | 1 | 1 | 1 | in | into | frame · substance · possible · other · in · into |
| 57 | 0111001 | 0 | 1 | 1 | 1 | in | out | frame · substance · possible · other · in · out of |
| 58 | 0111010 | 0 | 1 | 1 | 1 | is | into | frame · substance · possible · other · is · into |
| 59 | 0111011 | 0 | 1 | 1 | 1 | is | out | frame · substance · possible · other · is · out of |
| 60 | 0111100 | 0 | 1 | 1 | 1 | may | into | frame · substance · possible · other · may · into |
| 61 | 0111101 | 0 | 1 | 1 | 1 | may | out | frame · substance · possible · other · may · out of |
| 62 | 0111110 | 0 | 1 | 1 | 1 | to | into | frame · substance · possible · other · to · into |
| 63 | 0111111 | 0 | 1 | 1 | 1 | to | out | frame · substance · possible · other · to · out of |
| 64 | 1000000 | 1 | 0 | 0 | 0 | in | into | world · sign · fact · self · in · into |
| 65 | 1000001 | 1 | 0 | 0 | 0 | in | out | world · sign · fact · self · in · out of |
| 66 | 1000010 | 1 | 0 | 0 | 0 | is | into | world · sign · fact · self · is · into |
| 67 | 1000011 | 1 | 0 | 0 | 0 | is | out | world · sign · fact · self · is · out of |
| 68 | 1000100 | 1 | 0 | 0 | 0 | may | into | world · sign · fact · self · may · into |
| 69 | 1000101 | 1 | 0 | 0 | 0 | may | out | world · sign · fact · self · may · out of |
| 70 | 1000110 | 1 | 0 | 0 | 0 | to | into | world · sign · fact · self · to · into |
| 71 | 1000111 | 1 | 0 | 0 | 0 | to | out | world · sign · fact · self · to · out of |
| 72 | 1001000 | 1 | 0 | 0 | 1 | in | into | world · sign · fact · other · in · into |
| 73 | 1001001 | 1 | 0 | 0 | 1 | in | out | world · sign · fact · other · in · out of |
| 74 | 1001010 | 1 | 0 | 0 | 1 | is | into | world · sign · fact · other · is · into |
| 75 | 1001011 | 1 | 0 | 0 | 1 | is | out | world · sign · fact · other · is · out of |
| 76 | 1001100 | 1 | 0 | 0 | 1 | may | into | world · sign · fact · other · may · into |
| 77 | 1001101 | 1 | 0 | 0 | 1 | may | out | world · sign · fact · other · may · out of |
| 78 | 1001110 | 1 | 0 | 0 | 1 | to | into | world · sign · fact · other · to · into |
| 79 | 1001111 | 1 | 0 | 0 | 1 | to | out | world · sign · fact · other · to · out of |
| 80 | 1010000 | 1 | 0 | 1 | 0 | in | into | world · sign · possible · self · in · into |
| 81 | 1010001 | 1 | 0 | 1 | 0 | in | out | world · sign · possible · self · in · out of |
| 82 | 1010010 | 1 | 0 | 1 | 0 | is | into | world · sign · possible · self · is · into |
| 83 | 1010011 | 1 | 0 | 1 | 0 | is | out | world · sign · possible · self · is · out of |
| 84 | 1010100 | 1 | 0 | 1 | 0 | may | into | world · sign · possible · self · may · into |
| 85 | 1010101 | 1 | 0 | 1 | 0 | may | out | world · sign · possible · self · may · out of |
| 86 | 1010110 | 1 | 0 | 1 | 0 | to | into | world · sign · possible · self · to · into |
| 87 | 1010111 | 1 | 0 | 1 | 0 | to | out | world · sign · possible · self · to · out of |
| 88 | 1011000 | 1 | 0 | 1 | 1 | in | into | world · sign · possible · other · in · into |
| 89 | 1011001 | 1 | 0 | 1 | 1 | in | out | world · sign · possible · other · in · out of |
| 90 | 1011010 | 1 | 0 | 1 | 1 | is | into | world · sign · possible · other · is · into |
| 91 | 1011011 | 1 | 0 | 1 | 1 | is | out | world · sign · possible · other · is · out of |
| 92 | 1011100 | 1 | 0 | 1 | 1 | may | into | world · sign · possible · other · may · into |
| 93 | 1011101 | 1 | 0 | 1 | 1 | may | out | world · sign · possible · other · may · out of |
| 94 | 1011110 | 1 | 0 | 1 | 1 | to | into | world · sign · possible · other · to · into |
| 95 | 1011111 | 1 | 0 | 1 | 1 | to | out | world · sign · possible · other · to · out of |
| 96 | 1100000 | 1 | 1 | 0 | 0 | in | into | world · substance · fact · self · in · into |
| 97 | 1100001 | 1 | 1 | 0 | 0 | in | out | world · substance · fact · self · in · out of |
| 98 | 1100010 | 1 | 1 | 0 | 0 | is | into | world · substance · fact · self · is · into |
| 99 | 1100011 | 1 | 1 | 0 | 0 | is | out | world · substance · fact · self · is · out of |
| 100 | 1100100 | 1 | 1 | 0 | 0 | may | into | world · substance · fact · self · may · into |
| 101 | 1100101 | 1 | 1 | 0 | 0 | may | out | world · substance · fact · self · may · out of |
| 102 | 1100110 | 1 | 1 | 0 | 0 | to | into | world · substance · fact · self · to · into |
| 103 | 1100111 | 1 | 1 | 0 | 0 | to | out | world · substance · fact · self · to · out of |
| 104 | 1101000 | 1 | 1 | 0 | 1 | in | into | world · substance · fact · other · in · into |
| 105 | 1101001 | 1 | 1 | 0 | 1 | in | out | world · substance · fact · other · in · out of |
| 106 | 1101010 | 1 | 1 | 0 | 1 | is | into | world · substance · fact · other · is · into |
| 107 | 1101011 | 1 | 1 | 0 | 1 | is | out | world · substance · fact · other · is · out of |
| 108 | 1101100 | 1 | 1 | 0 | 1 | may | into | world · substance · fact · other · may · into |
| 109 | 1101101 | 1 | 1 | 0 | 1 | may | out | world · substance · fact · other · may · out of |
| 110 | 1101110 | 1 | 1 | 0 | 1 | to | into | world · substance · fact · other · to · into |
| 111 | 1101111 | 1 | 1 | 0 | 1 | to | out | world · substance · fact · other · to · out of |
| 112 | 1110000 | 1 | 1 | 1 | 0 | in | into | world · substance · possible · self · in · into |
| 113 | 1110001 | 1 | 1 | 1 | 0 | in | out | world · substance · possible · self · in · out of |
| 114 | 1110010 | 1 | 1 | 1 | 0 | is | into | world · substance · possible · self · is · into |
| 115 | 1110011 | 1 | 1 | 1 | 0 | is | out | world · substance · possible · self · is · out of |
| 116 | 1110100 | 1 | 1 | 1 | 0 | may | into | world · substance · possible · self · may · into |
| 117 | 1110101 | 1 | 1 | 1 | 0 | may | out | world · substance · possible · self · may · out of |
| 118 | 1110110 | 1 | 1 | 1 | 0 | to | into | world · substance · possible · self · to · into |
| 119 | 1110111 | 1 | 1 | 1 | 0 | to | out | world · substance · possible · self · to · out of |
| 120 | 1111000 | 1 | 1 | 1 | 1 | in | into | world · substance · possible · other · in · into |
| 121 | 1111001 | 1 | 1 | 1 | 1 | in | out | world · substance · possible · other · in · out of |
| 122 | 1111010 | 1 | 1 | 1 | 1 | is | into | world · substance · possible · other · is · into |
| 123 | 1111011 | 1 | 1 | 1 | 1 | is | out | world · substance · possible · other · is · out of |
| 124 | 1111100 | 1 | 1 | 1 | 1 | may | into | world · substance · possible · other · may · into |
| 125 | 1111101 | 1 | 1 | 1 | 1 | may | out | world · substance · possible · other · may · out of |
| 126 | 1111110 | 1 | 1 | 1 | 1 | to | into | world · substance · possible · other · to · into |
| 127 | 1111111 | 1 | 1 | 1 | 1 | to | out | world · substance · possible · other · to · out of |

## Worked examples

- c = 0 (`0000000`): frame, sign, fact, self, in, into — the first position, containment entered by the self, as a fact, in the frame.
- c = 1 (`0000001`): same, but direction out of — containment exited.
- c = 2 (`0000010`): frame, sign, fact, self, is, into — identity entered.
- c = 127 (`1111111`): world, substance, possible, other, to, out of — a directed quantity leaving, as a possibility, in the world, by the other.
- Phase is not in `c`: each position × 4 phases (instant 0, begin 1, end 2, sample 3) = 512 fact-forms.

## The naming map — applied after, and why that is fine

Note 05's three statuses: primitive/stipulated (accepted at the base, e.g. 'there is a distinction operation'); derived (follows by proof, e.g. two binary choices give four combinations); interpreted/assigned (a mathematical object given a domain meaning, e.g. one relation family designated as permission). 'Calling an assignment a derivation makes the system sound more inevitable than it is and makes hidden policy hard to find.'

Note 05 again: 'Mathematically, n independent binary choices yield 2^n leaves… This is a valid combinatorial derivation after the axes have been defined. The numbers do not determine the meanings. Four cells do not intrinsically mean in/is/may/to; six bits do not intrinsically encode relation/direction/modality/phase; 128 leaves do not intrinsically mean frame/world, sign/substance, or self/other. Those are design mappings.'

That is exactly reverse engineering down to primitives and building back up: the sequential actions in the log establish the *nature* of each relationship — in behaves like containment (transitive, part–whole), is like identity (one value per property), may like authority (traces to a root), to like a directed quantity (conserved, balances) — and the names are then applied to the slots those behaviours earned. The seed workbook's probe confirms the boundary: the equations alone do not say that M means 'is' in one operand position and 'into' in another; the labels are interpretive conventions. What the log establishes, through sequential actions, is the behaviour; what the naming map adds, afterwards, is the word for that behaviour. That is legitimate so long as the two are never conflated — which is why every position above is labelled by its coordinate first, and its name second.

## Why the math matters for lenses

Because a position *is* its coordinate, a lens is arithmetic, not a search. Filtering by one axis is masking one bit: all `to` facts are the positions where R = 3, i.e. c mod 8 in {6, 7}; all possible facts are M = 1, i.e. c in 16–31, 48–63, 80–95, 112–127; all world-frame facts are F = 1, i.e. c >= 64. A fold over a log prefix is a sum over positions, so a balance, a board, a graph or a timeline is a fold with a different mask and a different grouping — same log, same arithmetic, different lens. Cumulative processes become cumulative sums over coordinates: a `to` leg leaving one boundary and entering another is a +1 at one coordinate and a −1 at its mirror, and the total must sum to zero per book and unit. That is why coding relationships this way makes rapid lens application possible: the lens does not re-read the payload, it reads the coordinate.

Caveats, carried from the sources: 51 of the 128 positions hold ZAKO verbs, 35 have proposed names, 42 are open; 13 ZAKO verbs are not positions at all. The 6-bit stored form's context derivation is untested. The direction-bit meaning is disputed across inherited specifications. The step-4 naming is interpretive, and there is a second candidate 2×2 explanation (thing/change × membership/evaluation) that yields the same four relations. 'A unique address does not give a unique meaning. Meaning additionally needs typed operands, active definitions, a frame and evidence.' (relations-and-matrix.md)
