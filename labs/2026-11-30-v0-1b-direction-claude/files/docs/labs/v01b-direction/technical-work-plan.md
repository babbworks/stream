# STREAM v0.1b: technical work plan

**Lab:** `2026-11-30-v0-1b-direction-claude` · **Date:** 2026-12-01 · **Status:** working draft, for the owner to approve, amend or reject per section.
**Design source:** `master-design-note.md` (this lab). Section numbers written as "note §n" point there.
**Companions:** `system-overview.md`, `design-rationale.md`, `mathematics.md`.

This plan covers building the kernel and the system around it: encoding, log, reader, Books, authority, packs, setup, indexes, the seed language, the 128-position table, interfaces and migration. It is language-agnostic. Appendices A–C say how to approach it in assembly, C and Python. The existing Rust v1 kernel (`crates/`) stays the running reference for v1 and a source of tested parts; Appendix D says how it relates.

---

## 0. Ground rules for the build

1. **Specification first.** Every work package (WP) starts by writing its rules as text plus test vectors. Code follows. A disagreement between code and text is a bug in one of them, and gets fixed in writing.
2. **One reference implementation, then a second.** Build a small, readable reference first; Python suits this (Appendix C). A second, fast implementation (C, Rust, or C with assembly for hot paths) must then agree with it on every vector. That agreement is freeze gate G1 in the v0.1 header draft, applied to the whole kernel.
3. **Determinism.** No wall clock, randomness, floating point, hash-map iteration order, locale or thread timing may affect any result. Quantities are decimal strings or scaled integers; times come only from entries.
4. **One code path.** Submission and replay (`open`) run the same pipeline (note §4).
5. **Pure core, thin shell.** The kernel core is pure functions over `(state, entry) → (state', result)`. Storage, network, CLI and clocks live outside it.
6. **Everything refused is explained.** Each refusal has a stable code and a short reason, and is journaled.
7. **Gated decisions stay gated.** A WP that depends on an undecided item (§9) implements it behind a named parameter, with every candidate value covered by tests, until the owner decides.

---

## 1. Architecture

Layers, lowest first. Each layer depends only on the layers below it.

```
L13  Views and applications        boards, balances, timelines, notifications, drift
L12  Interfaces                    CLI, library API, text spelling, service endpoints
L11  Indexes and lenses            posting lists, masks, folds, checkpoints
L10  Seed language (unfolding)     relation · rule · action · activate · invoke · fresh · emit · retire
L9   Packs and policies            BIND, label packs (the 128 table), policy packs, strict modes
L8   Authority closure             delegation reachability, attenuation, goal-directed evaluation
L7   Pipeline and log store        step, batches, refusal receipts, segments, open/replay
L6   Kernel core                   births, derivation, laws, guards, effects
L5   State containers              Struct · Reg · Auth · Books · Open · Sym
L4   Symbol table                  names → ids, births, back-references
L3   Entry model                   roles, quantities, cites, absence codes
L2   Header codec                  v0.1 bitpack and the v0.1b type field
L1   Hashing and seals             SHA-256, segment hash, chain
L0   Bytes and canonical form      canonical JSON (v1), ASCII header alphabet
```

**Data flow for one line:** bytes (L0) → header + payload (L2, L3) → names resolved or born (L4) → F, S, O derived, c assembled, laws, guards, effect (L6) → committed to state (L5) and log (L7) → indexes updated (L11) → views refresh (L13).

---

## 2. Data model (language-agnostic records)

Field types: `u8/u16/u32/u64` unsigned integers; `id` = dense symbol-table integer; `pos` = log position (u64); `hash` = 32 bytes; `dec` = canonical decimal string or scaled integer with a declared scale; `bits` = bitset.

| Record | Fields |
|---|---|
| **Header** | type field (6 or 7 bits + phase 2), role presence (4), estimate (1), change (1), time delta (n bits), extended-follows (1); extended: absence kind × 4 (3 bits each), object/kind index (12), check bits (6) |
| **Entry** | pos, header, rec (id), for (id or none), roles: map role → (id or literal), quantity (dec, unit id) or none, cites (pos or none), source (id or none), payload hash |
| **Symbol** | id, canonical name, kind (id), owner (id), class (record/resource), traits (bits), issuer (bool), born (pos), live (bool) |
| **Kind** | a Symbol whose kind is `kind`; plus declared class (optional), unit dimension (optional, from packs) |
| **Membership** | member (id), boundary (id), opened (pos), closed (pos or none) |
| **Property** | bearer (id), property (id), value or `withdrawn`, set at (pos) |
| **Grant** | id, holder, granter, actions (set of positions or a position mask), scope (set of ids or a boundary), validity (pos or time interval), depth (u8), granted (pos), revoked (pos or none), kind: record / mandate / permission |
| **Book** | book id, unit id, posted (dec), reserved (dec), issuer (bool), outside (bool) |
| **OpenItem** | pos, c, kind: establishment / pending, consumed by (pos or none) |
| **Refusal receipt** | pos, digest of the submitted line, code, reason, failing guard |
| **Checkpoint** | segment number, chain value, state root hash, symbol count, index roots |
| **Pack** | hash, name, version, declarations (kinds, units, classes, labels, policies) |
| **Setup policy** | name, value (note §12.3), source (genesis or pack pos) |

---

## 3. Work packages

Each WP lists: **purpose · depends on · deliverables · method · tests · exit**.

### WP01 Canonical bytes (L0)
- **Purpose:** byte-exact parse and serialise, so that "canonical" is checkable.
- **Depends:** none.
- **Deliverables:** canonical JSON writer and reader (v1 rules: keys in byte order, no duplicates, no whitespace, integers only, quantities as decimal strings); the ASCII 64-symbol header alphabet codec; line framing.
- **Method:** `canonical(bytes) ⇔ serialise(parse(bytes)) == bytes`.
- **Tests:** v1 conformance case 04 (non-canonical); round-trip of all v0.1 header vectors; fuzzing for crashes and non-idempotence.
- **Exit:** every v1 conformance case gives the expected open result at the byte level.

### WP02 Hashing, seals and chain (L1)
- **Purpose:** v1 seal semantics, unchanged.
- **Depends:** WP01.
- **Deliverables:** SHA-256; segment hash over all bytes before the seal line; `h' = sha256(hex(h) ‖ hex(seg_hash))`; genesis chain 0²⁵⁶; segment OPEN carrying `prev`.
- **Tests:** v1 cases 02, 03, 06; NIST SHA-256 vectors.
- **Exit:** byte-identical chain values to the Rust v1 kernel on every conformance log.

### WP03 Kernel descriptor and Stage 0 (L1–L6 constants)
- **Purpose:** the kernel as data, plus start-up (note §11).
- **Depends:** WP02.
- **Deliverables:** the v0.1b descriptor text (D1–D16); its hash K; constant tables (bit projections, μ/ν/σ, seed kinds, role defaults, guard order, refusal codes); the start-up self-check (128 × 6 bit-law comparisons, plus the four effect laws on a sample state, note §3.4); the canonical bootstrap transcript generator; the `verbose-genesis` writer (off by default).
- **Tests:** the self-check passes; the transcript is byte-identical across implementations; the preamble check accepts the matching K and refuses others (v1 case 05).
- **Trace (round 8):** every Stage 0 step emits a trace event from one shared vocabulary (also used by `verbose-genesis` and the future activation window, note §21).
- **Exit:** two implementations produce the same K and the same transcript.

### WP04 Header codec (L2)
- **Purpose:** encode and decode headers, v0.1 and v0.1b.
- **Depends:** WP01.
- **Deliverables:** v0.1 short and extended header exactly as drafted; v0.1b type field with `wire.type` = **7 bits checked (default)** or 6 bits (compact profile) (note §1.1–1.2), with the freed bits assigned to the time delta; the stored-versus-derived check on write; typed absence codes 0–6 (7 reserved, refused); check bits; header-only filter function; the two-byte "what + shape" layout (note §1.3.1, option A, pending owner) alongside the v0.1 layout; printable spelling per Q12; phase read as (opens, closes) through a table, so either numbering works (note §3.6, Q10).
- **Gated by:** X06 overflow rule (D-09), the `wire.type` choice, versioning in the first field (G4).
- **Tests:** v0.1 vectors V01–V10 decode; X01–X08 refuse as specified; property test: decode(encode(h)) = h for all valid h; every single-character corruption of an extended header is caught.
- **Exit:** all published vectors pass in two implementations.

### WP05 Entry model and text spelling (L3)
- **Purpose:** the structured entry and its plain-text form.
- **Depends:** WP01, WP04.
- **Deliverables:** role set and role order (kernel slots); quantity parsing with unit symbols before or after the amount (`120 EUR`, `€120`, `5 kg`, `3h`), producing (dec, unit name); `cites`, `source`, `for`; absence per role.
- **Tests:** a unit-symbol corpus (prefix, suffix, glued, spaced, multi-character); decimal edge cases (scale, sign, leading zeros refused); missing versus absent-by-code.
- **Exit:** text spelling ⇄ structured entry ⇄ canonical bytes round-trips.

### WP06 Symbol table and births (L4)
- **Purpose:** resolve names; births by first mention (note §2.1, §6, §10).
- **Depends:** WP05.
- **Deliverables:** append-only table name → id (dense, birth ordinal) and id → Symbol; provisional births (discarded on refusal); role defaults; principals self-owned; back-references by id or birth position; per-segment birth lists.
- **Method:** a miss during resolution is the birth; no separate existence check.
- **Tests:** births are deterministic across replays; refused entries create nothing; strict-mode policies refuse instead of birthing; back-references resolve to the same id as names.
- **Exit:** replaying any log twice gives an identical symbol table hash.

### WP07 State containers (L5)
- **Purpose:** the six containers with their algebra (`mathematics.md` §5).
- **Depends:** WP06.
- **Deliverables:** Struct (membership intervals; single-place rule for resources); Reg (last-writer-wins map with ⊥ and `withdrawn` distinct); Auth (grant store); Books (posted, reserved, issuer, outside); Open (live establishments and pending items); Sym (from WP06). Each has: apply-delta, undo-delta, root hash, segment summary. Struct, Reg and Books are split into **authoritative** and **observed** partitions by F (note §3.5).
- **Tests:** composing segment summaries in any grouping equals sequential application (associativity); Books summaries in any order equal (commutativity); ⊥ is never confused with 0 or withdrawn.
- **Exit:** state root hash is identical across implementations after every conformance log.

### WP08 Derivation, actor and affected party (L6)
- **Purpose:** F, S, O and c (note §2).
- **Depends:** WP07.
- **Deliverables:** `actor(e)`, `affected(e)` per relation; `F`, `S`, `O`; assembling c; the stored-versus-derived check when 7 bits are stored.
- **Tests:** a table-driven suite covering every (R, role pattern, owner relation, kind class, source presence) combination; the 75-entry corpus re-read with the mismatch report (feeds WP21).
- **Exit:** totality: every admitted entry gets F, S, O, or a stated refusal code.

### WP09 Laws and citation checks (L6)
- **Purpose:** the bit laws and the use-once rule (note §3).
- **Depends:** WP08.
- **Deliverables:** μ, ν, σ; undo and settle checks; begin/end pairing (end cites an in-progress begin with the same c, and uses it up); Open-items consumption, including in-progress items; refusal codes for each failure.
- **Tests:** property tests over all 128 values (involution, idempotence, commuting); scenario tests: double settle, double reverse, undo of the wrong type, counterparty settle with ⊕8, settle by the same actor without ⊕8.
- **Exit:** no sequence of entries can consume an open item twice (fuzzed).

### WP09b Evidence links (L6)
- **Purpose:** links between different acts (note §3.7).
- **Depends:** WP09, WP16 (the per-position header summary).
- **Deliverables:** the six kinds (records, actuates, anticipates, realises, senses, under); a written contract per kind (required roles, bit constraint, used-up rule); the per-position summary of header bytes plus used flags; refusal codes; the evidence graph as an index for views (audit trails, "what supports this balance").
- **Tests:** a reported line can be recorded into a book only once; an outcome can't be recorded for an intent twice; a forecast can't cite a pending line as a fact; senses and under add no work beyond g_F and g_O; evidence links never use up targets unless their kind says so; the drift filter (c ⊕ 64) pairs frame and world lines without any link.
- **Exit:** reconciliation of a bank-statement feed and a meter feed runs end to end, with every accepted line traceable to its observation.

### WP10 Guards (L6)
- **Purpose:** the conjunction of guards in fixed order (note §5).
- **Depends:** WP09, WP13 for g_O.
- **Deliverables:** g_F, g_S, g_R, g_D, g_M, g_O, record-right, policy; a stable refusal code table; a "why" explanation per refusal; the rule that packs only add conditions.
- **Tests:** one positive and one negative test per guard per relation; ordering tests (the first failing guard is the one reported); policy packs cannot weaken a kernel guard.
- **Exit:** every refusal in the conformance suite has the expected code.

### WP11 Effects (L6)
- **Purpose:** the four operations behind the relations, each with its law (note §3.4, mathematics §5.5): enclose (in), call (is), cross (to), self-application (may).
- **Depends:** WP10.
- **Deliverables:**
  - `in`: open or close membership; resources move atomically between places.
  - `is`: set, replace or withdraw a property.
  - `may`: add or close a grant.
  - `to`: post both legs, or reserve (M = 1), or invert a cited entry (D = 1); `outside:<unit>` books; issuer books.
  - All relations: update Open-items.
- **Tests:** the four effect laws as property tests; conservation (sum of all books per unit = 0 after every frame entry); `available = posted − reserved` never below zero for non-issuer, non-outside books; a hold followed by post, void or timeout leaves the correct balances.
- **Exit:** conservation holds over fuzzed logs of 10⁶ transfers.

### WP12 Pipeline, batches and log store (L7)
- **Purpose:** the ten-step pipeline and durable storage (note §4).
- **Depends:** WP03–WP11.
- **Deliverables:** `step(state, entry)`; atomic batches (each entry typed against the state before the batch, unless the owner decides otherwise); refusal receipts with sticky retries (same digest → same receipt); segment management; `open` = replay through the pipeline; crash recovery (a torn final line is detected and truncated, never half-applied).
- **Tests:** replay = submission (metamorphic test); kill-and-restart at random points; v1 retry semantics.
- **Trace and pacing (round 8):** every pipeline step emits a trace event; a step-by-step runner advances one event when told to. Test: a paced run and an unpaced run reach identical state.
- **Exit:** a log written by one implementation opens with identical state in the other.

### WP13 Authority closure (L8)
- **Purpose:** may-paths, attenuation and revocation (note §3.3, §5).
- **Depends:** WP07.
- **Deliverables:** reference semantics = Reader A (finite relational closure, positive rules plus stratified negation); goal-directed evaluation (magic sets or tabling) for per-query cost; incremental maintenance that handles REVOKE (delete-and-rederive or counting); Reader B kept as a comparison machine; the D2 (branching delegation) and D5 (seeded bad edge) probes from the discriminator.
- **Tests:** A and B agree on all forest-shaped probes; A admits branching delegation; incremental results = full recomputation after every entry; seeded bad edges cannot exist because `open` replays through admission.
- **Exit:** per-query cost within budget (§7) at 10⁵ grants.

### WP14 Genesis, setup and policies (L7, L9)
- **Purpose:** the opening of a log (note §12).
- **Depends:** WP12.
- **Deliverables:** GENESIS (atomic; first and only; roots; clock; timezone; seed hash; policy hashes); the setup-policy registry with defaults and strict values; "policies only tighten"; the readiness predicate per principal; the `stream init` flow with a root name and a public key (ed25519), and named-trust logs labelled as such.
- **Tests:** the conformance vectors from prep file 05 (first entry not GENESIS; second GENESIS; recorder not a root; seed mismatch; empty roots; broken seal chain together with a genesis failure); every strict-mode setting refuses what it should.
- **Exit:** a two-line log is valid and lets a root write at once; strict-mode logs refuse births.

### WP15 Packs (L9)
- **Purpose:** BIND and pack content.
- **Depends:** WP14.
- **Deliverables:** pack format and hashing (`blobs/<sha256>`); one BIND line per pack; conflict rules (identical redeclaration accepted, conflicting refused); kinds with declared class; units with dimension, aliases (`€` = `EUR`) and conversions; policy packs; label packs.
- **Tests:** binding a pack twice; conflicting packs; a pack that tries to loosen a policy (refused); aliases resolve to one symbol id.
- **Exit:** existing `packs/` content loads, or a conversion note says what changes.

### WP16 Indexes, lenses and checkpoints (L11)
- **Purpose:** fast reading with no scans (note §10).
- **Depends:** WP12.
- **Deliverables:** posting lists by c, kind, owner, unit, boundary and principal; header-only filters; a running-total structure for balances at any position (Fenwick tree or a per-segment prefix); checkpoints at seals with root hashes; cold rebuild = replay.
- **Tests:** an index equals a brute-force recomputation on random logs; a restart from a checkpoint gives the same state as a full replay.
- **Exit:** budgets in §7 met at 10⁷ entries.

### WP17 Seed language (L10)
- **Purpose:** the unfolding kernel (note 15's eight forms).
- **Depends:** WP13, WP16.
- **Deliverables:** relation, rule, action, activate, invoke, fresh, emit, retire; the three kinds of state (definitions K, base facts B, derived closure C); termination under positive rules plus stratified negation over each entry's own roles; the activation dialogue (propose → check → record → activate → invoke); the seed text v0.1 and the canonical bootstrap transcript (L:1–L:16), run in both readers.
- **Tests:** the bootstrap transcript passes in A and B; refusal of a definition that uses an inactive rule; closure terminates on adversarial rule sets within the step limit.
- **Exit:** a seed-built log and a descriptor-built log give the same state for the shared transcript.

### WP18 The 128-position table (L9)
- **Purpose:** positions as data, names as a label pack.
- **Depends:** WP03, WP15.
- **Deliverables:**
  1. **Position registry:** a data file with 128 rows (c, the seven bits, mirror c⊕1, fact twin c−16 for pending cells, view c⊕8, cell status: named / weak / empty / invalid). Generated, never hand-typed.
  2. **Label pack:** verb names per cell from `verb-table-128-fresh.md`, with the owner's review edits (the HTML review export), hashed separately so renaming never changes K.
  3. **Naming checks:** every named cell's mirror is named as its undo; every pending cell's twin is named as its outcome; no two cells share a name; v1 verbs map to their cells.
  4. **Earning tests:** for every named cell, one fixture showing the calculable consequence that distinguishes it from its nearest neighbour (note 19 §7). Cells without a fixture are marked weak.
  5. **Empty and invalid cells:** a position may be empty (allowed, no name) or invalid (an entry there is refused, with a code). Fact-forms (c, phase) are checked per cell: the kernel allows all 512, and the workbook may mark individual cells invalid.
  6. **Phase names:** optional phase-specific names in the label pack (where ZAKO's 13 phase-variant verbs go).
- **Tests:** registry generation is deterministic; the label pack passes the naming checks; every v1 conformance entry maps to a cell.
- **Exit:** the owner has accepted a label pack version; empty and invalid cells are marked.

### WP19 Notifications and other views (L13)
- **Purpose:** views computed from bits and roles (note §9.1).
- **Depends:** WP16.
- **Deliverables:** a notification feed per principal (inform, awaiting response, undone, answered, reported from outside); balances; boards (membership); timelines (phase); drift (frame·is against world·is on one property); a refusal explorer.
- **Tests:** each notification class is produced by exactly the bit patterns specified.
- **Exit:** a demo application shows all five notification classes from a scripted log.

### WP19b Glyph view and the activation window (L13, later)
- **Purpose:** T5 rendering (`glyph-primitives.md`) and, later, the kernel activation window (note §21).
- **Depends:** WP12 trace, WP18 label pack (roots, inflections, idioms).
- **Deliverables:** T5 renderer with three densities and ASCII fallbacks; font tests; later, the window, driven 1:1 by trace events and able to pace the kernel.
- **Exit:** every conformance vector renders in compact T5 identically across implementations.

### WP20 Interfaces (L12)
- **Purpose:** how people and services use the system.
- **Depends:** WP12, WP14.
- **Deliverables:** CLI (`init`, `append`, `batch`, `open`, `verify`, `show`, `explain <pos>`, `why-refused <digest>`, `index rebuild`, `transcript`); a library API mirroring the pipeline; a text spelling for entries; a service endpoint for submissions with idempotent retries.
- **Exit:** the v1 README quick-start works against v0.1b with documented differences.

### WP21 Migration from v1
- **Purpose:** v1 logs under v0.1b.
- **Depends:** WP08, WP18.
- **Deliverables:** the v1 verb (phase << 6 | code) → (R, D, M, phase) table; a converter; a mismatch report wherever the derived F/S/O disagree with the verb's implied ones (lemmas L2, L3); the reconciliation of the three control-character definitions and the seal-code discrepancies (COMMIT 0x14 vs 0x15, seal 0x01 vs 0x02); or, if the owner chooses, the rule "v1 logs stay under v1".
- **Gated by:** Stage H (owner).
- **Exit:** every v1 conformance log either converts with a clean report or is refused with a stated reason.

### WP22 Conformance suite
- **Purpose:** the shared truth for every implementation.
- **Depends:** all WPs.
- **Deliverables:** valid and invalid vectors per WP; the corpus (75 entries) extended with counterexample entries (note: Phase 2 of the work plan); golden logs with expected state hashes; the bootstrap transcript; an expected-refusal table.
- **Exit:** two implementations agree on every vector.

### WP23 Performance and limits
- **Purpose:** budgets (§7) measured, not assumed.
- **Deliverables:** benchmarks at 10⁴, 10⁶ and 10⁷ entries; step limits for closure and rule evaluation; size limits (line length, roles, pack size); a regression gate in CI.

### WP24 Security
- **Purpose:** trust and abuse resistance.
- **Deliverables:** ed25519 keys for roots and principals (the private key never in the log); signature checks for recorders; bounded work per entry (no entry can force unbounded closure work); refusal of oversized or deeply nested input; a dependency review of the hash and signature libraries.

### WP25 Documentation and release
- **Deliverables:** the v0.1b specification text (from the master note once decided); a reader's guide; companion documents updated; release notes produced from the record (labs spec §15); freeze-gate status.

---

## 4. Dependency graph

```
WP01 → WP02 → WP03 ─────────────────────────────┐
  │                                              │
  └→ WP04 → WP05 → WP06 → WP07 → WP08 → WP09 → WP09b → WP10 → WP11 → WP12 → WP14 → WP15 → WP18
                            │                    ↑                   │        │
                            └──────→ WP13 ───────┘                   ├→ WP16 → WP17
                                                                     ├→ WP19
                                                                     ├→ WP20
                                                                     └→ WP21 (needs WP18)
WP22, WP23, WP24 run alongside from WP04 onward; WP25 closes.
```

---

## 5. Milestones

| M | Name | WPs | Exit |
|---|---|---|---|
| M0 | Groundwork | — | repo layout, CI, vector format, decisions in §9 recorded as parameters |
| M1 | v1 byte parity | 01, 02 | all six v1 conformance cases match the Rust kernel |
| M2 | Kernel as data | 03 | identical K and bootstrap transcript in two implementations |
| M3 | Header | 04, 05 | v0.1 vectors pass; v0.1b type field behind `wire.type` |
| M4 | Names and state | 06, 07 | identical symbol and state roots across replays |
| M5 | Core for `in` and `is` | 08–11 (in, is) | derivation, laws, guards, effects for membership and properties |
| M6 | Books | 11 (to) | transfers, holds, reversals, intake, issuers; conservation fuzzed |
| M7 | Authority | 13, 10 (g_O), 11 (may) | grants, mandates, delegation; A/B probes |
| M8 | A working log | 12, 14 | genesis, setup policies, strict modes, open = replay, crash recovery |
| M9 | Packs and the table | 15, 18 | packs load; label pack v1 passes naming checks |
| M10 | Fast reading | 16 | indexes and checkpoints within budget |
| M11 | Seed | 17 | bootstrap transcript runs in both readers |
| M12 | Use | 19, 20 | CLI, API, notifications demo |
| M13 | Migration | 21 | v1 logs convert or are refused with reasons |
| M14 | Second implementation | 22 | full agreement; freeze gates G1–G5 recorded |
| M15 | Release | 23–25 | performance and security gates; Version Alpha with release notes |

---

## 6. Testing strategy

| Layer | Kind of test |
|---|---|
| All | unit tests per function; vectors in a shared, language-neutral format (JSON lines: input, expected output or refusal code) |
| Bit laws | exhaustive over 128 values |
| Codec | property round-trips; fuzzing; corruption detection |
| Core | table-driven guard and effect tests; scenario scripts |
| State | algebraic property tests (associativity, commutativity where claimed) |
| Pipeline | metamorphic: replay = submission; crash and restart |
| Authority | differential A vs B; incremental vs full recomputation |
| Whole system | golden logs with expected state roots; differential testing between implementations; long fuzz runs on random valid and invalid logs |

---

## 7. Performance budgets (targets, to be measured in WP23)

| Operation | Target |
|---|---|
| Header decode and filter | O(1); about 10⁸ headers/s in a compiled implementation |
| Name resolution | O(1) expected per name (one hash, one probe) |
| Birth | O(1) amortised |
| Derivation of F, S, O | O(1) after resolution |
| Laws | O(1): one or two bit operations plus one set lookup |
| Guards except g_O | O(1) |
| g_O (authority path) | O(depth) on forest-shaped data; O(V + E) worst case with goal-directed evaluation |
| Effect and commit | O(roles) |
| Balance at any position | O(log n) |
| Restart | O(size of one segment) from the latest checkpoint |
| Cold rebuild | O(n), once |

---

## 8. Security outline

- Roots are supplied trust (a public key, or a name labelled "named trust"). Nothing in the log can create a root after GENESIS.
- Every recorder's line is signed or arrives over an authenticated channel; signatures are checked before the pipeline runs.
- Bounded work per entry: closure and rule evaluation run under a step limit; exceeding it is a refusal, never a stall.
- Inputs are bounded: line length, role count, pack size and nesting depth.
- Secrets never enter the log, a pack, a refusal reason or an index.

---

## 9. Decisions that gate work

| Decision | Gates | Where |
|---|---|---|
| F, S, O meanings | WP08 onward | note §15 Q1 |
| Class rule and intake from outside | WP06, WP11 | note §15 Q2 |
| Trait set | WP06, WP19 | note §15 Q3 |
| Ownership forms | WP10, WP14 | note §15 Q4 |
| `wire.type` (6 bits or 7 checked) | WP04 | note §15 Q5 |
| Batch typing rule | WP12 | note §15 Q6 |
| `resource.second-place` | WP10 | note §15 Q7 |
| X06 delta overflow; versioning (G4, G5) | WP04 | D-09 |
| ACT end reading (D-02) | WP18, WP21 | D-02 |
| Migration of v1 logs (Stage H) | WP21 | Stage H |
| Label pack version | WP18 exit | owner review of the 128 table |
| Licence | WP25 | release blocker |

---

## 10. Risks

| Risk | Mitigation |
|---|---|
| Derived bits disagree with existing data | WP21's mismatch report makes every disagreement visible before migration |
| Authority closure is too slow at scale | goal-directed evaluation; measured in WP23; Reader B kept as a fallback for forest-only deployments |
| Births by first mention create clutter from typos | aliases in packs; strict mode per deployment; a "rename" view (a new name declared equal to an old id) |
| Two implementations drift | shared vectors; differential tests in CI on every change |
| Scope grows in every direction | each WP's exit is fixed; one milestone at a time |

---

## Appendix A: approach in assembly

Use assembly only where measurement shows it pays, behind a C ABI. Keep a portable C fallback for every routine.

- **Good fits:** the header alphabet codec (table lookups and shifts); bit-field extraction and the law checks (single instructions: `xor`, `and`, `shr`); SHA-256 through the CPU's extensions (x86 SHA-NI, ARMv8 crypto) or a vectorised multi-buffer form for seal verification; header-only filtering over a block of headers with SIMD compares (AVX2 or NEON), producing a bitmap of matching lines.
- **Poor fits:** parsing, symbol tables, the closure, policies. Write those in C.
- **Practice:** pick the targets (x86-64 System V and AArch64) and the assembler (NASM, or GAS syntax). No heap allocation and no global state in assembly routines; the caller passes buffers. Constant-time handling is not needed (no secrets are processed), but determinism is: no floating point. Test each routine against the C fallback on every vector and on random input.

## Appendix B: approach in C

A good fit for the fast second implementation, and for embedding in other systems.

- **Language and build:** C17, `-std=c17 -Wall -Wextra -Werror`, with sanitizers (address, undefined) in CI; `stdint.h` fixed-width types everywhere; no undefined behaviour (no signed overflow, no type punning outside `memcpy`).
- **Memory:** arena allocators per segment and per batch; the symbol table as an open-addressing hash map plus a growable array; no allocation inside the pure core beyond the arena handed to it.
- **Numbers:** quantities as 128-bit scaled integers (two `uint64_t`, or `__int128` where available) with a declared scale per unit; overflow is a refusal.
- **Errors:** functions return a status code; refusal codes are an `enum` shared with the vector format.
- **Hashing and signatures:** a vetted library (for example libsodium for ed25519) and a small, tested SHA-256 (or the platform's).
- **Testing:** a small test framework (Unity or Criterion); libFuzzer or AFL++ harnesses for the codec, canonical parser and pipeline; differential tests against the Python reference through the shared vector files.
- **Structure:** one header file per layer; the pure core in its own translation units with no I/O.

## Appendix C: approach in Python

The reference implementation and the oracle for differential tests.

- **Version and style:** a current CPython 3; standard library only for the core (`hashlib`, `json`, `decimal`, `dataclasses`, `enum`); type hints throughout, checked with a type checker.
- **Clarity over speed:** frozen dataclasses for records; pure functions `step(state, entry) -> (state, result)`; state as immutable maps (or copy-on-write dictionaries) so earlier states stay available for debugging.
- **Numbers:** `decimal.Decimal` with a fixed context; never `float`.
- **Testing:** `unittest` (as the repo already uses) plus Hypothesis for property tests (bit laws, codec round-trips, algebraic laws, conservation); the shared vector files as the source of expected results.
- **Role:** generates the position registry (WP18), the bootstrap transcript (WP03) and golden logs (WP22). Every other implementation is checked against it.
- **Running untrusted inputs:** run with `-I` and keep fixtures in their own directories, as the repo's lab rules already require.

## Appendix D: the existing Rust kernel

The v1 kernel in `crates/` (21 tests, 6 conformance cases) stays as it is: the reference for v1 logs. Its canonical form, seals and chain code are candidates for reuse in WP01–WP02 because the rules are unchanged. A Rust second implementation of v0.1b would follow Appendix B's structure, with `#![forbid(unsafe_code)]` in the core. The choice of language for the second implementation is an owner decision.
