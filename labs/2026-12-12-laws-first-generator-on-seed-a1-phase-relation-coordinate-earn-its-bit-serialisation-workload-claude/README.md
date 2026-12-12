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
Read this narrowly. It does not say O is unearned: for pending creation the consequence is
deferred to settlement (the flip rule), `in` carries it in the boundary, and the O check (500) is a
real derivation consequence. It says the v0.1c kernel's *authority guards* do not distinguish the
O twins at most of these positions, which is the divergence the 2026-12-03 note flagged for `in`
("the reader's guard checks authority over the boundary instead"). A grant that authorises an
`is` act is never consumed (kernel line 745 discards it), the shape of FND-024, so use counts
cannot show the authority path; the verdict is the measure.

Assumptions for slice 1: the actor is non-root with a `record` grant; the O=1 subject is owned by
a root, not by another non-root; settlement is not measured. The kernel is v0.1c, which alpha
changes in places (reported authority, pending lifecycle).

**Open from slice 1.** The other 48 pairs: `may` and `to` (grant and book setup with a non-root
actor), undo (D=1), and settlement forms; whether a non-root O=1 owner changes the pattern; and
the same measurement under alpha's rules once a reference implementation exists.

**Open from stage 1.** Whether the three XOR conflicts are the full set at longer word
lengths; whether the same relation holds when legality depends on c; and how a board path
composes with this relation.
