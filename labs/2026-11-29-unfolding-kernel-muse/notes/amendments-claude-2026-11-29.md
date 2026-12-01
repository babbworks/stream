# Amendments to the STREAM Work Plan — Claude's review, 2026-11-29

**Status:** APPENDIX — PROPOSED, not decided. Nothing here changes the plan file
(`stream-work-plan.md`, 276 lines, prepared 2026-11-29). Each amendment below is
recorded with a verification verdict against the plan file and the source reports.
Morgen decides each one; until he does, the plan stands as written.

**Source of the amendments:** two replies from Claude (a second agent on Morgen's
other machines), 2026-11-29 ~13:08 EST. Caveat from Claude himself: his local
checkout at `~/github/stream` stops at PR #1 while the plan refers to main
`ccecd0d` / PR #9, and the `~/workspace/...` sources the plan cites are on this
VM, not his machine — so he checked the plan's reasoning **against itself**, not
against the repos. Verdicts below were re-checked on this VM against the plan
file and the source reports where a check was possible.

**How to read the verdicts:** CHECKS OUT — the claim is supported by the cited
evidence; PARTIALLY — supported in substance, with a qualification or a gap
named; DOES NOT CHECK OUT — the claim fails against the evidence (none so far,
but the slot is kept honest). A verdict of CHECKS OUT on a *proposal* means the
proposal is sound and consistent with the evidence — it does not mean it is
adopted.

---

## Reply 1 — Plan review (8 points)

### R1-1. D-03 is really E1 vs E2; "6 bits + a verb table" is not a third option

**Amendment:** Drop the "6 bits + a verb table" phrasing. The plan's own lemmas
(L1: the same stored 6 bits can carry different F/S/O context bits; L4: context
bits are fixed per verb, 13/13) mean the verb table only works if the verb's
identity is stored in the record — and that verb ID is information the 6 bits
don't hold. "6 bits + a verb table" therefore stores 6 bits **plus a verb ID**,
which is no longer 6 bits. That is basically E1: v1's byte is already
`phase << 6 | code`, a verb code. Pick one of two honest options: **E2** (store
the full 7-bit coordinate — no derivation, no possible ambiguity, Stage C stops
being needed) or **E1 + a verb→coordinate table** (keep v1's verb byte, look the
coordinate up; bonus: Stage H becomes "apply the table", so a v1 log converts
deterministically for free). Either way, write down what replaces the Stage C
gate: the do-not list says "no Rust until Stages A–C pass", and Stage C has
failed as specified — if the gate is not redefined, the Rust work stays blocked
forever. Also: plan line 176 ("Stages A–C have passed in the Lab") contradicts
Q1. That is a bug in the plan.

**Verification — CHECKS OUT (two parts).**
- *The information argument:* confirmed verbatim in
  `DERIVE-CONTEXT-V2-REPORT.md`: L1 — two stored-6 groups carry mixed FSO
  (`(is,0,0,instant)` → `{000 CREATE, 101 NOTE}`; `(to,1,0,instant)` →
  `{001 ACK, 111 PAY}`); L4 — FSO constant per verb, 13/13 verbs. The verb
  table is keyed by verb, and the verb's identity must come from somewhere in
  the record; the 6 stored bits (R 2 + D 1 + M 1 + phase 2) do not contain it.
  The plan's Q9 already anticipates the consequence in its own hedge ("E3
  stays the Lab's working encoding *only if* D-03 is resolved as '6 bits + a
  verb table' (which changes what E3 means)"), so this amendment makes
  explicit what the plan already implies.
- *The line-176 bug:* confirmed. Phase 3, "Explicitly not done", says
  "Stages A–C have passed in the Lab, but the Rust rebuild is Phase 4's
  decision" — while Q1 records that Stage C found no `derive_context`
  function exists (best audit candidate 4/75) and v2 recovers 6/75. "Passed"
  is wrong for C. The do-not list ("do not rebuild the Rust kernel until
  Stages A–C pass") therefore names a gate that, as written, can never open.
  **This is a genuine bug in the plan file and should be corrected whether or
  not the E1/E2 choice is adopted.**

**What it would change in the plan:** D-03's two options become E2 vs
E1+table; the "6 bits + a verb table" recommendation is withdrawn; Phase 3's
"Explicitly not done" line is corrected; the do-not list's Stages A–C gate is
redefined (e.g. "until Stages A–B pass and the Stage C verdict is recorded
and acted on", or replaced by the E1/E2 decision).

### R1-2. The seed (Phase 3) doesn't need Phase 2 — split it, move it up

**Amendment:** Split Phase 3 into **3a (start now)**: seed text v0.1, the
transcript, the Stage A workbook — written against the full coordinate, with
direction mode and ACT end as named open parameters; and **3b (after Phase 2)**:
anything that depends on the wire spelling. The plan says the reference AST
keeps the full context, so the seed works at the level of meaning and wire form
is an encoding question below it. The plan's own "cheapest approval" (Phase 1 +
D-13) already breaks Phase 3's entry gate. This takes Phase 2 off the critical
path for the lofty goal.

**Verification — CHECKS OUT.** The plan's break-resistant scenario §1 states
the wire form is "the full 7-bit position + phase in the reference AST".
Phase 3's entry gate requires Phase 2's exit (stored form and direction
decided), yet the plan's closing line recommends approving "Phase 1 (backfill
the Lab) + D-13 (E + Stage A)" as the cheapest useful approval — D-13 is a
Phase 3 decision. The plan is internally inconsistent here: its own cheapest
path violates its own gate. The 3a/3b split resolves the inconsistency without
changing any decision.

**What it would change in the plan:** Phase 3 gains entry gate "Phase 1 exit"
for 3a (seed against the full coordinate, direction/ACT end as named open
parameters); 3b keeps the Phase 2 gate; the "How to answer" closing line stops
contradicting the phase gates.

### R1-3. D-01 can't settle while D-02 stays open — test both ACT-end readings

**Amendment:** Run the extended corpus as a 2×2 grid: {Option 9, D1b} × {ACT
end = IN pair, ACT end = TO flow}. Record D-01 as **conditional**, e.g.
"Option 9 if ACT end = X". For the header cost, pick the option the plan lists
but doesn't recommend: a **1-bit projection in the short header, with the full
mode in the extended header** — the only option that doesn't re-encode the
published v0.1 presets, and it doesn't clash with D-10 ("no v0.2 work").
Widening the header is v0.2 work.

**Verification — CHECKS OUT (proposal; the header-cost claim is structurally
sound, untested against the draft in full).** The plan's Q2 records the O4/O5
failure as invariant and Phase 2's exit gate requires "D-01 decided" — with
D-02 (ACT end) decided-undecided, no direction candidate can pass all five
observables, so the gate as written cannot be met unconditionally; a
conditional D-01 is the honest form. The header option is listed in the plan's
Phase 2 step 2 among the widening options. Structurally it fits Draft v0.1:
the short header already carries a 1-bit direction field and an
extended-follows bit, and the extended header (60 bits) exists precisely to
carry more — a 1-bit projection in the short header leaves the published
5-character presets (extended-follows = 0) byte-identical. Not yet verified:
whether the extended header's 60-bit budget has room for a 2-bit mode
alongside the absence codes, kind index, and check bits — that needs a
bit-budget check against the draft before adoption.

**What it would change in the plan:** Phase 2's exit gate becomes "D-01
decided, conditionally on D-02 if D-02 is still open"; the 2×2 grid becomes
the Phase 2 test design; the header-cost recommendation becomes the 1-bit
projection, with the bit-budget check as a named step.

### R1-4. D-05 and Q6 are the same gap — fix both in `open()`

**Amendment:** D-05 happens because data seeded by the test harness bypasses
admission; Q6's v1 gap is that `open()` doesn't verify. Make `open()` replay
every entry through admission: genesis rules, seals, depth checks. Then no fact
exists that didn't come through admission, and Reader A doesn't need an extra
depth check outside its rules — keeping the reference semantics clean. Also on
R4: A's 294 rule applications per `can` query come from recomputing everything
from scratch each time; **semi-naive evaluation plus keeping the derived
closure updated as entries are appended** is the standard Datalog fix — do it
before Phase 4, or the A-vs-B competition measures a naive A, not A's real
cost.

**Verification — CHECKS OUT (proposal; the `open()` extension goes beyond
what Q6 decided).** D-05's cause (harness-seeded `delegate(..., depth=99)`
honoured by A) and Q6's v1 gap (`open()` does not verify seals or call
`Entry::check()`) are the same structural hole: facts can exist that admission
never saw. The plan's Q6 already decides genesis-first/only **at `open`** for
the new reader — Claude's proposal extends that decided rule from genesis to
seals and depth, which is coherent with it but is an extension, not a
restatement; it needs its own decision. The R4 point is sound: the plan's own
R4 names "incremental closure or memoisation for A" as the work, and measuring
A naive against B in Phase 4 would bias the competition. Doing the evaluation
work before Phase 4 is an ordering improvement, not a new claim.

**What it would change in the plan:** D-05's recommended fix becomes
"replay-through-admission in `open()`" (replacing the query-time depth check
outside the rules); Q6's genesis rule is extended to seals/depth; an
evaluation-performance step (semi-naive + incremental closure) is added before
Phase 4.

### R1-5. Books key: use (boundary, kind); check the unit, don't key on it

**Amendment:** (boundary, unit, kind) correctly stops steel and aluminium being
summed, but it also splits one quantity into separate books if two entries
spell its unit differently (steel in kg vs t). Each kind declares its canonical
unit; the book key is **(boundary, kind)**; a `to` leg with a non-canonical
unit is refused. Minimal Books excludes conversions anyway, so this costs
nothing and removes the book-explosion risk.

**Verification — CHECKS OUT (proposal).** The plan's D-11 recommends
(boundary, unit, kind) precisely to stop the steel/aluminium sum (BKL-05),
and its Q5 names unit confusion as a risk. Claude's variant keeps that
protection (kind in the key) while removing the split-book failure mode the
plan's key introduces (kg vs t for the same kind). It is consistent with
Minimal Books (no conversions), since refusing a non-canonical unit is cheaper
than converting it. One open point the amendment doesn't settle: where the
canonical unit per kind is declared (the kind-definition table, presumably —
that table is a v2 input already) and what "refused" means for a leg that
arrives with a non-canonical unit (admission refusal vs fold refusal).

**What it would change in the plan:** D-11's book key becomes (boundary,
kind) with a per-kind canonical unit and a refusal rule for non-canonical
units; Q5's unit-confusion risk is reworded accordingly.

### R1-6. The publishing approval gate can be bypassed — OPEN ALTERNATIVE, NOT ADOPTED

**Amendment (Claude's proposal):** If the agent holds the Telegraph token and
can edit `queue.json`, it can write `approved_by` itself — "the publisher
refuses unapproved rows" isn't a gate against the very agent it's meant to
check. Propose instead: **approval = Morgen merging a PR** (the agent opens a
PR that sets rows to `queued`; Morgen's merge on master is the approval —
recorded, attributed, reviewed with git tools already in use). **Keep the token
off this VM**; the publisher runs only on the machine that already holds the
token (the plan says deb — Claude asks whether it now means tpad or the
Toughbook, given the hostname history). It publishes only approved rows from
master. That removes the D-15 token handover and risk R6 entirely, and "no
agent runs `post`" is enforced rather than promised. The feed is small: one
Liquid page, e.g. `stream/feed.xml` with `layout: null`, looping over
`site.data.telegraph.posts` filtered to `section == "stream"` — build it, not
the "link to the Notes page" fallback.

**Verification — PARTIALLY. The bypass observation is correct; the proposal
CONTRADICTS a decision Morgen has already made, and is recorded here as an
open alternative, NOT as adopted.**
- *The bypass:* correct as stated. Owner-only approval recorded in a file the
  publishing agent can write is not a check on that agent. The plan's Phase 6
  step 3 models the gate on "Only the owner changes a version or a state",
  but a queue file is not protected the way a git merge is.
- *The conflict:* Morgen decided 2026-11-29 12:51 EST that he **will provide
  the Telegraph token for Muse's usage here** (recorded in MEMORY.md and in
  the plan's D-15). Claude's "keep the token off this VM" directly contradicts
  that decided handover. It is a legitimate alternative — and arguably a
  stronger security posture — but it is **not** the decided route, and adopting
  it would mean reversing a decision Morgen made an hour before these replies
  arrived.
- *The hostname question* ("deb, or tpad, or the Toughbook?") is unverified
  speculation on Claude's part: the publishing research established the token
  is on deb at `~/.config/babb-home/telegraph.env`; no evidence in the record
  says it has moved. Do not treat the question as a fact.
- *Interaction with PR #25:* babb-home PR #25 (open, unmerged) already
  implements the queue + owner-only-approval mechanism the plan describes.
  Adopting Claude's merge-as-approval would require reworking that PR's
  approval mechanism, not just its docs.
- *The feed page:* the proposed `stream/feed.xml` (layout null, loop over
  `site.data.telegraph.posts` filtered to stream) is concrete and consistent
  with the research finding that `/feed.xml` (jekyll-feed, from `site.posts`)
  excludes Telegraph notes. Untested — no Liquid page has been built or
  rendered — but sound as a design.

**What it would change in the plan (if adopted):** D-15's token route becomes
"no token on this VM; publisher runs only on the token-holding machine";
Phase 6's approval gate becomes merge-as-approval; R6 is removed rather than
mitigated; the feed fallback ("Notes page is the feed") is dropped in favour
of the built feed page. **None of this is decided. Morgen would need to reverse
his 12:51 EST token decision explicitly for any of it to move.**

### R1-7. Move D-08 (issues) to just after Phase 1

**Amendment:** Phase 5 holds back the issues "so the record describes a settled
thing", but the 16 decisions in the plan are exactly what an issue tracker is
for. Per AGENTS.md, repo-owned records are the authority, so issues in
`babbworks/stream` fit. Do D-06 (new status) first so the labels exist, then
file D-01 to D-16 as issues and run Phases 2–4 from them.

**Verification — CHECKS OUT (ordering judgement, consistent with the plan's
own gates).** The plan's Phase 5 entry gate already says "none — this phase
can start in parallel with Phases 2–4"; its placement in Phase 5 rests on a
preference ("the plan prefers the kernel work to settle first"), not on a
dependency. Filing the decisions as issues early is consistent with that gate
and with the plan's own statement that repo-owned records are the authority.
D-06 first (so `status:new` labels exist) is a correct sequencing detail.

**What it would change in the plan:** D-08 (and D-06/D-07) move to a new
Phase 1b, immediately after the Lab backfill; Phases 2–4 then run from the
issue list; Phase 5 keeps the freeze gates and artifact harmonization.

### R1-8. D-12: name a cost you can measure now

**Amendment:** M4 ("honest total") can't be scored until the dependency
accounting exists, and Phase 3 only starts that accounting. Define M4
concretely now — e.g. **trusted lines of code + seed-text bytes + the number
of declared trust assumptions** — and report M1/M2/M5 against it from the
first draft.

**Verification — CHECKS OUT (proposal).** The plan's D-12 recommends M4 with
M1 as tie-breaker but never defines M4 measurably; Phase 3 "starts" the
dependency accounting that would let M4 be scored. Claude's definition is
concrete, computable from the first draft, and composed of things the plan
already counts (trusted size is measured for both readers; seed-text bytes is
M2; trust assumptions are the seed's declared premises). It does not change
any decision, only makes D-12 operational from the start.

**What it would change in the plan:** D-12 gains the concrete M4 definition;
Phase 3's dependency accounting becomes a measurement against that definition
from the first seed draft, rather than a new accounting started from scratch.

---

## Reply 2 — Docs review (8 points)

Claude read the three docs at `~/inbox/stream/` (on his machine):
`stream-128-positions.md`, `stream-genesis-from-nothing-to-something.md`,
`stream-kernel-how-a-log-builds-itself.md`. His summary of the design is
accurate as far as it goes (two kernels — built v1 vs aspired unfolding; 128
positions as 7 stipulated axes; the stipulated/derived/interpreted discipline;
masking as arithmetic; closure as positive Datalog). The eight points below
are where he pushes.

### R2-1. The 6-bit stored form fails on information content — two architectures

**Amendment:** The 6 stored bits are R(2) + D(1) + M(1) + phase(2), leaving
only 16 type cells. With 51 + 35 = 86 named positions, telling them apart
needs ⌈log₂ 86⌉ = 7 bits of type. The 3 missing bits can't be free; they have
to come from the payload (roles plus the Register). L1, where the same stored
bits carry different context bits, is exactly the pigeonhole witness. L2/L3
sharpen it: in the corpus, O ("self/other") does not track whether the actor
is the recorder — the same actor is "self" for ACT and "other" for QUERY —
it tracks the verb. So the corpus's F/S/O bits are verb-class labels, while
the naming map says they are relations between the operands. **The data and
the names disagree.** Two coherent architectures — pick one; either removes
the dispute:

| | A: F/S/O are type bits | B: F/S/O are views |
|---|---|---|
| Stored type | Full 7-bit c + 2 phase bits (E2) | 4-bit cell (R, D, M) + 2 phase bits: honestly 6 bits |
| F/S/O | Stored, constant per verb | Computed at read time from roles: subject = recorder → self; object anchors the frame → frame; kind has a conserved unit → substance |
| "128 positions" | 128 types | 16 types × 8 contextual readings |
| Consequence | The 6-bit claim is dropped | The 6-bit claim becomes true, but the corpus verbs have to be re-read under the operand meanings, and some ZAKO verbs will split or merge |

Option B is the mathematically elegant one — it keeps the 6-bit claim and
makes `derive_context` a well-posed function of roles rather than of the type
field. The catch: v2 scored 6/75 because the corpus doesn't behave the
operand way. Option A matches the data as it is.

**Verification — CHECKS OUT (the argument; B's read-time computation is
untested).**
- *The counting:* 51 + 35 = 86 named positions; 2⁶ = 64 < 86 ≤ 128 = 2⁷, so
  ⌈log₂ 86⌉ = 7. Confirmed arithmetic.
- *L1 as pigeonhole witness:* confirmed verbatim in the v2 report (L1:
  identical stored bits, different context — "a proof, not a heuristic
  failure").
- *L2/L3:* confirmed verbatim (L2: `agent:claude-07` is O=0 for ACT, O=1
  for QUERY; L3: `task-83` is F=0 for AMEND, F=1 for ACT/QUERY/NOTE/ESTIMATE).
  The v2 report adds L5/L6 (the verb-proxy artefact), which sharpens the same
  point: kind-field presence implies F=0 and S=0 in this corpus because
  kind-carrying facts are definitional/log verbs.
- *Architecture B's cost:* the re-reading it requires is real and untested.
  Under B, the corpus verbs as currently coded are wrong in the O bit
  (QUERY's `other` is the intended respondent, who is **not named in any
  role** of the fact — v2 report §3), so B cannot be a pure re-interpretation
  of the existing corpus; it needs corpus entries that name the respondent, or
  verbs split/merged. That work is not scoped anywhere yet.
- *Relation to R1-1:* architecture A **is** E2; architecture B is a
  redefined E3 in which the 6 bits are honestly 6 bits and the context is
  genuinely derived. R2-1 and R1-1 agree that "6 bits + a verb table" is not
  a third option — R2-1 replaces it with a sharper fork.

**What it would change in the plan:** D-03 becomes the A-vs-B fork (not
E1-vs-E2 vs "6 bits + verb table"); the plan gains the open question Claude
asks at the end (see below); if B is chosen, the corpus re-reading becomes a
named Phase 2/3 work item with its own cost.

**The open question for Morgen (Claude's, endorsed here as the decision that
picks between A and B):** the naming map says O is an operand relation; the
corpus behaves as if O is a verb class. **Which is the intended meaning?**
That one answer picks between A and B, and with it most of D-03 and Q9.

### R2-2. Direction is a separate axis in the encoding but not in meaning

**Amendment:** In the derivation table, step 2's into/out is used up building
the four relations at step 4, and then step 5 adds into/out again. D1b gives D
a different meaning for each relation (open/close, assert/withdraw,
grant/revoke, incoming/outgoing) — so D only means something **together with
R**. Practical consequence: a mask on D alone ("all into facts") is
semantically meaningless across relations — the one place the "lens is
arithmetic" claim fails. Masks on R×D are fine. Either document D-only lenses
as invalid, or accept Option 9 (a named pair plus a mode), which makes the
dependence explicit.

**Verification — CHECKS OUT.** D1b's per-relation meanings are in the plan's
Q2 (note 19 §5). A D-only mask across relations therefore mixes four different
meanings under one bit, which is exactly what Claude says. Within a single
relation a D mask is fine, and R×D masks are fine — Claude says both, and
both follow. This is a documentation fix (one paragraph in the derivation
ledger / seed text), not a design change — unless it tips the D-01 choice
toward Option 9, which is precisely what Option 9's named pair is for.

**What it would change in the plan:** a named line in the seed text /
derivation ledger: "D-only lenses are invalid; direction is always read as
R×D"; D-01's Option 9 case gains one more argument.

### R2-3. The conservation claim mixes up type counts with quantities

**Amendment:** "+1 at one coordinate and −1 at its mirror (c XOR 1)" counts
facts by type. Books conserve measures per (book, unit). Two legs can sit at
mirrored coordinates and still not balance — e.g. 5 kg out and 3 kg in balance
on type count but not on mass. The mirror is a useful consistency check (every
out-leg should have an in-leg). It isn't conservation. That paragraph should
say so before someone builds a check on it.

**Verification — CHECKS OUT.** The sentence is in
`stream-128-positions.md:181`: "a `to` leg leaving one boundary and entering
another is a +1 at one coordinate and a −1 at its mirror, and the total must
sum to zero per book and unit." The +1/−1 are counts of legs at coordinates;
the "total must sum to zero per book and unit" is about quantities. The
paragraph runs the two together, and a reader could build a check on the
mirror that passes while the Books don't balance (5 kg out, 3 kg in: two legs,
mirror counts +1/−1, mass −2 kg). The fix is a wording correction in the
128-positions doc and anywhere the plan repeats the claim (the plan itself
does not state the mirror claim in Q2/Q5 — it is in the positions doc, so the
correction belongs there, with a note in the plan's Q5).

**What it would change in the plan:** one correction note in Q5 / the seed
text: mirror = consistency check (every out-leg has an in-leg); conservation
= measures per (book, unit), checked by the Books, not by the mirror.

### R2-4. Fold efficiency: split state by its algebra

**Amendment:** Every query is currently a full fold, O(n). The four containers
have different algebraic shapes: **Books** form an abelian group (deltas in
ℤⁿ per (book, unit); summaries of segments combine associatively, so prefix
sums or a Fenwick tree give the balance at any address in O(log n); a tree of
segment sums can be checked against the existing "close commits by hash of the
balance table"); **Register and authority** depend on order (positional
reading), so they are sequential state machines — checkpoint them at every
seal, keyed by the chain hash, so a query at address *a* costs O(*a* − last
seal), and a checkpoint can be verified because it is tied to the chain value;
**C** (the derived closure) stays disposable, as designed. The seal chain
already gives content-addressed cut points; a state snapshot keyed by chain
can be checked by anyone who replays that segment, so checkpoints cost no
extra trust — a cache with a hash attached. Only the Books are commutative,
which is why "a fold with a different mask" is fast for balances and slow for
"who may record X at address a": two different query engines over one log.

**Verification — CHECKS OUT (sound design; untested in this codebase).**
The algebraic claims are standard and match the v1 design as described: Books
are deltas per (book, unit) — additive, commutative; Register/authority are
positional (read under the declarations in force at an entry's position) —
order-dependent; the seal chain is a hash chain, so a checkpoint keyed by
chain value is verifiable by replay. No part of this has been implemented or
measured in either reader; it is a design proposal for Phase 4's cost work,
not a measured result. One phrase could not be verified on this VM: "close
commits by hash of the balance table" — the exact wording was not found in the
readers' comparison report; treat it as Claude's paraphrase of the v1 close
rule, not as a quoted requirement.

**What it would change in the plan:** Phase 4's cost measurement gains a
concrete design to test (prefix sums/Fenwick for Books, seal-keyed checkpoints
for Register/authority); R4's mitigation becomes this split rather than the
generic "incremental closure or memoisation".

### R2-5. A vs B is a choice of evaluation strategy, not of semantics

**Amendment:** B is cheap because it walks a chain top-down, guided by the
query; A is expensive because it materialises the whole closure bottom-up for
every query. Branching delegation turns the delegation graph into a directed
acyclic graph (DAG); walking up a DAG with a visited set is still O(V+E) per
query, so B didn't have to restrict itself to forests to stay cheap. The
standard bridge is **goal-directed evaluation of A's own rules** — the
magic-sets transformation, or tabled top-down Datalog — keeping A's semantics
(joins, branching, recursion) at roughly B's cost per query. That turns Phase
4's A-vs-B competition from "pick one" into "A's meaning, B's strategy", and
it reduces risk R4. One more effect: **retire** makes the base facts shrink
over time; positive rules guarantee termination for each snapshot, but keeping
the closure up to date incrementally across a retire needs deletion-aware
maintenance (DRed or counting) — name this in the seed text.

**Verification — CHECKS OUT (standard results; the DAG claim is sound).**
Magic-sets and tabled top-down evaluation are the standard goal-directed
forms of Datalog; applying them to A's rules preserves A's semantics by
construction. Branching delegation does produce a DAG (delegations point from
delegator to delegatee; a cycle would be a delegation loop, which the D3
2-cycle test shows is harmless in both readers — a cycle is possible in the
graph, so strictly the walk is over a directed graph with a visited set, still
O(V+E); the "DAG" label is loose but the cost bound holds either way). The
retire point is new and correct: the plan's readers treat facts as
monotonic, and a retire that removes a base fact breaks incremental closure
maintenance unless DRed/counting is used — the plan does not currently name
this anywhere. It belongs in the seed text as a stated constraint.

**What it would change in the plan:** Phase 4's competition gains a third
outcome — "A's meaning, B's strategy" (goal-directed evaluation of A) —
alongside "A wins" and "B wins"; the seed text gains a named note on retire
and incremental maintenance; R4's mitigation is sharpened accordingly.

### R2-6. Phase: "Forced" is the wrong grade

**Amendment:** Begin/end imply pairing (an interval needs a reference from end
back to begin), and sample implies a series — those are constraints **between
entries**, not a property of a single fact. Treat phase as a small temporal
role with its own pairing rule, and grade it **Strong** (a stipulated design),
not Forced. That also explains why 13 ZAKO verbs are phase variants rather
than positions.

**Verification — CHECKS OUT (judgement, consistent with the plan's own
flagged tension).** The plan's Q8 records that 13 ZAKO verbs are not
positions at all (phase names/variants), and the derivation notes the tension
between DIGEST's "phase ×4 (forced)" and note 06's "re-entry → time is
interpretive". A pairing rule between entries (end refers back to begin) is a
relation across facts, not a property of one fact, so "Forced" — which in the
DIGEST grading means forced by the derivation — is the wrong grade for it.
"Strong (a stipulated design)" fits the plan's own grading language.

**What it would change in the plan:** the derivation ledger's grade for the
phase step changes from Forced to Strong, with the pairing rule written as a
cross-entry constraint; the 13 phase-variant ZAKO verbs are explained by that
rule rather than listed as an anomaly.

### R2-7. Don't try to fill all 128

**Amendment:** "A claim of 128 usable types requires an inhabitant for each"
puts pressure on the 42 open slots. A product code doesn't need every cell
filled: the masking only needs the axes to mean something. Mark cells as
**invalid** in the workbook where no behaviour earns them — the plan's own rule
from note 19 §7. A sparsely filled 7-cube keeps every lens property. Filling
cells to complete the grid is how labels get applied without being earned
(risk R10).

**Verification — CHECKS OUT.** The plan's Q8 already cites note 19 §7 ("each
split must earn its bit") and R10 already names the risk ("labels applied
without being earned"). Claude's point is a restatement with a concrete
mechanism (mark cells invalid in the workbook) rather than a new claim — and
the mechanism is the right one, since the workbook is where supported cells
are enumerated. No correction needed to the plan's substance; the workbook
spec in Phase 3 should carry the "mark invalid" instruction explicitly.

**What it would change in the plan:** Phase 3's Stage A workbook gains the
explicit instruction: unsupported cells are marked invalid, not left blank;
R10's mitigation names the workbook marking.

### R2-8. One consistency fix between Genesis and Books

**Amendment:** The plan's auto-created book has "opening balance zero". The
Genesis discipline says a query before birth returns ⊥, not 0. Both can hold
if the book's birth is a recorded fact, which the plan proposes: before birth
the balance is ⊥, at birth it is 0. Write that rule into the seed so the two
docs don't contradict each other.

**Verification — CHECKS OUT.** The Genesis discipline is confirmed in
`stream-genesis-from-nothing-to-something.md:51`: "a query before an
enclosure's birth returns undefined (⊥), 'not outside' — its absent pre-birth
state is never treated as zero." The plan's Q5 proposes "opening balance zero"
for an auto-created book, and in the same paragraph requires "the book's birth
must be a recorded fact, not a fold side effect". Claude's rule (⊥ before
birth, 0 at birth) is exactly the combination of those two, and it resolves a
real contradiction between the plan's Q5 and the Genesis doc. The fix is one
rule in the seed text.

**What it would change in the plan:** Q5 / the seed text gains the rule:
"a book's balance before its recorded birth is ⊥; at birth it is 0."

---

## The decision session (Reply 1's table, reproduced)

| Decide now (cheap, reversible) | Needs the 2×2 run | Leave gated |
|---|---|---|
| D-16 backfill, D-13 as 3a, D-14 CLI, D-09 (X06 reject), D-06/D-07, D-08 moved up, D-03 → E2 or E1+table | D-01 (conditional on ACT end) | D-10, D-04 implementation, Rust go/no-go, D-15 token (avoided by point 6) |

**Updates from owner decisions 2026-11-29 13:44 EST (see the section at the end of this file):** D-11 is now **decided** — book key (boundary, kind) with the canonical-unit rule and non-canonical-unit refusal, approved by Morgen; it no longer sits in the "decide now" column as an open item. D-03 remains **undecided**, but a third reading is now on the record as PROPOSED: the construction-order reading (verb table applied after the fact, because the seed + established math determine the tables and addresses procedurally). It does not replace the E2 vs E1+table choice in the table above; it reframes what the choice is about, and the construction-order test (`~/workspace/stream-unfolding-work/construction-order-test.md`) is the evidence that would settle it. The mirror check is **approved as a consistency check** (R2-3), not as conservation.

Notes on the table, from verification: "D-15 token (avoided by point 6)" in
the right-hand column is **not** the decided position — Morgen decided the
token handover on 2026-11-29 12:51 EST, and R1-6 is an open alternative to
that decision, not a replacement for it. "D-13 as 3a" is the R1-2 split, which
checks out. "D-09 (X06 reject)" matches the plan's own recommendation
already; deciding it now costs nothing new.

## What Claude asked for

Reply 1 ends by asking whether to write these amendments into the plan file
or publish them as a page to mark up section by section. **Neither has been
done.** This appendix is the record; the plan file is untouched. The choice —
amend the plan file, or publish a markup page — is Morgen's.

Reply 2 ends by asking whether to draft point 1 (the type-bits vs views note)
as a short design document for the Lab. **That draft has been written** as a
separate file (see the accompanying report): the staged Lab's
`notes/type-bits-vs-views.md` — placed in `notes/`, not `files/`, per the Lab's
AGENTS.md ("Change files in the working folder, never in `files/`"; design
docs live in `notes/`). Marked DRAFT — UNDECIDED.

## Verification summary (one line each)

- R1-1 (D-03 = E1 vs E2; line-176 bug): CHECKS OUT — L1/L4 verbatim; the
  line-176 "Stages A–C have passed" sentence is a genuine bug.
- R1-2 (seed split 3a/3b, start now): CHECKS OUT — the plan's cheapest
  approval already breaks its own Phase 3 entry gate.
- R1-3 (2×2 grid; 1-bit projection header): CHECKS OUT — conditional D-01 is
  the honest form; the projection fits Draft v0.1 structurally, bit-budget
  check still needed.
- R1-4 (`open()` replay; semi-naive before Phase 4): CHECKS OUT — same
  structural hole as Q6; the extension beyond genesis-only needs its own
  decision.
- R1-5 (Books key (boundary, kind), canonical unit): CHECKS OUT — keeps the
  BKL-05 protection, removes the split-book failure mode; refusal semantics
  still open.
- R1-6 (publishing gate bypassable; merge-as-approval; token off VM): PARTIALLY
  — the bypass is real, but the proposal contradicts Morgen's decided token
  handover (2026-11-29 12:51 EST); recorded as an open alternative, NOT
  adopted. The feed page design is sound, untested.
- R1-7 (D-08 right after Phase 1): CHECKS OUT — consistent with Phase 5's own
  "can start in parallel" entry gate.
- R1-8 (define M4 concretely now): CHECKS OUT — makes D-12 measurable from
  the first draft.
- R2-1 (information content; architectures A vs B): CHECKS OUT — 86 needs 7
  bits; L1–L3 verbatim; B's read-time computation is untested and needs corpus
  entries naming the respondent.
- R2-2 (D-only lenses invalid): CHECKS OUT — follows from D1b's per-relation
  meanings; a documentation fix.
- R2-3 (mirror is a consistency check, not conservation): CHECKS OUT — the
  sentence is at `stream-128-positions.md:181`; 5 kg out / 3 kg in is the
  witness.
- R2-4 (fold efficiency by algebra): CHECKS OUT — sound design, untested in
  this codebase; the "close commits by hash" phrase could not be verified
  verbatim.
- R2-5 (A vs B = evaluation strategy; retire needs DRed/counting): CHECKS OUT
  — standard results; the "DAG" label is loose (a cycle is possible; the
  O(V+E) bound holds either way); the retire point is new and correct.
- R2-6 (phase grade Strong, not Forced): CHECKS OUT — consistent with the
  plan's own flagged tension (note 06).
- R2-7 (don't fill all 128; mark cells invalid): CHECKS OUT — restates the
  plan's own note 19 §7 rule with a concrete mechanism.
- R2-8 (⊥ before birth, 0 at birth): CHECKS OUT — resolves a real
  contradiction between Q5 and the Genesis doc (line 51).

---

## Owner decisions 2026-11-29 13:44 EST

Morgen's own words, paraphrased closely: something simple is being missed again and again. If the seed is the minimal needed to make the first mark and logs and build out according to established math, then we know what the resulting tables will be and their addresses (codings) — so it is just a procedural question of applying the verb table after the fact, since we know which sequence of established addresses belongs to which verb. Recorded here as three items: two approvals, one proposal.

### (i) Books key (boundary, kind) — APPROVED

D-11 is now decided: the book key is **(boundary, kind)**, with the canonical-unit rule from R1-5 — each kind declares its canonical unit, and a `to` leg with a non-canonical unit is **refused**. This is the book-explosion prevention: the key can no longer split one quantity into separate books because two entries spell its unit differently (steel in kg vs t), and it still stops different quantities sharing a unit from being summed (steel vs aluminium, both kg — BKL-05). Two points stay open and are not decided by this approval: where the canonical unit per kind is declared (the kind-definition table, presumably — that table is already a v2 input) and what "refused" means for a leg that arrives with a non-canonical unit (admission refusal vs fold refusal). Minimal Books excludes conversions, so the refusal costs nothing.

### (ii) Mirror check — APPROVED as a consistency check

The mirror check is approved — with its meaning fixed as R2-3 states it: it is a **consistency check, not conservation**. The mirror (c XOR 1) counts facts by type: every out-leg should have an in-leg at its mirror coordinate. Books conserve **measures** per (book, unit); two legs at mirrored coordinates can still fail to balance (5 kg out and 3 kg in balance on type count but not on mass). The paragraph at `stream-128-positions.md:181` should say so before anyone builds a check on it. Approval of the check is approval of the check *as a consistency check*.

### (iii) The seed / verb-table-after-the-fact reading — PROPOSED, NOT DECIDED

Morgen's reading: the seed is the minimal needed to make the first mark and logs and build out according to established math. The construction is deterministic — mark → cross → call → combine → … — so the resulting tables and their addresses (codings) are known by construction, and the verb table is applied **after the fact**: we know which sequence of established addresses belongs to which verb. Under this reading the address→verb mapping is not looked up per record from a table stored alongside the bits; it is known because the construction that produced the record is known.

**The honest caveat, stated precisely.** This reframes Stage C rather than passing it as specified. What Stage C and v2 tested was per-record derivation: given the 6 stored bits plus kind, roles, and log frame, recover FSO — and v2 recovers 6/75, with lemmas L1 (stored bits alone cannot determine context: two stored-6 groups carry mixed FSO) and L4 (FSO constant per verb, 13/13) showing the verb is the only input that varies exactly as FSO varies. The construction-order reading does not dispute L1 or L4; it changes what is being derived *from*. It works only if:

1. The reader replays the **same construction deterministically** — the address is a function of construction history, not of the 6 stored bits alone. A reader that receives only the 6 bits (plus kind and roles) cannot recover the address→verb mapping without the construction; a reader that replays the seed's construction can.
2. It holds only for entries **produced by the canonical construction**. For an entry that arrives from outside that construction — a foreign log, a hand-written entry, a migrated v1 entry — the address carries no construction history, and the mapping does not hold.
3. The verb table itself must still be **part of the trusted, versioned seed package** — agreed, not stored per record. The lookup is not eliminated; it is relocated from per-record storage to the seed package. Whether that rescues the 6-bit claim or just relocates the lookup is exactly what the test in Task 2 must settle (see `~/workspace/stream-unfolding-work/construction-order-test.md`).

**Status:** PROPOSED. D-03 remains undecided. The construction-order reading is a third way of seeing the A/B fork in the type-bits-vs-views draft — neither "F/S/O are type bits" (A) nor "F/S/O are views computed at read time" (B), but "the mapping is known because the construction is deterministic". It does not yet decide between A and B, and it does not change the 2026-11-29 13:43 EST decision to keep both readings until the corpus is re-read. The corpus re-read (see Task 2's discriminating cases) is the evidence that would discriminate it.
