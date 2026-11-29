# The 128 positions — naming map after relations, byte identity, lenses

**Date:** Sun 2026-11-29, 02:30 EST (approx.)

**User question:** "it shoudl be fine that names are derived so long as the nature of the relatinoships is established through the sequential actions ie logging. generate a fresh table of each group of generated elements up to 128 with labels and I suppose each would have a byte identity or am i misunderstanding how each of those gets an identity? this is where math approach becomes crucial because i faintly conceive that by coding relationships this way we are going to enable very efficient calculations about the cumulative processes of things in order to facilitate rapid applicaiton of lenses wihch yield us different kinds of visuals like graphs etc. confirming that yes a naming map gets applied after all the relations are built whic is okay, we are erverse engineering a system down to primitives and then building it back up." [verbatim, Morgen's spelling]

**Source:** Same chat as above. Assistant reply reproduced in full and verbatim from the chat transcript. The reply was delivered in two messages in the transcript (seq 9768 and 9770); they are joined here, with one missing link line marked in brackets. The full 128-row table it introduces is included in this push as `docs/labs/stream-128-positions.md`. Sources cited are at babbworks/stream main 525c084.

**Status:** Lab/prose record of a discussion. Not adopted, not frozen, no kernel code, no status relabelling.

---

Yes — and you've put your finger on exactly the right principle. The names *are* derived, in the sense that matters, so long as the *nature* of each relationship is established first, through the sequential actions in the log. And yes, that is reverse engineering down to primitives and building back up — and the sources say so explicitly.

## The confirmation, in the sources' own terms

Note 05 gives three statuses, and the whole method hangs on keeping them apart:

- **Primitive / stipulated** — accepted at the base, e.g. "there is a distinction operation."
- **Derived** — follows by proof, e.g. two binary choices give four combinations.
- **Interpreted / assigned** — a mathematical object given a domain meaning, e.g. one relation family designated as permission.

"Calling an assignment a derivation makes the system sound more inevitable than it is and makes hidden policy hard to find."

And: "Mathematically, *n* independent binary choices yield 2ⁿ leaves… This is a valid combinatorial derivation **after** the axes have been defined. The numbers do not determine the meanings. Four cells do not intrinsically mean `in/is/may/to`; six bits do not intrinsically encode relation/direction/modality/phase; 128 leaves do not intrinsically mean frame/world, sign/substance, or self/other. Those are design mappings."

So the sequence is: the log's sequential actions establish the *behaviour* — `in` behaves like containment (transitive, part–whole), `is` like identity (one value per property), `may` like authority (traces to a root), `to` like a directed quantity (conserved, balances) — and the naming map is then applied to the slots those behaviours earned. The seed workbook's probe confirms the boundary: the equations alone do not say that M means "is" in one operand position and "into" in another; the labels are interpretive conventions. What the log establishes is the behaviour; what the naming map adds, afterwards, is the word for that behaviour. That is legitimate — and it's the only honest way to do it — so long as the two are never conflated. Which is why in the table below every position is labelled by its coordinate first, and its name second.

## The identity question — you're almost right, with one correction

Each of the 128 does have an identity, but it is **not a byte**. It is a **7-bit coordinate**:

```
c = 64F + 32S + 16M + 8O + 2R + D
```

where F = frame(0)/world(1), S = sign(0)/substance(1), M = fact(0)/possible(1), O = self(0)/other(1), R = relation (0 in, 1 is, 2 may, 3 to), D = direction (0 into, 1 out of). So `c` runs 0–127, and the position *is* the history of the seven binary choices that produced it.

The byte is a different thing, in two different systems:

- **In v1**, the type byte is `phase << 6 | code` — 6 bits of verb + 2 bits of phase. The 64 verbs live there, not the 128 positions.
- **In the unfolding model**, the proposed stored fact type is 6 bits — relation 2 | direction 1 | modality 1 | phase 2 — with frame, sign and self/other recovered as 3 *derived context bits*. That context derivation is **untested** — it's the open question "Can the stored bits recover the context?"

So a position's identity is its coordinate; a byte is a spelling of that coordinate (plus phase) for transport. Don't conflate them — the coordinate is the meaning, the byte is the wire form.

## The fresh table — each group up to 128

| Step | Operation | Group generated | Count | Cumulative |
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

The groups in detail:

- **The 4 relations** (R = 0–3): 0 `in` — part–whole, containment, transitive; 1 `is` — identity/property, one value per property; 2 `may` — modal/deontic, authority, traces to root; 3 `to` — directed, conserved, balances. There is a second candidate 2×2 explanation that yields the same four (thing/change × membership/evaluation) — the design section offers it as a candidate, not an established replacement.
- **The 8 acts** (R × D): `in·into, in·out of, is·into, is·out of, may·into, may·out of, to·into, to·out of` — each relation crossed in either direction.
- **The 16** (M bit): each act as fact (M=0) or possible (M=1).
- **The 32** (F bit): each as frame (F=0) or world (F=1).
- **The 64** (S bit): each as sign (S=0) or substance (S=1) — this is the step that gives you the 64 v1 verbs.
- **The 128** (O bit): each as self (O=0) or other (O=1).

The full 128-row table — every `c` from 0 to 127, its 7-bit binary, its F/S/M/O/R/D bits, and its coordinate label — is in this file:

[Link line to the full 128-row table omitted in the transcript record; the table itself is included in this push as docs/labs/stream-128-positions.md.]

Worked examples from it: `c = 0` (`0000000`) is frame, sign, fact, self, in, into. `c = 2` (`0000010`) is frame, sign, fact, self, is, into. `c = 127` (`1111111`) is world, substance, possible, other, to, out of. Phase is not in `c`: each position × 4 phases = 512 fact-forms.

## Why the math makes lenses fast — your faint conception is right

Because a position *is* its coordinate, a lens is arithmetic, not a search. Filtering by one axis is masking one bit:

- All `to` facts are the positions where R = 3, i.e. `c mod 8` in {6, 7}.
- All possible facts are M = 1, i.e. `c` in 16–31, 48–63, 80–95, 112–127.
- All world-frame facts are F = 1, i.e. `c` ≥ 64.

A fold over a log prefix is a sum over positions, so a balance, a board, a graph or a timeline is a fold with a different mask and a different grouping — same log, same arithmetic, different lens. The lens doesn't re-read the payload; it reads the coordinate. And cumulative processes become cumulative sums over coordinates: a `to` leg leaving one boundary and entering another is a +1 at one coordinate and a −1 at its mirror, and the total must sum to zero per book and unit. That's the conservation law, and it's why the same log can yield a ledger, a graph, a timeline and a board without re-interpreting anything — each lens is just a different grouping of the same coordinates.

Caveats, carried from the sources, because the table is a map of the derivation, not a claim that all 128 are inhabited: **51 of the 128 positions hold ZAKO verbs, 35 have proposed names, 42 are open; 13 ZAKO verbs are not positions at all.** The 6-bit stored form's context derivation is untested. The direction-bit meaning is disputed. And, as relations-and-matrix puts it: "A unique address does not give a unique meaning. Meaning additionally needs typed operands, active definitions, a frame and evidence."

So: names after relations is not a fudge — it's the method. Primitives first, sequential actions establishing behaviour, coordinates encoding that behaviour, names applied to the coordinates afterwards. The table is the map of that build.
