# Origami and folding as inspiration for STREAM — a jump-off exploration

**Date:** 2026-12-11. **Prompt (the owner, in his words):** how might the ideas behind
"origami indexing" — origami and folding generally — simply be taken as inspirational
conceptual jump-off points to enrich what STREAM is, based on their ideas of origami
and folding and "points coming into touch with other points through minimal Moves".

**Standing:** inspiration only. No spec change, no Reader change, no adoption implied.
"Origami indexing" is not a recognized term in computer science and not a STREAM term
(zero hits for "origami" in the local checkout, the remote-main tree at `4372512`, the
preservation-branch review tree, and the takeover notes). This file is about the
underlying ideas of origami and folding, not the phrase. Every mapping below is tagged
**confirmed resonance / open question / amusing comparison only**, and an analogy is
never presented as a claim about STREAM. Where a mapping is only poetic, that is said
plainly — that is a valid result.

**Baselines:** the master overview set (`../README.md` (master-overview baseline section) — v0.1c spec, Dec 8
handover, Architecture and Work Breakdown space, design record, Dec 5
initialization-synthesis lab, reader register), the orientation map
(workspace orientation map, not landed), and the Winskel comparison
(`winskel-ictac-2015.md`). STREAM facts used here are taken from those files; the
path-schema discipline applies (question → starting conditions → steps → constraints →
observed result / interpretation / limit; evidence tags used precisely; layer
discipline — test within one layer first).

**Origami sources (web, 2026-12-11):** Demaine et al., "Recent Results in
Computational Origami" (survey, martindemaine.org); Eppstein, "Computational
Complexities of Folding" (OSME 2024); Akitaya, Cheung & Demaine, "Box Pleating is
Hard"; Akitaya, Demaine & Ku, "Simple Folding is Really Hard" (JIP 2017); Lang,
"A Computational Algorithm for Origami Design" (TreeMaker, 1996); Lang & Demaine,
"Facet Ordering and Crease Assignment in Uniaxial Bases"; Demaine, Demaine & Lubiw,
fold-and-cut theorem (1999); Huzita–Hatori axioms (Wikipedia / Lang, langorigami.com);
Kawasaki's and Maekawa's theorems (Wikipedia); origami-folding.com essays on the
seven operations, the two conditions at a point, the flap/circle argument, and the
fold-and-cut construction.

---

## 1. Origami in its own terms — the ideas that are actually load-bearing

Origami, mathematically, is the study of what a sheet can become under folding, where
folding is an **isometry**: distances measured *along the sheet* never change. That one
fact does most of the work. Everything else follows from it.

### 1.1 A fold is a reflection that brings distant points into touch

A single fold is a reflection across a straight line, the crease. Fold point P onto
point Q and the crease is the perpendicular bisector of segment PQ; fold a line onto a
line and the crease bisects the angle between them. The moved points land exactly where
reflection puts them — no stretching, no tearing, no new material. Two consequences
matter for what follows:

- **Contact is the operation.** A fold's whole content is that points which were far
  apart on the flat sheet are now touching — lying on top of one another, or on a
  common line, in the folded state. The fold does not create the points; it changes
  which points are neighbours.
- **Distance is the constraint.** Because folding preserves distances along the sheet,
  the folded distance between any two points can never exceed their unfolded distance.
  This is a hard inequality, not a tendency: if the paper you would need for two flaps
  cannot be packed into the square, no crease pattern exists — not "nobody has found
  one", but none exists.

### 1.2 A crease pattern is a plan, complete before a single fold is made

A crease pattern is a division of the square into polygonal regions by straight line
segments. Each segment is a crease, marked mountain (folds away from you) or valley
(folds toward you). A complete description of a flat-folded shape needs three things:
the locations of the creases, their mountain/valley assignment, and the **stacking
order** of the folded layers. The pattern is the whole design, written down flat; the
folded form is what the pattern *becomes*. Unfolding a finished model yields its crease
pattern — the plan is recoverable from the product, and the product is determined by
the plan plus the stacking order.

Two cautions belong to this idea. First, a crease pattern is not a guarantee: a pattern
can be locally consistent and globally impossible (see §1.5). Second, unfolding is not
undoing in the physical sense — a fold leaves a crease mark in the paper, so an unfolded
sheet is not the sheet you started with; the positions are restored, the uncreased state
is not.

### 1.3 Seven operations, and no eighth — a small complete move set

The Huzita–Hatori (Huzita–Justin) axioms list the operations a single fold can perform,
specified by alignments of existing points and lines. Discovered by Jacques Justin
(1986), rediscovered by Humiaki Huzita (1991) and Koshiro Hatori (axiom 7, 2001);
Robert Lang proved the list is complete — there is no eighth single-fold operation.

1. Fold through two given points.
2. Fold bringing one point onto another.
3. Fold bringing one line onto another.
4. Fold through a point, perpendicular to a line.
5. Fold bringing a point onto a line, passing through another point (0, 1, or 2
   solutions — a quadratic).
6. Fold bringing two points onto two lines simultaneously (0–3 solutions — a cubic;
   the Beloch fold; this is the operation that lets origami solve cubics, trisect an
   angle, and double a cube, all beyond straightedge and compass).
7. Fold bringing a point onto a line, perpendicular to another line.

The list is short, complete, and not obvious that either should be true. Its shape is
worth noticing: every operation is a *bringing-into-contact* (a point onto a point, a
point onto a line, a line onto a line) plus at most one *passing-through* or
*perpendicular* condition. Three conditions overdetermine a line; one leaves it free.
And the operations do not always have a solution — axioms 5 and 6 can have zero. A
move set can be complete and still refuse a request.

### 1.4 Local conditions are arithmetic; global foldability is hard

At a single vertex, flat-foldability is decidable by inspection, with two independent
tests:

- **Maekawa's theorem:** at every flat-foldable interior vertex, the numbers of
  mountain and valley folds differ by exactly two, |M − V| = 2. The proof is a winding
  count: the cross-section of a flat-folded vertex is a closed path turning through
  one full circle, each crease turning it half a circle one way or the other. A
  corollary: every flat-foldable vertex has an even number of creases.
- **Kawasaki's (Kawasaki–Justin) theorem:** the alternating sum of the angles around
  the vertex is zero — equivalently, the alternating angle sums are each exactly 180°.
  A vertex needs both conditions; either can hold while the other fails.

But local foldability is not global foldability. Deciding whether a general crease
pattern folds flat at all is **NP-hard** (Bern & Hayes, 1996), NP-complete even for box
pleating (Akitaya et al.), and even *finding the layer-stacking order* of a pattern
known to fold flat is NP-hard. Simple folding — one fold line at a time, the practical
form used in sheet-metal bending — is strongly NP-complete in general, though map
folding (rectangular grids) has polynomial cases. The hard part is global: which layers
end up on top of which, everywhere at once. Computational origami's survey puts it
plainly: results fall into universality results, efficient decision algorithms, and
intractability results — and **origami design is much easier to solve than origami
foldability**.

### 1.5 Design is easier than foldability — and TreeMaker exploits exactly that

The most striking asymmetry in the field: *designing* a foldable shape is tractable
where *deciding whether a given pattern folds* is not. Universality results say any
tree-shaped base, any polygonal silhouette, and any polyhedral surface can be folded
from a large-enough sheet. Robert Lang's tree method (1996, implemented in TreeMaker)
works in three steps:

1. **Reduce the subject to a tree.** An insect becomes a stick figure: a weighted tree
   graph, limbs with lengths, connections between them. Everything about the subject
   that is not "how long is each appendage, and how are they joined" is discarded.
2. **Turn each flap into a circle.** A flap of length L needs a disc of radius L. The
   isometry fact from §1.1 is what makes this a real constraint: circles for different
   flaps cannot overlap, because paper cannot stretch. Internal tree edges become
   "rivers" — strips of fixed width that must run between the corresponding circles.
3. **Pack.** Fit the circles and rivers into the square as tightly as possible. The
   packing dictates where the creases go; standard "molecules" fill in the internal
   crease structure. The result is a crease pattern that folds flat into a base whose
   flaps have the lengths and connections the tree specified.

The packing is a necessary condition, not a sufficient one — non-overlapping circles
mean the paper is *available*, not that a working pattern exists — and finding the best
packing is itself hard (TreeMaker uses numerical optimisation, with no optimality
guarantee). The method produces uniaxial bases (flaps along a single line). But the
shape of the move is the lesson: **start from the tree you want, derive the pattern
from a packing constraint, and let the pattern be the design**.

### 1.6 The fold-and-cut theorem — one fold sequence, one cut, any outline

Demaine, Demaine & Lubiw (1999): any straight-line drawing — any polygon (concave,
with holes), several disjoint polygons, even floating line segments and isolated points
— can be cut from a single sheet by folding it flat and making **one straight cut**.
The construction works by bringing the entire outline onto a single line by folding
alone. The straight-skeleton method shrinks each face inward at constant speed, edges
staying parallel; the vertices trace the skeleton, whose arcs are angle bisectors —
loci of points equidistant from the edges they separate — and folding along a skeleton
arc lands the two neighbouring edges on top of one another. Perpendicular creases
dropped from skeleton nodes finish the alignment. The theorem's content, for our
purposes: **an arbitrarily complicated set of points can be brought into contact along
one line, by a folding sequence, without cutting anything first**. The cut is one act
at the end; the folding does all the bringing-together.

---

## 2. The jump-off mappings, one by one

Each mapping states the origami idea, the STREAM side, and a tag. Tags:
**confirmed resonance** (the contact is real and checkable), **open question** (the
contact suggests a question worth asking, not an answer), **amusing comparison only**
(poetic resemblance; do not build on it). No mapping is a spec claim. STREAM facts
cited are from the master overviews, orientation map, and Winskel comparison.

### M1 — A fold brings distant points into touch; a STREAM move brings distant principals into relation

- **Origami:** a fold's whole content is contact — points far apart on the sheet end
  up touching. Axiom 2 is literally "place p1 onto p2".
- **STREAM:** a move is an operation in an 8-element monoid; continuations (768 legal
  ones) carry an entry from one position to another, and entries relate principals
  through grants (`for`), books, `cites`, `under`, `records`, `acknowledges`. A grant
  over one's own book to another, a `to` transfer between books, a recorder acting for
  a principal P — each is a way of bringing two things that were separate into a
  recorded relation.
- **Tag: open question.** The phrase that started this file — points coming into touch
  through minimal Moves — is, in origami terms, exactly axiom 2 plus a minimality
  condition. The question it raises for STREAM is: is there a well-defined notion of
  "the smallest number of moves/entries that brings A and B into relation", and would
  it be worth having? See E1 in §3.
- **What would make it more than a question:** a definition of the distance (shortest
  continuation path in the 128-position graph? fewest entries in a log that establish
  the relation? fewest grants?), plus one worked pair where two different routes are
  compared and the shorter one is actually shorter by the definition.

### M2 — A crease pattern is a plan written flat; a STREAM log is a record written in sequence

- **Origami:** the crease pattern is the complete design, written down before folding;
  the folded form is what the pattern becomes; unfolding recovers the pattern.
- **STREAM:** the log is the complete record, written entry by entry; replay folds the
  whole log to rebuild state (stateₙ = apply(stateₙ₋₁, entryₙ)); views are pure folds
  of the log, computed and never written back (d-085).
- **Tag: confirmed resonance, with a reversal worth keeping.** Both systems have a
  flat/sequential form that *is* the thing, and a derived form that is computed from
  it. But the direction of "plan" is reversed: in origami the pattern is written first
  and the folded form follows; in STREAM the log is written first and the state/views
  follow. The log is not a plan for a future folding — it is the record of foldings
  already performed. Confusing the two directions would mislead: a STREAM log does not
  say what *will* happen, only what was recorded.
- **The useful residue:** the crease pattern's completeness — locations + mountain/valley
  assignment + stacking order — is a checklist STREAM already mirrors in its own way:
  a log entry needs its position, its facts, and its place in the sequence (the stacking
  order is the log order). A "complete description" test for a STREAM trace — does this
  trace record everything needed to replay it, with nothing left to the reader's
  discretion? — is the same kind of question, and v0.1c §10 conformance (same verdicts
  + same whole end state) is already its answer in kernel terms.

### M3 — Unfolding a sheet vs unfolding from a genesis mark

- **Origami:** unfolding a model yields its crease pattern; unfolding restores positions
  but not the uncreased sheet.
- **STREAM:** the unfolding kernel starts from one genesis mark — one unit of kind —
  and unfolds outward into the 128 positions (c = 64F + 32S + 16M + 8O + 2R + D), 128
  positions × 4 phases = 512 fact-forms; the v0.1c2 seed A1 *generates* the 128, the
  moves, and the 768 continuations from a first distinction; launch profiles are
  unfoldings of different depths.
- **Tag: confirmed resonance, as language — and one sharp difference.** Both use
  "unfolding" for the move from a compact beginning to the space of what can happen
  (the Winskel comparison records the same resonance, R1). The difference: origami
  unfolding is an inverse operation — it takes a finished folded thing back to its
  plan. STREAM unfolding is a *generative* operation — it takes a first distinction
  forward to a vocabulary that did not exist before the unfolding. Origami unfolds to
  recover; STREAM unfolds to create. The physical caution also carries over as a
  question, not a claim: in origami a fold leaves a mark, so unfolding is not undoing;
  in STREAM, does a reversed anchor (d-092, μ) or a refused entry leave a comparable
  trace — and the answer there is already yes in kernel terms (refusals are journaled,
  the Reader marks entries unsupported while kernel verdicts stand), which is a
  confirmed resonance worth noting, not a new idea.

### M4 — Seven axioms, no eighth; eight moves, 768 continuations

- **Origami:** seven single-fold operations, proved complete by Lang — a small move
  set from which every single fold is one of the seven. Some operations have zero
  solutions: completeness does not mean every request succeeds.
- **STREAM:** an 8-element monoid of moves, 16 stems, 768 legal continuations; a
  continuation cell may differ only in bits 1, 8, 16 (§13.5); moves keep the stem
  (mask 0x66). The kernel's guard pipeline refuses entries that do not satisfy the
  rules, with codes.
- **Tag: amusing comparison only — with one open question inside it.** The numbers
  (7 vs 8) are a coincidence, and the structures are different kinds of thing: the
  axioms enumerate *alignments* of points and lines; the monoid enumerates *transitions*
  between positions. Do not map them onto each other. The open question is the
  *shape* of the claim, not its content: has STREAM ever stated, as Lang stated for
  the axioms, that its move set is complete — and if not, is completeness of the move
  set a thing worth proving, or is the monoid simply what the seed generates? That is
  a question for the seed-math work (v0.1c2), not a claim that the answer is yes.
  The companion point is real and worth keeping: in origami, a complete move set still
  refuses requests (axioms 5 and 6 can have zero solutions). STREAM's refusals are the
  same shape of fact — a rule can be complete and still say no — and that is already
  how the kernel behaves.

### M5 — Local conditions are arithmetic; global foldability is hard

- **Origami:** Maekawa (|M − V| = 2) and Kawasaki (alternating angle sums 180°) decide
  a single vertex by inspection, independently, and both are necessary. Global
  flat-foldability is NP-hard; even the layer order of a known-foldable pattern is
  NP-hard.
- **STREAM:** the kernel's guard pipeline checks each entry locally in order — bytes,
  chain/seals, header/context, identities/births, derive (refusal 500 on stored/derived
  mismatch), links, guards (702 before 705), effect, commit — and each check is cheap.
  Replay is deterministic: same bytes + policy packs → same verdicts and same whole
  end state (§10 conformance). STREAM proves things about its finite space by
  exhaustion over 128 cells (Lean, `test_laws.py`).
- **Tag: confirmed resonance.** The *shape* of the difficulty is the same in both
  systems: local checks are easy and global consistency is where the work lives. In
  origami the global problem is layer ordering; in STREAM the global problem is the
  end state after a whole log — which is why replay folds the *whole* file, every time,
  rather than trusting stored state. The resonance is a reason to keep replay
  exhaustive, and a warning against any future shortcut that checks entries only
  locally: Maekawa and Kawasaki are both necessary and neither is sufficient, and a
  STREAM analogue of that warning is that a per-entry guard pass is not a conformance
  proof. That is already STREAM's position (§10); origami supplies the language for
  saying why.
- **Open question inside it:** is there a STREAM analogue of the *layer-order*
  problem — a global question that is easy to state, hard to decide, and invisible to
  local checks? Candidates: whether two logs that agree entry-by-entry agree in end
  state under different pack policies; whether a set of grants is jointly satisfiable;
  whether a batch is atomic in all interleavings. None of these is known to be hard;
  the question is whether any of them has been asked. (Layer: kernel/runtime and
  combinatorial/mathematical; evidence tag would be hypothesis/open question until a
  probe exists.)

### M6 — TreeMaker: design from a tree; STREAM: design from a first distinction

- **Origami:** TreeMaker reduces a subject to a weighted tree, turns flaps into
  circles by the isometry constraint, packs the circles, and derives the crease
  pattern. Design (any tree-shaped base can be folded from a large-enough sheet) is
  much easier than foldability. The tree is the *specification*; the pattern is
  *derived*.
- **STREAM:** the v0.1c2 seed A1 computes the kernel tables — 128 positions, weights,
  moves, 8-element monoid, 768 continuations, 16 stems — from a first distinction.
  The seed is the specification; the tables are derived, not typed.
- **Tag: confirmed resonance.** This is the strongest structural parallel in the file.
  Both systems have the same architecture: a compact specification (a tree / a first
  distinction) plus a derivation (packing / seed computation) that produces the full
  working structure, with a hard constraint doing the real work (paper cannot stretch /
  the distinction's laws). The TreeMaker lesson that transfers cleanly is about
  *where the design lives*: in origami the design lives in the tree, not in the
  pattern; in STREAM the design lives in the seed, not in the tables. That is already
  STREAM's direction (law-based genesis as the baseline, Dec 3). What TreeMaker adds
  is a *method* shape worth imitating: state the wanted structure as a tree first, then
  derive — and, just as usefully, state what the method cannot do (TreeMaker gives
  uniaxial bases only; packing is necessary, not sufficient; no optimality guarantee).
  A STREAM analogue of that honesty would be: for any derivation from the seed, state
  which structures it can produce, which it cannot, and what it does not guarantee.
- **Amusing comparison only, attached:** the circle-packing picture itself — flaps as
  discs that must not overlap — has no STREAM counterpart. Do not go looking for
  circles in the 128 positions.

### M7 — A folded stack: many layers touching at one point

- **Origami:** a flat-folded shape is a stack: many layers of the same sheet lying on
  top of one another, all touching at the folded point, with a definite stacking order
  (which layer is on top of which). The stacking order is part of the complete
  description, and it is the hard part (NP-hard to find, even when the pattern is
  known to fold).
- **STREAM:** many entries, identities, and grants can share one book, one anchor, or
  one register entry; a book holds many facts; a time anchor is cited by many entries;
  the Register holds identities that many entries point at.
- **Tag: open question.** The question is whether "which layer is on top" has a STREAM
  analogue worth naming: when many entries touch one book or one anchor, is there an
  ordering among them that matters — and if so, is it the log order, the causal order
  derivable from links, or something else? The Winskel comparison already asks the
  neighbouring question (Q1: a derived partial-order view of a log; Q4: does replay
  order change the result for independent paths). The folded-stack image adds one more
  phrasing of the same question: a stack is a set of things in contact *with an
  order*; a book is a set of entries in contact — with what order? If the answer is
  "log order, and that is all there is", the analogy is exhausted and that is a fine
  result. If the answer is "there is also a causal order, and the two can disagree",
  then the stack image has done real work: it says the disagreement is not a bug but
  the structure itself, and the Reader's job is to show both orders.
- **What would test it:** the Q4 probe (swap independent entries, compare end-state
  hashes over the 52 v0.1c vectors). If swapping changes nothing, the stack has one
  order that matters; if it changes something, the stack has two.

### M8 — The fold-and-cut theorem: bring everything onto one line, then one cut

- **Origami:** any straight-line drawing can be brought onto a single line by folding
  alone (straight skeleton: shrink faces, vertices trace bisectors, fold along them);
  one straight cut then releases the whole drawing. The folding does all the
  bringing-together; the cut is one act at the end.
- **STREAM:** a trace is a sequence of entries; a batch is all-or-nothing; a seal
  covers a segment; a view is computed from the whole log.
- **Tag: amusing comparison only.** The theorem is about geometry — aligning edges in
  the plane — and STREAM has no plane. But the *shape* of the move is a useful
  provocation, and it is worth stating as one: is there a STREAM operation that is
  "bring everything relevant onto one line, then one act"? Candidates worth one
  sentence each, and no more: a seal, which brings a whole segment under one check;
  a batch, which commits many facts together or not at all; a view, which brings a
  whole log onto one screen. None of these is a fold-and-cut; the resemblance is in
  the rhythm (many preparations, one decisive act), and rhythms are cheap. Keep it as
  a design-feeling note, not a research claim.

### M9 — Simple folds: one line at a time

- **Origami:** simple folding — folding along one line at a time — is the practical
  form (sheet-metal bending), and it is strongly NP-complete in general, with
  polynomial cases for maps.
- **STREAM:** replay applies one entry at a time, in log order; each entry's facts
  take effect together or not at all.
- **Tag: amusing comparison only.** "One at a time" is where the resemblance ends:
  origami's hardness is about choosing the *order* of fold lines; STREAM's order is
  given (the log). The one transferable caution is about *order dependence*: in simple
  folding, the order of folds matters and a wrong early fold can make the pattern
  unfoldable; in STREAM, the order of entries is the log, and the Q4 probe (does
  swapping independent entries change the result?) is exactly the question of whether
  STREAM has an order-dependence of the same shape. That probe is already proposed;
  origami adds no new content to it, only a second way of saying why it matters.

### M10 — Mountain and valley: two directions of the same act

- **Origami:** every crease is mountain (away) or valley (toward); flip the sheet and
  they swap. The assignment is part of the complete description, and Maekawa counts
  the difference.
- **STREAM:** entries have direction D (into/out of), phase (instant/begin/sample/end),
  and the O bit (self/other); the 8-element monoid's moves include reversals (μ
  reverses a time anchor, d-092).
- **Tag: amusing comparison only.** Direction bits are not mountain/valley folds, and
  the Maekawa count (|M − V| = 2) has no STREAM counterpart — do not go looking for
  one. The only residue worth keeping is a feeling: in origami, the *same* crease
  pattern with a different mountain/valley assignment is a different folding, and the
  assignment is data, not decoration. In STREAM, the same log with different
  phase/direction bits is likewise a different log. That is a truism in both systems,
  and it is the whole content of this mapping.

---

## 3. Concrete enrichments worth trying — labs or sketches, not spec changes

Each enrichment states what it is, what would test it, and what would falsify the
analogy. None of them changes the spec, the kernel, or the Reader. Each is small
enough to be one lab or one sketch.

### E1 — A "fold distance" between positions and principals

- **What:** define, for a pair of STREAM positions (or principals, or books), the
  minimum number of moves — or of entries — needed to bring them into relation.
  Candidates to try, in order: (a) shortest continuation path in the 128-position
  graph under the monoid (purely combinatorial, computable by exhaustion over 768
  continuations); (b) fewest entries in a log that establish a stated relation
  between two principals (needs a fixture and a kernel run); (c) fewest grants in a
  chain from A to B (authority distance). Start with (a): it needs no new machinery.
- **What would test it:** compute (a) for all pairs and look at the distribution —
  is it a real metric (symmetric? triangle inequality? diameter small?), or does it
  collapse (everything distance 1 or 2, or everything unreachable)? Then try (b) on
  one concrete pair (e.g. a partner recording a claim on behalf of an undertaking —
  the path-schema proposal's own worked miniature example) and see whether the
  entry-count distance and the continuation distance agree, disagree, or measure
  different things.
- **What would falsify the analogy:** if (a) is trivial (diameter 2, everything
  adjacent to everything) the metric says nothing and the fold image was only
  decorative; if (b) depends entirely on which grants happen to exist, then "distance"
  is a property of a particular log, not of the positions, and the right name for it
  is not a distance but a *path length in this log* — which is still a useful notion,
  but a different one. Either outcome is a result; the enrichment is the *asking*,
  not a particular answer.
- **Path-schema framing:** question + intended capability (can closeness between
  positions be measured?); layer combinatorial/mathematical first, kernel/runtime
  second; starting conditions given (128 positions, monoid, 768 continuations) and
  unknown (whether any distance so defined is informative); outcome split
  observed/interpretation/limit.

### E2 — A crease-pattern-style diagram of one STREAM trace

- **What:** draw one real trace (a short log, or one v0.1c vector) as if it were a
  crease pattern: the entries as creases, the relations between them (continuations,
  `cites`, grants) as the pattern's lines, and the end state as the folded form —
  the same trace shown flat (the log, in order) and folded (the state it produces,
  with the entries that touch one book stacked). A static diagram first; an
  interactive one only if the static one earns it.
- **What would test it:** show it to someone who knows the trace and ask whether the
  diagram shows anything the log listing does not — specifically, whether the
  "stacked" view makes visible which entries touch the same book or anchor, and
  whether any contact it shows is surprising. If it shows nothing new, it is
  decoration; if it shows a contact that the log order hides, it is a view worth
  keeping (and it is, in effect, the derived partial-order view of Winskel Q1,
  drawn in origami clothes).
- **What would falsify the analogy:** if every contact the diagram shows is already
  obvious from the log order, or if the diagram needs arbitrary layout choices that
  create apparent contacts that are not real, then the crease-pattern picture is
  misleading for traces and should be dropped. The test is the same as for any
  visualisation: does it reveal, or does it invent?

### E3 — An unfolding/folding pair of views in the Reader

- **What:** a Reader sketch (paper only, no code) with two paired views of the same
  log: an *unfolded* view (the log flat, in order, with the genesis mark and the
  derivation of each entry's position visible) and a *folded* view (the current state
  — books, balances, open phases — with the entries that produced each element
  stacked behind it, reachable by opening the stack). The pair is the origami idea
  that a folded form and its crease pattern are the same object in two states.
- **What would test it:** the sketch is judged by one question — can a reader go from
  the folded view to the exact entries that produced a given state element, and back,
  without losing their place? That is a usability test on a sketch, not a build. It
  touches the Reader design that is still next work (handover §5.1) and the d-085
  view discipline (views computed, never written back), so the sketch must respect
  both: the folded view shows state, the unfolded view shows the log, and neither
  writes anything.
- **What would falsify the analogy:** if the two views turn out to be the views the
  Reader already has (a log view and a state view) with new names, then origami added
  nothing and the sketch should be filed as a naming suggestion, not a design. If the
  "stack" interaction (open a state element, see the entries behind it) turns out to
  be unimplementable without storing derived state, then the sketch conflicts with
  d-085 and should be dropped on that ground.

### E4 — A probe: does some trace admit a shorter equivalent trace?

- **What:** take a real trace (one v0.1c vector, or a short log from the Reader study)
  and ask whether a shorter trace — fewer entries, or fewer moves — produces the
  same end state (same verdicts + same whole end state, §10 conformance). This is the
  origami question "can this be folded in fewer folds?" asked of a log, and it is the
  empirical companion to E1: fold distance is only interesting if some traces are
  longer than they need to be.
- **What would test it:** run the probe over the 52 v0.1c vectors: for each, try
  deleting or merging entries and re-running the kernel; record which traces admit a
  shorter equivalent and which do not. The kernel is the judge — the probe is a
  replay/test observation, not a judgement call.
- **What would falsify the analogy:** if no trace admits a shorter equivalent (every
  entry is load-bearing), then STREAM traces are already minimal and the
  shorter-trace question is closed for the tested cases — a clean negative result.
  If *every* trace admits a shorter equivalent, something is wrong with the notion
  of "equivalent" (probably the end-state comparison is too coarse), and the probe
  needs a stricter equivalence before it means anything. Either way, the probe
  answers a question the kernel can settle, which is the best kind of enrichment.
- **Note on scope:** this probe overlaps the Winskel Q4 probe (swap independent
  entries, compare end-state hashes) and the polycursion tests (does replay order
  change the result for independent paths?). Run them together as one probe family,
  not three separate ones.

### E5 — A Huzita–Hatori-style table for STREAM's moves (a sketch, not a claim)

- **What:** a one-page table, modelled on the seven axioms, that lists STREAM's
  moves as "bringing-into-contact" operations: for each move, what it brings into
  touch (which positions, which roles), what it requires (which guards, which grants),
  and whether it can fail (which refusal codes). The point of the exercise is the
  *table*, not the content: forcing each move into the form "brings X onto Y,
  requires Z, fails with code C" and seeing which moves resist that form.
- **What would test it:** the moves that resist the form are the finding. If all
  eight moves fit the form cleanly, the table is a useful teaching page. If some do
  not — if a move's content is not a bringing-into-contact at all — then the table
  has shown the limit of the fold image, which is itself the result (see §4).
- **What would falsify the analogy:** the table is a sketch; it cannot be falsified,
  only found useful or not. The honest criterion is whether anyone reaches for it
  when explaining a move. If nobody does, it was an amusing comparison, and it stays
  filed as one.

---

## 4. What does NOT carry over — where the analogy breaks

These are stated as breaks, not as puzzles to solve. Forcing any of them would
mislead.

1. **Geometry vs combinatorics.** Origami is geometry: points, lines, angles,
   distances in the plane, and theorems about them (Kawasaki's angle sums, the
   circle-packing inequality). STREAM is combinatorics: 128 positions, an 8-element
   monoid, 768 continuations, all enumerable and provable by exhaustion. There is no
   plane in STREAM, no angle to sum, no distance to preserve. Any mapping that needs
   a geometric fact (an angle, a bisector, a packing) has no STREAM side to land on.
   The fold image survives this break only where it is about *contact and order*,
   not about *shape*.
2. **Continuous paper vs discrete entries.** A sheet is continuous: a fold can be
   placed anywhere, a crease can be drawn at any angle, and the interesting questions
   are about existence (is there a folding?) and optimality (the smallest square?).
   A STREAM log is discrete: entries are atomic, positions are 128 in number, and
   the interesting questions are about acceptance (does the kernel accept this entry?)
   and conformance (does replay give the same end state?). Continuity is doing real
   work in origami — it is what makes the Huzita–Hatori axioms an enumeration of
   *alignments* rather than a list — and it has no counterpart in STREAM.
3. **Physical contact vs recorded relation.** When two points of paper touch, they
   are in the same place; the contact is the fact. When two STREAM principals are
   brought into relation, the relation is *recorded* — a grant, a `to` entry, a
   `cites` link — and the record is the fact, not any physical proximity. A folded
   stack's layers are in contact whether or not anyone records it; a STREAM relation
   does not exist until it is recorded, and it ceases to be checkable if the record is
   lost. The fold image must never be allowed to suggest that relations in STREAM
   exist apart from their records. (This is also why the "origami indexing" phrase is
   a misnomer for STREAM: there is no index that folding creates; the Register is a
   record, and folding does not index it.)
4. **The sheet is conserved; a log only grows.** Paper is neither created nor
   destroyed by folding; the sheet you end with is the sheet you started with, only
   rearranged. A STREAM log is append-only: entries are added, never removed, and the
   log you end with is longer than the log you started with. Reversal in STREAM (μ
   reversing a time anchor, d-092) is a recorded act with its own entry, not an
   unfolding of the paper. The origami image of "fold and unfold the same sheet"
   therefore misdescribes the log's arrow of time. Unfolding a log (replay) does not
   return you to the genesis mark; it rebuilds the present state from the whole past.
5. **Design vs foldability asymmetry does not transfer as stated.** In origami,
   designing a base is easier than deciding whether a pattern folds, and TreeMaker
   exploits that. In STREAM, the corresponding asymmetry — if there is one — has not
   been established: it is not known whether designing a log (writing entries that
   the kernel accepts) is easier than deciding something about a log, because the
   "something" has not been named. The M5 open question (is there a hard global
   question invisible to local checks?) is the honest form of this point; asserting
   the asymmetry without naming the hard question would be borrowing origami's
   conclusion without its premise.
6. **No mountain/valley, no Maekawa count, no Kawasaki angles in STREAM.** Stated
   flatly because these are the parts most likely to be forced: direction bits (D),
   phase, and F/S/O are not mountain/valley assignments; there is no |M − V| = 2
   condition on STREAM entries, and looking for one would be numerology; there are no
   angles in the 128 positions to sum. The local/global lesson of §1.4 transfers; its
   arithmetic does not.
7. **"Minimal" means different things.** In origami, minimal can mean fewest folds,
   smallest square, fewest seams — each a well-defined optimisation with its own
   hardness. In STREAM, "minimal Moves" (the owner's phrase) does not yet have a
   definition: fewest moves, fewest entries, fewest grants, and shortest continuation
   path are four different minima, and they need not agree. Until one is defined and
   measured (E1), "minimal" in STREAM is a direction of interest, not a quantity.

---

## 5. Next steps — questions for the owner, not decisions

1. **Fold distance (E1):** is "the minimum number of moves/entries that brings A and
   B into relation" a quantity you want defined — and if so, which minimum: shortest
   continuation path in the 128-position graph, fewest entries in a log, or fewest
   grants in a chain? The combinatorial one (shortest continuation path) can be
   computed by exhaustion with no new machinery; the other two need fixtures.
2. **The trace diagram (E2):** would a crease-pattern-style drawing of one real trace
   — flat log and folded state side by side, entries that touch one book stacked — be
   worth one sketch, to see whether it shows anything the log listing hides? If so,
   which trace: a v0.1c vector, or a Reader-study log?
3. **The shorter-trace probe (E4, with Winskel Q4):** should the probe family run —
   swap independent entries and delete/merge entries, comparing end-state hashes over
   the 52 v0.1c vectors — as one piece of kernel work? It is the most directly testable
   thread in this file, and it answers both the replay-order question and the
   shorter-trace question at once.
4. **The paired Reader views (E3):** is the unfolded/folded pair — log flat with
   derivations visible, state folded with entries stacked behind each element — a
   sketch worth making while the Reader design is still next work, or should it wait
   until the Reader design itself is under way?
5. **The move table (E5):** is a Huzita–Hatori-style table of the eight moves, each
   forced into "brings X onto Y, requires Z, fails with code C", worth one page as a
   teaching sketch — knowing that the moves which resist the form are the finding?
6. **Scope check:** is there a thread here you want pursued first, or is this file
   enough for now — filed as inspiration, to be picked up when one of these questions
   becomes the next thing?

---

## Sources

- STREAM baselines: `../README.md` (master-overview baseline section), workspace orientation map (not landed),
  `winskel-ictac-2015.md` (and through them: v0.1c spec, Dec 8 handover, Dec 5
  initialization-synthesis lab, reader register, Dec 10 comparison).
- Demaine, Demaine et al., "Recent Results in Computational Origami" —
  https://martindemaine.org/papers/OSME2001/paper.pdf
- Eppstein, "Computational Complexities of Folding" (OSME 2024) —
  https://ics.uci.edu/~eppstein/pubs/Epp-OSME-24.pdf
- Akitaya, Cheung & Demaine, "Box Pleating is Hard" —
  https://erikdemaine.org/papers/BoxPleatingHard_JCDCGG2015full/paper.pdf
- Akitaya, Demaine & Ku, "Simple Folding is Really Hard" (JIP 2017) —
  https://erikdemaine.org/papers/SimpleFolds_JIP/paper.pdf
- Lang, "A Computational Algorithm for Origami Design" (TreeMaker) —
  http://courses.csail.mit.edu/6.885/fall04/erik_notes/anydpi/L18_paper.pdf
- Lang & Demaine, "Facet Ordering and Crease Assignment in Uniaxial Bases" —
  https://erikdemaine.org/papers/TreeMaker_OSME2006/paper.pdf
- Demaine, Demaine & Lubiw, fold-and-cut problem —
  https://erikdemaine.org/foldcut/ and https://en.wikipedia.org/wiki/Fold-and-cut_theorem
- Huzita–Hatori axioms — https://en.wikipedia.org/wiki/Huzita%E2%80%93Hatori_axioms
  and https://www.origami-folding.com/essays/one-fold-at-a-time/
- Kawasaki's theorem — https://en.wikipedia.org/wiki/Kawasaki%27s_theorem ; Maekawa's
  theorem — https://en.wikipedia.org/wiki/Maekawa%27s_theorem
- Tree method / flap-circle argument —
  https://www.origami-folding.com/essays/a-flap-costs-a-circle/
- Fold-and-cut construction —
  https://www.origami-folding.com/essays/one-straight-cut/
- Folding as reflection — https://atelierfactory.jp/ai-kaisetsu/origami-math/en.html

*Standing restated: inspiration only. Nothing in this file changes the spec, the
kernel, or the Reader, and no analogy here is a claim about STREAM.*
