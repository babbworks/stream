# Law-first matrix: v0.1c, alpha, beta-one, beta-two

**Standing: research guidance and dialogue input. Nothing here is spec, adopted, affirmed or
registered.** Registration is not adoption. Comparisons are guidance; only the owner
decides. Prepared 2026-12-12 on branch `research/law-first-matrix-variants` from main
f5861f6. Re-verify main and open PRs before relying on it.

## Why this exists

The variants are compared in pieces (alpha Appendix B, beta-one §1, beta-two companion §3),
but no single page states the **laws** each one institutes side by side. This page does
that. Each cell is a statement a probe could try to break, not a topic label. Where no probe
exists the cell says so.

This page starts from the open question in the beta dialogue:

> Do laws compose fractally (an initiation opens a scaffold; computed addresses live inside
> it; acts spawn further scaffolds), or does one centre win?

It does not answer it. It lays out what each variant is committed to so the question can be
tested.

## Read status (honest)

| Source | Status | What was read |
|---|---|---|
| `spec/versions/v0.1c.md` | partial | §2.4 lead byte, §2.5 header bytes, §5 stored bits, §13.2 derivation |
| `v0.1d-alpha.md` | partial | §2 coordinate, phase, derivation; §3.1-3.3 wire |
| `v0.1d-beta-one.md` | partial | front matter, §1 priority table, §3 clauses A-D, §4.1 |
| `v0.1d-beta-two.md` | partial | front matter, §1-2, §6.1-6.3, §15-16 |
| `v0.1d-beta-two-companion.md` | partial | §7 falsifiers F1-F10 |
| Muse matrix (Appendix A) | mapped_from_note | pasted by Morgen, not checked against its sources |

Cells marked **(unchecked)** rest on a trace in another variant's text, not on a reading of
the original. Cells marked **(none)** mean no probe or test exists yet.

## The matrix

Columns: what the variant says it institutes. "Probe" is the nearest falsifier or suite; F1-F10
are the beta-two companion §7 falsifiers.

| # | Law area | v0.1c (baseline) | alpha | beta-one | beta-two | Probe |
|---|---|---|---|---|---|---|
| L1 | **Centre** | The fact at a coordinate c. | Same; seam-closing, 45 of 102 findings adopted-in-alpha. | Same, conservative; no new relations or positions; six preserved items. | The **initiation**: purpose, horizon, pace; systems for actions spawn systems. | F2, F10 |
| L2 | **Address** | c = 64F+32S+16M+8O+2R+D, 128 cells, stored and derived; mismatch refuses 500. | Same; 512 fact-forms as `c + phase`. | Same, preserved. | No coordinate. Identity by birth (digest plus local index); no register, no path grammar. | F1 |
| L3 | **Smallest fact** | Lead byte; with H set, two header bytes follow. With H clear, header inherited from context or previous fact; fact 0 under a context carries a context varint after its lead byte. | Same shapes; header byte 2 bit 0 becomes even parity (refusal 129). | Same as alpha; parity recommended, CRC-8 deferred. | Canonical form is an **acceptance rule**: no inheritance, no optional-field omission; larger entries, "paid openly", measured against budgets. | F5 |
| L4 | **Scale** | 128 positions; 16 stems; phase outside c. | 128 × 4 phases = 512 fact-forms. | Same. | Not widened: unbounded by operation set (14) and declared action kinds; legacy 128 is a derived profile (§17). | (none) for fractal scaffold composition |
| L5 | **Algebra** | Continuation may change D, O, M only; 768 of 16,384 ordered pairs lawful, 32 components of 4. | Same, kept "as design": unlawful transformation is a new act. | Same, preserved; replay-as-fold written as Clause D. | Monoid abandoned; typed transitions "carry the same law with sentences". Replay-as-fold kept. | F1; replay-order independence (SYN-C001) |
| L6 | **Failure** | Permissive degenerate facts; three measured crash shapes (unchecked, from beta-one §1.1). | Refusal totality: accept with effect or refuse with code; never crash, never half-apply. | Same, plus Clause C (refusal, not absorption). | Same law; most crash shapes made unrepresentable by fixed signatures. | Totality fuzz; F9 |
| L7 | **Authority** | Grants, amend, deference (§6). Measured widening shapes (unchecked, FND-023/080). | Authority only narrows; amend re-runs creation guards. | Same, P0. | Same law plus spawn attenuation and spin-out horizon cover. | Authority suite; F9 |
| L8 | **Strata** | Frame bit F: enacted vs reported from outside. | Tag-and-filter fence; promotion by `records`. | Same plus Clause B (approximant labelling). | Three strata: enacted, reported, projected; `PROMOTE` is the only crossing. | Strata suite; F4 |
| L9 | **Absence** | Permissive absent roles. | Typed absence deferred in parts. | Clause A normative; absent required role refuses 704. | Ten typed gap kinds as objects; no bottom or default. | Reader annotation probe; F8 |
| L10 | **Phase / lifecycle** | Phase in header byte 2. | Sample 00 observes; end 01; begin 10; instant 11; two-axis item state. | Same, P0. | Lifecycle orthogonal to anything coordinate-like. The M=1,D=1 quarter (32 positions, unreachable by construction) disappears with the coordinate. | Pairing matrix PPV-01..24 |
| L11 | **Quantity** | Whole counts of unit step; exact arithmetic. | Conservation per unit and stratum. | Same. | Same law; projected material covers nothing. | Quantities suite |
| L12 | **Causality** | Links and citation. | Chain, seals, cites; contact measured, replay-independence narrow (FND-028). | Replay as fold; independence only under a stated criterion. | Explicit causal parents and contacts; incomparability is allowed; fragmentation is intended. | F6 |
| L13 | **Integrity** | Seals chained by SHA-256. | Parity localises; seal is prefix integrity only. | Same; digest is a spelling digest; multiple spellings of one fact by design. | One spelling, one byte identity; state digest in conformance. | Header field-space suite; F5 |
| L14 | **Cost and risk** | Baseline. | Buildable; centre instrument risk. | Inherits the coordinate's limits. | Loses folding and bit efficiency until probes show otherwise. **Unmeasured** for all four; benchmark harness gates any speed claim. | F5, benchmark harness |

## What the matrix shows

These are observations from the table, not recommendations.

1. **L6, L7, L8, L11 are common to alpha, beta-one and beta-two.** Refusal totality,
   narrowing authority, the stratum fence and conservation survive the choice of centre.
   They are the shared spine. Beta-two says this itself: those laws "survived every probe;
   the coordinate system is what the probes indicted".
2. **The variants differ on L2, L3, L4, L5.** Those four rows are one decision seen from four
   sides: is an act addressed by a computed coordinate with continuation law, or born with a
   purpose and a typed transition? That decision is the fork.
3. **The two-byte case is an L3 claim, not an L2 claim.** "Two bytes alter a record's state"
   is not written in any variant's text. In v0.1c it can occur when the header is inherited
   from a context. It works because both ends already share fold state. Beta-one keeps it
   (multiple spellings are "the compression story"); beta-two removes it by making
   canonicality an acceptance rule. So the integrity loss beta-two pays is specific:
   **inheritance**, not the 128.
4. **Beta-two's F1 asks the right question for the fork.** If lawful-continuation structure
   predicts errors that typed transitions miss, the coordinate was load-bearing. No F1 test
   has run.
5. **L4 has no probe.** Whether scaffold composition (128 × 4 = 512, then paths) holds across
   levels, or each level needs its own geometry, is open and has nothing to test it.

## Proposed next probes (proposal, none run)

- **P-A: two-byte census.** In v0.1c, count how many facts in the dataset tiers (760 / 2,277 /
  9,108) are fully inherited (H clear, no extras). That measures how much of the two-byte
  case occurs in practice. Reads existing logs only.
- **P-B: scaffold generator test.** Write one manufacturing cell and one money flow as
  scaffolds. If a single generator derives both legal-move sets, laws compose fractally; if
  not, each level needs its own geometry.
- **P-C: F1/F2 as written** in the beta-two companion §7, once a pilot exists.

## Posture B fields (imported or proposed ideas)

For each variant, against v0.1c. Scale and reversibility are my reading and need the owner's
check.

| | Invariants preserved | Invariants broken | Layer | Change scale | Reversible? |
|---|---|---|---|---|---|
| alpha | coordinate, monoid, genesis, replay, append-only | none claimed | wire, kernel | minor | yes, proposal only |
| beta-one | same six | none claimed | wire, kernel | minor | yes |
| beta-two | refusal totality, authority narrowing, fence, conservation, seals | coordinate, monoid, verb table, header-bit encoding, inheritance | kernel, wire, reader | major | not by edit; needs the §17 legacy profile |

## Appendix A: Muse's matrix (as pasted, dialogue input, not checked)

Submitted by Morgen on 2026-12-12 as Muse's take. Kept verbatim in substance; my
reorganisation above is separate, so the original can be compared.

> Law-first matrix, dialogue/proposal, none adopted: Centre: Alpha coordinate c+phase;
> beta-one same synthesis governing; beta-two initiation purpose/horizon/pace spawning.
> Address: Alpha/beta-one computed folding scaffolding two-byte alteration locality; beta-two
> content birth operations/kinds, coherence re-earned probes. Absence: Alpha typed header
> gaps deferred; beta-one normative; beta-two ten incomparable gap objects no bottom/default.
> Authority: All narrowing intersection/minimum amend no widen/resurrect; beta-two
> spawning/promotion. Strata: Alpha enacted/reported records crossing tag-filter; beta-one
> approximant labelling; beta-two enacted/reported/projected promotion only. Phase: Alpha/
> beta-one sample/begin/end/settle/undo, M1D1 cost; beta-two lifecycle orthogonal
> unreachable unrepresentable. Quantity: All conservation unit/stratum reserves once outside
> counterparty; beta-two projected covers nothing. Causality: Alpha chain/seals/cites contact
> measured replay partial; beta-one replay fold; beta-two explicit parents/contacts
> incomparability parallel causes fragmentation. Failure: All refusal totality never
> crash/half-apply/absorb. Seamlessness: Alpha/beta-one fixed scaffold deterministic guards;
> beta-two purpose-born spawned horizon/pace situated. Cost/risk: Alpha buildable 45/102
> centre instrument/project risk; beta-one safest inherits limits; beta-two purpose-true loses
> folding/bit efficiency until probes. Discovery question: laws compose fractally; initiation
> opens scaffold computed addresses inside; acts spawn scaffolds, or one centre wins?

### Differences from Muse's version

| Muse | This page | Reason |
|---|---|---|
| Descriptive cells | Cells state laws; probes named | A law can be falsified; a topic cannot |
| No v0.1c column | v0.1c baseline column added | All variants deviate from it |
| "Address" row mixes computed folding and two-byte locality | Split into L2 Address and L3 Smallest fact | The two-byte claim is a wire claim |
| No algebra row | L5 Algebra added | Beta-two abandons the monoid; this is the root of the integrity loss |
| No scale row | L4 Scale added | The 128 to 512 question is open and central |
| "Seamlessness" | Dropped | Not defined in any variant text |
| "Cost/risk: safest, purpose-true" | L14 Cost and risk, marked unmeasured | Those are judgements; nothing is benchmarked |
| "M1D1 cost" | Explained in L10 | M=1, D=1 is the unreachable quarter (32 positions) |
| Muse's single "Failure" row | Kept as L6 and called the shared spine | It is the strongest row |
