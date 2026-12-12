# Reading digest for the variant matrix

**Standing: research guidance. Nothing here is spec, adopted, affirmed or registered.**
Prepared 2026-12-12 for Babb. The alpha and beta specs are playful investigations with no
current consequence, held with the gravity of something that could matter for history and
industries. The spirit is discovery; measurements serve discovery and never replace it.

Order of reading follows dependency (owner instruction, 2026-12-12): method and rules, the
v0.1c baseline, the findings, the synthesis, alpha, beta-one, beta-two, then the
computation folders, then the owner's own words, then outside comparisons. Ids are bare.
Read status uses: `read_in_full`, `partial`, `abstract_only`, `mapped_from_note`.

Each entry: **status**, **settles**, **leaves open**, **bears on** (a matrix row, L0-L14).

---

## a. Method and rules

### `AGENTS.md` (repo root)
- **Status:** read_in_full (supplied as session context).
- **Settles:** registration is not adoption; owner-only decisions; bare EXT/FND/SYN ids;
  honest read status; Posture A (compare as-is) and Posture B (revisionary, with the six
  stated fields); parked work is first-class; findings are appended in the same pass.
- **Leaves open:** nothing for the matrix; it is the rule set the matrix must obey.
- **Bears on:** the whole page, especially the Posture B table.

### `design/RESEARCH-METHOD.md`
- **Status:** read_in_full. (Owner note placed it under `outside-comparisons/`; it is at
  `design/RESEARCH-METHOD.md`.)
- **Settles:** seven layers L0 to L6 and a transition gate; "mathematical reachability does
  not establish stateful authority; kernel acceptance does not establish a valid
  organization; a recorded decision does not enforce it; a proof does not ratify a rule";
  hypothesis H-ORG-01 (sole proprietorship and partnership may suffice, by composition and
  unfolding, to build more complex organisations) is open, not a theorem.
- **Leaves open:** H-ORG-01 is the closest written statement of the fractal-composition
  question in the beta dialogue. It is stated at the organisation layer (L4), not as a
  kernel law.
- **Bears on:** L4 (scale), L0, and the layer column of the Posture B table. The matrix
  should say which layer each law lives at.

## b. Baseline

### `spec/versions/v0.1c.md`
- **Status:** read_in_full.
- **Settles:**
  - The cell, c = 64F+32S+16M+8O+2R+D; 128 positions; derivation of F, S, O checked, 500 on
    mismatch (§13.2, §5).
  - **Move records (§2.11):** lead byte, a move byte whose bits 0-2 are μ, ν, σ, and a
    distance varint to the cited entry. A move record carries no header (124) and inherits
    the cited entry's phase, roles and values. "A settlement of a pending payment is
    therefore four bytes: lead, move, distance, time (vector W02)." This is the nearest
    written form of "two bytes alter a record's state": opener plus signifier, with the
    distance as the address.
  - Header inheritance (§2.5-2.6): with H clear a header comes from the cited entry, the
    previous fact, or a context reference. Contexts are per segment (d-063).
  - Genesis is entry 1, c = 0; the kernel has no policy defaults (d-050).
  - Conformance (§10): same verdict and same whole end state as the native kernel; 52
    vectors; Rust port agrees on all 52.
- **Leaves open:** d-093 (reversal of a bind or peer pin); two rules with no vector (issuer
  negative class, deference levels 951/952); §12 lists views and label packs as not yet
  written.
- **Bears on:** L2, L3, L5, L13. **Corrects my earlier matrix:** the two-byte case belongs
  to move records and therefore to the monoid (L5), not to header inheritance (L3) alone.

## c. Findings (evidence layer)

### `design/registers/findings.csv`
- **Status:** read_in_full: 111 rows on main. This branch adds one row, FND-112 (two citation
  slips in beta-one). Framing, dialogue state and parked candidates are kept in the matrix,
  not in the register.
- **Settles (evidence, all measured against the v0.1c kernel unless the row says otherwise):**
  - Core: 768 edges, 128 self-loops, 32 components of 4, 15,616 unreachable ordered pairs
    (FND-009); regular 8-map monoid with 16 orbits (FND-018); symmetry identity-only
    (FND-026); conservation held on 21 settlement steps (FND-017).
  - Seams: crash shapes (FND-021, 047, 075); amend/uses/validity (FND-023-025, 087);
    fence leaks (FND-051, 057, 077-081); phase split (FND-037, 092-096); wire/seal gaps
    (FND-083-086, 088, 089); reach and deference spec-only (FND-056, 060).
  - Replay independence is narrow: 20 of 20 contact-disconnected swaps preserve verdicts and
    canonical end state; strict actor-disconnected has 0 pairs (FND-028).
  - Sample is the fourth phase: 00 sample, 01 end, 10 begin, 11 instant; 512 entry types
    (FND-013).
  - Verb table: attempt-2 labels 127 of 128, c117 unlabelled (FND-007, 012).
- **Leaves open:** whole decision queue is the owner's. Register inconsistencies logged:
  FND-098 and 101 (EXT id gaps), FND-104 (51 vs 52 clusters), FND-105 (ranking ids drift
  from the concept CSV).
- **Bears on:** L6-L13. The matrix's "Probe" column should cite these ids, not the specs'
  own summaries.
- **Count note:** the owner's note said 111 rows; main has 111. This branch adds six.

### `design/findings-inventory/milestone-report.md`
- **Status:** read_in_full.
- **Settles:** five integrity invariants (refusal totality, authority soundness, frame
  separation, phase coherence, canonical completeness); "defects are not in the coordinate
  system; they are at the seams where spec, kernel, wire and Reader disagree"; v0.1d as a
  seam-closing release; benchmark harness before any performance claim; performance
  unmeasured (throughput, memory, render latency, Rust parity).
- **Also states a position on the fork:** "that disconnection is fitness, not defect. A
  universal log should make unlawful transformations unrepresentable as continuations and
  force them to be new acts with new authority... The graph's islands are the type
  system." Beta-two's critique of the coordinate quotes the same measurement and reads it
  the opposite way.
- **Leaves open:** its own count (51 clusters) disagrees with the inventory CSV (52,
  FND-104).
- **Bears on:** L5 and the fork. The matrix should record that the same measurement
  (768 of 16,384) is read as fitness in the milestone report and as an indictment in
  beta-two.

### `design/findings-inventory/material-recording-report.md`
- **Status:** read_in_full.
- **Settles:** twelve material issues left by alpha, severity S1 to S3. The two S1 issues are
  seal finality (a sealed log proves a prefix, never completeness) and "no alpha kernel, no
  alpha vectors, Rust parity unverified": "every other issue is specification risk; this
  one is existence risk."
- **Also settles, relevant to the fork:**
  - Issue 2: parity covers only the header; the most compact forms (context, move,
    inherited) have no header cover, so "the most compact logs have the least header
    cover." CRC-8 costs 1.40% on the census but 25% on a 4-byte settlement.
  - Issue 4: canonical spelling is a writer profile in alpha; readers accept non-canonical
    spellings. Beta-two makes canonicality an acceptance rule.
  - Issue 6: P12, "the log records acts, not calculations", and the genesis unit are still
    open freeze items. Beta-two's projected stratum and typed gap objects touch P12.
  - Issue 5: case folding of names is decided (not case-sensitive); the mechanism is open.
- **Leaves open:** all twelve gates are the owner's. Reader and utilization issues are
  excluded by the materiality test (appendix): alternative monoids (KEX-Q001), two-log
  architecture (KEX-Q002), fold distance, views.
- **Bears on:** L3, L9, L13, L14, and a new "existence" row: no variant has a kernel.

## d. Synthesis (outside concepts joined to findings)

### `design/synthesis/grand-synthesis.md`
- **Status:** read_in_full.
- **Settles:** the headline is as the owner stated it: findings decide what v0.1d must fix;
  outside concepts strengthen argument, labelling and probes. Four amendment-clause
  candidates only: SYN-C005 typed absence, SYN-C036 approximant labelling, SYN-C022
  refusal-not-absorption, SYN-C051 replay-as-fold. Tier S after the join: SYN-C001
  (replay-order independence) and SYN-C004 (monotonicity catalogue); SYN-C003 left tier S
  because FND-026 had already settled it. Sixteen decision cards, naming last including c117.
- **Leaves open:** Q4 concepts that contradict a finding or scope were parked, not rejected:
  SYN-C002 shorter trace (end-state equivalence is not record equivalence), SYN-C045
  link-as-state / two-log (KEX-Q002).
- **Bears on:** every law row; it fixes which of beta-two's imported ideas are only
  rationale. It also names B-backfill gaps (canonical encoding, seal witness, authority
  theory, phase pairing, naming) that were not started under the source rule.

### `design/synthesis/ranking-disposition.md`
- **Status:** read_in_full. Provisional; its concept ids drift from the CSV (FND-105).
- **Settles:** rubric: Tier S needs STREAM-side testability; analogy-only cannot reach S;
  anything breaking a kernel invariant or changing log architecture is a major owner
  decision regardless of leverage.
- **Bears on:** the Posture B table. Beta-two changes log architecture in the ranking's own
  sense, so under this rubric it is a major owner decision.

### `design/synthesis/concept-register.csv`
- **Status:** read_in_full (52 concepts; canonical per FND-105).
- **Settles, for the fork:**
  - SYN-C042 finite exact kernel guardrail: no fluctuations, space, limit; "geometry and
    continuity do not transfer".
  - SYN-C021 horizon annotation is a **method** concept: parked register rows carry a prose
    last-evaluated horizon, "never a score". Beta-two makes horizon a kernel field declared
    at initiation. These are different things sharing a word.
  - SYN-C013 fragmentation as intended partition: owner norm question still open (adaptive
    Q1). Beta-two builds fragmentation in as intended structure.
  - SYN-C045 and SYN-C049 (two-log pointer; many finite logs) are parked; beta-two §16.2
    adopts the peer-log picture.
  - SYN-C027 fold distance and SYN-C030 unfolding/folding view pair are parked Reader
    items, not kernel laws.
- **Leaves open:** whether concept ids in beta-two's appendix match this CSV (to check when
  beta-two is read).

## e. The variants

### `spec/versions/v0.1d-alpha.md` (1,202 lines)
- **Status:** read_in_full.
- **Settles:**
  - What alpha is: a proposal that "takes [the findings inventory's] recommendations as its
    drafting choices"; it preserves the coordinate, the monoid, the 768 continuations and the
    four relations, and says so (§1, §2.1: "that disconnection is retained as design").
  - Wire version 2: even parity in header byte 2 bit 0, refusal 129; header cover applies
    **only to explicit-header facts** (§3.1). Context, move and inherited facts "carry no
    header bytes and no header check". So alpha itself states that the compact forms,
    including the move record, are the least covered.
  - Canonicality is a **writer profile**, not an acceptance rule (§3.4). Digest is a
    spelling digest.
  - Phase is two bits outside c; 512 fact-forms are addressed `c + phase` (§2.2).
  - M=1 D=1 (32 positions) are "unreachable by construction" and named for completeness
    (§8.3 rule 7, Appendix A); c117 SELF_REVOKE carried open.
  - 128 verb names are proposed, none affirmed; counts agree 49, proposed 41,
    contested-resolved 37, open 1 (Appendix A).
  - Appendix B dispositions: adopted-in-alpha 45 (A15 B9 C10 D11), partial 1 (FND-060),
    proposed naming 11, evidence 16, deferred/parked 29 = 102.
- **Leaves open:** acknowledge lifecycle deferred (§6.6); d-093; case folding mechanism; P12
  and genesis unit; migration reports but does not repair (§13); no reference implementation,
  so conformance is "defined by the vector suites below" and none exists (§14).
- **Checked for carried errors:** none found in Appendix B arithmetic (45+1+11+16+29 = 102;
  verb table 49+41+37+1 = 128, unreachable 32). The alpha was drafted against synthesis
  phases 1-4 and states that Phase 5 was "merged in parallel" and is dispositioned only in
  companion Block G; so alpha predates the four governing clauses that beta-one then writes
  as §3 (typed absence, approximant labelling, refusal-not-absorption, replay-as-fold).
- **Bears on:** L2, L3, L5, L6-L13, L14 (all rows; alpha is the reference for the betas).

### `spec/versions/v0.1d-alpha-companion.md` (697 lines)
- **Status:** read_in_full.
- **Settles:** 34 numbered choices (A1-A10, B1-B7, C1-C5, D1-D3, E1, F1, G1, R1, P1, M1, V1),
  each with the alternatives rejected. The alpha's own account of the header check: parity
  is "zero bytes, teachable"; CRC-8 costs "25% on the 4-byte settlement" (the move record,
  see v0.1c §2.11). Choice A4 rejects a logical-fact digest as "a second format to specify,
  implement twice and keep in agreement". Choice B6 makes context `src` inherited.
- **Also states:** test improvements, five possible reductions (none adopted), and 14
  new-test groups; "no reduction is adopted by this companion".
- **Leaves open:** eight deferred owner gates in decision order; budgets (P1); witness form (A5).
- **Bears on:** L3, L13, L14; and the migration row (M1).

### `spec/versions/v0.1d-beta-one.md` (1,075 lines)
- **Status:** read_in_full.
- **Settles:**
  - Beta-one is a conservative evolution of alpha. It preserves six things "unless measured
    evidence compels a seam repair": the 128 positions, the monoid, genesis, replay,
    refusal, append-only. §2 and §15 say what was checked and that "no evidence compels
    changing any of those six".
  - It writes the four Phase 5 clauses as governing text (§3): typed absence (A), approximant
    labelling (B), refusal not absorption (C), replay as fold (D). Alpha predates them.
  - It restates the five integrity invariants and changes the fifth: "canonical
    completeness" becomes a stated spelling discipline; multiple spellings of one logical
    fact exist "by design (inheritance is the compression story)" (front matter, §4.4).
  - It resolves alpha's open logical-digest alternative against adoption (§4.4).
  - **Changes against alpha, all deliberate and stated:** adds `seal.max-entries: none` as an
    explicit form (§4.5); removes alpha's numeric performance budgets from normative standing
    (§12.2); keeps alpha's 704 uniform enforcement and says the owner may soften it (§5.2);
    makes reach implementation conditional with an explicit-defer fallback (§7.5); does not
    reprint the 128-name table (§10); adds a canonical end-state serialisation requirement
    to close FND-055 before any conformance claim (§14); adds a migration flag for
    `deference: acknowledge` logs (§13).
  - Appendix A restates alpha's disposition counts and says beta-one "inherited alpha's
    dispositions, did not re-derive them".
- **Leaves open:** all of alpha's gates, plus the 16 owner cards in its companion.
- **Carried or new citation errors flagged (to confirm against the register):**
  1. §2.1 cites "atlas locality FND-017/FND-026"; FND-017 is quantity conservation and
     locality is FND-009 (FND-026 is symmetry).
  2. §7 cites "45/45 chain probes, FND-052"; FND-052 is the `src` derivation; the 45/45
     chain probes are in FND-003.
  Neither changes a rule; both mis-point a reader at evidence.
- **Inherited without re-derivation (possible carried errors):** alpha's choice that move,
  context and inherited facts have no header cover (§4.1) is carried unchanged, although the
  material-recording report says the most compact forms therefore have the least cover and
  that CRC-8 would cost 25% on a 4-byte settlement. Beta-one records the trade but does not
  re-examine it.
- **Bears on:** L0-L14; it is the control against which beta-two is read.

### `spec/versions/v0.1d-beta-one-companion.md` (304 lines)
- **Status:** read_in_full.
- **Settles:** its own account of how it was made: "alpha + alpha companion read fully,
  grand synthesis fully, milestone report, **v0.1c/concepts/crosswalk/findings skimmed for
  traceability**." So beta-one's authority over v0.1c and the findings is second-hand
  through alpha; this is the main carried-error exposure. It lists 15 alpha gates it
  resolves as recommendations (not decisions) and 16 owner cards in grand DC order.
- **Also states:** what was deliberately not changed (128, monoid, 768, 32 islands "retained
  as type system", genesis, replay, append-only), and eleven tradeoffs that remain real,
  including "parity is minimum, not maximum... context/move/inherited facts uncovered" and
  "naming deferred is naming undecided".
- **Leaves open:** all 16 cards; freeze queue (trait Q3, case fold, genesis unit, P12, phase
  renumbering, O rule beyond spec reading); d-093; BL53; FND-103 to FND-107.
- **Bears on:** L5 (explicitly: "disconnection retained as type system"), L13, L14.

### `spec/versions/v0.1d-beta-two.md` (1,067 lines)
- **Status:** read_in_full. (Lines 1-140 and 873-975 were read in an earlier pass; 140-873 and
  975-1067 now.)
- **Settles:**
  - **Mandate (quoted in §front matter):** "supporting acting and the unfoldment of systems
    for actions... goal- and purpose-driven initiations of action sets, at varying time
    horizons, spawning further action sets at different paces." The 128, the monoid, the verb
    table and the header encoding "were explicitly permitted to be abandoned if justified."
  - **Abandoned as kernel structure, argued in §2.3:** the 128 (continuation reaches 768 of
    16,384 pairs; a quarter unreachable; symmetry identity-only; six concerns conflated in one
    integer), the monoid ("typed transitions carry the same law with sentences"), the
    universal verb table, and "the header-bit encoding". §2.3 names the devices: "Inheritance,
    context, move records and spelling variants bought compression at the cost of
    canonicality". Move records are therefore explicitly among what is abandoned.
  - **Kept:** refusal totality, authority narrowing (alpha §6.2/6.3 "retained"), the fence with
    tag-and-filter, records promotion, conservation per unit per stratum, seals as prefix
    integrity, genesis with no defaults, sample-distinct phase, two-axis lifecycle,
    append-only, parked-is-first-class, no-utility guardrail, fragmentation as structure.
  - **What beta-two is built on:** purpose, horizon and pace (horizon kinds instant, bounded,
    standing, generational, parked; §3, §9.3). Relative to alpha it adds: fourteen operations
    (§6.1); initiation and spawning (§5); three strata with `PROMOTE` the only crossing (§10); ten typed
    absence kinds as first-class gap objects (§10.5); explicit causal parents and contacts
    (§11); content-addressed birth ids (§4.1); canonical-or-refused encoding (§15.1); semantic
    refusal families (§8.2).
  - **Derivation (state of §15):** entries are fully explicit: "no inherited, context or
    defaulted fields" (§4.3); canonicality "is an acceptance rule, not a writer profile".
- **Where it departs from the synthesis, by its own text:**
  - Typed absence (SYN-C005) was an amendment-clause for wording and labelling; beta-two makes
    it kernel objects (gap with fillable-by and fill-by horizon). The synthesis said "no
    outside mechanism enters the kernel"; beta-two says outside concepts enter as
    "kernel causality... contact operation... gap objects... parking annotation".
  - Horizon annotation (SYN-C021) is a method-lane concept for register rows; beta-two makes
    horizon a kernel field declared at initiation and parking a lifecycle state.
  - Differentiation count and composition (SYN-C017/C018, parked B to C) become required
    Reader views (§5.3, §14.2); partial-order (SYN-C007, gated on the SYN-C001 probe),
    unfolding/folding pair (SYN-C030, parked), contact-history (SYN-C011, sketch-only) are
    "provide or explicitly not provide".
  - Deference acknowledge lifecycle is implemented (§7.4) where alpha and beta-one defer it.
  - Refusal families are made semantic (§8.2) where alpha and beta-one say pipeline families
    must not be read as semantic (FND-011). This renumbers every code.
  - Case-folding of names is settled by construction: "names fold at parse" (§4.1). Alpha and
    beta-one list the mechanism as a freeze item.
- **Not found in the text:** a derivation of initiation, purpose, horizon, pace, the fourteen
  operations or the ten gap kinds from 1 unit of kind (owner direction 006); the P11 test is
  not among F1-F10. Genesis is described as "an authored forced first distinction, a policy
  act" (§16.1, SYN-C016), which is consistent with 006 but not a derivation.
- **Leaves open:** projected scope, spin-out rule, pace-coupling refusal, canonical strictness,
  hash and encoding freeze, which line carries v0.1d (§18).
- **Bears on:** every row; it is the divergent reading on L0-L5, L9, L10, L12, L13.

### `spec/versions/v0.1d-beta-two-companion.md` (367 lines)
- **Status:** read_in_full.
- **Settles:**
  - **A gap in its own sources, stated in the front matter:** "No beta-one text was staged
    with this draft's sources." The sources were alpha, alpha companion, v0.1c, grand
    synthesis, concepts, crosswalk, milestone, findings, AGENTS. So beta-two was written
    without reading beta-one; §17.3 gives two conditional readings. Beta-one in fact is the
    seam-closing line (alpha semantics, coordinate retained), so §17.3's first reading
    applies; the two drafts landed in the same merge (PR #90).
  - Choice register T1-T18 and ten falsifiers F1-F10 (F1 coordinate load-bearing; F2 initiation
    friction; F5 performance budgets; F9 any authority or fence regression is "disqualifying").
  - "The most reversible break is refusal renumbering"; the least reversible is the centre (T1),
    and the companion recommends deciding it "by F1/F2 probes on existing tiers".
  - It prices the move: "the wire census showed inheritance was the compression story (16 of
    71 facts inherited); beta-two spends those bytes on canonicality". It does **not**
    measure what a settlement (the four-byte W02) costs as a beta-two entry; "entry size
    grows" is stated, not quantified.
- **Leaves open:** whether the two-byte case is something to regain (F5's fallback: "inherited
  fields return"), and who decides the centre.
- **Bears on:** L3, L14, and the open question the owner raised: "computational integrity ...
  especially two-byte transmissions".

## f. Computation folders, kernel explorations, sessions

### `design/dataset/README.md`
- **Status:** read_in_full.
- **Settles:** three layers. Layer 1 correctness: the 33-entry Reader log plus 52 vectors
  (213 entries, 48 refused verdicts, 18 of 30 refusal codes covered by vectors). Layer 2
  scale: workshop 9,108 and handoffs 2,327, **v0.1b, synthetic**, never conformance. Layer 3
  gap scenarios: expected, **not measured**, never replayed. No real data. Replay verdicts
  are recorded, not re-run (owner decision 2026-12-12).
- **Leaves open:** layer 3 replay; tier generator for handoffs (FND-032); handoffs actors are
  all roots, so delegation is untested.
- **Bears on:** every measured claim: the datasets are v0.1b and v0.1c, not alpha or beta.

### `design/mathematical-atlas/README.md`
- **Status:** read_in_full (lines 1-60 earlier, 60-248 now).
- **Settles:** the numbers the three variants argue over. Continuation 768 edges, 128
  self-loops, 640 distance-1, 15,616 unreachable; monoid regular, 16 orbits of 8; 64 F/S/O
  census contexts, all accepted, 64/64 flipped twins refused 500; **symmetry hierarchy**:
  "no non-identity map here is a spec symmetry... Phase excluded; phase semantics need their
  own relation before extending to 512 fact-forms"; refusal inventory 30 codes; replay
  independence: tier B 20/20 swaps preserve verdicts and end state, tier A 35 of 51 pass and
  16 fail, strict actor-disconnected 0 pairs, 61 wire-unreachable; "evidence is narrow".
- **Matters for the gen-spec fusion:** the atlas says phase has no relation of its own yet, so
  "phase composition as a partial monoid or category over the 512" is a new structure, not a
  measured one.
- **Bears on:** L2, L4, L5, L10, L12.

### `design/kernel-explorations/README.md` + `questions.csv` + `options.csv` + `notes/2026-12-12-beyond-the-verb-table.md`
- **Status:** read_in_full.
- **Settles:** the baseline direction (owner, 2026-12-03): "laws are primary, the 128 is
  derived from the opening moves, the table is a cache of generated positions, and the
  encoding `c` is the naming of generated positions, not their definition. Any treatment
  proposed must say whether it preserves that direction." KEX-Q001 and KEX-Q002 are
  `parked`, 11 options (KEX-O001 to KEX-O011).
- **The gen-spec fusion ideas already have homes here:**
  - "Variant boards only with a homomorphism down to base 128" and "scale lives in the path"
    correspond to KEX-O003 (product or wreath construction: positions paired with sector or
    context state, "projected back to base positions", projection "must be total and
    mechanical").
  - "Phase composition as a partial monoid or category" corresponds to KEX-O005 (category or
    groupoid; "composition is partial", "arguably more honest for authority; unproven").
  - "Strata as boards" and process logs correspond to KEX-O009/O011 (two logs; process as
    derived views).
  - The legitimacy test for any extension: generators and relations stated, extension set
    generated mechanically, every extension traceable to a base position, "an extension that
    cannot be traced is a new stipulation and must be named as one."
- **Leaves open:** which treatment is small enough to probe first; whether 768 is "the
  invariant, or only the reference count" (note, open question 2).
- **Bears on:** L4, L5, and the gen-spec fusion direction.

### `design/sessions/` (README + `2026-12-12-atlas-pause.md`)
- **Status:** read_in_full. The latest note is the atlas pause.
- **Settles:** it names the Dec 11 branches and the five unidentified-provenance scans, and
  lists branches whose deletion was paused: `lab/launch-vectors-muse`,
  `research/stream-organization-unfolding`, `research/stream-logic-verification`,
  `lab/evidence-contracts`.
- **Branch state:** at the time of reading, `git branch -r` listed about 14 remote branches.
  After `git fetch --all --prune` later the same day, the remote is `main`, the three Dec 11
  branches and this branch, which matches the handover. A parallel session deleted the rest.

## g. Your own words (read after the specs, as directed)

### `labs/2026-12-03-stream-launch-paths-muse/notes/owner-direction-batch1-001` to `007`
- **Status:** read_in_full (seven notes; 001-005 and 007 this pass, 006 earlier).
- **Settles your usage, in your words:**
  - **Scaffolding.** 002: "the relations are the content; the numbers are scaffolding": test
    constants, arbitrary numbers that the log should derive instead of import. 006: "derive
    everything from that one unit, and do not leave it (do not import external
    scaffolding)." In the lab record it is therefore a **thing to avoid**.
  - **Unfoldment (P11, 003).** "Compress processes. Eliminate dependencies." The test for any
    design decision: "can this be derived from what came before, or does it need something
    from outside? If from outside, it is a dependency to eliminate or a front-load to
    compress." Corrected the same day: these are **yardsticks, not laws**; "compromise
    admitted... recorded openly, not a design that quietly drops the principle."
  - **Law-based genesis (004).** "We are preferring the genesis mode that is based on laws,
    this is meant to be the baseline against which we analyze and design our kernel."
    "Any proposed kernel behaviour must be derivable from the laws, or it is a stipulation
    that must be justified and recorded as such." The named stipulation boundary: the four
    operations exist, trust in the roots, measure, time.
  - **128 after the laws (007).** "We don't want the 128 to be built before laws etc are
    computed." Confirmed: "the monoid through steps gets us laws and the 128" (co-derived).
  - **The 128 follows the 64 (005).** O is a function of operands, so the doubling is
    derived: "the 128 = the 64 positions, each with the O bit computed from the operands."
  - **The Register is one map, the Books one map keyed by (boundary, kind)** (005); the
    kind registry is a book.
  - **Leaning B (004)** is stated as an owner leaning, with the corpus cost named. The
    shipped v0.1c stores all seven bits (d-045 option b), so B was not what shipped.
- **Leaves open (per the notes themselves):** which laws generate the 128 (007 open);
  whether the 006 reading matches your meaning ("the owner should confirm or correct it").
- **Bears on:** L0 (rewrite: the test is stipulations recorded as stipulations), and the
  two terms to confirm.

### `labs/2026-12-03-stream-launch-paths-muse/notes/derive-function-o-64pair-results-001.md`
- **Status:** results note read_in_full; the spec note, probe script and entry fixture not read.
  Found late, after I had stated the wrong figure; corrected here and in the handoff.
- **Settles:** the 64-pair earn-its-bit test ran on 2026-12-03: 64 of 64 (R, D, M, phase)
  cells pass over 128 constructed entries; 52 cells have a strong consequence (authorization,
  effect holder, inside-total delta), 12 a recorded-legs consequence.
- **Leaves open (its own words):** the grid covers 16 of 64 (F, S, M, R, D) coordinate pairs,
  because F and S were tied to R; 48 pairs need a grid varying F and S independently of R.
  Check 1 is a consistency check (expectations written from the same rule); the actor is root
  throughout; M=1 with phase=end is inert in 8 cells; a non-root actor's version is not run.
- **Bears on:** K0 (whether the 128 follows the 64) and the generator lab's first test.

### `design/stream/persistent-questions.md`
- **Status:** read_in_full.
- **Settles:** a default is not a decision; "What stays fixed?" is open ("a small fixed
  kernel is easy to audit and slow to change; a reader that learns its vocabulary changes
  easily and moves trust into activation and governance"); "Does one vocabulary cover real
  work?" is open and names the failure shape: "domain dialects multiplying until no shared
  view can compare them", which is the risk beta-two's profiles carry (its companion says
  there is "no kernel fix for vocabulary drift").
- **Bears on:** L1, L4.

## h. Outside comparisons

### Register: `sources.csv`, `observations.csv`, `suggested-work.csv`, and `design/outside-comparisons/README.md`
- **Status:** sources.csv read_in_full (23 rows); README partial (first 120 lines: standing,
  the two postures with seven guardrails, baseline); observations and suggested-work read by
  count only here (their content is carried by the concept register and crosswalk).
- **Settles:** 23 sources: read_in_full 9, `consulted_via_web_full_read_not_claimed` 13 (the
  origami cluster, EXT-SRC-006 to 018), `abstract_only` 1 (EXT-SRC-019). The owner called the
  origami document "superb and a model for continued assessments" and directed that
  observations and tests be logged even when they cannot be run.
- **Count check:** see the line printed with this pass (observations 254, suggested work 51).
- **Bears on:** the structure of the matrix: observations tagged by posture and layer,
  invariants preserved or broken, settling test.

### Full comparison documents
- **Origami** (`origami-folding-inspiration.md`): read_in_full (this session, earlier).
  M3 and M6 give the sense of "unfolding" that matches your owner-direction usage (design
  lives in the seed; tables are derived). Note the doc itself says "Origami unfolds to
  recover; STREAM unfolds to create." M7 and E4 (stack order; swap independent entries) are
  the replay-independence family the atlas already measured narrowly (E1 fold distance:
  answered, mostly unreachable).
- **Others** (Winskel, domain theory, Ball, adaptive networks, Petri, Macauley-Mortveit,
  Anaxagoras, Aaronson, Recursive Value, polycursion): not read in full. Their findings and
  concepts reach this digest only through the findings register, the concept register and the
  crosswalk. Marked `mapped_from_note`.

## i. Code read after the specs, to check the matrix's claims

### `kernel/v0.1c/kernel/kernel01c.py` (lines 274-364, 480-829), `tests/test_laws.py`, `wire/stream_wire.py` (move-record decode)
- **Status:** `test_laws.py` read_in_full; kernel pipeline (`_fact`, `_actor`, `_genesis`,
  `_cited`, `_entry`, `_apply`) read_in_full; amendment, bookkeeping, deference and the wire
  codec read by search only (move decode and header resolution). Not run.
- **Confirms:** F, S and O derive as the spec says (src presence, class of subject, owner of
  subject versus actor; 500 on mismatch, 701 reported without src, 501 absent subject). The
  moves are c^1, c^8 and c&~16; the continuation rule equals the monoid image (768, tested);
  CONTINUATION_BITS covers exactly D, O and M. The crash and gap findings are visible in code:
  settling a target without an amount indexes a missing key (FND-021); the context branch
  records an item with no write-right guard (FND-059); `reach` is not stored (FND-056);
  grants and reserves carry no partition (FND-051, FND-078).
- **Adds three facts:** (1) a move record is a wire-layer encoding; the kernel never sees the
  move byte. (2) Some illegality is already structural at decode (124, 122, 125) and the rest
  is kernel refusal. (3) F has five decision sites (701, partition, three link checks, one
  authority bypass), and the repo's own test shows F cannot be a continuation bit.
- **Not checked:** anything in the amendment, deference and bookkeeping paths; behaviour at
  runtime; the Rust port. No claim in the matrix was contradicted.
- **Bears on:** K2, K4, K9, K11; H2, H3, H7.
