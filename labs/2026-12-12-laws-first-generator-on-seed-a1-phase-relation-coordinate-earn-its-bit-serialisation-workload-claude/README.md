# Laws-first generator on seed A1: phase relation, coordinate earn-its-bit, serialisation, workload

## Question

Starting from seed A1 (9 stipulations), can the phase relation be stated as its own relation and does it compose as a partial monoid (KEX-Q004); does the 128 follow the 64 across all coordinate pairs; what is a canonical end-state serialisation; and what do v0.1c move records cost in a generated binary workload, same-board and cross-board?

## What was done

Standing: lab, not kernel. Research guidance; nothing adopted. Owner direction 2026-12-12 gave
this lab: a laws-first executable generator of the 128 including phase, the phase relation as
its own relation, earn-its-bit over all coordinate pairs, a canonical end-state serialisation,
and a binary-form workload; P12 and the genesis unit are declared parameters, not settled.

**Correction to the brief, found by reading before building.** An executable laws-first
generator of the 128 already exists: seed A1 (`kernel/v0.1c2/seed/a1/seed.py`, with C and
assembly twins and a Lean project; spec note `spec/versions/v0.1c2.md`). It derives the
carrier, crossing and calling, the four relations as (direction, comparison) pairs, change,
every one-bit function, the weights, the monoid of the three generators, the 768 continuations,
the roots and the stems, and checks the four relation laws. It lists 9 stipulations. So this
lab builds on A1 and does not rebuild it. What A1 does not do: derive the six axes and their
order (ST04, ST05) or the choice of generators mu, nu, sigma (ST07), which together are the
open "which laws and splits generate the 128" question; and give phase any relation (it is a
2x2 product, a count of 4).

**Stage 1 (done): the phase relation** (`experiments/laws-first-generator/phase_relation.py`,
tests `test_phase_relation.py`, run 20261212T214751399188Z, exit 0). Phase bits are taken from
A1's own carrier; names are attached afterwards. The relation is alpha section 8.2 and 8.3 read
as written, as the lifecycle of one act chain (8 states, 10 events), with each transition tied
to its rule.

**Stage 2, slice 1 (done): earn-its-bit on the real kernel, non-root actor**
(`experiments/laws-first-generator/earn_its_bit_kernel.py`, tests `test_earn_its_bit_kernel.py`).
The 2026-12-03 test used a root actor and consequences from a separate model. Root bypasses
authority, so it cannot show a kernel consequence. This builds logs with a non-root actor (born
with a `record` grant) and replays them through the v0.1c native kernel. Slice 1: relations in
and is, D=0, every F, S and M: 16 of the 64 coordinate pairs. Not run: may, to, undo (D=1), and
settlement.

**Stage 2, re-scoped (owner direction 2026-12-12): the declared-breaks register for gen-spec**
(`experiments/laws-first-generator/declared_breaks.py`, `declared-breaks.csv`, tests
`test_declared_breaks.py`). The test of a successor is whether it diverges from v0.1c exactly where
it declared, so this builds the list of declared breaks. Part A is mechanical: the 17 rows of alpha
section 1 ("What changes from v0.1c"). Part B is the author's reading of gen-spec-1 as of PR #95
head `c50455bf8714192cbe86f57b7cd43d0f3ce5e828` (not yet on main; rebuild against main once #95 merges): for each alpha break,
whether gen-spec-1 states it, partly states it, or is silent. Part C: gen-spec-1's own 11
departures from v0.1c, with settling tests.

**Stage 2, the Legal() core and its classification** (`legal_core.py`, `classify_probes.py`, tests
`test_legal_core.py`). An executable core of gen-spec legality on a single board, implementing the
clauses that can be judged independently (1 address, 2 roles present, 3 phase sequence from the
stage 1 automaton and alpha 8.3 rules 1 to 8, 4 authority for `in` acts as BOTH boundary and member,
5 stratum on continuations, 6 conservation and one place). Authority outside `in`, amend,
deference, bookkeeping, context, compound entries and wire refusals are not modelled and are
reported as such, never counted as agreement. Each entry is classified as same, declared break,
undeclared divergence, or not modelled, using v0.1c's own pre-state (so only the first divergence
in a log is exact).

**Stages 3 and 4 (not started):** a canonical end-state serialisation; a binary workload of v0.1c
move records priced same-board and cross-board.

## What was learned

**What stage 1 proves (within its model).**
- The legal phase composition is a partial monoid of 19 elements (18 plus a zero map for
  sequences refused from every state), with sample (00) as its identity. Associativity and the
  identity are automatic for partial maps; they are not the finding.
- **Collapse holds.** begin then end equals instant, as a map on chain states and on relation
  effect. For pending items, begin, end, settle equals instant, settle; and an ended pending
  interval equals a pending instant once behaviourally equal states are merged.
- **Behavioural classes** (states with identical futures): pending and pending-ended merge;
  retired and undone merge; none, establishment, in-progress and pending in-progress stay
  distinct. So closed things differ from live ones and never resume: "exhausted or closed never
  resurrect" is a property of the relation, not an added rule.
- **The Klein-four XOR is an algebra of interval phase within a fixed modality.** It is a
  homomorphism from legal words to the phase bits on the interval fragments {sample, begin,
  end, instant} and the pending-interval fragment (0 conflicts, words to length 5). It breaks in
  exactly three places over the whole alphabet (words to length 4), and each involves a pending
  item being settled or retired: instant equals pending-then-settle as a map but their phase
  XORs differ (instant versus sample); begin-then-retire equals pending-then-retire; and the same
  again with undo. So settlement (sigma) and retirement are a second composition law, outside
  the phase XOR. This is consistent with the two-axis state in alpha section 8 and says the
  partial monoid over the 512 needs modality as its own law, not only phase.

**What it assumes (named).**
- P1: one act chain only; position c and the relation effect enter only as a signed count.
  Whether legality depends on c is not tested.
- P2: alpha section 8 as written; where alpha is silent the chain is not modelled.
- P3: names after structure. P4: the reversal interval (begin and end with D=1) is not modelled.
- That the chain model is faithful to the kernel is not shown; it is alpha, not the v0.1c
  kernel (whose behaviour differs where FND-092 to FND-096 record).

**Where the 128 does or does not follow the 64 (partial: 16 pairs, kernel behaviour only).**
The 2026-12-03 test passed 64 of 64 act cells and covered 16 of 64 coordinate pairs (the earlier
"4 of 64" figure was superseded). Slice 1 measures another 16 pairs on the real kernel. Per
position, weakest first (the O twin has no consequence at creation for a non-root actor):
- **14 of 16 have none.** Relation `in` (8 of 8): kernel authority is over the boundary, never
  the member, so the O twins always agree (accepted when the actor owns the boundary, refused
  705 when a root owns it without a grant, accepted with a grant). Relation `is` pending
  creation (M=1) and reported (F=1): no authority check runs (a pending creation is
  uncommitted; reported facts bypass it), so the twins agree.
- **2 of 16 are earned at creation:** enacted, committed `is` facts (c2/c10 and c34/c42): the
  actor's own subject is accepted, a root's subject is refused 705 without a grant and accepted
  with one.
**Framing (owner direction 2026-12-12): v0.1c is evidence, not oracle.** v0.1c is an unfrozen draft
with 111 findings, among them the shapes gen-spec exists to reject. This slice shows what the
current kernel does; it cannot say whether O earns its bit in the design, because the guards it
measures are themselves among the findings. The lab therefore moves to testing the successor on
its own terms (declared breaks, then an executable legality core) and does not extend this
slice to may, to and undo.

Read this narrowly. It does not say O is unearned: for pending creation the consequence is
deferred to settlement (the flip rule), `in` carries it in the boundary, and the O check (500) is a
real derivation consequence. It says the v0.1c kernel's *authority guards* do not distinguish the
O twins at most of these positions, which is the divergence the 2026-12-03 note flagged for `in`
("the reader's guard checks authority over the boundary instead"). Whether gen-spec should keep
the boundary rule or authorise over the member is a design question for the owner, not a result. A grant that authorises an
`is` act is never consumed (kernel line 745 discards it), the shape of FND-024, so use counts
cannot show the authority path; the verdict is the measure.

Assumptions for slice 1: the actor is non-root with a `record` grant; the O=1 subject is owned by
a root, not by another non-root; settlement is not measured. The kernel is v0.1c, which alpha
changes in places (reported authority, pending lifecycle).

**Result of the register.** Alpha declares 17 breaks from v0.1c. gen-spec-1 states 4 (seals,
absent roles, amend, frame fence), states 4 partly (uses, phase and items, Reader, performance), and is
silent on 9 (wire version, bounds, digest meaning, signatures and names, validity, reach, deference,
context authority, anchors). Silence is not an error: gen-spec-1 does not say whether it inherits
alpha's declared breaks, so under the owner's test those 9 would show up as undeclared divergences
the moment a legality suite runs. The register therefore asks gen-spec-1 one question: inherit
alpha's declared breaks by reference, or restate them? Several of the silent rows are wire-level and
may be left to the transport work deliberately; that should be said.

**Decision card for the owner (a question, not a finding): authority for `in` acts under gen-spec.**
The v0.1c kernel checks authority over the boundary and never over the member, so the O twins
(who owns the member) have no consequence at creation. Options:
(a) boundary only (inherited from v0.1c and alpha): boundary governs admission; O is a derived
label with its consequence at settlement and in the Reader. (b) member only: standing over the
thing joining. (c) both: boundary governs admission, member governs standing; the O twins then differ
in consequence, which is what earn-its-bit asks. Muse's lean is (c). Cost of (c): a second check
on every committed `in`, and a rule for who has standing over a member that is a resource.
Reversible before freeze. Settling test: Legal() core, clause 4, over the `in` vectors.
**Owner choice, 2026-12-12 (in conversation): (c) both.** Recorded here and in the declared-breaks
register as a gen-spec departure from v0.1c. It is not yet in gen-spec-1's text or in the Decisions
log, which only the owner writes; the register keeps it marked "declared by the owner, pending text".

**Result of the classification.**
- **52 vectors (213 entries):** 134 same, 79 not modelled, 0 divergent. The vectors were written to
  pass v0.1c, so they hardly contain the shapes gen-spec rejects; they can confirm agreement, not
  test the declared breaks. Legal() independently reproduces 15 of v0.1c's refusals (not vacuous).
- **Phase-pairing probes (3,192 candidates, built to hit those shapes):** 1,988 same; **822
  declared breaks**, all clause 3 (phase and items), where v0.1c accepts and alpha 8.3 refuses;
  60 declared relaxations at area level (v0.1c refuses 603 where alpha 8.3 rule 1 lets an end close a
  pending begin, FND-093); 114 where both refuse for different clauses (check order, not verdict);
  208 not modelled (compound entries and shapes outside the clauses); **0 undeclared divergences**.

How to read it. (1) This reproduces what FND-092 to FND-096 already found, now from an executable
legality function; the new fact is that, on this corpus, gen-spec's phase legality diverges from
v0.1c only where alpha 8.3 declares, and in no other clause. (2) The first runs showed 24 and then
278 undeclared divergences; every one was a missing rule in the core that alpha 8.3 states
explicitly (a sample with D=1, retire in a non-instant phase, settle and undo in one move, identity
for samples, overdrawing a reversal, a book born in the same entry holding nothing), which I
added, citing the rule. The core was therefore completed from alpha's text with v0.1c's refusals
as the prompt for what was missing; the 822 declared breaks (v0.1c accepts, Legal refuses) were not
tuned against anything. (3) The declaration is **area level** ("Phase/items"), which is weak: a
rule-level register (alpha 8.3 rules 1 to 8) would make the check sharper. (4) Clauses 2, 4, 5 and 6
are exercised little by this corpus; their breaks (absent roles, fence leaks, authority) live in
other probe corpora not yet run through Legal().

**Open from slice 1.** The other 48 pairs: `may` and `to` (grant and book setup with a non-root
actor), undo (D=1), and settlement forms; whether a non-root O=1 owner changes the pattern; and
the same measurement under alpha's rules once a reference implementation exists.

**Open from stage 1.** Whether the three XOR conflicts are the full set at longer word
lengths; whether the same relation holds when legality depends on c; and how a board path
composes with this relation.
