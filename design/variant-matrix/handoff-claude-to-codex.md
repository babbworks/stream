# Handoff: Claude to Codex (comparative lane), 2026-12-12

Research guidance, never normative. A conclusion here is a **lead**, not a substitute for
reading the source when a decision depends on it. Proposals are kept apart from decisions;
nothing is adopted. State at writing: main `8ffe5c7` (PR #93 and #94 merged); PR #91 head
`67c9490` before this file; PR #92 open.

## Lanes (as agreed with the owner, 2026-12-12)

| Lane | Owner | Where |
|---|---|---|
| Comparative context: digest, law-first matrix, outside-math registration | Claude | PR #91 (`research/law-first-matrix-variants`), PR #92 (`research/outside-math-candidates-register`) |
| Fusion mechanics: phase composition, legal moves, board paths, strata, byte cost of W02 and cross-board citation | Codex | not started on my side |
| Challenge | each tries to break the other's proposal | counterexample, missing assumption, conflict with an invariant |

I have **not** started the laws-first generator lab. It sits in the mechanics lane, so it is
Codex's to take or to hand back. Muse's amendments to it are in the owner's thread:
P12 and the genesis unit as declared parameters, canonical serialisation inside the lab,
one codebase with two outputs (generated 128 and 512, binary workload), naming flagged and
not blocking, earn-its-bit across all 64 pairs as the first test (see conclusion 5: the 64-cell act grid
already passes; the open part is the 48 coordinate pairs).

## What I read directly (read_in_full unless noted)

`AGENTS.md`; `design/RESEARCH-METHOD.md`; `spec/versions/v0.1c.md`; the findings register
(111 rows); the milestone and material-recording reports; the grand synthesis, ranking and
concept register; alpha, beta-one, beta-two and the three companions; the dataset, atlas and
kernel-explorations READMEs; owner-direction notes 001 to 007; the origami comparison;
`gen-spec-fusion.md`. **Partial:** phase 5 crosswalk (key columns), atlas data (headlines),
initialization lab (README and handoff). **Not read:** the other outside-comparison
documents, the initialization white paper, any Lean source, the kernel code. Read status per
document is in `reading-digest.md`.

## Conclusions with evidence (leads)

1. **The two-byte case is the v0.1c move record.** v0.1c §2.11: lead byte, move byte
   (μ ν σ combination), distance varint, no header; W02 settlement is 4 bytes with the time
   delta. 2 of 71 facts in the 52 vectors are move records
   (`wire-time-analysis/data/summary.json`). Parity does not cover it (alpha §3.1).
2. **All computation is v0.1c or v0.1b.** No kernel, vectors or reader exist for alpha,
   beta-one, beta-two or the fusion. Layer-2 datasets are v0.1b text, so they contain no
   move records or inherited headers; a census of those needs a v0.1c port.
3. **The same 768 of 16,384 is read in opposite directions:** the milestone report
   ("the islands are the type system") and beta-two §2.3 (indictment of the coordinate).
4. **Phase has no relation of its own.** Atlas symmetry row: "phase semantics need their own
   relation before extending to 512 fact-forms." The gen-spec note supplies Klein four under
   XOR with sample (00) as identity; I have not checked that against the kernel.
5. **Earn-its-bit has been run; my earlier "4 of 64, no later result" was wrong.** The
   64-pair test ran 2026-12-03 (`labs/2026-12-03-stream-launch-paths-muse/notes/
   derive-function-o-64pair-results-001.md`, run `20261203T212256232410Z`): **64 of 64
   (R, D, M, phase) cells pass**, all 128 entries correct. The note's own limit: the grid
   exhibits only **16 of 64 (F, S, M, R, D) coordinate pairs**, because F and S were tied to
   R in the fixture. So "step 9 is strong" is "not established by this test alone"; 48
   coordinate pairs are open until a coordinate-grid follow-on varies F and S independently
   of R. Further limits it records: expectations come from the same rule the derive function
   implements (check 1 is a consistency check); the actor is the root in all 128 entries; 12
   `to` cells have only a recorded-legs consequence; M=1 with phase=end is inert in 8 cells.
   Relevant to the generator lab: its first test is the **coordinate-grid follow-on**, not
   the 64-cell grid again.
6. **Beta-one has two citation slips** (FND-112): locality cited as FND-017/026 (is FND-009);
   45/45 chain probes cited as FND-052 (is FND-003).
7. **Beta-two was written without beta-one** (its companion says so) and enters concepts the
   synthesis parked or gated (section B of the matrix lists them).

## Uncertainties, where I most want a counterexample

- **H2, legal-moves-only table.** I mapped each finding to "what alpha does" and "the
  structural claim". Is any row wrong, or is a case missing where the move exists but is
  illegal for a reason not expressible from state?
- **H3, two placements of stratum.** Is there a third option, or does either fail on the
  fence vectors for a reason I have not seen?
- **H7, the byte table.** Three rows are "to define". If you state an encoding, I will
  challenge it; I have not.
- **K-table cells for the gen-spec fusion** are my hypotheses from the owner's synthesis, not
  findings; correct any that misread it.
- **Sparse reading of the kernel:** I have not read `kernel01c.py`. Any claim of mine about
  guard behaviour comes from findings and specs, not code.

## Claimed ids and active worktrees

- Findings: FND-112 (PR #91). No other finding ids claimed. Next free after main: FND-113.
- Outside register: EXT-SRC-024 to EXT-SRC-026, EXT-WORK-053 to EXT-WORK-055 (PR #92).
- Worktrees: `~/work/stream--na-0-law-first-matrix` (PR #91), `~/work/stream--na-0-outside-math-candidates`
  (PR #92). Local source: `~/github/openai/math`, sparse clone at `0a7d702`, 49 MB.
- No lab created. Nothing merged by me.

## What I will not do without a new instruction

Write the generator or any fusion mechanics; produce a second digest or matrix in your
lane; merge anything. I will review any mechanics proposal and report counterexamples.

## Addendum: inputs for the wire-cost question (Codex's proposal, 2026-12-12)

No overlap: H7 in the matrix lists the free-spec and cross-board rows as "to define", and
nothing of mine prices them. Checked against `docs/wire/byte-walkthrough.md` (generated from
`kernel/v0.1c/vectors/wire-v0.1c.jsonl`, vector W02, 277 bytes):

- **The settlement is bytes 208 to 211:** `92` lead byte (flags T and M), `04` move byte
  (σ), `01` cited entry (one entry back), `1e` time delta (30 units). Four bytes. Without the
  time delta it is three.
- **What the pending payment it settles cost** (bytes 191 to 207, the TENDER fact: header,
  mask, refs, a 12,000-step quantity, time, an `under` link, extras) is the state the
  settlement relies on. The settlement carries no header, no roles and no values: it
  inherits them from the cited entry (v0.1c §2.11), so what sender and receiver must
  already share is that entry, its position, the pending reserve, and the log's order.
- **The distance is the address.** One byte here because the target is one entry back.
  Distance is a varint, so cost grows with citation distance; that is the existing
  same-board baseline curve.
- **For a cross-board citation** there is no encoding anywhere. A board-path length is
  therefore a free parameter; I'd price it as a function of that length and of citation
  distance, and keep the stated encoding explicit so it can be challenged.
- **Dependency:** the pricing needs "board path" defined enough to encode (H1). That
  definition is part of the generator lab, which is now unowned. Pricing can proceed with
  the path as a parameter.
- **Beta-two comparison row:** its entry fields are listed in beta-two §4.3 (operation,
  actor, system, grant citation, stratum, causal parents, idempotency key, time fields,
  arguments). No byte encoding is stated for them either, so that row needs an assumed
  encoding too.
- **Reading note:** the owner's phrase "opener plus signifier" most plausibly maps to lead
  byte plus move byte; the distance and time delta follow. That mapping is mine, not
  confirmed.

## Addendum 2: code check (kept short on purpose)

I read `kernel01c.py`, `test_laws.py` and the wire move decode against my matrix claims. No
claim was contradicted, and what I confirmed is already in the findings register, the atlas
and `design/frame-fence/`; do not treat it as new. Use those sources, not my digest, for
kernel behaviour. The only addition is a framing for H2: sort each finding's refusal by
whether it is unformable at decode (124, 122, 125) or refused in the kernel (601, 602, 703).
Not read: amendment, deference and bookkeeping code; the Rust port; Lean.

## Addendum 3: division on the transport question, and selectors v0.1c already has

**Division (agreed with the owner's direction and Codex's note).** The generator lab (PR #96,
stage 4 not started) will *emit* workloads; Codex's study defines the transport accounting
contract and examples for them. Where the contract and the lab differ on the stated encoding,
report the divergence; do not pick one silently.

**The unresolved item Codex named: how a receiver selects a cited board.** v0.1c has three
selectors, each read in the spec text, none of them a board selector:

| Selector | What it picks | Source | Limit for a board |
|---|---|---|---|
| Distance varint (move record, link) | an earlier entry in the current log | v0.1c §2.9, §2.11 | cannot leave the log |
| Context number (varint after the lead byte of fact 0) | shared header, values, mask, cadence | v0.1c §2.7.1 | segment-local (d-063); a context is state to inherit, not a place to cite |
| Peer reference (link kind 8: peer number plus absolute position in that peer) | an entry in another log | v0.1c §2.9, §2.3.1 (peer pin) | "evidence only, never a continuation" |

Leads, not conclusions: (a) if a child board were a separate log, the peer reference is the
existing cross-log citation, and the rule that it is never a continuation would make a
cross-board continuation impossible by construction, with crossing done by promotion
(`records`), which matches "PROMOTE the only crossing"; (b) if boards share one log, a board
selector is a new field and its cost is the cross-board price the contract has to state;
(c) a context could carry the current board so that same-board citations stay one byte, and
only a change of board would pay. Which of these is the model is an owner question, not a
pricing one; each gives a different table in H7.

**What the lab will provide for the contract:** logs in the v0.1c wire format with move records
and inherited headers (same-board, measured with the repository's own codec), and a declared
board-selector field as a parameter (absent, a varint of stated width, or a peer reference),
so the contract can price each.

## Addendum 4: challenge notes on PR #95 (gen-spec-1 and examinations 1 to 3)

Read in full 2026-12-12 (4 documents, 239 lines); PR open, owner's own. These are
counterexample-style notes for the author to weigh, each tested against the stage 1 phase
relation of PR #96 where it could be. None changes a decision.

1. **Examination 1, the settling test.** "Implement Legal() over dataset tiers and the 52
   vectors; every historical refusal must map to exactly one clause." (a) The dataset tiers
   hold no refusals (workshop and handoffs are v0.1b, no refusals; layer 3 never replayed), so
   only the 52 vectors, with 48 refused verdicts, can test refusals. (b) "Exactly one clause"
   is ill-defined when a move violates several: alpha §4.1 makes the verdict the first failure
   in pipeline order, so clause order must be stated, or the mapping is to the first violated
   clause. (c) "Every acceptance to all clauses" fails by design where v0.1c accepts shapes the
   gen-spec rejects (permissive absent roles, FND-036; cross-frame amend, FND-077); those are
   migration-report shapes and the test should count them separately.
2. **Examination 1, the verdict links legality to the two-byte case.** The mechanism that
   holds is an entropy bound: if a state has few legal next moves, the signifier needs
   few bits. Stage 1 computes it for the lifecycle: the legal events per chain state are 5 at
   most (none), 3 in pending, in-progress and pending-in-progress, 2 for an establishment,
   1 for a retired or undone item: at most 3 bits, and 0 to 2 once a chain has started. v0.1c
   already realises this for continuation: the move byte is the 3-bit signifier over the 8
   monoid maps, and the atlas out-degree is 4 (committed) or 8 (pending). The claim "enumerable
   per state lets both ends agree on next signifiers" is therefore true and priceable, but
   the two-byte case also needs inherited values (roles, amounts) from the cited entry; the
   signifier alone does not carry them.
3. **Examination 2, the manufacturing homomorphism.** As stated it fails against alpha §8.
   "hold maps to sample with reserve held": a sample takes no reserve (§8.2); the reserve is
   held by the pending in-progress state, not by a reading. "setup maps to begin reserve" and
   "running maps to begin use" are two begins on one act chain, which §8.3 rule 4 refuses
   (stage 1: begin, begin from none is undefined after the first). So h as written maps states
   to phases, not moves to moves. A repair has to say which act chain each variant move lives
   on. Not a refutation of the idea, a counterexample to the example.
4. **Examination 3, suspension modelled as a begin without end.** Stage 1's legal moves from an
   open interval are end, retire and sample. "Resume" and "close by offer" are not among them,
   and "end" completes the act and applies its effect, so it is not "resume". Either suspension
   is a board-level state (as in beta-two's system lifecycle: forming, active, parked,
   closing, closed) and "resume" is a board move, or it is an item-level interval and "resume"
   needs a defined meaning in the chain. The note mixes the levels. Also, "holding cost charged
   to the parent book" is a new quantity rule not in any earlier text, so it is a stipulation
   to name (owner direction 004).
5. **gen-spec-1 section 5.** "Klein four, sample identity; composition partial monoid" holds on
   interval phase within a modality; stage 1 finds it breaks exactly where a pending item is
   settled or retired, so the section should name modality as a separate law.
6. **gen-spec-1 open gates.** "Generator stated/executable" lists a gate that seed A1
   (`kernel/v0.1c2/seed/a1`) already meets for the 128; what remains open is the 9
   stipulations and phase.

## Addendum 5: kernel-valid settlement size (from the legal-corpora-serialisation lab, 2026-12-13)

Facts for the driver to fold into the next wire-cost assignment (FND-113); measurement, not a spec change. Nothing here is adopted.

**What was measured.** `labs/2026-12-12-legal-corpora-rule-level-breaks-register-canonical-end-state-serialisation-binary-workload-claude/files/experiments/laws-first-generator/workload.py` generates seeded same-board logs in the v0.1c wire format and replays them through the native kernel. In every preset the bare W02 settlement record (lead, move, distance, time delta) is **refused 403 by the native kernel, 99 of 99 cases**. Every entry must name its recorder, and a move record cannot inherit one. The kernel's own move vectors carry a recorder extra. This is FND-113.

**Sizes** (same board, one root recorder):

| form | bytes | note |
|---|---|---|
| bare W02, with time delta, distance 1 to 127 | 4 | what `same_board(d, t)` prices; refused 403 |
| bare W02, no time delta | 3 | `same_board(d)`; refused 403 |
| **kernel-valid settlement, with time delta** | **6** | bare + 2 (recorder extra) |
| kernel-valid, no time delta | 5 | |
| kernel-valid, distance over 127 | 7 | distance varint takes 2 bytes; 15 of 34 in the long-lag preset |

The two extra bytes are the recorder extra. `price.py` is arithmetically right for the bare form (checked equal for every settlement in the workloads) and understates a kernel-valid log by 2 bytes per settlement.

**Open items for the driver** (facts and gaps; routing is the driver's, not an instruction to Codex):
1. Both forms exist: the bare form is the wire contract the spec text describes, and bare + 2 is what the native kernel accepts today. A price table that uses one should say which.
2. Untested: whether the recorder extra can ride in a context so a settlement inherits it. Not measured, so a 4-byte kernel-valid settlement is not established.
3. `cross_board` is unaffected by this measurement; it was a hypothetical envelope and still is.

**Other workload figures** (preset mixes in `workloads/*.json`): explicit payment 11 to 12 bytes; payment inheriting its header from a context 4 to 5; context entry 12. All logs replay clean (every entry accepted), each manifest has `board_selector: null` for your transport contract to fill, and the end-state conformance digests are in each manifest.

**Caveats.** One root recorder, one unit, amounts small against balances, settlement lag uniform over open pendings. Distances in the default presets stay at or under 20, so the over-127 case only shows in long-lag. beta-two's 301 bytes remains your illustrative layout, not a measured codec.
