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

**Stages 2 to 4 (not started):** earn-its-bit across the coordinate pairs; a canonical end-state
serialisation; a binary workload of v0.1c move records priced same-board and cross-board.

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

**Where the 128 does or does not follow the 64.** Not yet run (stage 2). The last recorded
result is the 2026-12-03 64-pair test: 64 of 64 act cells, 16 of 64 coordinate pairs; 48
coordinate pairs remain open. Stage 2 is the follow-on that varies F and S independently of R.
The earlier "4 of 64" figure in conversation was superseded by that note.

**Open from this stage.** Whether the three XOR conflicts are the full set at longer word
lengths; whether the same relation holds when legality depends on c; and how a board path
composes with this relation.
