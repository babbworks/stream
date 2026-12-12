# Law-first matrix: v0.1c, alpha, beta-one, beta-two

**Standing: research guidance and dialogue input. Nothing here is spec, adopted, affirmed or
registered.** Registration is not adoption. Comparisons are guidance; only the owner
decides. Prepared 2026-12-12 on branch `research/law-first-matrix-variants` from main
f5861f6, revised the same day after reading the master comparison set. Re-verify main and
open PRs before relying on it.

## Why this exists

The variants are compared in pieces (alpha Appendix B, beta-one §1, beta-two companion §3),
but no single page states the **laws** each one institutes side by side, nor which of those
laws have been **computed** and on which spec version. This page does both. Each law cell is
a statement a probe could try to break, not a topic label. Where no probe exists the cell
says so.

It starts from the open question in the beta dialogue:

> Do laws compose fractally (an initiation opens a scaffold; computed addresses live inside
> it; acts spawn further scaffolds), or does one centre win?

It does not answer it. It lays out what each variant is committed to, and what has and has
not been measured, so the question can be tested.

## Read status (honest)

| Source | Status | What was read |
|---|---|---|
| `spec/versions/v0.1c.md` | partial | §2.4 lead byte, §2.5 header bytes, §5 stored bits, §13.2 derivation |
| `v0.1d-alpha.md` | partial | §2 coordinate, phase, derivation; §3.1-3.3 wire |
| `v0.1d-beta-one.md` | partial | front matter, §1 priority table, §3 clauses A-D, §4.1 |
| `v0.1d-beta-two.md` | partial | front matter, §1-2, §6.1-6.3, §15-16 |
| `v0.1d-beta-two-companion.md` | partial | §7 falsifiers F1-F10 |
| `design/outside-comparisons/comparisons/origami-folding-inspiration.md` | read_in_full | the owner's model for assessments; method used for the structure of this page |
| `design/README.md`, `docs/creation/HANDOVER-2026-12-08.md` | read_in_full | standing rules; v0.1c state, kernel, wire, what is tested |
| `reader/python/README.md`, `reader/index.json` | read_in_full | the reader targets v0.1b |
| `labs/2026-12-03-stream-launch-paths-muse/notes/owner-direction-batch1-006.md` | read_in_full | owner direction: derive everything from 1 unit of kind (status note: its reading awaits owner confirmation) |
| `design/mathematical-atlas/README.md` | partial | first 60 lines: mapped spaces and computations |
| `design/wire-time-analysis/data/summary.json`, `encoding-census.csv` | partial | totals; first 13 census rows |
| `design/mathematical-atlas/data/replay-independence.csv` | partial | first rows only; results not summarised |
| `design/stream/unfolding-kernel.md`, initialization synthesis lab README and HANDOFF | partial | opening sections only; the white paper itself not read |
| Muse matrix (Appendix A) | mapped_from_note | pasted by Morgen, not checked against its sources |

Cells marked **(unchecked)** rest on a trace in another variant's text, not on the original.
Cells marked **(none)** mean no probe or test exists yet.

## Two terms to confirm, not assume

- **"Folding."** The origami document uses it for the unfolding of the kernel from a seed:
  the design lives in the seed and the tables are derived (its M3, M6). I first read your
  critique's "folding" as replay-as-fold (a fold over the log). The two are different laws.
  This page keeps both: L0 is derivation from the seed; L5 holds replay-as-fold. **Which did
  you mean?**
- **"Scaffold."** Owner direction 006 says to derive everything from 1 unit of kind and "not
  import external scaffolding"; batch1-002 calls test amounts "scaffolding" against the
  relations that are "the content". The beta dialogue instead uses "scaffold" for a structure
  an initiation creates. Those uses point in opposite directions. **Which sense does the
  free-spec use?**

## The matrix

Columns state what each variant institutes. "Probe" is the nearest falsifier or suite; F1-F10
are the beta-two companion §7 falsifiers.

| # | Law area | v0.1c (baseline) | alpha | beta-one | beta-two | Probe |
|---|---|---|---|---|---|---|
| L0 | **Derivability from one unit of kind** (owner P11 test: derivable from the 1 unit of kind, or does it need something from outside?) | Seed A1 (v0.1c2) generates the 128 positions, the moves and the 768 continuations from a first distinction; derivation of F, S, O stated in §13.2. | Preserved. | Preserved. | Stipulated, not derived: initiation, purpose, horizon, pace, 14 operations and ten gap kinds are introduced as kernel concepts. No derivation from 1 unit of kind is written in the text read. | P11 test applied to each beta-two concept (none yet) |
| L1 | **Centre** | The fact at a coordinate c. | Same; seam-closing, 45 of 102 findings adopted-in-alpha. | Same, conservative; no new relations or positions; six preserved items. | The **initiation**: purpose, horizon, pace; systems for actions spawn systems. | F2, F10 |
| L2 | **Address** | c = 64F+32S+16M+8O+2R+D, 128 cells, stored and derived; mismatch refuses 500. | Same; 512 fact-forms as `c + phase`. | Same, preserved. | No coordinate. Identity by birth (digest plus local index); no register, no path grammar. | F1 |
| L3 | **Smallest fact** | Lead byte; with H set, two header bytes follow. With H clear, header inherited from context or previous fact; fact 0 under a context carries a context varint after its lead byte. | Same shapes; header byte 2 bit 0 becomes even parity (refusal 129). | Same as alpha; parity recommended, CRC-8 deferred. | Canonical form is an **acceptance rule**: no inheritance, no optional-field omission; larger entries "paid openly", measured against budgets. | F5 |
| L4 | **Scale** | 128 positions; 16 stems; phase outside c. | 128 × 4 phases = 512 fact-forms. | Same. | Not widened: set by the 14 operations and declared action kinds; legacy 128 is a derived profile (§17). | (none) for path composition |
| L5 | **Algebra and replay** | Continuation may change D, O, M only; 768 of 16,384 ordered pairs lawful, 32 components of 4. | Same, kept "as design": unlawful transformation is a new act. | Same, preserved; replay-as-fold written as Clause D. | Monoid abandoned; typed transitions "carry the same law with sentences". Replay-as-fold kept. | F1; replay-order independence (SYN-C001) |
| L6 | **Failure** | Permissive degenerate facts; three measured crash shapes (unchecked, from beta-one §1.1). | Refusal totality: accept with effect or refuse with code; never crash, never half-apply. | Same, plus Clause C (refusal, not absorption). | Same law; most crash shapes made unrepresentable by fixed signatures. | Totality fuzz; F9 |
| L7 | **Authority** | Grants, amend, deference (§6). Measured widening shapes (unchecked, FND-023/080). | Authority only narrows; amend re-runs creation guards. | Same, P0. | Same law plus spawn attenuation and spin-out horizon cover. | Authority suite; F9 |
| L8 | **Strata** | Frame bit F: enacted vs reported from outside. | Tag-and-filter fence; promotion by `records`. | Same plus Clause B (approximant labelling). | Three strata: enacted, reported, projected; `PROMOTE` is the only crossing. | Strata suite; F4 |
| L9 | **Absence** | Permissive absent roles. | Typed absence deferred in parts. | Clause A normative; absent required role refuses 704. | Ten typed gap kinds as objects; no bottom or default. | Reader annotation probe; F8 |
| L10 | **Phase / lifecycle** | Phase in header byte 2. | Sample 00 observes; end 01; begin 10; instant 11; two-axis item state. | Same, P0. | Lifecycle orthogonal to anything coordinate-like. The M=1, D=1 quarter (32 positions, unreachable by construction) disappears with the coordinate. | Pairing matrix PPV-01..24 |
| L11 | **Quantity** | Whole counts of unit step; exact arithmetic. | Conservation per unit and stratum. | Same. | Same law; projected material covers nothing. | Quantities suite |
| L12 | **Causality** | Links and citation. | Chain, seals, cites; contact measured, replay-independence narrow (FND-028). | Replay as fold; independence only under a stated criterion. | Explicit causal parents and contacts; incomparability allowed; fragmentation intended. | F6 |
| L13 | **Integrity** | Seals chained by SHA-256. | Parity localises; seal is prefix integrity only. | Same; digest is a spelling digest; multiple spellings of one fact by design. | One spelling, one byte identity; state digest in conformance. | Header field-space suite; F5 |
| L14 | **Cost and risk** | Baseline. | Buildable; centre instrument risk. | Inherits the coordinate's limits. | Loses inheritance and bit efficiency until probes show otherwise. | F5, benchmark harness |

## What has been computed, and on which version

This is the column the first draft lacked. Everything below was run against **v0.1c** (or
v0.1b where stated). **No computation, kernel, vector set or reader exists for alpha,
beta-one or beta-two**; both betas say their conformance suites have not run. So the
measurements describe the baseline the variants deviate from. They bear on the variants only
where a variant preserves or abandons the thing measured.

| Law area | Computation (where) | Result | Baseline | Bears on |
|---|---|---|---|---|
| L2, L5 | Continuation graph (`mathematical-atlas`) | 768 directed edges incl. 128 self-loops; 640 ordered pairs at distance 1; 15,616 of 16,384 unreachable; 32 components of 4 | v0.1c kernel `test_laws.py` | Beta-two's case against the 128. Also answers origami E1 (a fold distance over this graph mostly measures unreachability) |
| L5 | Monoid action (`mathematical-atlas`) | 8 distinct maps; 16 orbits of 8, matching the 16 stems | v0.1c | What beta-two abandons |
| L3 | Wire vector census (`wire-time-analysis`) | In the 52 vectors: 71 facts, 50 explicit headers, 16 inherited, 3 context, 2 move | v0.1c | The two-byte question. These are test vectors, not workloads; dataset tiers not measured here |
| L13 | Header check options (`wire-time-analysis`) | Parity: 0 extra bytes. Entry CRC-8: 1.4% overhead. Fact CRC-8: 1.91%. CRC-2 misses 77 of 253 double-bit patterns | v0.1c | Alpha and beta-one adopt parity (recommended); beta-two uses canonical form instead |
| L12 | Replay-independence (`mathematical-atlas`) | CSV exists; some pair rows record `fail` with verdict diffs. **Not summarised yet** | v0.1b vectors in v0.1c | F6, SYN-C001 |
| L6, L7, L8 | State and authority map, frame-fence probes, refusal and authority sweeps | CSVs exist | v0.1c kernel | Totality, authority and fence are the shared spine; their measured gaps are findings FND-021, 023, 047, 075, 077-081 (unchecked) |
| L10 | Phase pairing vectors (`phase-pairing/vectors.jsonl`) | PPV set exists | v0.1c | Phase coherence |
| all | Reader and kernels | Python reader targets v0.1b (27 of 27 vectors, 46 tests). Native kernel v0.1c passes 52 vectors; Rust port agrees on all 52 | v0.1b, v0.1c | There is no alpha or beta kernel to run |

## What the matrix shows

These are observations from the table, not recommendations.

1. **L6, L7, L8, L11 are common to alpha, beta-one and beta-two.** Refusal totality,
   narrowing authority, the stratum fence and conservation survive the choice of centre.
   Beta-two says this itself.
2. **The variants differ on L0, L2, L3, L4, L5.** Those five rows are one decision seen from
   five sides: is the structure derived from a seed with a computed coordinate, or born with
   a purpose and a typed transition?
3. **L0 is the row the dialogue was missing, and it is the owner's.** By the owner's own P11
   test, beta-two's concepts need a derivation from 1 unit of kind, or they are imports. That
   test is not in the beta-two companion's falsifiers F1-F10.
4. **The two-byte case is an L3 claim, not an L2 claim.** "Two bytes alter a record's state"
   is written in no variant. In v0.1c it can occur when the header is inherited: 16 of 71
   facts in the vectors. It works because both ends share state. Beta-one keeps inheritance;
   beta-two removes it by making canonicality an acceptance rule. So the integrity loss
   beta-two pays is specific: **inheritance**, not the 128.
5. **Two origami questions are already settled by the atlas.** E1 (fold distance over the 768
   continuations) is answered: most pairs are unreachable. The origami file's E4/Q4
   shorter-trace and swap-independent-entries probe is the same family as the replay-
   independence CSV, and has a CSV but no summary.
6. **L4 has no probe.** Whether scaffold composition (128 × 4 = 512, then paths) holds across
   levels, or each level needs its own geometry, is open and has nothing to test it.

## Proposed next probes (proposal, none run)

- **P-A: two-byte census at workload scale.** The 52 vectors give 16 of 71 inherited. Repeat
  on the dataset tiers (760 / 2,277 / 9,108) to see how much of the two-byte case occurs
  in realistic logs. Reads existing logs only.
- **P-B: scaffold generator test.** Write one manufacturing cell and one money flow as
  scaffolds. If a single generator derives both legal-move sets, laws compose fractally; if
  not, each level needs its own geometry. Needs the "scaffold" sense confirmed first.
- **P-C: P11 test on beta-two.** For each beta-two concept (initiation, purpose, horizon,
  pace, the 14 operations, the ten gap kinds), state whether it derives from 1 unit of kind
  or needs something from outside. Paper only.
- **P-D: F1/F2 as written** in the beta-two companion §7, once a pilot exists.

## Posture B fields (imported or proposed ideas)

For each variant, against v0.1c. Scale and reversibility are my reading and need the owner's
check.

| | Invariants preserved | Invariants broken | Layer | Change scale | Reversible? |
|---|---|---|---|---|---|
| alpha | coordinate, monoid, genesis, replay, append-only | none claimed | wire, kernel | minor | yes, proposal only |
| beta-one | same six | none claimed | wire, kernel | minor | yes |
| beta-two | refusal totality, authority narrowing, fence, conservation, seals | coordinate, monoid, verb table, header-bit encoding, inheritance; derivability from 1 unit of kind not shown | kernel, wire, reader | major | not by edit; needs the §17 legacy profile |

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
| No derivability row | L0 added | Owner direction 006 and the P11 test |
| "Address" row mixes computed folding and two-byte locality | Split into L2 Address and L3 Smallest fact | The two-byte claim is a wire claim |
| No algebra row | L5 added | Beta-two abandons the monoid; this is the root of the integrity loss |
| No scale row | L4 added | The 128 to 512 question is open and central |
| No measured evidence | "What has been computed" table | Separates computed fact from spec claim |
| "Seamlessness" | Dropped | Not defined in any variant text; "scaffold" sense unconfirmed |
| "Cost/risk: safest, purpose-true" | L14, marked unmeasured | Those are judgements; nothing is benchmarked |
| "M1D1 cost" | Explained in L10 | M=1, D=1 is the unreachable quarter (32 positions) |
| Single "Failure" row | Kept as L6 and called the shared spine | It is the strongest row |
