# Freeze / adoption record — gen-spec-2 reference pack v2026-12-18, amended 2026-12-18 (secondary-reachable);
kernel holes fix 2026-12-18 (HOLE-01..06); boundary pin + no syntactic join amendment 2026-12-18 (PIN-01, card 1A);
born-empty grant amendment 2026-12-18 (EMPTY-01, sub-card 1B);
canonical reorder amendment 2026-12-18 (CANON-01, card 2);
Cards 1-12 amendment 2026-12-19 (DIGEST-01 tagged digest, d-119..d-130);
case-folding amendment 2026-12-19 (CASE-01, d-131)

Status: **ADOPTED by Morgen, 2026-12-18, as amended 2026-12-18
(secondary-reachable; boundary pin + no syntactic join; born-empty grant; canonical reorder).** Morgen adopted the frozen
version for Assembly/Codex design and as the gen-spec-2 constitution;
the dated amendment amends that same gen-spec-2 in place (spec §2.8),
it is not a separate version. Landed: PR #144 merged main bd009cd (adoption);
PR #145 merged main c0ea5e2 (secondary-reachable amendment);
PR #146 merged main ddc0655 (support-docs consistency).

Adopted spec as amended: `spec/gen-spec-2.md`, **1929 lines**,
SHA-256 `799f9d67cd0334a8e624b538f09ae83a9b3f37f332d86bb430abda48943a76bd` (pack copy, canonical; 1785 lines /
6ff3b0f8… before case-folding amendment; 1730 lines / 30bb829c…
before Cards 1-12 amendment). The `spec/versions/gen-spec-2.md`
copy carries the same §2.4 case-folding amendment at
1891 lines, SHA-256 `1bedab51884260a6f64abec6cbb7a9ff5ba8d786e8c5da9430931f13136b14a2`, and still lags the
pack copy by §8.5a (kind declaration) and §10.1b (act
immutability) plus the clause-1 derived-records wording — lag
recorded here, not silently repaired in the case-folding batch;
the consistency checker pins this versions-copy SHA.
Pre-amendment adopted spec: `spec/gen-spec-2-frozen-candidate.md`,
1,340 lines, SHA-256
`e413ed955484d6c42d0ba86cb311c7b64eb73af6397e7d1fc0424b22049850e4`;
the amendment is a declared break against it (declared-breaks
SEC-01, spec §15). Appendix B canonical table hash as amended:
`9c68d02c1add031c877b5beb35655cb4e0632921589d7e9b9ccdfb002c006e99`
(reachability `cont-only` -> `secondary` on the 32 M=1,D=1 rows
only; census CSV updated in step).
The pre-adoption frozen candidate Morgen tapped on was 1,339 lines,
SHA-256 `000284f43ff6233ee5e8d1b9e26d2e689424374a099ecabb70d7bd56e8a6ff97`;
the adopted file differs by the adoption status/header record and
Appendix A/§17 status wording only. Appendix B Verb Table/signature
census and the refusal-code table are inside the adopted spec.
Hashes for every pack file are in `MANIFEST.sha256`.

Evidence at adoption:
- Decisions Q1–Q57, F1–F6, and G1–G3 applied in the adopted text.
- Phase 1: purpose vector 173/173 modelled, 52/52 full, under
  adapter stipulations S1–S7; KG04 declared break.
- Phase 2 exit met: matrix 9,720/9,720 verdict+code, omission
  278/278, probes 27/27, interleavings 32,768 exhaustive plus
  2,000 seeded clean, mutants 12/12.
- Phase 3 exit met on the independent primary metric: second
  implementation from spec text, 55,000 entries, agree 100.00%,
  divergent 0. Census references resolve; Q1–Q57 traced.
- Reference kernel: **205 tests OK** (176 at adoption, +4 secondary32,
  +9 holes-fix attack/legal, +1 secondary-vector runner executing all
  96 secondary vectors, +4 boundary-pin attack/legal, +5 born-empty
  attack/legal, +6 canonical-reorder).
- Holes fix 2026-12-18 (HOLE-01..06, FND-162..167, declared-breaks
  HOLE-01..06; `audit/README-HOLES-FIX.md`): data.action authority
  spoof, profile narrower_than 6/6 widenings, secondary
  liveness/closure/m-bound, coordinate O unchecked, F4 destination
  scope, record-only clause-7 exit — all fixed kernel-to-spec.
  Phase 2 rerun generators extended: matrix 9,720/9,720, omission
  278/278, probes 27/27, interleavings 32,768 + 2,000 seeded clean,
  secondary matrix 768/768, mutants 16/16. Phase 3 rerun emitting
  cited secondary pairs: independent 55,000/55,000 agree (1,992
  secondary emitted), clause-mapped 85.1%; sequential
  63,579/63,716 (99.78%, 137 authority-cascade divergences, 2,316
  secondary emitted; denominator grew with antecedents).

- Boundary pin + no syntactic join amendment 2026-12-18 (PIN-01,
  FND-168, STMT-451/452; owner card 1A): grant comparison pinned
  to board, syntactic join forbidden, meet refuses where absent;
  spec §5.2 dated amendment, kernel/second aligned, 4 attack/legal
  tests (chained widening + cross-term refuse 702, boundary-different
  mint legal, transitivity property). Phase 2 rerun 9,720/9,720,
  secondary 768/768, mutants 16/16. Phase 3 rerun independent
  55,000/55,000; sequential 63,589/63,716 (127 cascade, was 137).
  Staged local with holes-fix bundle, not yet pushed/merged.
- Born-empty grant amendment 2026-12-18 (EMPTY-01, FND-169,
  STMT-453/454, d-117; owner sub-card 1B): explicit empty actions
  and/or uses=0 mint the recorded bottom of the permission order,
  narrower than every grant, authorising nothing (every act under
  it refuses 702; omission/null still 704, negative uses 710);
  spec §5.2 dated amendment superseding F6 uses>=1 creation rule,
  kernel/second aligned, 5 attack/legal tests incl. empty-as-
  wildcard. Phase 2 rerun 9,720/9,720, omission 278/278, probes
  27/27, interleavings clean, secondary 768/768, mutants 17/17
  (M17 born-empty wildcard killed). Phase 3 rerun independent
  55,000/55,000 (1,992 secondary emitted), clause-mapped
  43,911/51,639 (85.0%, waiver stands); sequential
  63,587/63,716 (99.80%, 129 cascade). Staged local, not pushed.

- Canonical reorder amendment 2026-12-18 (CANON-01, FND-170,
  STMT-455/456/457, d-118; owner card 2, contrary to the
  Reader-view recommendation): history digest over canonical
  order of independent acts (footprint/conflict/dependency DAG/
  lexicographically smallest topological order, spec §10.1a);
  arrival order of independent acts not digest-attested; dependent
  order preserved; seal binds canonical prefix, seal is a barrier;
  snapshot carries canonical prefix except across a seal. Kernel/
  second aligned, 6 tests (24 independent permutations
  digest-equal, dependent same-book order preserved, mints/finite
  uses conflict, seal prefix, snapshot, second agrees); suite
  **205 tests OK**. Phase 2 rerun 9,720/9,720, omission 278/278,
  probes 27/27, interleavings clean, secondary 768/768, mutants
  18/18 (M18 arrival-order digest killed). Phase 3 rerun
  independent 55,000/55,000 (1,992 secondary), clause-mapped
  43,911/51,639 (85.0%, waiver stands); sequential
  63,587/63,716 (99.80%, 129 cascade — unchanged: verdict fuzz,
  canonical digest does not retire the cascade waiver). Costs
  named: Q48 O(1) append superseded (reference recompute O(n^2)
  footprint pairs, cached), footprint table is normative
  construction version, snapshot/pruning heavier. Staged, not pushed.

Named residual waivers / open items at adoption (Q20/Q29: named item,
reason, revisit; a waiver is not an evidence pass and waives no
other gate):
1. **Vector F4 declared break** — old ported vectors replay purpose
   126/173 (regenerated 2026-12-19 under CASE-01; see
   conformance/vector-replay-README.md addendum); 46 of 47 misses
   are F4 admitted-boundary refusals (702), incl. N01 pos3 whose
   expectation flipped to accepted under CASE-01
   because the vectors carry no ADMIT facts. Revisit: add ADMIT-bearing
   vectors or rewrite the corpus under a new hash; do not tune an
   adapter to invent admission facts.
2. **Sequential cascade** — canonical-reorder sequential run agrees 99.80%
   with 129 authority-cascade divergences (denominator 63,716 with
   secondary antecedents; earlier 272/61,500); not the Phase 3 exit
   metric. Revisit when sequential/stateful conformance is claimed.
3. **Clause identity** — both-refused clause-mapped agreement is
   85.0% on the canonical-reorder rerun (85.2% at adoption); verdict equivalence is exact on the independent run, clause
   identity is not. Revisit before claiming verdict+clause equivalence
   across implementations generally.
4. **Centre pilot** — horizon+reason kernel standing is Q3/Q51 law;
   empirical discrimination remains synthetic/lab evidence. Revisit
   at a real pilot board / discriminating probe corpus.
5. **Parity / benchmark** — no matched-corpus parity rerun against
   the final kernel; no speed or byte-size claim stands. Canonical
   digest recompute is O(n^2) footprint pairs in the reference
   kernel (cached); no incremental-digest claim stands (CANON-01). Revisit
   before any performance or two-byte-encoding claim.
6. **Category conventions** — debit-positive convention is assumed,
   compound entries over two legs have no pair class, and category
   mode is not recorded in the log. Revisit with factory-math /
   financial-profile pilot; a convention flip is a declared break.
7. **Reader / benchmark gates** — no production Reader implementation
   and no gen-spec-2 benchmark gate pass; Reader remains derived,
   disposable, and labelled, never truth. Revisit before production
   Reader or performance claims.
8. **32 M=1,D=1 positions — SUPERSEDED by amendment 2026-12-18.**
   Was: tentative, not directly reachable, no continuation path
   defined, all 32 refuse 600. Now (spec §2.8): secondary-reachable,
   never initiable — direct initiation still refuses 600; generic
   act/begin/end citing a live pending antecedent at c−1 may close
   the pending situation, single-use, verb/OPEN grant + standing,
   record-only outside enacted F=0. Declared break SEC-01.
   Implementation evidence now supplied (holes-fix rerun):
   96 secondary vectors executed by runner, secondary matrix
   768/768, Phase 3 generators emit cited secondary pairs and
   agree 55,000/55,000 independent. Residual: S has no derivation
   rule in adopted text (identity/pairing only, HOLE-04/FND-165);
   coordinate O checked where the principal resolves.

Assembly use: design against `spec/` + `conformance/`; bridge every
Assembly operation to coordinate+phase+roles+grant or refuse by name;
name traps QUESTION/COMPLETE/CANCEL/UNASSIGN/BUDGET are M=1,D=1
secondary positions: never initiate them, and use them only in
generic secondary form citing a live c−1 antecedent (spec §2.8) —
no purpose-kind bridge to a secondary position exists yet. New
Assembly conformance vectors should carry ADMIT facts and state
verdict+clause; secondary vectors additionally state the
antecedent digest, pair identity, and expected 600/601/602/603/
611/702 clause where refusing.

- Cards 1-12 amendment 2026-12-19 (d-119..d-130, FND-171..173,
  STMT-458..462; owner taps 2026-12-18 22:14 + 2026-12-19
  00:07-00:18 EST): Card 1 spec-wins tagged digest DIGEST-01
  (spec 8.4/15; kernel+second adjusted, bare refuses 710, vectors
  test_cards1_12); salvaged Codex clause-7 5 probes reconstructed
  FND-171; Cards 2-12 bind schema/bridge/service layer (standing
  test/qualified vocab, data buckets, kind/facet/frame,
  sector_profile/operator_stance, hybrid registry, facet v1,
  JSON frame, partial outcomes, snapshot redact, sensitivity
  policy, shared board) — no new kernel clause. Suite **214 tests
  OK** in lab layout and pack conformance layout (denominator
  repaired FND-173; earlier 180 claim retired). Phase 2 rerun
  matrix 9,720/9,720, omission 278/278, probes 27/27,
  interleavings clean, secondary 768/768, mutants 18/18. Phase 3
  independent 55,000/55,000 (1,992 secondary), clause-mapped
  43,911/51,639 (85.0%, waiver stands); sequential
  63,587/63,716 (99.80%, 129 cascade, waiver stands).
  Consistency checker audit/check_consistency.py — run at every
  landing. Staged local, NOT pushed; landing vs main ddc0655
  only while Morgen watching.

- Act immutability amendment 2026-12-19 (owner decisions canonical
  digest wins + adopt immutability; spec §10.1b, clause 1;
  declared break IMMUT-01): acts immutable, derivation in derived
  records keyed by canonical digest, pending/citations keyed
  canonical, footprint readers threaded with derived recomputed by
  replay. Kernel PR #167 merged main c308638; conformance 214/214.
  History digests change where mutation entered identity; canonical
  act identity unchanged. Wrong-mode category replay diverges in
  derived records, not refusal.

- Kind declaration amendment 2026-12-19 (spec §8.5a, declared
  break KIND-01): declaration only via opening unit table or
  define_kind c18 under grant, board-scoped; undeclared kind
  reference refuses 712 every phase/stratum incl. reported/sample;
  redefinition refuses. Adapter enforcement PR #160 main 9b48f18;
  kernel-native enforcement landed 2026-12-19 (check before
  clause-7 record-only exit; zero-declaration softness closed
  same day, fixtures declare kinds in genesis units).

- Kind owner-decisions amendment 2026-12-19 (spec §8.5a,
  declared break KIND-02): grant scope.kind/amount_kind must
  name a declared kind or refuse 712 (opening grants included);
  kernel built-ins grant/admit/category-pair/close/clock
  auto-declared in genesis/initiate opening units; service
  kinds opt-in by board template (plain/work/factory), never
  default-populated. Stream not deployed: no deployed-log
  migration owed; pre-amendment logs with prospective scope
  kinds or redefined built-ins replay-refuse under new kernel.

- Case-folding amendment 2026-12-19 (spec §2.4, §1.6 clause 2,
  §10.1, §10.1b, §10.4, §15, Appendix A; declared break
  CASE-01; decision d-131; FND-175; STMT-006): names fold
  `A`–`Z` as part of canonicalisation, before encoding/digest,
  under a closed lowercase ASCII two-tier grammar — core
  `[a-z][a-z0-9]*([-_][a-z0-9]+)*` 1–32 chars (boards,
  boundaries/book keys, kinds, principals, grant actions and
  scope fields, amount kind, interval/offer ids, genealogy
  refs, facet names/values, profile/sector names, identity
  role values, purpose-kind names, closed vocabulary words);
  composition only `outside:<name>` (prefix folds), path ids,
  request keys ≤64; derived `<boundary>:reserve` kernel-owned
  and never submittable. Exact, never folded: unit values by
  field position (kind name `unit` folds, unit value does
  not), header alphabet, digests/citations, generated ids,
  typed explicit-open (`open` reserved in name positions).
  Purpose/note/question text and display annotation untouched.
  Case twins are the same act (611 unflagged, flagged retry
  no-op); outside-grammar names refuse 711 at clause 1
  (canonical form). Wholly canonical logs replay unchanged;
  mixed-case logs change digests/citations/history/seals and
  merge case-twin books/boundaries/kinds/principals, converting
  only by explicit declared-break migration. Owner basis: rule
  2026-12-03, Q16, mechanism cards 2026-12-19 (d-131).
  **Erratum:** pre-amendment §2.4 in both live copies and in
  the frozen candidate `spec/gen-spec-2-frozen-candidate.md`
  cited d-039 as the case decision; d-039 is the 2026-12-08
  v0.1c scope decision and is unchanged. The frozen candidate
  text is not edited; this entry is its erratum record. Live
  copies and the Q16 answer line now cite d-131; nothing
  renumbers. Register state at this entry: CASE-01 row added
  to declared-breaks; KIND-01 and IMMUT-01 rows are still
  absent from that register (verified 2026-12-19) and are owed,
  not invented here. Reference docs
  `reference/adversarial-hunt.md` and
  `reference/systematic-audit-program.md` (AUD-03) still call
  case-folding/d-039 renumbering open — correction owed
  outside this batch's paths. N01 ported vector still asserts
  the pre-break case-sensitive refusal — rework owed in the
  vector lane (waiver 1 denominator). Spec/paper lane staged
  local 2026-12-19, not pushed; kernel/adapter/app/Rust/vector
  implementation in sibling lanes; MANIFEST.sha256 re-pin by
  integrator after all lanes.
