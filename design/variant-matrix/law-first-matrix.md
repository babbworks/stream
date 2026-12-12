# Law-first matrix: v0.1c, alpha, beta-one, beta-two

**Standing: research guidance and dialogue input. Nothing here is spec, adopted, affirmed or
registered.** Registration is not adoption. Comparisons are guidance; only the owner decides.
Prepared 2026-12-12 for Babb, on branch `research/law-first-matrix-variants` from main
f5861f6, rebuilt after reading the master set (see `reading-digest.md`, which holds read
status per document). Re-verify main and open PRs before relying on it.

Two lines are compared, not reconciled (see section H): **a** keeps genesis and unfoldment to
the 128 (alpha, beta-one); **b** is the free-spec (beta-two and its dialogue). The aim is a
unified v0.1d. The alpha and beta specs are playful investigations with no current consequence, held with
the gravity of something that could matter for history and industries. The spirit is
discovery. Measurements here serve discovery and never replace it. This page recommends no
variant; it states what each is committed to, what has been computed and on which version,
and what each reading would need to be true.

## Read this first: three things that changed since the first draft

1. **The two-byte case is the v0.1c move record, not header inheritance.** v0.1c §2.11: a
   move record is a lead byte, a move byte (a non-empty combination of μ, ν, σ) and a
   distance varint to the cited entry, with no header. A settlement is four bytes with the
   time delta (vector W02). That is the nearest written form of "opener plus signifier
   altering a record's state", with the distance as its address. It depends on the monoid.
   Beta-two §2.3 names move records among the compression devices it abandons. *To confirm
   with you: is "two bytes" the lead byte plus move byte?* (FND-118.)
2. **The measured evidence is v0.1c and v0.1b only.** Nothing is computed for alpha,
   beta-one or beta-two: no kernel, vectors or reader exist for them, and both betas say so.
   The table "What has been computed" marks every number with its version.
3. **"Folding" is confirmed; "scaffold" is not.** Your lab record gives "scaffold" a sense
   that cuts against the free-spec's use. See "Two terms".

## Read status

Full list with what each document settles: `reading-digest.md`. In short: read_in_full for
`AGENTS.md`, `RESEARCH-METHOD.md`, v0.1c, the findings register (111 rows on main; this
branch adds FND-112 to FND-123), the milestone and material-recording reports, the grand
synthesis, ranking, concept register, alpha and its companion, beta-one and its companion,
beta-two and its companion, the dataset, atlas and kernel-explorations READMEs, the latest
session note, owner-direction notes 001 to 007, persistent questions, the origami
document and the outside-register source list. `partial`: the phase 5 crosswalk (key columns),
the atlas data files (headlines), the initialization lab (README and handoff only).
`mapped_from_note`: the outside comparison documents other than origami, and Muse's matrix.

## Two terms: one confirmed, one still to confirm

- **"Folding" (confirmed by you, 2026-12-12).** It means both (a) derivation from laws, the
  design living in the laws with the 128 a cache of generated positions and `c` its naming
  (007, KEX baseline), and (b) replay as a fold over the log (beta-one Clause D). You also
  named the shared state that makes two bytes work as important. The matrix keeps these as
  three laws: K0 (derivation), K8 (replay fold) and K11 (smallest fact, shared state). One
  tension is recorded and not resolved (FND-124): beta-two's text keeps replay as a fold
  (§2.1, §15.4), so what the critique names as lost may be the fold doing work **on the
  wire**, since every beta-two entry is explicit and needs no shared state to be read. That
  is my reading; it is not confirmed.
- **"Scaffold" (still to confirm).** In your 2026-12-03 notes it is something to avoid: "the
  relations are the content; the numbers are scaffolding" (002), and "do not import external
  scaffolding" (006). The free-spec uses "scaffold" for a structure an initiation creates.
  *Which sense does the free-spec carry?* (FND-117.)

## A. Kernel laws each variant institutes

Each row is a law a probe could try to break. "Probe" is the nearest falsifier or suite
(F1-F10 are beta-two companion §7). Cells marked (unchecked) rest on a trace in another
document and not on the original.

| # | Law | v0.1c | alpha | beta-one | beta-two | Probe |
|---|---|---|---|---|---|---|
| K0 | **Derivation: laws primary** | The 128 is co-derived from the monoid through the derivation steps; `c` names generated positions (007; KEX baseline). Stipulation boundary: four operations, trust in roots, measure, time (004). Seed A1 (v0.1c2) generates the tables. | Preserved. | Preserved; extensions must "state generators and relations and trace mechanically to base positions, or be named a new stipulation" (§2.1). | The 128 is abandoned as kernel; the kernel is fourteen operations plus concepts. No stipulation list is in the text read. | Paper: list beta-two stipulations against the owner boundary (FND-123) |
| K1 | **Record acts, not calculations (P12)** | Not stated; "log records acts, not calculations" is a candidate. | Freeze item. | Freeze item (§15). | Stated as model sentence 2 (§1.2): "Acting is recorded, not calculated." | Confirm intended (FND-121) |
| K2 | **Refusal totality** | Crash shapes measured (FND-021, 047, 075). | Every encodable entry accepts or refuses; absent required role refuses 704. | Same, plus Clause C. | Same; shapes unrepresentable by fixed signatures. | Totality fuzz; F9 |
| K3 | **Authority only narrows** | Grants, amend, deference; widening shapes measured (FND-023, 080). | Amend re-runs creation guards; no resurrection. | Same, P0. | Same law, plus spawn attenuation and spin-out cover. | Authority suite; F9 |
| K4 | **Frame fence** | Frame bit F; grants and reserves leak (FND-051, 057, 077-081). | Tag-and-filter; `records` promotion sole crossing. | Same, plus Clause B (approximant labelling). | Three strata (adds projected); `PROMOTE` sole crossing. | Fence suite; F4 |
| K5 | **Absence is typed** | Absent roles accepted degenerate. | Partly deferred. | Clause A normative; refusal 704. | Ten gap kinds as objects with fillable-by and fill-by horizon. | Reader probe; F8 |
| K6 | **Phase coherence** | Phase in header byte 2; sample 00 distinct (d-054, FND-013). | Two-axis modality × lifecycle; sample never transitions. | Same, P0. | Lifecycle orthogonal; phase retained, bits dropped. | PPV-01 to PPV-24 |
| K7 | **Conservation** | Whole counts of the unit's step; legs sum to zero. | Per unit per partition. | Same. | Per unit per stratum; projected sums into nothing. | Quantities suite |
| K8 | **Replay is a fold; conformance = verdicts + end state** | §10 conformance. | §14. | Clause D; canonical end-state serialisation required (§14). | State digest in conformance (§15.4). | Second implementation |
| K9 | **Continuation law** | μ ν σ; 768 of 16,384 pairs; move record is the continuation. | Preserved "as design". | Preserved "as type system". | Typed transitions; inverse acts; "continuations... a conformance property of the legacy profile". | F1 |
| K10 | **Address / identity** | Computed coordinate; identity = birth path `pos.fact.role`; Register numbering. | Same. | Same. | Content-addressed birth id; no register, no paths. | Human-reference tasks |
| K11 | **Smallest fact** | Inherited header, context, move record (4 bytes for a settlement). | Same, plus parity on explicit headers only. | Same; "inheritance is the compression story". | Fully explicit entry: operation, actor, system, grant, stratum, causal parents, idempotency key, time, arguments. | F5 |
| K12 | **Digest meaning** | Unstated. | Spelling digest; canonical writer profile. | Same; logical digest rejected. | One spelling; canonical is an acceptance rule. | Spelling-variant suite |
| K13 | **Seal** | Prefix hash and chain. | Prefix integrity; cadence in GENESIS; witness external. | Same, plus `seal.max-entries: none`. | Same. | Truncation suite |
| K14 | **Genesis** | Authored; no kernel defaults (d-050). | Same. | Same. | Same; "authored forced first distinction". | — |
| K15 | **Initiation, purpose, horizon, pace** | None. | None. | None. | Mandatory at initiation; horizon five kinds; pace declared. | F2, F3 |
| K16 | **Causality** | Links and citation. | Chain, seals, cites; replay independence narrow (FND-028). | Replay as fold; independence under a stated criterion. | Explicit causal parents and contacts; incomparability allowed. | F6 |

## B. The three variants compared across the dimensions you named

| Dimension | alpha | beta-one | beta-two |
|---|---|---|---|
| **Findings (102)** | Row by row in Appendix B: adopted-in-alpha 45 (A15 B9 C10 D11), partial 1 (FND-060), proposed naming 11, evidence 16, deferred or parked 29. Arithmetic checked. | Inherits those dispositions "by reference"; changes are listed in companion §1. Authors skimmed v0.1c and the findings for traceability. Two citation slips (FND-119). | No row-by-row disposition; Appendix groups sources and atlas findings (14 rows). Most seams closed "by construction" or retained from alpha text. |
| **Synthesis concepts (52)** | Drafted against phases 1-4; Phase 5 "merged in parallel", dispositioned only in companion Block G. | Writes the four clauses (SYN-C005, C036, C022, C051) as governing text; no outside mechanism enters the kernel. | Uses those four plus concepts the synthesis dispositioned as parked, gated, sketch-only, method-lane or vocabulary (FND-120): C007, C010, C011, C013, C017, C018, C019, C021, C027, C028, C030. |
| **Integrity** | Five invariants, testable. | Same five; "canonical completeness" restated as a spelling discipline. | Seven: adds purpose traceability and horizon honesty. |
| **Initiation** | None; kernel is the fact at a coordinate. | None. | `INITIATE`; purpose, horizon, pace; spawning with attenuation and spin-out; closure as offer. |
| **Encoding** | Wire v2; parity on explicit headers only; bounds at decode; segment state machine. | Same; CRC-8 reserved. | Canonical, explicit, no inheritance; larger entries "paid openly". |
| **Identity** | Register numbering; birth paths; reported births provisional; outside per counterparty at profile strength. | Same. | Birth ids by content hash; provisional flag becomes stratum tag; boundary books per counterparty. |
| **Authority** | Creation sound (45/45); amend, uses, validity, reach repaired; deference lifecycle deferred. | Same; reach has a defer fallback. | Same rules "retained"; deference lifecycle implemented as pending plus gap. |
| **Phase** | 512 fact-forms as `c + phase`; M=1 D=1 (32) unreachable by construction, named. | Same. | Phases kept as lifecycle; the 512 and the unreachable quarter vanish with the coordinate. |
| **Reader** | Labelling duties (§11). | Same, plus effective-cover display. | Required views: purpose tree, partial-order, contact-history, marking, horizon and pace, differentiation, gap view. |
| **Performance** | Budgets before claims; numbers proposed in the companion. | Numeric budgets removed from normative text; harness required. | Same posture; honest cost: explicit entries, causal parents. **Unmeasured for all.** |
| **Migration** | Re-encode with a stricter-shape report; some logs stay v0.1c. | Same, plus a flag for `deference: acknowledge`. | Translate with a loss report; purpose, horizon and pace become typed gaps; both drafts stay readable. |
| **Implementation cost** | Existing native kernel and Rust port must move; no alpha kernel exists. | Same; Rust parity "unverified". | Second implementation from scratch, every vector rewritten (companion §3.3); the largest concrete cost it names. |

## C. What has been computed, and on which version

Everything below was run against **v0.1c** unless stated. **No computation exists for alpha,
beta-one or beta-two.** The measurements describe the baseline the variants deviate from.

| Law | Computation | Result | Version | Bears on |
|---|---|---|---|---|
| K9 | Continuation graph (atlas) | 768 edges incl. 128 self-loops; 640 at distance 1; 15,616 of 16,384 unreachable; 32 components of 4 | v0.1c | Milestone report reads it as fitness ("the graph's islands are the type system"); beta-two reads it as indictment. Same number, opposite reading. Also answers origami E1 |
| K9 | Monoid action (atlas) | 8 maps; 16 orbits of 8, matching the 16 stems | v0.1c | What beta-two abandons |
| K11 | Wire vector census | 52 vectors: 71 facts; 50 explicit headers, 16 inherited, 3 context, 2 move | v0.1c | The two-byte case: 2 of 71 facts are move records. Test vectors, not workloads |
| K13 | Header-check options | Parity 0 extra bytes; entry CRC-8 1.4%; **25% on a 4-byte settlement**; CRC-2 misses 77 of 253 double-bit patterns | v0.1c | Compact forms have the least header cover (alpha §3.1) |
| K16 | Replay independence | Tier B 20/20 swaps preserve verdicts and end state; tier A 35 of 51 pass, 16 fail; strict actor-disconnected 0 pairs; 61 wire-unreachable. "Evidence is narrow" | v0.1c | F6; the free-spec's "both ends hold the fold" |
| K6 | Phase pairing | 3,392 probes; PPV vectors | v0.1c | Phase coherence |
| K4 | Frame fence | 20 probes | v0.1c | Strata |
| K2-K3 | Refusal and authority probes | 63 refusal probes (all 12 uncovered codes reached); 44 authority probes | v0.1c | Totality, authority |
| symmetry | Symmetry hierarchy | Identity-only for spec-preserving maps. "Phase excluded; phase semantics need their own relation before extending to 512 fact-forms" | v0.1c | Phase composition has no measured structure yet |
| K7 | Conservation sweep | 21 generated steps held | v0.1c | Conservation |
| datasets | Reader log + 52 vectors (v0.1c); workshop 9,108 and handoffs 2,327 (**v0.1b**); layer 3 not replayed | — | mixed | Layer 2 is v0.1b and "never conformance" |
| readers | Python reader targets **v0.1b** (27 of 27 vectors); native v0.1c kernel passes 52; Rust agrees on 52 | — | v0.1b, v0.1c | No alpha or beta kernel |

## D. Your free-spec direction, mapped to what already exists

None of this is adopted. The right-hand column says where each idea already has a home, so
it can be tested against the corpus and not re-invented.

| Free-spec element | Nearest existing record | Status |
|---|---|---|
| Computed addresses retained | v0.1c §13.2 derivation; alpha §2.3; owner 007 (laws first) | Stated law (K0, K10) |
| Initiation as opening move creating a child board | Beta-two §5.1 `INITIATE` creates a system, but with no board or address; KEX-O003 (product or wreath: positions paired with context, total projection to base) | New; "board" has no text |
| Legal-moves-only; typed absence = named illegal moves | Alpha §8.3 rule 7 (M=1 D=1 "unreachable by construction"); refusal codes 601/602/603; Clause A | Partly stated; "named illegal moves" would be a new framing |
| 128 = 7-bit act geometry; 512 = ×4 phases (00 sample, 01 end, 10 begin, 11 instant) | v0.1c §2.5; alpha §2.2; FND-013 | Stated |
| Scale by composing scaffold paths, not widening the field | KEX-O003; v0.1c §3.1 paths; alpha §15 (path-schema pilot held) | **Open; no probe** |
| Phase composition as a partial monoid or category over the 512 | KEX-O005 (category or groupoid, "unproven"); atlas: phase has no relation yet | Open; no probe |
| Strata as boards, `PROMOTE` the only crossing | Alpha §7.4 records promotion; beta-two §10.3 | Crossing stated; "board" new |
| Variant boards only with a homomorphism to base 128 | KEX legitimacy test; beta-one §2.1 | Stated as a rule for extensions |
| Suspension distinct from exhaustion and closure | Beta-two §5.4 parking (no uses, no reserves unless carried), `CLOSE`, uses=0 (alpha §6.3) | Three states exist; "suspend while consuming the horizon" is not in text |
| Sender and receiver both holding the fold | v0.1c §2.6-2.7 inheritance and contexts; §10 conformance (same bytes, same end state) | Stated for inheritance; beta-two removes it |
| Horizon: instant, bounded, standing-with-review, generational, parked | Beta-two §9.3 (the same five kinds) | Stated in beta-two only |
| Names not case-sensitive | Alpha and beta-one: freeze item (mechanism open); beta-two §4.1 settles fold at parse | Mixed |
| Scale lives in the path | v0.1c §3.1; Register numbering | Stated, but identity not geometry |

## E. What the matrix shows

These are observations, not recommendations.

1. **K2, K3, K4, K7 are common to all three variants.** Refusal totality, narrowing
   authority, the fence and conservation survive the choice of centre. Beta-two says so.
2. **The variants differ on K0, K9, K10, K11, K15.** Those are one decision seen five ways:
   is the structure derived from laws with a computed address, or born with a purpose and a
   typed transition?
3. **The same measurement is read in opposite directions.** The milestone report calls the
   disconnection (768 of 16,384) "fitness, not defect... the islands are the type system".
   Beta-two quotes it as the indictment of the coordinate. Beta-two's F1 asks which reading
   predicts errors; no F1 test has run.
4. **The two-byte claim rests on the monoid.** The move record is the continuation law made
   small. Header parity does not cover it (alpha §3.1), CRC-8 would cost 25% of it, and
   beta-two abandons it. The companion says "entry size grows" and does not price the W02
   case.
5. **Your own test for beta-two is stipulations recorded as stipulations** (004, 003 yardstick
   caveat), not derivability. Beta-two names its losses carefully, but the text read has no
   list of its stipulations; FND-123 records this.
6. **Beta-two was written without beta-one.** Its companion says so; §17.3's first reading
   (beta-one is the seam-closing line) is the one that applies.
7. **Beta-one inherited from alpha and skimmed the sources it inherited from.** Two citation
   slips found (FND-119); the larger exposure is alpha's choice that move, context and
   inherited facts carry no header cover, which beta-one records but does not re-examine.
8. **Scale and phase composition have no probe.** The free-spec's central extension (512 to
   more by composing paths) has KEX options and no settling test run.

## F. Proposed next probes (proposal; none run)

- **P-A (revised).** Census of move records and inherited facts in the dataset tiers
  (760 / 2,277 / 9,108; v0.1b). Vectors: 2 of 71 facts are move records.
- **P-B.** Scaffold generator test: one manufacturing cell and one money flow as scaffolds;
  does one generator derive both legal-move sets? Held until the "scaffold" sense is confirmed.
- **P-C (revised).** List beta-two's stipulations against the owner boundary (four
  operations, trust in roots, measure, time); mark each justified or unjustified.
- **P-D.** Price W02 (a settlement) as a beta-two entry in bytes.
- **P-E.** F1 and F2 from the beta-two companion, once a pilot exists.

## G. Posture B fields (proposed ideas), against v0.1c

Scale and reversibility are my reading; the owner checks them.

| | Preserved | Broken | Layer | Scale | Reversible? |
|---|---|---|---|---|---|
| alpha | coordinate, monoid, genesis, replay, append-only | none claimed | wire, kernel | minor | yes (proposal) |
| beta-one | same six | none claimed | wire, kernel | minor | yes |
| beta-two | refusal totality, authority narrowing, fence, conservation, seals | coordinate, monoid, verb table, header-bit encoding, inheritance, move records; laws-first derivation not shown | kernel, wire, reader | major | not by edit; legacy profile (§17.2) |

## H. Fusion hypotheses: line a with line b's opening-move law

**Frame (owner, 2026-12-12).** The work is exploratory and comparative, toward a unified
v0.1d. **Line a** keeps the fundamental approach: genesis and unfoldment to the 128 (alpha,
beta-one). **Line b** is the free-spec: other ways to construct the whole while achieving the
goals and principles already affirmed (beta-two, and the free-spec dialogue). Neither is
being chosen here. This section tests the owner's synthesis, "alpha's geometry, beta-two's
genealogy", against the corpus. All of it is hypothesis; none is adopted.

| Fusion move | What it needs to be true | Nearest record | Settling test | Note from the corpus |
|---|---|---|---|---|
| Initiation opens a child board; address = path of boards + position + phase; scale lives in the path | A board is a unit with its own 128-geometry, and the path composes | beta-two §5.1; KEX-O003 (product or wreath, total projection to base); v0.1c §3.1 paths | KEX legitimacy test: generators, relations, mechanical trace to base positions | "Board" has no text in any variant. Path-schema pilot is held (alpha §15) |
| Legal-moves-only: absent role, exhausted grant, wrong stratum, short balance are illegal moves, named by typed-absence class | Refusals can be restated as move legality with no change of verdict | alpha §4.2 (704), §6.3, §7.2; Clause A | Vector parity: each current refusal maps to one illegal-move class | Alpha already refuses these; this is a new framing of existing behaviour, which is a real gain if it names the classes, and a vocabulary change if it does not |
| Strata as boards of identical geometry; `PROMOTE` the only crossing; the fence becomes topology | Stratum is carried by board identity, not by a bit | alpha §7; beta-two §10 | FND-126 | **Design question:** F is bit 6 of c, derived as [src present] and checked. If the board carries stratum, F is redundant, and a third stratum (projected) cannot fit a 1-bit F |
| Phase as a partial monoid or category over the 512; certified sub-folds collapse to one signifier; intervals computed, not stored | A composition law exists for phase, defined only when legal | KEX-O005; atlas ("phase needs its own relation before extending to 512") | Formalise the smallest category over a grant-chain scenario; check against kernel verdicts | Atlas excluded phase from the symmetry audit; no phase relation exists yet |
| Variant boards need a proven homomorphism to the base 128; no homomorphism, no board | The projection is total and mechanical | KEX-O003; beta-one §2.1 (extensions must trace to base or be named stipulations) | As above, per variant geometry | Matches your own stipulation rule (004): a stipulation is allowed if recorded |
| Suspension distinct from exhaustion and closure; suspend-while-consuming or suspend-while-holding declared at initiation | Three terminal-ish states with different resume rules | beta-two §5.4 parking (no uses, no reserves unless carried); `CLOSE`; alpha §6.3 (uses=0 is dead) | State-machine vectors per option | The two declared suspend options are not in any text |
| Transmission: sender and receiver hold the fold; opener plus signifier alters state; richer context makes the signifier more predictable | The move record still works when context includes purpose, parent and pace; cross-board citation costs nothing extra | v0.1c §2.11 (four-byte settlement); §2.6-2.7 | FND-127: price W02 and a cross-board citation | **Untested.** In v0.1c the move record addresses its target by a distance back; with boards the address needs the board path, so the two-byte case may hold only within one board |
| Initiation declares purpose, horizon, pace once in the opening move | These can be stated at one point without per-act cost | beta-two §5.1, §9.3, companion F2 | F2 pilot | K0: purpose, horizon and pace are stipulations; your rule asks that they be recorded as such (FND-123) |

What the fusion would keep from line a: the computed address, derivation checks, phase to
512, header plus signifier, fold and replay, refusal totality, authority narrowing,
conservation, seals. What it would take from line b: initiation as opening-move law,
strata as structure, typed absence with fill rules, explicit causal genealogy. The questions
that decide whether the two lines meet are FND-126 (where stratum lives) and FND-127 (what
the two-byte case costs across boards).

## I. Outside candidates named for comparison (not read, not registered)

Supplied by the owner on 2026-12-12, ranked, with the standing carried: claimed, partially
formalized, retraction history. Titles only; no authors, years or links were supplied, and
none are invented here. Logged as FND-128. Nothing here is a comparison.

| Candidate | Where it would touch | Posture and depth |
|---|---|---|
| Euclidean geometry in the asymptotic spectrum of tensors (Nov 24 family) | K9, K10, K11: geometry that makes computation cheap and addresses computable; fold or path geometry | A; highest priority |
| Connected-sum monoid of smooth homotopy four-spheres (Dec 4) | K9; KEX-Q001; whether the partial monoid or category over the 512 wants the same treatment | A; abstract and structure |
| Arithmetic tensor geometry | KEX-O003: one scaffold, two domains, as the variant-board homomorphism question | A; read after the first |
| Integer multiplication and FFT exponent papers | K11: transmission and computation efficiency | second rank |
| Paths, trees and grids separate Valiant's hierarchy | scale in the path | second rank |
| Schanuel, abc, Vojta, Zilber-Pink, extended RH | none | skip for comparison |

## Appendix A: Muse's matrix (as pasted, dialogue input, not checked)

Submitted by Morgen on 2026-12-12 as Muse's take. Kept so the original can be compared.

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

Checked against the corpus: "alpha typed header gaps deferred" is roughly right (typed absence
is a labelling duty in alpha §11 and normative in beta-one Clause A). "M1D1 cost" is the
unreachable quarter (alpha §8.3 rule 7). "Alpha buildable 45/102" matches Appendix B. "Beta-one
safest" is a judgement. "Seamlessness" has no definition in any variant.

### Differences from Muse's version

| Muse | This page | Reason |
|---|---|---|
| Descriptive cells | Cells state laws with probes | A law can be falsified; a topic cannot |
| No v0.1c column | Baseline column | Every variant deviates from it |
| No derivation row | K0, with your own stipulation test | Owner directions 003, 004, 007 |
| "Address" mixes folding and two-byte locality | K9 continuation, K10 address, K11 smallest fact | The two-byte case is the move record |
| No measured evidence | Section C, marked by version | Separates computed fact from spec claim |
| "Seamlessness" | Dropped | Not defined; "scaffold" sense unconfirmed |
| "Cost/risk: safest, purpose-true" | Section B, marked unmeasured | Those are judgements |
| Single "Failure" row | K2, the shared spine | Strongest row |
