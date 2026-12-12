# Law-first matrix: v0.1c, alpha, beta-one, beta-two, gen-spec fusion

**Standing: research guidance and exploration. Nothing here is spec, adopted, affirmed or
registered.** Registration is not adoption. Comparisons are guidance; only the owner decides.
Prepared 2026-12-12 for Babb on branch `research/law-first-matrix-variants` from main
f5861f6; read status per document is in `reading-digest.md`. Re-verify main and open PRs
before relying on it.

This is discovery work toward a unified v0.1d, not an audit. The alpha and beta specs are
playful investigations with no current consequence, held with the gravity of something that
could matter for history and industries. Measurements serve discovery and never replace it.
The matrix recommends no variant. Its columns are the corpus names, because the names carry
the history being compared:

Two categories, by owner definition (2026-12-12; `design/kernel-explorations/notes/gen-spec-fusion.md`):
**gen-spec** is faithful to v0.1c intentions and geometry, with generative unfolding retained
(laws primary, 128 derived, table as cache, encoding as naming); **free-spec** departs in
part or whole from it, and beta-two is the exemplar.

- **alpha** and **beta-one**: gen-spec. Beta-one is a conservative evolution of alpha.
- **beta-two**: free-spec; the free-reign redesign built on initiation, purpose, horizon and
  pace.
- **gen-spec fusion** (revised alpha): gen-spec that absorbs beta-two's initiation as an
  opening move (KEX-Q003 to KEX-Q006). It has no text yet. Its column states hypotheses,
  each with a settling test in section H.

## Read this first

1. **The two-byte case is a v0.1c move record inside a shared fold.** v0.1c §2.11: a lead
   byte, a move byte (a non-empty combination of μ, ν, σ) and a distance varint to the cited
   entry, with no header. A settlement is four bytes with the time delta (vector W02). That
   is the nearest written form of "opener plus signifier altering a record's state". It
   depends on the monoid and on both ends holding the same state. Beta-two §2.3 names move
   records among the compression devices it abandons.
2. **All computation is v0.1c or v0.1b.** No kernel, vectors or reader exist for alpha,
   beta-one, beta-two or the gen-spec fusion, and both betas say so. Section C marks every number
   with its version.
3. **"Folding" means both derivation from laws and replay as a fold** (owner, 2026-12-12),
   and the shared state that makes two bytes work is also important. The matrix keeps three
   laws for this: K0, K8 and K11. Beta-two's text keeps replay as a fold (§2.1, §15.4); what
   the critique names as lost may be the fold doing work on the wire, since every beta-two
   entry is explicit. That is a reading to confirm, not a result.
4. **"Scaffold" is settled for the fusion.** The gen-spec note defines initiation as creating
   "a scaffold with its own 128 positions, books, grants" and lists scaffolding among what
   the fusion retains. It is the child board. The 2026-12-03 sense is different and still
   holds: imported scaffolding and arbitrary constants are what the log should derive instead
   ("the numbers are scaffolding", 002; "do not import external scaffolding", 006).

## A. Kernel laws each line institutes

Each row is a law a probe could try to break. "Probe" is the nearest falsifier or suite
(F1-F10 are beta-two companion §7). The gen-spec fusion column is hypothesis throughout.

| # | Law | v0.1c | alpha | beta-one | beta-two | gen-spec fusion (hypothesis) | Probe |
|---|---|---|---|---|---|---|---|
| K0 | **Derivation: laws primary** | The 128 is co-derived from the monoid through the derivation steps; `c` names generated positions (007; KEX baseline). Stipulation boundary: four operations, trust in roots, measure, time (004). | Preserved. | Preserved; extensions must "state generators and relations and trace mechanically to base positions, or be named a new stipulation" (§2.1). | The 128 is abandoned as kernel; fourteen operations and concepts instead. No stipulation list in the text read. | Kept. Every board's geometry must project to the base 128 by a total, mechanical map. | List stipulations against the owner boundary; KEX legitimacy test |
| K1 | **Record acts, not calculations (P12)** | Candidate, not stated. | Freeze item. | Freeze item. | Model sentence 2 (§1.2). | Not addressed. | Confirm intended |
| K2 | **Refusal totality** | Crash shapes measured (FND-021, 047, 075). | Every encodable entry accepts or refuses; absent required role refuses 704. | Same, plus Clause C. | Same; shapes unrepresentable by fixed signatures. | **Structural legality:** an illegal move does not exist from a position; typed-absence class names why (see H2). | Totality fuzz; F9 |
| K3 | **Authority only narrows** | Widening shapes measured (FND-023, 080). | Amend re-runs creation guards; no resurrection. | Same, P0. | Same law; spawn attenuation and spin-out cover. | Exhausted and closed never resurrect; suspended is a held-open interval (H6). | Authority suite |
| K4 | **Frame fence** | Frame bit F in `c`; grants and reserves leak (FND-051, 057, 077-081). | Tag-and-filter; `records` promotion sole crossing. | Same, plus Clause B. | Three strata (adds projected); `PROMOTE` sole crossing. | Strata as boards; `PROMOTE` the only crossing; two placements of stratum (H3). | Fence suite; F4 |
| K5 | **Absence is typed** | Absent roles accepted degenerate. | Reader labelling duty. | Clause A, normative. | Ten gap kinds as objects. | Typed-absence classes name why a move is illegal. | Reader probe; F8 |
| K6 | **Phase coherence** | Phase in header byte 2; sample 00 distinct. | Two-axis modality × lifecycle. | Same, P0. | Lifecycle orthogonal; phase retained, bits dropped. | Phase sequence is part of legality (H2); composition as partial monoid or category (H4). | PPV-01 to PPV-24 |
| K7 | **Conservation** | Whole counts of the unit's step; legs sum to zero. | Per unit per partition. | Same. | Per unit per stratum. | Per board per unit. | Quantities suite |
| K8 | **Replay is a fold; conformance = verdicts + end state** | §10. | §14. | Clause D; canonical end-state serialisation. | State digest (§15.4). | Sender and receiver both hold the fold; receiver recomputes address and legality or refuses. | Second implementation |
| K9 | **Continuation law** | μ ν σ; 768 of 16,384 pairs; move record is the continuation. | Preserved "as design". | Preserved "as type system". | Typed transitions; inverse acts. | Partial composition over the 512, defined only when legal (H4). | F1; KEX-O005 |
| K10 | **Address / identity** | Computed coordinate; birth path `pos.fact.role`; Register. | Same. | Same. | Content-addressed birth id. | Address = board path + position + phase; scale lives in the path (H1). | KEX-O003 |
| K11 | **Smallest fact** | Inherited header, context, move record (4 bytes for a settlement). | Same, plus parity on explicit headers only. | Same; "inheritance is the compression story". | Fully explicit entry. | Opener plus signifier inside a shared fold; cross-board citation priced separately (H7). | F5; price W02 |
| K12 | **Digest meaning** | Unstated. | Spelling digest; canonical writer profile. | Same; logical digest rejected. | Canonical is an acceptance rule. | Not addressed. | Spelling-variant suite |
| K13 | **Seal** | Prefix hash and chain. | Prefix integrity; cadence in GENESIS. | Same, plus `seal.max-entries: none`. | Same. | Not addressed. | Truncation suite |
| K14 | **Genesis** | Authored; no kernel defaults. | Same. | Same. | Same. | Alpha's genesis and unfoldment. | — |
| K15 | **Initiation, purpose, horizon, pace** | None. | None. | None. | Mandatory at initiation; horizon: instant, bounded, standing-with-review, generational, parked (§9.3); pace declared (§9.4). | Initiation as opening-move law: purpose, horizon, pace declared once; opens a child board (H1, H8). | F2, F3 |
| K16 | **Causality** | Links and citation. | Chain, seals, cites; replay independence narrow (FND-028). | Replay as fold. | Explicit causal parents and contacts. | Genealogy through the board path; explicit causality not stated. | F6 |

## B. The lines across the dimensions you named

| Dimension | alpha | beta-one | beta-two | gen-spec fusion (hypothesis) |
|---|---|---|---|---|
| **Findings (102)** | Row by row in Appendix B: adopted-in-alpha 45 (A15 B9 C10 D11), partial 1 (FND-060), naming 11, evidence 16, deferred or parked 29. Arithmetic checked. | Inherits those dispositions by reference; companion §1 lists changes. Authors skimmed v0.1c and the findings. Two citation slips (FND-112). | No row-by-row disposition; its appendix groups sources and atlas findings (14 rows). Most seams closed by construction or retained from alpha text. | Tests crash, fence, phase, uses and balance findings structurally (H2). |
| **Synthesis concepts (52)** | Drafted against phases 1-4; Phase 5 dispositioned only in companion Block G. | Writes the four clauses (SYN-C005, C036, C022, C051) as governing text. | Uses those four and more: C007, C010, C011, C013, C017, C018, C019, C021, C027, C028, C030, which the synthesis dispositioned as parked, gated, sketch-only, method-lane or vocabulary. | Draws on beta-two's genealogy; concept use not yet stated. |
| **Integrity** | Five invariants. | Same five; the fifth restated as a spelling discipline. | Seven: adds purpose traceability and horizon honesty. | Five, with refusal made structural. |
| **Initiation** | None. | None. | `INITIATE`; spawning with attenuation and spin-out; closure as offer. | Opening-move law that creates a board. |
| **Encoding** | Wire v2; parity on explicit headers only; bounds at decode. | Same; CRC-8 reserved. | Canonical, explicit, no inheritance. | Alpha's wire plus a board path; not specified. |
| **Identity** | Register numbering; birth paths; reported births provisional. | Same. | Content-hash birth ids. | Board path + position + phase. |
| **Authority** | Creation sound (45/45); amend, uses, validity, reach repaired; deference deferred. | Same; reach has a defer fallback. | Same rules retained; deference lifecycle implemented. | Exhausted, closed and suspended are distinct. |
| **Phase** | 512 fact-forms; M=1 D=1 (32) unreachable, named. | Same. | Lifecycle; the 512 and the quarter vanish. | Partial composition over the 512. |
| **Reader** | Labelling duties (§11). | Same plus effective-cover display. | Required views: purpose tree, partial-order, contact-history, marking, horizon and pace, differentiation, gap. | Not specified. |
| **Performance** | Budgets before claims. | Numeric budgets removed from normative text. | Same; honest cost: explicit entries. | Wire cost of opener plus signifier is the claim (H7). **Unmeasured for all.** |
| **Migration** | Re-encode with a stricter-shape report. | Same, plus a flag for `deference: acknowledge`. | Translate with a loss report; purpose, horizon, pace become typed gaps. | Not specified. |
| **Implementation cost** | Native kernel and Rust port must move; no alpha kernel. | Same; Rust parity "unverified". | Second implementation from scratch; every vector rewritten. | Alpha's kernel plus board path; unknown. |

## C. What has been computed, and on which version

All v0.1c unless stated. **No computation exists for alpha, beta-one, beta-two or the
gen-spec fusion.**

| Law | Computation | Result | Version | Bears on |
|---|---|---|---|---|
| K9 | Continuation graph (atlas) | 768 edges incl. 128 self-loops; 640 at distance 1; 15,616 of 16,384 unreachable; 32 components of 4 | v0.1c | The milestone report reads it as fitness ("the graph's islands are the type system"); beta-two reads it as indictment. Same number, opposite readings |
| K9 | Monoid action | 8 maps; 16 orbits of 8, matching the 16 stems | v0.1c | What beta-two abandons |
| K11 | Wire vector census | 52 vectors: 71 facts; 50 explicit headers, 16 inherited, 3 context, 2 move | v0.1c | 2 of 71 facts are move records. Test vectors, not workloads |
| K13 | Header-check options | Parity 0 extra bytes; entry CRC-8 1.4%, **25% on a 4-byte settlement**; CRC-2 misses 77 of 253 double-bit patterns | v0.1c | Compact forms have the least header cover (alpha §3.1) |
| K16 | Replay independence | Tier B 20/20 swaps preserve verdicts and end state; tier A 35 of 51 pass, 16 fail; strict actor-disconnected 0; 61 wire-unreachable. "Evidence is narrow" | v0.1c | F6; both ends holding the fold |
| K6 | Phase pairing | 3,392 probes; PPV vectors | v0.1c | Phase coherence |
| K4 | Frame fence | 20 probes | v0.1c | Strata |
| K2-K3 | Refusal and authority probes | 63 refusal probes (all 12 uncovered codes reached); 44 authority probes | v0.1c | Totality, authority |
| symmetry | Symmetry hierarchy | Identity-only for spec-preserving maps. "Phase excluded; phase semantics need their own relation before extending to 512 fact-forms" | v0.1c | Phase composition has no measured structure yet |
| K7 | Conservation sweep | 21 generated steps held | v0.1c | Conservation |
| data | Reader log + 52 vectors (v0.1c); workshop 9,108 and handoffs 2,327 (**v0.1b**); layer 3 not replayed | — | mixed | Layer 2 is "never conformance" |
| readers | Python reader targets **v0.1b** (27 of 27); native v0.1c kernel passes 52; Rust agrees on 52 | — | v0.1b, v0.1c | No alpha or beta kernel |

## D. What the matrix shows

Observations, not recommendations.

1. **K2, K3, K4, K7 are common to alpha, beta-one and beta-two.** Refusal totality,
   narrowing authority, the fence and conservation survive the choice of centre. Beta-two
   says so itself.
2. **The lines differ on K0, K9, K10, K11, K15.** Derivation, continuation law, address,
   smallest fact and initiation are one decision seen five ways.
3. **The same measurement is read in opposite directions** (section C, K9). Beta-two's F1
   asks which reading predicts errors; no F1 test has run.
4. **The two-byte case rests on the monoid and a shared fold.** Header parity does not cover
   it (alpha §3.1), a CRC-8 would cost 25% of it, and beta-two abandons it. The beta-two
   companion says "entry size grows" and does not price the W02 case.
5. **Your own test for beta-two is stipulations recorded as stipulations** (003 and 004: the
   principles are yardsticks, and a stipulation is allowed if "justified and recorded as
   such"). The beta-two text read has no list of its stipulations.
6. **Beta-two was written without beta-one.** Its companion says so.
7. **Beta-one inherited from alpha and skimmed v0.1c and the findings.** Two citation slips
   were found (FND-112). The larger exposure is alpha's choice that move, context and
   inherited facts carry no header cover; beta-one records the trade and does not re-examine it.
8. **Scale by path, phase composition and stratum placement have no probe.** They have KEX
   options and settling tests below, none run.

## E. Posture B fields, against v0.1c

Scale and reversibility are my reading; the owner checks them.

| | Preserved | Broken | Layer | Scale | Reversible? |
|---|---|---|---|---|---|
| alpha | coordinate, monoid, genesis, replay, append-only | none claimed | wire, kernel | minor | yes (proposal) |
| beta-one | same six | none claimed | wire, kernel | minor | yes |
| beta-two | refusal totality, authority narrowing, fence, conservation, seals | coordinate, monoid, verb table, header-bit encoding, inheritance, move records; laws-first derivation not shown | kernel, wire, reader | major | not by edit; legacy profile (§17.2) |
| gen-spec fusion | alpha's substrate (hypothesis) | unknown until H3 and H7 are tested | kernel, wire | unknown | unknown |

## H. Gen-spec fusion (revised alpha): a direction to explore, with settling tests

Tracked as KEX-Q003 (initiation, boards, computed addresses), KEX-Q004 (phase composition),
KEX-Q005 (strata as boards, the F bit, variant boards) and KEX-Q006 (suspension and no
resurrection); all parked. H1 and H8 to Q003, H4 to Q004, H3 and H5 to Q005, H6 to Q006,
H7 to Q003 element 7. The owner's note adds one concrete fact for H4: phase is a Klein four
under XOR with sample (00) the identity.

The direction (owner, 2026-12-12): alpha's geometry, beta-two's genealogy. Keep alpha's
substrate entire (computed 128-position address, phase to 512, derivation check, header plus
signifier, fold and replay, refusal totality, authority narrowing, conservation, seals), and
absorb beta-two as opening-move law. These are hypotheses to test. None is graded here and
none is a finding.

### H1. Initiation opens a child board; address = board path + position + phase

- **Needs to be true:** a board has its own 128-geometry and boards compose by path; the
  path is computed, not assigned.
- **Nearest records:** beta-two §5.1 (`INITIATE` creates a system, with no address);
  KEX-O003 (product or wreath: positions paired with context, total projection to base);
  v0.1c §3.1 (birth paths); alpha §15 (path-schema pilot held).
- **Settling test (KEX legitimacy):** state generators and relations; generate the extension
  set mechanically; check every extension traces to a base position; report adjacency against
  the 768 baseline.

### H2. Legal-moves-only: illegality is structural

- **The claim:** from a position the move does not exist, so the entry cannot be formed.
  Scope: grant exhaustion, stratum crossing, phase sequence, balance, absent roles, with
  typed-absence classes naming why. Alpha refuses these **after the fact**; its probes found
  the crash shapes and amend resurrection. It is not a restatement of 704.
- **Test it against the findings, not 704 alone.** For each, ask whether the offending entry
  can be *expressed* from the state that makes it illegal:

| Finding | What alpha does (refusal after the fact) | Structural claim | Test |
|---|---|---|---|
| Absent role crashes (FND-021, 047, 075) | Refuses 704 before guards | A fact missing a required role has no encoding from that position | Probe entries from the crash inventory: unconstructible, or still decodable and refused? |
| Amend resurrection, widening (FND-023, 080) | Re-runs creation guards | A revoked or exhausted grant offers no amend move | Authority probes (44) re-run as move-set membership |
| Uses lattice (FND-024) | Once-per-act table | Exhausted grant has no act move | Uses probes (10) |
| Fence leaks (FND-051, 057, 077-081) | Tag-and-filter; refuses 601/705 | A reported grant offers no enacted act | Fence probes (20) |
| Phase sequence (FND-092 to 096) | Two-axis state; refusals 601-603 | A lone end, a begin settlement, a terminal citation are not in the move set | PPV-01 to PPV-24 (3,392 probes) |
| Balance (703) | Refuses at guard | An overdraw has no move | Quantity sweep (21 steps) |

- **Open mechanical questions:** the legal-move set must be computable by both ends from
  shared state, so its cost per position is the measure; and a bit-string that encodes an
  out-of-set move still reaches the receiver, so refusal totality does not disappear, it
  becomes rare by construction. How rare is testable.

**Code check (v0.1c kernel, `kernel01c.py`; read 2026-12-12).** Illegality already lives in
two places, and the split matters for the structural claim. At the **wire layer** some moves
cannot be formed: a move record carrying a header is refused 124, a move byte with reserved
bits 122, a move citing an unknown or forward position 125; the decoder resolves a move
record's header from the cited entry, so decoding already depends on prior log state. At the
**kernel layer** the rest are refused after the fact: wrong cell change 601, not an open
pending item 602, not enough available 703. A structural version would move entries of the
second group into the first. The kernel itself never sees the move byte: the wire layer
resolves it into the continued cell `c` and the inherited roles, so a move record is an
encoding of a `cites` continuation, and the legality it carries is the kernel's
continuation check (lines 581-604).

### H3. Strata as boards: where does stratum live?

Today the frame is bit F inside `c`, derived as [src present] and checked (500). Projected is
beta-two's third stratum. Two placements; neither is settled.

| | Placement | What it frees or costs | Mechanical test |
|---|---|---|---|
| **1** | Stratum moves to the board path, outside `c`, like phase | Frees F for re-derivation (dropped, or reassigned); `c` has 64 positions per board; projected fits naturally | Generate positions per board; show S and O derivations are unchanged; re-express "reported requires src" as a board rule; replay the 52 vectors under the map for identical verdicts and end state; count positions against 128 |
| **2** | F stays in `c` for enacted and reported; projected is board-level only | F derivation and the 128 are untouched; projected needs a board flag with its own rules | Show projected acts cover nothing enacted; `PROMOTE` projected to enacted maps to a legal move; F derivation still checked on enacted and reported boards; replay the 52 vectors unchanged |

**Code check: where F is used in the v0.1c kernel.** Five decision sites a stratum-in-board
placement would touch: the source rule (701, line 538) and F derivation (line 542); partition
selection `part = "obs" if F else "auth"` (547); the cross-frame link checks, `records`
(622), `actuates` (631) and `realises` (643); and the authority bypass for reported facts at
O=1 (745). Grants (`self.grants`) and reserves (`self.reserved`) carry no partition, which is
FND-051 and FND-078 as code. The repository's own test says why F is not a continuation bit:
widening the monoid by an F flip doubles the accepted pairs "and a fact now 'continues' its
report" (`tests/test_laws.py`). So under either placement the crossing from reported to
enacted has to stay a promotion (`records`), not a continuation.

### H4. Phase as a partial monoid or category over the 512

- **Nearest records:** KEX-O005 (category or groupoid, "arguably more honest... unproven");
  atlas ("phase needs its own relation before extending to 512 fact-forms").
- **Settling test:** formalise the smallest category over a grant-chain scenario; check
  composition against kernel verdicts; certified sub-folds collapse to one signifier only
  where composition is defined.

### H5. Variant boards need a homomorphism down to the base 128

- **Nearest records:** KEX-O003; beta-one §2.1; owner stipulation rule (004).
- **Settling test:** per variant geometry, a total mechanical projection; no projection, no
  board; fragmentation refused at contact.

### H6. Suspension distinct from exhaustion and closure

- **In the text:** beta-two's `parked` lifecycle and horizon kind (§5.4, §9.3): parked
  material "consumes no uses, holds no reserves (reserves must be released or explicitly
  carried under grant)", with a mandatory revaluing annotation; `CLOSE` closes, dissolves,
  parks or unparks. Alpha §6.3: a grant with uses zero is dead.
- **Not stated in the text read:** whether a bounded horizon keeps running while an item is
  parked. The fusion's declared options, suspend-while-consuming-the-horizon and
  suspend-while-holding, would answer exactly that.
- **Settling test:** state-machine vectors for exhausted, closed and suspended; resume legal
  only while horizon remains; the two declared options as separate vectors.

### H7. Two bytes: opener plus signifier inside a shared fold

Priced in bytes, with the same-board baseline so the comparison is honest.

| Case | Bytes | Status |
|---|---|---|
| v0.1c settlement of a pending payment: lead, move, distance, time (W02) | 4 | **Measured** (vector W02) |
| v0.1c move record without the time delta | 3 | From §2.11 |
| Free-spec, same board: opener plus signifier in a shared fold, receiver recomputes address and legality | not yet stated | **Baseline to define** |
| Free-spec, cross-board citation: adds the board path to the address | not yet stated | **Priced separately** |
| Beta-two explicit entry for the same settlement (operation, actor, system, grant, stratum, causal parents, idempotency key, time, arguments) | not yet stated | To price for comparison |

- **Settling test:** state an encoding for each unstated row; encode W02 each way; report
  bytes, and what each end must already hold. The claim to test is that the two-byte case
  survives richer context ("context makes the signifier more predictable"); the first
  question is how a cross-board distance is addressed.

**Code check:** the settlement works as four bytes because the wire decoder rebuilds the
fact from the cited entry (`stream_wire.py`, header "by move from the cited entry": cell with
the moves applied, phase, estimate and roles inherited), and the kernel's settle check then
requires the same s/o/k and the pending amount (lines 588-596). Both ends must therefore
hold the cited entry; the shared fold is a decode-time dependency, not only a replay one.

### H8. Initiation declares purpose, horizon and pace once

- **Needs to be true:** they can be stated at the opening move with no per-act cost.
- **Nearest record:** beta-two §5.1, §9.3, §9.4; companion F2 (initiation friction).
- **Note:** purpose, horizon and pace are stipulations under the owner's rule; recording
  them as stipulations (003, 004) is the test, and the horizon kinds are already in
  beta-two §9.3.

### Also stated already

128 = 7-bit act geometry and 512 = × 4 phases (sample 00, end 01, begin 10, instant 11)
are v0.1c §2.5, alpha §2.2 and FND-013. Names not case-sensitive: freeze item in alpha and
beta-one (mechanism open); beta-two §4.1 settles fold at parse.

## I. Outside candidates

Three sources from OpenAI's math history page (github.com/openai/math, December 12, 2026
entry, with the November 24 and December 4 families) are registered at summary level in the
Outside Comparisons Register (EXT-SRC-024 to EXT-SRC-026, PR #92), with the standing carried on that page:
claimed, partially formalized, retraction history. No analysis beyond summary and relevance.

| Candidate | Where it would touch the matrix |
|---|---|
| Euclidean geometry in the asymptotic spectrum of tensors (Nov 24) | K9, K10, K11: geometry that makes computation cheap and addresses computable |
| The connected-sum monoid of smooth homotopy four-spheres (Dec 4) | K9; KEX-Q001; H4 |
| Arithmetic tensor geometry | H5: one scaffold, two domains |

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
unreachable quarter (alpha §8.3 rule 7). "Alpha buildable 45/102" matches Appendix B.
"Beta-one safest" is a judgement. "Seamlessness" has no definition in any variant.

### Differences from Muse's version

| Muse | This page | Reason |
|---|---|---|
| Descriptive cells | Cells state laws with probes | A law can be falsified; a topic cannot |
| No v0.1c column | Baseline column | Every line deviates from it |
| No derivation row | K0, with the owner's stipulation test | Owner directions 003, 004, 007 |
| "Address" mixes folding and two-byte locality | K9 continuation, K10 address, K11 smallest fact | The two-byte case is the move record |
| No measured evidence | Section C, marked by version | Separates computed fact from spec claim |
| No fusion column | Column and section H | The gen-spec fusion direction is the point |
| "Seamlessness" | Dropped | Not defined in any variant text |
| "Cost/risk: safest, purpose-true" | Section B, marked unmeasured | Those are judgements |
| Single "Failure" row | K2, the shared spine | Strongest row |
