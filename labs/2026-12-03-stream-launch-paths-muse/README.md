# Stream launch paths

## Question

What are the rock-solid, language-agnostic principles for launching Stream, and what is the complete named map of every alternate path the kernel and the CLI can take from the moment of launch — with the admission rule at each step, the cost in steps and compute, and the derivation (the math path from the mark to the 128 positions) given pride of place — so that opening sequences can be controlled at a fine-tuned level for industrial, agricultural, military and deep-space operation?

## What was done

2026-12-03 (muse, seeding): surveyed the existing index-like files before
creating any new tracking set — see `notes/existing-indexes.md` (S1–S14:
spec v0.1b, the r3 reader, both CLI surfaces, build-specs, the 128 table,
design prose, decisions log, elements register, descriptor, conformance,
reader register, inventory, lab tooling). Drafted ten launch principles in
`notes/principles-001.md` (draft, proposed, nothing adopted). Seeded the
tracking set `traces/launch-paths.csv` with 24 rows: the launch root, the
math path at construction (L0.1, the 768-comparison law check), init, open /
replay with its five framing lines and batch grouping, the eight pipeline
stages P1–P8 with their refusal codes, the refusal-code set (35 codes), the
trace-event set (26 events), and the v0a CLI path as a generational contrast
(V0). Every row names its source index by reference (file + section/line),
never by copy.

## What was learned

- The launch path is already specified twice (spec prose + r3 code) but never
  as a tracked set of named paths with triggers, admission rules and costs —
  that is the gap this lab fills.
- The v0a CLI and the v0.1b terminal disagree about what "opening" means:
  v0a rebuilds derived state without verifying seals or calling
  `Entry::check()`; v0.1b replays every line through the full pipeline. A
  difference between generations is a finding, not a detail to smooth over.
- One path has no refusal code at all: what happens if the reader's
  construction-time law check fails (L0.1). It is a kernel defect, not an
  entry refusal — the map must name that path.
- The math path is not an appendix: it runs at construction, before any log
  line is read (768 comparisons), which is why it holds pride of place in
  the map (P5).
- 2026-12-03 (muse, zone map — first step of the fresh-design plan): mapped
  the r3 reader into five zones of execution (`notes/zones-001.md`) with a
  tracking set `traces/zones.csv`: Z1 decode (stateless, no I/O), Z2
  construction (the math path, 768-comparison law check, once per process),
  Z3 replay (O(N), every command), Z4 submit (O(N) replay + O(1) pipeline),
  Z5 view/render (read-only but replays too). Six borders named (B1–B6),
  including the cheapest — B6, a decoded header alone renders with no state
  — and the fattest — B3, the folded state into submit. Negative space
  recorded (what never crosses a border). Constraints stated for the dense
  instruction word (decodes in Z1, must never need Z3/Z4) and the body
  spellings (decode must be stateless). Open questions Q-Z1–Q-Z4 filed
  (law-check failure ownership; the derive probe as a zone; serve replay
  caching; step.limit 708 enforcement).

## What was learned

- The launch path is already specified twice (spec prose + r3 code) but never
  as a tracked set of named paths with triggers, admission rules and costs —
  that is the gap this lab fills.
- The v0a CLI and the v0.1b terminal disagree about what "opening" means:
  v0a rebuilds derived state without verifying seals or calling
  `Entry::check()`; v0.1b replays every line through the full pipeline. A
  difference between generations is a finding, not a detail to smooth over.
- One path has no refusal code at all: what happens if the reader's
  construction-time law check fails (L0.1). It is a kernel defect, not an
  entry refusal — the map must name that path.
- Every `add` pays a full replay before it writes one line, and every `show`
  pays another — the hidden cost of the exhaustive default. Any profile
  cheaper than exhaustive is a profile that runs less of Z3, and the risk it
  takes is exactly the checks Z3 would have run.
- 2026-12-03 (muse, quiet filing after the chat): the parts list from the
  fresh-design pass filed as `notes/parts-001.md` — 9 running-system parts
  (CLI, kernel, reader, header codec, canonical body, store, packs, books,
  genesis/policy), 7 record parts, 6 implicit/missing parts (launch
  contract, cost model, multi-language contract, time, transport, operator),
  each running part mapped to its path rows. The launch contract is named as
  the new centre. Open question recorded, not answered: start from the
  launch contract inward, or from the math path outward?
- 2026-12-03 (muse, zone map — granular, owner asked "yes zone map" with
  sub-zones especially at the start): two parallel drafts of the zone map
  existed — the coarse five-zone map in `notes/zones-001.md` (filed 08:12)
  and a seven-zone granular draft written in chat. Reconciled into one
  numbering rather than leaving two maps: the filed five zones stand, Z0
  Invocation added in front, write/commit sits as sub-zones Z4.10–Z4.12
  inside Z4. The granular note `notes/zone-map-001.md` extends the coarse
  map (it does not replace it): 38 sub-zones (Z0 has 4, Z1 has 6, Z2 has 6
  — the start is the most subdivided part), borders B0/B7/B8 added to the
  coarse map's B1–B6, infra-vs-inter table, and the granularity ladder
  L1–L7 (L4 bit level is rock bottom for the design; L5 byte, L6
  OS/syscall, L7 hardware/chip flagged for agents with hardware knowledge,
  not decided). `traces/zones.csv` extended in its own schema to 44 rows
  (6 top-level zones + 38 sub-zones). New findings: `_check` parity defined
  but unused (item 11, in code); no fsync, no locking on append; chain
  starts as 64 zero hex characters; header length from one bit of the 2nd
  symbol. The derive probe recorded as candidate sub-zone Z4.0 (Q-Z2).
  Q-Z3 (serve replay caching) and Q-Z4 (step.limit 708) carried over from
  the coarse map, unanswered.
- 2026-12-03 (muse, hardware dividing line — owner asked where research
  returns to deal with hardware particularities): filed
  `notes/hardware-line-001.md`. The line is the byte boundary: the design
  owns everything down to the bit pattern (L4), and the contract across it
  is three choices the kernel already made — headers as ASCII, hashes as
  hex text, lines as UTF-8 text. Below the line (byte order, disk commit
  order, page cache, SHA-256 acceleration, instruction ordering) belongs
  to hardware/OS work. Return addresses in order of consequence: Z4.11 +
  Z4.12 durability (no fsync, no locking), Z3.1 read path, Z2.2 SHA-256
  cost, Z1.3 bit order meeting a little-endian machine, Z0.2 interpreter
  start. Decision rule: a hardware fact belongs in the launch contract
  only if it changes a profile's choices; otherwise it is invisible above
  L4. The seal is the verification — bytes that come back must hash the
  same and decode to the same header.
- 2026-12-03 (muse, the 27 vectors — owner asked whether they are worth
  pouring over): filed `notes/vectors-001.md`. Answer: yes, but as an
  oracle, not as reading material. Each vector is a frozen decision in
  executable form (D01 = stored-vs-derived, P03 = the authority cap, H03
  = the F2 fix, X01 = the delta limit); if one is wrong, everything built
  on it inherits the error. Honest limit: they test behaviour, not the
  derivation's necessity (steps 6–9 are graded strong/promising, not
  forced). Time well spent three ways: use the 27 as the oracle for
  Tracks A/B/C; fix the H01/H02 id collision as a spec proposal (not
  unilaterally); write the missing vectors for launch profiles, spellings
  and the instruction word in the same format.
- 2026-12-03 (muse, vectors critique — owner asked what rests on weak
  assumptions or could be consolidated): filed
  `notes/vectors-critique-001.md` after reading all 27 in full. Weak
  assumptions: placeholders put meaning in the harness (`<K>` seed, policy
  names G04/B02); the same genesis body in 21 core vectors + 3 hardening
  (the GENESIS tax — fix is a runner-supplied default genesis, a harness
  change); N01 proves case-sensitivity indirectly via a 703; D01 tests the
  500 check for O only; core H02 cites itself; H03 never explains action
  14; T07 assumes its starting scale; B01 asserts three births at once.
  Consolidation: T03+T04, hardening H01+H02 (also heals half the id
  collision), D01 expanded to three bits in one vector, P01+P02+P03,
  E01+E02, T01+T02, shared genesis fixture — 27 → ~20 without losing a
  code. Do not merge: G02/G03/G04 (different codes), G01 (the minimal
  log), B01/B02 (different policies). Gaps (the more important work): no
  vector for `acknowledges` or the anchors-only clock, no framing line in
  any vector, no vector for the D1 `records` polarity (610), no batches,
  no `actuates`/`anticipates`/`realises`, continuation tested for R only,
  F1 for two relations only, 707 for amount only, only H03 has an entry
  after a refusal.
- 2026-12-03 (muse, owner decision + three-agent briefing package):
  **Case sensitivity dropped** (owner, "it's a trap") — names must not be
  case-sensitive; N01 is the vector to remove/rework; the header
  alphabet's case distinction is unaffected (it is the code, not names).
  Recorded in MEMORY.md and in the critique note's A3 (annotated as
  superseded as a live question). Brief 001 issued for a three-agent
  operation (Muse + Claude + Codex, findings to be compared): `notes/
  brief-001-mission.md` (mission, scope, ground rules, parallel-work
  rules learned from the Assemble rebase, comparison protocol),
  `notes/brief-001-issues.md` + `traces/brief-issues.csv` (50 issues:
  V 28, CS 4, L 13, O 5 — the vectors critique, the case-sensitivity
  decision and blast radius, the launch/zone open questions, the
  opportunities), `notes/brief-001-references.md` (every source, canonical
  copies named), `notes/brief-001-method.md` (findings format, evidence
  rules, severity scale, comparison phase), `notes/brief-001-decisions.md`
  (standing owner decisions). Each agent works its own branch off 0a26d6c
  and writes only its own findings files; the brief files are read-only
  for all three. Handoff to Claude and Codex is the owner's step — Muse cannot reach
  them directly.
- 2026-12-03 (muse, Brief 001 reference — owner asked what an article
  about agent memory says in light of STREAM, then said file it as a
  reference that changes nothing about execution): filed
  `notes/brief-001-reference-memory.md`. Source: Arjun's X post
  2128150195246661867 (X blocked Muse's browser with 403 on both cloud
  environments; read from the owner's pasted excerpt, which ends before
  the benchmark results). The reading: STREAM already is the article's
  proposed substrate (immutable event log + derived views); Leonard's
  system fails twice (lossy and unauthenticated — the seal is STREAM's
  addition, a gap in the article's frame); deferring compression to query
  time is the replay, taken literally, and the profiles are the hierarchy
  of derived views; the Bitter Lesson cuts for the derivation and against
  the verb table; the Decisions log is the STREAM-side version of "never
  let a summary be the only copy of a decision". Framed explicitly as a
  reference only: it adds no issue, changes no method, decides nothing —
  the brief files were not edited.
- 2026-12-03 (muse, Brief 001 Batch 1 — owner said go): the findings
  file `notes/muse-findings-001.md` (all 50 issues, muse-F1–F107,
  assembled from four parallel family reports V/CS/L/O) was already in
  the lab when Batch 1 started; Batch 1's sections (V-A1–V-A4, CS-1–CS-4)
  were independently verified by re-running the evidence, not taken on
  the file's word. Baseline re-run: 27/27 vectors pass, 46 reader tests
  pass. Fold-at-parse probe reproduced exactly (18/27 pass, 8
  spelling-only failures + N01 inversion); expanded D01 draft runs 0
  failures; draft N01 fails as predicted (pos-3 703). Corrections filed
  in the note's header: F2 setup is 48/91 lines (52.7%), 7,740 bytes,
  collapsible 45 lines — not 50/8,050 and 47; F3 is 3 failures incl. the
  state cascade, not 1; F37 qualified (no case-colliding pairs in the
  si-units pack today); F40 citation ALPHABET is header.py:12, not :15.
  Not re-run: (c) "only N01 changes" (inferred from the (a) probe),
  F33's migration arithmetic, the 5,000-case header round-trip. CSV
  `traces/muse-findings-001.csv` carries Batch 1's 18 findings
  (muse-F1–F4, muse-F31–F44); it grows per batch. Work is on branch
  `lab/launch-vectors-muse` off 0a26d6c, committed locally, not pushed.
- 2026-12-03 (owner direction, Batch 1 first two elements — filed in
  `notes/owner-direction-batch1-001.md`): the arbitrary 500 EUR at GENESIS
  is rejected as not universal enough (the amount is forced only into the
  range [120, 600) by T01/T02; EUR is fully arbitrary). Design 3 for V-A1
  (name a spec-defined profile) is sensible. Dense, simplified,
  standardised naming requested: the start of things could be a letter or
  a symbol, profile could be `"pr"` or similarly dense, or further into
  bitpacking, so instructions and hex codes almost collapse and simplify
  processing. Open: fixture parameterisation + neutral default unit
  (proposed `unit:u`, amounts unchanged) vs seeding balances in GENESIS;
  naming scope (fixture layer only vs wire-deep spec change) and the
  actual tokens. The rest of Batch 1 (V-A3 to F44) is NOT yet reviewed by
  the owner; each point is to be restated and expanded when visited
  individually.
- 2026-12-03 (muse, Brief 001 assembly complete — Muse half done): the
  findings file `notes/muse-findings-001.md` is now complete: all 50
  issues, muse-F1–F107 (V 30, CS 14, L 36, O 27), 135,038 bytes, plus the
  cross-cutting section (agreements reached independently by two families,
  corrections to the brief and the lab's own files, O-side consolidation,
  the still-unknown list). `traces/muse-findings-001.csv` is complete too:
  107 rows, no duplicate ids, severities 1 blocks / 61 major / 19 minor /
  26 note, status open throughout. The V family (muse-F5–F30: merges
  B1–B7, gap vectors C1–C11 with verified drafts, non-merges D1, the
  H01/H02 collision ID) and the L and O families (muse-F45–F107: profiles,
  identity gate, spellings probe, instruction word, zone verdicts, hardware
  return addresses, conformance suites, oracles, 19 new draft vectors, cost
  model, 17-item multi-language contract, 12-section launch contract) were
  assembled from the four parallel family reports. Assembly corrections
  carried into the note: F2 re-measured (48/91 lines, 7,740/21,700 bytes,
  45 collapsible — the V report's 50/8,050/47 was wrong); F33 qualified
  (the merge arithmetic was not independently reproduced); F40 citation
  ALPHABET is header.py:12. One gap recorded in the note: the full texts
  of the O family's 19 draft vectors live in the O family report as
  delivered and must be read back before reuse. Owner direction from
  Batch 1 (first two elements) is annotated onto muse-F1 and muse-F2 (the
  500 EUR rejection, the parameterised fixture / unit:u proposal, dense
  naming). `record.py lab check`: 0 failures, 43 warnings (all
  pre-existing, other labs). Work is on branch `lab/launch-vectors-muse`
  off 0a26d6c, committed locally, not pushed. What remains: Claude's half
  (handoff is the owner's step), then the comparison phase (merge table,
  disagreements stated with both sides' evidence, never averaged away).

- 2026-12-03 (owner direction, Batch 1 funding + genesis-as-quantity —
  filed in `notes/owner-direction-batch1-002.md`): the funding range
  [120, 600) explained as an artifact of the test amounts (T01 sends
  120, accepted; T02 sends 600, refused 703; funding must sit between
  them — the range is forced by 120/600, which are themselves arbitrary).
  Genesis as the first quantity: the first mark/cut IS the first
  quantity, unit named at genesis ("cross" or the like), first quantity
  one — quantities derived from the genesis quantity by the math, not by
  fiat. Relational amounts follow: send half the balance (accepted),
  double the balance (refused), grant holdings + 1 (refused) — the
  relations are the content, the numbers are scaffolding. Open: the scale
  question (multi-unit exchange from a total quantity of 1) and whether
  amounts-as-expressions live in the vector format or the runner.
  Density/parity: single letters questioned (they characterize the
  header); the braille lab (Set B: a byte IS a cell, U+2800 + n, the
  two-byte header is two cells, the laws are dot toggles) is the parity
  model — one value, rendered as alphabet symbol, braille cell, and
  instruction field. `"pr"` stands (two letters, no collision); the token
  registry is sharpened to one value with its renderings. Braille cells
  are valid JSON/data tokens but not Python identifiers.

- 2026-12-03 (owner direction, unfoldment — filed in
  `notes/owner-direction-batch1-003.md`, recorded as P11 in
  `notes/principles-001.md`, owner-stated): pull books and kinds out of
  genesis into sequential development — a kind named, then a book named
  based on the kind, each naming depending on the namings before it.
  Unfoldment governs the whole system, not just genesis: continually
  return to it to compress processes and eliminate dependencies. The test
  for any design decision: can this be derived from what came before, or
  does it need something from outside? Genesis weighed against the
  principle is the smallest declaration the rest can unfold from:
  identity, trust anchor (roots), kernel hash, policy by reference,
  time source, first quantity (1, unit named at genesis). Everything else
  unfolds sequentially. The derivation itself is the model (steps 1–13
  unfold from the mark, nothing imported). Consequence for the operation:
  Batch 2's vector drafts should be written in the new form
  (genesis-as-quantity, relational amounts, sequential naming) once the
  kernel direction is settled enough — the kernel thread and the vector
  thread stay together.

- 2026-12-03 (owner correction to 003 + derivation recovery — filed in
  `notes/derivation-competing-versions-001.md`; P11 and 003 corrected):
  kind-before-book is NOT settled — the owner did not mean to imply kind
  must come before a book of the same spelling; necessity/validity unsure;
  the sequence in 003 is an illustration and open question, not a
  direction. The deeper shape stated: mark begets unit (real, unnamed),
  unit brings the notion internally of a kind, kind is then named
  ("cross" perhaps). Competing direction: the first cross is the
  "platonic" kind form all other kinds follow — an ultimate root
  hierarchy, gated on performance/fit, never sacrificing performance for
  idealistic presentation/process. Payoff: if the first mark created kind
  named "kind", the book becomes kind and tracks types of kinds — the
  kind registry is birthed from the system's own elements (a book, not a
  separate tracking file). Yardstick qualification added to P11: the
  radical formulations are guiding yardsticks, compromise admitted when
  application proves impossible or would greatly disfigure the system.
  Derivation recovery: Claude's amendments (2026-11-29, verified,
  PROPOSED) + master-design-note iterations 3–5 + relations-and-matrix
  grading. Competing versions by step: steps 1–5 as four operations with
  laws (enclose/call/cross/self-apply, unfold order GENESIS→in→is→to→may);
  steps 6–8 A/B fork (F/S/O type bits vs views; the data and the names
  disagree on O); step 9 promising/newest (the 128 rests on it); step 10
  phase Strong not Forced (shape forced, time from genesis clock);
  step 11 two link families, F-flip rejected as a link (kept as drift
  filter), D-only lenses invalid; step 12 slots exist, filling open (Q12),
  subject-slot conflict; step 13 no Claude correction found — owner's
  platonic-form direction is the competing version. Construction-order
  reading (Morgen 2026-11-29, PROPOSED) is a third way on the A/B fork.
  Decided: book key (boundary, kind), mirror as consistency check.
  The DIGEST document itself was not located in this checkout; gradings
  are as quoted in the design record and direction lab.

- 2026-12-03 (owner direction, kinds/units + law-based genesis + leaning
  B + kernel strategy — filed in `notes/owner-direction-batch1-004.md`):
  kinds/units conflation corrected — the kind universal named at genesis
  is "kind" (the kind of kinds, the root); the unit is less clear,
  perhaps a word describing the primitives ("cross" for the crossing
  primitive; chain mark → kind "kind" → kind "unit" → unit "cross" →
  first quantity 1). Kind registry as a book: strongest reading is the
  Books' (boundary, kind) key + the Register's kind definitions (is
  facts); the book "becomes kind" in that the book is organized by kind;
  which book and the precise sense stay open. Law-based genesis is the
  preferred mode and the baseline for kernel analysis/design: genesis
  carries the laws, everything else derives; minimal declarations are
  identity, roots, kernel hash, policy by reference, time source, first
  quantity, kind "kind". Leaning B: F/S/O computed at read time from
  roles; O is an operand relation (naming map), the corpus is wrong not
  the map; cost is the corpus re-read; stored form becomes honestly 6
  bits; 128 becomes 16 types × 8 readings; B subsumes the
  construction-order verb-mapping benefit (to check). Step 9's weakness
  recorded (newest, corpus L2/L3 against its reading, earn-its-bit unmet
  as an operand relation; under B sidestepped by definition). Strategy:
  kernel shape (descriptor + four operations with laws + B derive
  function + 8-stage pipeline + log); sequencing B-confirm → derive
  function → genesis format → corpus re-read → vectors in the new form
  (Batch 2) → kernel/reader build → launch profiles; unfoldment applied
  at each decision with compromises recorded openly (trust anchor and
  clock are the known necessary declarations).

- 2026-12-03 (B derive-function probe RUN — spec in
  `notes/derive-function-b-001.md`, probe script
  `notes/derive_function_b_probe.py`, results in
  `notes/derive-function-b-results-001.md` +
  `traces/derive-function-b-results-001.csv`; verified by re-running
  the probe here, counts reproduce exactly): B does NOT close the gap
  on this corpus in any honest form. H-strict (honest B, spec as
  written) recovers 0/75; H-prime replicates v2 Mode B exactly at 6/75
  (entries [3,4,5,6,7,74]); ceiling (verb-keyed act + relation tables)
  reaches 15/75 with 60 still refused, all on O. Per-bit: H-strict F
  51/24/0, S 0/75/0, O 15/56/4; H-prime S 42/33/0; ceiling F/S 75/0/0,
  O 15/60/0. Refusal breakdown: F 24 (anchor never registered, no
  relation field); S 75 in H-strict (no act definition); O 56 binding
  (54 entries name no O-relevant party at all). Counterexamples: the
  relation field genuinely decides F when supplied (C1, C3); the
  entity-kind table is actively misleading (C2 — wrong F and S);
  honest O has a wrong-bit failure mode (C1: NOTE's O-relevant party
  is the owner of the noted work, not the subject). Honesty statement:
  the act is carried by no role (ACT/QUERY identical payload key-sets;
  29 distinct stored-6+payload signatures, 0 mapping to more than one
  verb) — the kind table keyed by act, the anchor-relation, and the act
  effect class are all VERB-KEYED; the O-relevant party roles are NOT
  BUILDABLE AT ALL, not even from the verb (the respondent is a specific
  party no field names). L5/L6 re-confirmed. What would change the
  verdict: a corpus carrying act, anchor, anchor-relation and
  respondent/owner/concerned-party roles as real fields, plus an O rule
  for entries naming no party — or a decision that B is "6 bits + verb
  table" after all, with the no-label-lookup constraint lifted. v2's
  derive_context.py untouched; the probe derives its refusal breakdown
  from v2's trace text. Lab check 0/0.

- 2026-12-03 (owner direction, forward design from the B probe — filed
  in `notes/owner-direction-batch1-005.md`): design forward, ignoring
  the old corpus as a constraint — the probe verdict is about old entries
  built under old assumptions; the corpus gets rebuilt/re-read under the
  new design. Redesigned entry: R is the act (already carried); S from
  the kind definition in the Register (no act table); F from the
  anchor-relation (or `source`); O from the O-relevant party, leading
  candidate the existing framing field `for` (probe spec already defines
  it so for QUERY); an entry needing O but naming no party is refused or
  defaults by a stated rule. No verb table: the verb is the reading,
  computed from roles + kind definitions. The 128 from the 64: O
  function — O=0 iff the affected thing is inside the actor's ownership
  boundary (per Struct), O=1 iff outside or addressed to another party
  (per `for`) — the doubling is a function of the operands; 16×8 is the
  storage factoring, the doubling is the meaning. Test: earn-its-bit per
  position (64 self/other pairs); positions that fail do not double and
  are marked invalid. Register vs Books: four structures, one per
  operation (Struct/Reg/Books/Auth); Register one map keyed by name
  (singular), Books one map keyed by (boundary, kind) with many books as
  entries; plurality in keys, not structures; emergence order GENESIS →
  in → is → to → may (Register before Books, by derivation); Register
  order-dependent, Books commutative — that difference is why they are
  separate structures. Maximum derivable from unfoldment: the four
  structures, key shapes, emergence order, contents (folded by replay),
  singular/plural answer, kind registry as a book, O function, required
  entry roles; not derivable: the four operations, trust, measure, time,
  and the names.

- 2026-12-03 (workshop draft, unfoldment under the O rewrite — filed in
  `notes/unfoldment-workshop-o-rewrite-001.md`; not a direction, not
  adopted): step-by-step walkthrough presuming the O rewrite — laws
  unfold first (construction checks); GENESIS (c=0, no role bits) with
  O not applicable (the mark has no other yet); first namings (is/call,
  Register emerges, self — the log naming its own contents; the O=1
  version is another log's naming reported here); first movements (to/
  cross, Books emerge, relational amounts half accepted / double
  refused, conservation as the cross law); first permissions (may/
  self-apply, Auth emerges, grants other-directed via `for`); first
  report (F=1 world lines typically O=1, auditor case F=1/O=0 as the
  test); replay (profiles as unfoldings of different depths). The 128
  as the 64 acts each written from one of two sides — the doubling is
  perspectival, O computed from operands. Seven live workshop questions
  (Q1 kind "kind" in Register at S0? Q2 first quantity's book? Q3
  GENESIS O ⊥ or 0? Q4 counterparty as entry or reading? Q5 grant O by
  `for` or object? Q6 F/O correlation and auditor case? Q7 where genesis
  process ends and log unfolding begins?).

- 2026-12-03 (O-function probe — filed in
  `notes/derive-function-o-001.md` (spec),
  `traces/derive-function-o-entries-001.json` (20 new-form entries),
  `notes/derive_function_o_probe.py` (13 self-tests pass),
  `notes/derive-function-o-results-001.md`,
  `traces/derive-function-o-results-001.csv`; evidence run
  20261203T171513659525Z exit 0): the per-act O rule recovers O on 20/20
  new-form entries, 0 wrong, 0 ambiguous. C1 fixed: O14 (NOTE, noted
  work owner named) O=1 correct where the B probe's honest run gave O=0
  wrong; O15 (owner unnamed) O=Ambiguous, a correct refusal that never
  guesses. C2 (S from the act, ignoring the kind field) and C3 (F from
  the anchor being the log, O=Ambiguous) pass. Coverage: 11 positions
  exhibited, 4/64 self/other pairs [2, 4, 68, 102] — the earn-its-bit
  test is far from complete; the full 64-pair test is follow-on work.
  What it proves: the rule is implementable and self-consistent on
  entries carrying the roles. What it does not prove: the rule is right
  (expectations were written from the same rule; F is circular — the
  independent evidence for F is the B probe's C1). 005 corrected: the O
  function comparator is the owner boundary declared in GENESIS (not the
  actor's boundary), input is the O-relevant principal per act; the
  128-from-64 claim stands in the corrected form. Also noted: the babb.tel
  certificate check from this VM was inconclusive (DNS resolves into
  CGNAT space, TLS handshake fails with wrong-version — the path is
  intercepted, so no reliable cert reading is possible here); the expiry
  is the owner's own tracked item (GoDaddy + powerbook1), no message sent.

- 2026-12-03 (workshop answers Q1–Q7 — filed in
  `notes/unfoldment-workshop-answers-001.md`; correction pointer
  appended to the workshop note): Q1 agreed — kind "kind" enters the
  Register on the first `is` entry (maximally consistent; GENESIS does
  one thing, the mark; first `is` is self-referential, root kind
  self-parented, no regress; unit "cross" likewise via `is`; first
  quantity created by the mark, placed by the first `to` from the
  genesis as source). Root book defined — the log's own book, keyed by
  (L, unit), holding the first quantity and the system's essence,
  written once at genesis and rarely after; the root-actor's-book
  reading set aside. Q3 agreed — GENESIS's O is ⊥ (established symbol
  for undefined; ⊥-before-birth rule applied to O; occurs exactly once;
  later no-party entries are refused, not ⊥). Q4 agreed — counterparty
  is a reading, not a second entry: one entry per act (position scheme),
  double-entry principle (one record, both sides, BitLedger spirit;
  directional indicators D/R say which side is which), and under B it
  is forced (stored form has no O bit to differ in); the exact
  BitLedger 14 pairs not verified against the spec here. Q5 — the
  fine-grained considerations: effect lands on the beneficiary (the
  grant changes the holder's authority, not the object); beneficiary
  rule gives a natural counterparty (giver ↔ receiver); O tracks where
  the effect lands (grant → beneficiary, `to` → destination, `is` →
  named thing's owner, NOTE → noted work's owner); the disagreeing case
  (grant over own book to another) resolves to the beneficiary rule;
  conclusion (mine, not decided) the beneficiary rule is stronger. Q6
  re-explained from the floor (F = whose distinction, O = whose side;
  the correlation question; the auditor case F=1/O=0 as the independence
  test; the probe's NOTE rule as evidence it is genuine). Q7 agreed —
  unfold from operations, labels confirm: genesis ends at the mark +
  minimal declarations (no "unit"/"cross" as established facts); the
  log's unfolding begins with the first `is` entries; the general rule
  governs the whole system (verb names confirm computed positions —
  which is why the verb table as a lookup is the wrong shape).

- 2026-12-03 (workshop answers continued — filed in
  `notes/unfoldment-workshop-answers-002.md`): root book explored freely
  — existence is a Register fact, the *count* is the root book's
  quantity; the root book is derived (computed by folding), not written,
  which is why it is once-written/rarely-written; the boundary is prior
  to the root book (the mark, not an entry in it); the root book has two
  phases (holds the first quantity at genesis, empties into the working
  books, accumulates the counts — the log's self-account). BitLedger 14
  pairs revisited and read (v3 §6.1 + §7; Custom Domain Extension Block
  is Universal Domain §9.2 — the pairs are the financial enumeration,
  the extension is the mechanism for a domain to supply its own):
  0000–1101 the 14 pairs, 1110 correction/netting, 1111 compound
  continuation; bits 37–40 (Direction, Status, Completeness, Extension);
  mapping to STREAM drafted (pairs ↔ valid (kind1, kind2) for a `to`,
  enumerated per domain from the kind system; Direction ↔ D; Status ↔
  hold/posted; Completeness ↔ phase; Extension ↔ extended-follows;
  1110 ↔ SUPERSEDE; 1111 ↔ batch/continuation links; the extension ↔
  the kind system as the general form). Q5 acknowledged (well outlined,
  no action). Two unfoldings — kernel and leg (my reading, to confirm):
  the kernel's unfolding (laws → structures → log) and the leg's
  unfolding (each `to`'s two legs into the Books — the first quantity's
  journey); in both, supplemental things aggressively discarded; the
  owner's message cut off at "supplememtanr" — the unfinished thought
  is open for them to finish.

- 2026-12-03 (sidebar — Lean formalization, filed in
  `notes/lean-formalization-001.md`; a possibility, not a direction):
  what putting the kernel in a Lean-testable form would mean — the
  derivation's grades become proof statuses (forced = proved, strong =
  proved under assumptions, promising = conjectured); the stipulations
  become an explicit axiom list (the purity, made checkable — Lean makes
  "smuggled" impossible to hide); the 768-comparison law check becomes a
  proof by computation; the concrete theorems listed (monoid laws,
  conservation, O well-defined, emergence order forced, 128 = 64 × 2 via
  O, header round-trip, fold homomorphism, refusal completeness); two
  forms (kernel in Lean — code and proof one artifact; Lean model of the
  Rust/Python kernel — with a correspondence gap); pragmatic shape (Lean
  for the math core, Rust/Python for the implementation, the 27 vectors
  as the bridge); honest limits (Lean proves the model not the world,
  axioms still stipulated but explicit, cannot prove the names — Q7,
  weeks of work, not a systems language); launch connection (P5 — law
  checks move from every launch to build time). Open: a probe (formalize
  the move laws + the 128) or a sidebar to keep in mind.

- 2026-12-03 (O rule ACCEPTED as the working O function — filed in
  `notes/o-rule-accepted-001.md`; owner decision, working decision not
  spec adoption): the per-act O rule from the O probe is the working O
  function; Q5 settled (a grant's O is set by the beneficiary `for`);
  the O rule's correctness is not settled (20/20 confirms satisfiability,
  not truth); the 64-pair earn-its-bit test is the next step
  (owner-directed); spec adoption is separate work, not decided.

- 2026-12-03 (workshop question — is the grant's O-by-beneficiary
  anomalous? Filed in `notes/o-grant-beneficiary-anomaly-001.md`):
  no — but it looks anomalous if O is thought to be determined by the
  object. The grant is the only act whose O-relevant principal comes
  from `for` rather than `o` (a real distinctiveness), and it is the
  discriminating case that confirms the effect-location principle (O
  tracks where the effect lands; for `to`/`is`/`in` the effect lands on
  the object, so the two rules coincide; for a grant they come apart and
  the effect rule holds). Also the receiving-side formulation (O follows
  the receiving side — destination for `to`, beneficiary for a grant)
  and the counterparty (giver ↔ receiver is natural under the
  beneficiary rule, not under the object rule). Caveat: if the O
  function were required to have a single source (always the object),
  the grant would be the counterexample — but that rule is the wrong
  principle. The 64-pair test (running) will exhibit the `may` cells
  and check whether the Auth-holder consequence differs.

- 2026-12-03 (64-pair earn-its-bit test — DONE, committed locally; spec
  `notes/derive-function-o-64pair-001.md`, probe
  `notes/derive_function_o_64pair_probe.py`, entries
  `traces/derive-function-o-64pair-entries-001.json` (128 entries, SHA
  3c41c56e…), results `notes/derive-function-o-64pair-results-001.md`,
  per-entry table `traces/derive-function-o-64pair-results-001.csv`,
  consequence detail
  `traces/derive-function-o-64pair-consequences.txt`): **64/64 pairs
  pass** on the (R, D, M, phase) grid (R verified in=0/is=1/may=2/to=3,
  M 0=fact/1=pending, phase sample 00/begin 10/end 01/instant 11 — all
  from reader code + spec v0.1b); 128/128 entries fully correct (F/S/O
  128/0/0, no AMB). Per R: `in` 16/16, `is` 16/16, `may` 16/16, `to`
  16/16. Consequences: authorization own vs grant (G1/G2/G3) for
  `in`/`is`, effect holder self vs another for `may`, inside-total
  delta (self 0.00, other −10.00 transfer / +10.00 reversal) for the 4
  `to` posting cells; the 12 `to` non-posting cells pass on the
  recorded legs' side (weaker, flagged). **Coordinate coverage is
  16/64 pairs** (32 positions), up from the O probe's 4/64 — F and S
  are tied to R in the one-template-per-(R,D) design, so the 64 cells
  collapse onto 16 coordinate pairs; covering all 64 coordinate pairs
  needs F/S varied independently of R (a coordinate-grid test — defined
  follow-on, not claimed here). Step 9 is therefore strong for the 64
  (R, D, M, phase) cells and 16/64 coordinate pairs, not yet for all 64
  coordinate positions. Caveats: M=1+phase=end (8 cells, phase inert on
  a pending opening); `in` minimal-model consequence vs the reader's
  `in` guard (member vs boundary); actor is the root in all 128
  entries. Evidence run 20261203T212256232410Z (exit 0, self-tests
  pass). Run notes: `lab test` needs an absolute script path (a literal
  `<lab>` is treated as relative under `<work>`); two failed invocations
  recorded in runs.jsonl, changed nothing.

- 2026-12-03 (unfolding narrative — filed in
  `notes/unfolding-narrative.html`, an HTML doc for iteration): narrates
  the unfolding from the exact moment after a command is given in the
  CLI (`add`, a transfer of half the balance from `book:ops` to
  `book:acme`) — §0 the keypress (Z0 spawn/interpreter/imports/dispatch),
  §1 Z1 Decode (the pure zone: byte gate, header, canonical body, name
  folding), §2 Z2 Construction (the laws unfold first: descriptor hash
  → K, 128 tables, 768-comparison move-law check, operation laws, state
  init; a construction law-check failure has no refusal code, L0.1),
  §3 Z3 Replay (preamble K check, framing dispatch, batch grouping,
  every line re-proved through the same pipeline; O computed fresh at
  read time), §4 Z4 Submit (P5 derive — F from the anchor-relation, S
  from the kind definition, O from the destination, 1 other; P7 guards —
  authority on the target, 705 without a grant; P8 effect — legs sum to
  zero, balances ops 0.5 / acme 0.5 / root book 0, total 1 conserved;
  line assembly, append with no fsync, seal), §5 Z5 View (model, state,
  trace, receipt), §6 cost and profiles (unfoldings of different depths;
  trust named as the profile's risk), §7 refusals (302/500/703/705/203/
  210-213/611), §8 six open points for iteration (argv form, profile
  selection, O function/coordinate-grid test, root-book count keys,
  durability, construction failure). Self-contained, theme-aware,
  responsive.

- 2026-12-03 (owner direction 006 — 1 unit of kind as the start, filed
  in `notes/owner-direction-batch1-006.md`; FOCUSED on first kernel
  activation per the owner's redirect): the start is 1 unit of kind
  (one unit, and that unit is (of) kind "kind"); the unfoldment stays
  immersed in that one unit (P11 test: derivable from the 1 unit of
  kind, or needs something from outside). Consequences recorded: the
  genesis is one thing not two (amount 1, kind "kind"); no contradiction
  with Q1/Q7 (the thing is created by the mark, defined by the call);
  the root book holds 1 unit of the kind named "cross" (a member of kind
  "kind"); the two unfoldings share the starting point (the leg is the 1
  unit of kind unfolding outward, the kernel is the laws unfolding around
  it). Focus: the first kernel activation is the only launch with no
  replay (no log yet — the unfolding starts from the mark); the profiles
  do not differentiate on the first activation the way they do on an
  opening; the first entry is GENESIS (c=0, no role bits, O=⊥) and the
  first `is` entries follow it. The unfolding narrative was REWORKED to
  that focus (`notes/unfolding-narrative.html`): §0 the first command
  (`init`), §1 Z1 Decode of the genesis request, §2 Z2 Construction
  (laws first, then the mark — 1 unit of kind; S₀: Struct L, Register
  empty, root book 1 unit of kind, Auth roots), §3 Z3 Replay skipped
  (no log yet), §4 Z4 Submit of GENESIS (genesis checks 210/211/213;
  preamble + GENESIS + first seal), §5 Z5 View (the first log exists;
  S₀ rendered; the genesis receipt), §6 cost and profiles on first
  activation, §7 genesis refusals (a refused genesis leaves nothing
  behind), §8 six open points for iteration. Lean probe scope unaffected.

- 2026-12-03 (Lean Phase 1 probe — project at `lean/`, results in
  `notes/lean-probe-001.md`): elan + Lean 4.36.0 stable installed (Lake
  5.0.0), core Lean only, no Mathlib. Formalized and proved: the
  coordinate (c = 64F+32S+16M+8O+2R+D, round-trip, bit views);
  the move laws (μ=c^1, ν=c^8, σ=c&~16; six defining relations; the
  8-element link monoid — closed, associative, identity; the
  continuation rule is exactly the monoid's image, 768 pairs, verified
  three ways — Lean, Python test_laws.py, formula 128×8−64×4; the
  F-flip widening doubles it to 1536); phase as a separate 2-bit header
  field (sample/begin/end/instant), header round-trip, and the
  coordinate independent of the phase bits. `lake build` exit 0 (~10s).
  No `sorry` anywhere (`#print axioms` — the `decide` theorems are
  kernel-checked with no axioms or `propext` only; the `native_decide`
  theorems carry a per-theorem trust axiom; `monoid_closed` alone also
  depends on Classical.choice + Quot.sound). Honest limit: Lean proves
  the model, not the world — the correspondence to the Python reader is
  checked by the 27 vectors, not by Lean. Follow-on work recorded
  (O function, conservation, fold/replay, full header codec, Mathlib).

- 2026-12-03 (zone walkthrough for first activation — filed in
  `notes/zone-walkthrough-first-activation-001.md`, journey-ordered
  checklist, the zone-ordered record stays `notes/zone-map-001.md`):
  Stage 1 Z0 Invocation (spawn, `-I` interpreter start, import graph,
  argv dispatch `init`); Stage 2 Z1 Decode of the genesis request (byte
  gate, header, canonical body, name folding — the pure zone); Stage 3
  Z2 Construction (descriptor hash → K, 128 tables, 768-comparison
  move-law check, operation laws, state init; F-Z2 law-check failure has
  no refusal code, L0.1; Lean Phase 1 now proves the move laws and the
  coordinate round-trip, so the construction math is proved not only
  checked); Stage 4 the mark — GENESIS position 0, 1 unit of kind (S₀:
  Struct L, Register empty, root book 1, Auth roots; 210/211/213);
  Stage 5 the first `is` entries (Z3 replay now applies — preamble,
  framing, batch grouping, per-line submit; kind "kind" self-parented,
  kind "cross" a member of it; Q-Z2 the derive probe Z4.0); Stage 6 the
  first `to` (first quantity placed; guards on the target; F-Z4.11 no
  fsync, single-writer, no locking); Stage 7 the first `may` (first
  grant; O by beneficiary `for`; 64-pair `may` cells 16/16); Stage 8
  ready state (sealed and verified via Z5; the kernel is ready to create
  new arbitrary logs — `init` repeatable with any name/roots/policy/time
  source; Q-Z3 replay caching, Q-Z4 step.limit 708). Borders B0–B8 as
  the disciplined checkpoints (B2 construction→replay is the one that
  matters most for the launch contract). Granularity ladder L1–L7
  (L2 is this walkthrough; L4 bit level is rock bottom for the design).
- 2026-12-03 (Lean Phase 1 probe COMPLETE — subagent, commit `38f0131`,
  not pushed; `notes/lean-probe-001.md`): elan installed, Lean 4.36.0
  stable, Lake 5.0.0, core Lean only, no Mathlib. `lake build` exit 0
  (verified by the parent by re-running the build, 10 jobs). 25 theorems,
  no `sorry` anywhere (verified by `#print axioms`). Proved: the
  coordinate (`c = 64F + 32S + 16M + 8O + 2R + D`, encode/decode
  round-trip, bit views); the move laws (μ, ν, σ; the 8-element link
  monoid; the continuation rule is exactly the monoid's image; 768
  verified three ways — Lean count, Python test, formula 128×8 − 64×4;
  widened 1536, double); phase as a separate 2-bit header field
  (phase_independent: decoding a coordinate is unaffected by the phase
  bits). Honest limit: `decide` theorems depend on no axioms or
  `propext` only; `native_decide` theorems depend on `propext` plus a
  per-theorem trust axiom (the compiled evaluation is trusted, not
  kernel-checked); `monoid_closed` additionally on `Classical.choice`
  and `Quot.sound`. Lean proves the model, not the world — the
  correspondence to the Python reader is checked by the 27 vectors, not
  by Lean; the derivation is not proved forced; the names are not proved
  right. Design decisions recorded (lakefile.toml, ∀ inside the
  proposition, `/- -/` comments, `List.eraseDups`, `native_decide` for
  big computations, σ as `c &&& 111`, the legal mask corrected 104→102
  by `native_decide` refuting the 768 count). Follow-on recorded in the
  results note (O function, conservation, fold/replay, full 30-bit
  header codec, Mathlib), not built. The probe's README entry landed in
  the parent's commit `d88029a`; the subagent's commit `38f0131` holds
  the Lean project (10 files) and the results note.

- 2026-12-03 (owner direction 007 — the 128 is not built before the
  laws are computed, filed in `notes/owner-direction-batch1-007.md`):
  the laws are computed first; the 128 is generated from them — not
  built as a table beforehand and then checked against the laws. The
  current order inverts this twice: in Z2 (Z2.3 builds the table, Z2.4/
  Z2.5 then check the laws against it) and in the Lean probe (Phase 1
  defines `Stream.Coordinate` and the 128, then proves the move laws
  over it). The direction inverts both: the laws are primary, the 128
  is derived (the table is a cache of the generated positions, the
  encoding c is the *naming* of the generated positions). Generative
  reading (mine, not decided): the laws are generators; start from c=0
  (the mark) and apply them, and the reachable set is the 128; the
  768-comparison check becomes redundant as a check (the generation *is*
  the proof) and what remains is a generation check (the generated set
  has 128 positions). Open: which laws generate the 128 — the move laws
  (μ/ν/σ) as generators produce the 8-element link monoid, not the 128
  directly; the 128 is produced by the *splits* (derivation steps 6–9,
  each doubling 16 → 32 → 64 → 128). So the "laws etc" are the splits
  *plus* the move laws, and the exact generative construction (the orbit
  from the mark) is the design work to be done. Consequences: (a) Z2 is
  reordered (law computation before table build; Z2.3 becomes
  "generate the positions from the laws"); (b) the Lean Phase 1 order is
  inverted (the theorems still hold; the rework is structural, a new
  phase); (c) the derivation's order is the construction's order. Next
  step offered (not yet selected): rework Lean to the new order and/or
  update the zone map's Z2; the generative mechanism needs settling
  first, or the rework will encode a guess.

- 2026-12-03 (the monoid through steps — owner-confirmed restatement,
  filed in `notes/monoid-steps-laws-128-001.md`; direction 007 refined):
  the monoid through steps gets us the laws and the 128. The generative
  chain, in order: (1) the mark — c=0, 1 unit of kind (006, the seed
  position); (2) the operations — in/is/may/to with their laws (the
  starting rules); (3) the monoid — the 8-element link monoid, generated
  by μ, ν, σ (the compressed seed structure: the generators + their
  relations); (4) the steps — the derivation steps (1–13), the splits
  (16 → 32 → 64 → 128), the phase, the crossings, the roles, the kind
  trees (the unfolding process); (5) the laws and the 128 — *both*
  products of the monoid through the steps (the laws are the unfolded
  rules, the 128 the unfolded set; neither built before the other; the
  continuation rule *is* the monoid's image, 768 pairs — a consequence,
  not a check); (6) the table — a cache of the generated positions;
  (7) the encoding (c) — the naming of the generated positions, after
  the generation. Refinement of 007: the laws and the 128 are
  *co-derived* from the monoid via the steps (not one derived from the
  other); 007's order stands, the mechanism is the monoid through steps
  (the open question — which laws generate the 128 — is answered: the
  splits *and* the move laws, together, as the monoid unfolded through
  the derivation). Consequences: Z2 becomes "generate the positions from
  the monoid through the steps" (Z2.3 is the cached result; Z2.4/Z2.5
  state the laws, not check a pre-built table); the Lean order is the
  monoid first, then the steps generating the 128, then the encoding
  (the theorems still hold; the rework is structural). The 1 unit of
  kind and the monoid are the two seeds (the thing and the structure);
  everything unfolds from them through the steps. Next step offered
  (not yet selected): rework Lean to the new order and/or update the
  zone map's Z2; the mechanism is now settled, so the rework no longer
  risks encoding a guess.

- 2026-12-03 (chain items 2–4 analyzed — filed in
  `notes/chain-2-4-operations-monoid-steps-001.md`, grounded in
  `reader/python/stream01b/kernel.py` and
  `kernel/v0.1c/tests/test_laws.py`): taking 2–4 as the chain's items
  2–4 (the operations, the monoid, the steps). The distinction: a coded
  calculation is a function (run per entry or per construction, then
  discarded); a live cached result is a value (computed once, stored,
  carried forward and used). Overall fact: in the current kernel,
  *nothing* is cached across commands except the log file (and the
  descriptor) — the folded state, the tables, the chain and the trace
  are within-command live results, rebuilt by replay on the next
  command. Item 2 (operations): coded — `_check_operation_laws` (the
  four laws on toy data, at construction), the derive (P5, per entry),
  the guards `_holds`/`_grant_live` (P7, per entry), `_apply` (P8, the
  four state updates, per accepted entry), `_resolve`/`_ensure_kind`
  (P4, per new name); cached — `books`, `reg`, `members`, `grants`,
  `sym`, `items`, `chain`, `time` (the folded state, within-command).
  Item 3 (monoid): coded — `_check_move_laws` (six relations over 128
  c, 768 comparisons, at construction) and the continuation bitmask
  `d & ~CONTINUATION_BITS` (P6, per cited entry); cached — **none in
  the kernel** (the monoid and the 768-pair image are not built or
  cached — implicit; the cached form lives in the law tests
  (`image`/`rule` sets) and in Lean (the 8 maps, the image, the 768
  count, proved); `CONTINUATION_BITS` as a coded constant). Implication:
  under the monoid-through-steps order the kernel *should* build the
  monoid and carry it. Item 4 (steps): coded — the construction (Z2),
  which enacts the derivation's result at launch (not the derivation
  itself); the phase (header decode), the roles (slots per entry), the
  kind trees (`_ensure_kind`/`_resolve`); under the new order the
  *generation* (the splits as a generative function); cached — the
  tables (Z2.3 — **correction to the zone map: no table is built in the
  code**, `tables.build` is a trace event; the 128 is implicit as
  `range(128)`, the seed kinds are `SEED_KINDS` in `self.sym`), K
  (Z2.2), the empty state (Z2.6), the trace — all within-command.

- 2026-12-03 (the log records acts, not calculations — owner-stated
  principle, candidate for P12, filed in
  `notes/log-records-acts-not-calculations-001.md`): if we wrote each
  calculation to the log, we would need a precoded understanding — a
  statement, decided in advance, of what that format should be (what a
  calculation looks like in the log: its type, its fields, its
  encoding). That precoded format would be a stipulation (an imported
  structure, decided outside the unfolding), and it would undermine the
  intention: to *create* the logic of the log and system (by the
  unfolding, from the monoid through the steps), not to *impose* it by a
  precoded format. It would also create a circle (the log depending on
  the format, the format on the logic, the logic on the format) instead
  of an unfolding. What the log records: entries (the acts) and framing
  lines (the preamble, the seals, the segments, the time anchors, the
  binds, the refused lines) — the *outcomes* (data), not the *functions*
  (the derive, the guards, the effect, the law checks, the monoid, the
  steps are performed by the kernel and re-performed on replay — that is
  why replay works: the calculations are derived from the log, not read
  from it). Where the calculations live instead: in the kernel (the
  code), in the derivation (the math path), in the Lean proofs (the
  verification), and in the trace (Z5.3 — a view and evidence, derived
  and ephemeral, not a part of the log; the lab's evidence is a
  different log, the lab's record, not the Stream log). The test (P11):
  can the logic be derived from what came before, or does it need a
  precoded format from outside? If the latter, it is a stipulation — and
  the log must not record it. Adoption as P12 is the owner's call.

- 2026-12-03 (the monoid at work — a walkthrough, filed in
  `notes/monoid-walkthrough-001.md`): a companion block of explanatory
  text to sit alongside the monoid explanation (the plain semi-technical
  account of the 8-element link monoid) when making a video — for
  example, as a second source in NotebookLM. It gives the video its
  setup (why a monoid at all: the rule is a structure you compute from,
  not a table you look up), its worked example (from position 0, the
  eight moves collapse into four destinations — 0, 1, 8, 9 — because σ
  does nothing when M is already clear; from position 16, all eight
  destinations are distinct — 16, 17, 24, 0, 25, 1, 8, 9 — because M
  was set; the asymmetry: 16 → 0 is legal (settle) but 0 → 16 is not
  (you can't unsettle); 0 → 2 is not allowed at all), the 768 count
  (64 positions with M clear × 4 + 64 with M set × 8 = 256 + 512 =
  768), and its payoff (the seed unfolds: the monoid generates the 128
  positions and the 768-pair rule, co-derived; the log starts from one
  unit of kind, c = 0, and the first entries follow by the monoid's
  moves). Checked against `kernel.py` and `test_laws.py`.

- 2026-12-03 (kernel direction brief — `notes/kernel-direction-brief-001.md`):
  a one-page summary of the owner-affirmed direction for the kernel and
  the system around it, for passing on to another reader (a
  collaborator, a reviewer, another agent). It states: what STREAM is
  (a log system; the kernel is the reader that replays entries,
  enforces the rules, and folds the state); the start (1 unit of kind,
  the mark c = 0, first kernel activation as the focus, GENESIS as the
  first entry, the root book holding the first quantity); the order
  (the monoid through the steps gets us the laws and the 128 —
  co-derived, neither built before the other; the table is a cache, the
  encoding c is the naming, after generation; Z2 becomes "generate the
  positions", Lean becomes monoid → steps → 128 → encoding); the
  kernel's shape (it calculates the derive/guards/effect/law checks/
  continuation bitmask and carries the folded state within a command,
  rebuilt by replay on the next command; it does not build or cache the
  monoid; Z2.3 builds no table — the rework, offered and unselected,
  makes the monoid a live cached result in the kernel and the table
  build the generation); the log records acts, not calculations
  (candidate P12); what is affirmed vs what is not (affirmed: 006,
  007/the monoid restatement, the log-acts principle; working but not
  adopted: the O rule; leaning: B, law-based genesis; not decided:
  case folding, item 11, d-038, the v0.1b freeze; offered and
  unselected: the Lean rework and/or Z2 update, the coordinate-grid
  test); the evidence (Lean 25 theorems, no sorry; the 64-pair test
  64/64 with coordinate coverage 16/64; reader r3 27/27 vectors, 46
  tests); and the source notes for going deeper.

- 2026-12-03 (gathering for handoff — the monoid explanation filed):
  the plain semi-technical account of the 8-element link monoid (given
  in the chat) was chat-only, so it is now filed as
  `notes/monoid-explanation-001.md` (companion to the walkthrough) so
  another reader or agent can pick it up from the lab. The two
  pass-on copies in `~/workspace/your_files/` (the kernel direction
  brief and the monoid walkthrough) are duplicates of lab files, not
  separate materials — the lab originals are the record. The lab's
  evidence files (the `lab check` runs' `runs.jsonl` and
  `.stderr`/`.stdout`, generated by the tooling, not hand-edited) are
  committed with this piece so the remote lab is complete. The whole
  branch `lab/launch-vectors-muse` is pushed to origin.

- 2026-12-03 (gathering the uncommitted worktree changes — with the
  superseded note): the three worktrees with uncommitted changes were
  checked by diffing, not by assuming. F3/F4 probe worktree (Dec 2)
  and Bundy worktree (Dec 1) held nothing new — their files are
  byte-identical to what is already in their labs' `files/` on main
  and pushed (F3/F4: the probe experiments and the probe-hooks
  kernel.py; Bundy: the bundy-projection experiments, minus
  `__pycache__`). Those worktrees are stale working copies; their
  content is safe. Assemble worktree (Dec 1) held two genuinely new
  things, now gathered onto `lab/assemble-study` (commit 5143c10,
  pushed, verified on the remote): `experiments/assemble-map/` (the
  128-composition traces, crosswalk, contract enforcement, bundle
  promotion, dispatch authority; 1.1M) and `experiments/lab-room/` (the
  small viewer/server; 44K). The worktree's `authors.csv` +codex line
  was already on main and on `lab/assemble-study`, so it was reverted,
  not re-applied. Note, as the owner said: some of this may be
  superseded. In particular the F3/F4 probe hooks (the prototype in the
  lab's `files/reader/kernel.py`) are superseded in substance by
  reader r3, which implemented F3 (anchors-only clock) and F4
  (`acknowledges`) properly — the probe hooks are preserved as the
  record of the probe, not as current code. The Assemble experiments
  are preserved as the record of the Dec 1 working state and may be
  superseded by later Assemble/spec work. (The remote
  `lab/assemble-study` had moved ahead since the local last fetched —
  three genero docs commits — so the gathered commit was rebased onto
  the remote tip before pushing; the push is a clean fast-forward.)

- 2026-12-03 (what the kernel does mathematically at init —
  `notes/kernel-math-at-init-001.md`): a working guide for the other
  agent (and for the owner), grounded in the code as read this turn
  (`kernel.py`, `header.py`, `test_laws.py`, the descriptor). It gives
  the map (where to look, with exact files/functions/lines); the bit
  layout of c, resolved from `header.py` (F=bit6, S=bit5, M=bit4,
  O=bit3, R=bits1–2, D=bit0; `position = 64F+32S+16M+8O+2R+D` — this
  resolves the earlier uncertainty about bit 5); the init sequence
  step by step in the exact order the code runs it (descriptor →
  K=sha256 → tables.build as a trace event only → the move-law check
  (μ=c^1, ν=c^8, σ=c&~16; six relations over range(128); 768
  comparisons) → the operation-law check on toy data → the empty
  state); the intake (the kernel names itself via K, the log names
  the kernel in the preamble, GENESIS births the roots/log/policy —
  with the note that the code does NOT enforce GENESIS at c=0, it is
  a convention from direction 006); the entry pipeline step by step
  (parse → names/births → the derive F/S/O with the 500 check → the
  continuation links via `d = c ^ t.c` and `CONTINUATION_BITS =
  0b0011001` → the evidence links → the guards → the effect →
  `_apply`); the monoid step by step from absence to mark and onward
  (the mark c=0 IS the monoid's identity; the generators are functions
  used only in the check; the 8 maps and the image are NOT built in
  the kernel — they exist only in the tests and in Lean; the
  bitmask is the image compressed into a coded constant; the steps
  are NOT coded as steps); and the conclusions for coding in order
  (build the monoid at init and carry it; generate the positions from
  the monoid through the steps; derive the continuation rule from the
  built monoid; keep the log recording acts, not calculations; the
  affirmed init order; decide GENESIS c==0; use `header.py` as the
  authority). Open questions listed at the end (root-book count key,
  the coordinate-grid test, the Lean rework, GENESIS c==0, item 11,
  d-038).

## Landing note (2026-12-12)

Preserved from branch `lab/launch-vectors-muse` (head `0123a81`) onto main
`da526e6` after review against v0.1c. This is the Dec 3 Muse half:
launch paths, zones, derivation versions, O-function probes, 107 findings,
case-folding work, P12 candidate, genesis and kernel-direction briefs.
Standing preserved: findings are not adopted; the Dec 10 Muse-vs-Claude
comparison dispositioned many of them. Case-folding mechanism and the
O rule both remain open until freeze by owner decision 2026-12-12;
P12 remains a candidate, not adopted. Material predates v0.1c and
assumes v0.1b/r3 in places; re-verification against v0.1c is not claimed.
The branch root `lean/` probe is preserved under `files/lean-probe/`
rather than landed at repo root. Preservation is not adoption.
