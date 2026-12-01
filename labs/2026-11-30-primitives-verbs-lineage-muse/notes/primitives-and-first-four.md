# Primitives, restated — and the first four positions, asked afresh

**Status:** Working document, 2026-11-29. Nothing here is decided. Claims are marked
**stipulated** (a convention we chose), **derived** (forced by what came before),
**strong** (well-supported but not forced), **promising** (newest, least tested), or
**interpretive** (a naming choice, not a derivation). Sources: `docs/kernel-model/DIGEST.md`
§1–§2, `design/stream/relations-and-matrix.md`, the Genesis tier-1 notes, the slot-naming
candidates (`stream-unfolding-lab-prep/08`), and the 75-entry corpus
(`docs/kernel-model/test/corpus.json`). The 128-positions table is at
`workspace/your_files/stream-128-positions/stream-128-positions.md`.

---

## 1. The primitives, restated

There are three primitives and four operations. The primitives are what the system
is *made of*; the operations are what you *do* with them. Nothing else is primitive —
everything else in STREAM is built from these by the thirteen steps in §2.

### The three primitives

| Primitive | Plain words | What it assumes | What it produces |
|---|---|---|---|
| **boundary (distinction)** | A cut that separates an inside from an outside. To draw a boundary is to say: this side is marked, that side is not. | That there is something to cut — a domain of addressable positions or entities, Ω, supplied in advance. The cut does not create the domain. | The four relations, and direction into or out of. |
| **next (succession)** | One thing after another. Before/after, first/second, counting. | That there is an order in which things can be placed — a sequence, not just a set. | Order, counting, addresses, quantities, phase. |
| **same (equality)** | Two occurrences being the same one, or two different ones. | That occurrences can be told apart and identified again — identity precedes naming. | Identity; self versus other. |

**Chosen constants (stipulated, not derived):** the character set (ASCII) and the hash
(SHA-256). These are choices the seed makes; the derivation does not produce them.

Two warnings from the Genesis notes, kept here because they bound everything below:

- A pure distinction does not supply physical time. Re-entry is said to give time,
  but the Genesis grading calls that interpretive: a specific state transition and
  succession rule are still needed. **Time in STREAM comes from `next` plus a clock
  declared in GENESIS, not from the mark alone.**
- The minimum fixed reader needs a representation of input, a way to delimit an
  expression, operation dispatch, a rule for equality/normalisation, an outcome channel,
  and a trust profile. **None of these follows from an unrepresented "nothing."**
  The seed is minimal, not nothing.

### The four operations

| Operation | Plain words | What it assumes | What it produces | *Laws of Form* root |
|---|---|---|---|---|
| **cross** | Go from one side of a boundary to the other. | A boundary already drawn, with two sides. | A change of side; applied twice, you are back where you started. | Crossing twice returns you. |
| **call** | Say which side: is, or is not. | A boundary already drawn, and something to say it about. | An assertion (is / is not); called twice, it is the same assertion. | Marking twice is marking once. |
| **combine** | Take two distinctions together, side by side. | Two distinctions that can be held at once. | A product: the answers multiply. Two binary distinctions give four cells. | Marks side by side. |
| **re-enter** | Apply a distinction to the space that contains it — draw the distinction inside its own domain. | A space that can contain a description of itself, and a state-update function that can apply a distinction to a state containing its own description. | Self-reference; oscillation; and, by the DIGEST's claim, time. | Re-entry gives oscillation, and so time. |

**The recursion (stipulated as a design rule, not proved):** every distinction is a
boundary, so it begets its own into and out of. Applying one distinction to another
begets a new distinction. This is the engine that makes the counts grow — but note
what it does *not* say: it does not say the new distinction is *meaningful*. Meaning
is attached afterwards, by the naming map. The Genesis notes put it plainly: "n
independent binary choices yield 2ⁿ leaves… This is a valid combinatorial derivation
**after** the axes have been defined. The numbers do not determine the meanings."

### The count table, steps 0–13

Step 0 is not in DIGEST §2 (which starts at step 1); it is in the 128-positions
table. It is included here because the derivation needs a starting point, and the
starting point is itself a choice.

| Step | Operation | Applied to | Produces | Count | Grade | Why that grade |
|---|---|---|---|---|---|---|
| 0 | — | nothing | the unmarked state, S₀ | 1 | **stipulated** | S₀ is a formal empty state defined inside the model, not a metaphysical nothing. We *declare* a starting point; the mark does not derive it. |
| 1 | given | nothing | the mark: marked / unmarked | 2 | **forced** | Given a distinction, there are exactly two sides. Nothing else is possible. |
| 2 | cross | the mark | direction: into, out of | 2 | **forced** | A boundary has two sides; crossing goes one way or the other. |
| 3 | call | the mark | assertion: is, is not | 2 | **forced** | Calling says which side; there are two sides to say. |
| 4 | combine | direction × assertion | the four relations: in, is, may, to | 4 | **forced in count, interpretive in naming** | 2 × 2 = 4 is forced. That the four cells *are* in/is/may/to is a naming choice — see §2. |
| 5 | cross | each relation | acts: each relation into or out of | 8 | **forced** | Every distinction begets its own into and out of (the recursion). |
| 6 | call | an act | fact / possible | 16 | **strong** | Calling an act asserts it happened or not yet. Well-supported, but it assumes an act can be *called* the way a mark can — a second use of `call` at a new level. |
| 7 | re-enter | the log's own boundary | frame / world | 32 | **strong** | Re-entering the log's boundary splits "about the record" from "about the work." Strong, but it assumes the log *has* a boundary that can be re-entered — i.e. the log is itself a thing in the world it records. |
| 8 | call | what crosses | sign / substance | 64 | **strong** | Calling what crosses distinguishes a record of something from the thing itself. Assumes the crossing thing can be sorted into record vs thing — which is itself a distinction the system has to make, not one it is given. |
| 9 | call `same` | subject and object | self / other | 128 | **promising but newest** | `same` is only used here, for the first time, nine steps in. It assumes subject and object exist as things `same` can be applied to — but subject/object are only *named* at step 12. The grading is honest about this: promising, newest, least tested. |
| 10 | re-enter | time | phase: instant, begin, end, sample | ×4 | **forced** | Given re-entry and succession, phase follows. But see the warning above: this is forced only if time is already available as succession; the mark alone does not supply it. |
| 11 | cross | each context line | crossings between rows: sensing, actuating, realising, anticipating, recording | +5 kinds | **strong** | Crossing a context line is a genuine operation, but the five kinds are a *list*, not a derivation — nothing in "cross" yields exactly these five. See §3. |
| 12 | combine, inside a fact | direction × assertion | roles: subject, object, kind, measure | 4 per fact | **strong** | Same combine as step 4, applied at a new level. The count (2 × 2 = 4) is forced; that the four cells are *these* four roles is stipulated. See §3. |
| 13 | call, repeated | a kind | kind trees | as deep as needed | **strong** | Calling a kind repeatedly refines it. Assumes kinds can be subdivided without limit and that subdivision preserves the kind's meaning. |

---

## 2. Revisiting the assumptions, steps 0–12

For each step, the thing it takes for granted that no earlier step established.

### Step 0 — the unmarked state

**Assumption:** that there is a state to start from, and that it can be represented
(S₀, the empty formal state). The philosophical "nothing" — the ground prior to the
subject/object split — is *not* this. S₀ is a defined, empty container; the medium
(a machine, characters, a hash, an agreed seed) is supplied before anything is read.
**What is smuggled in:** the entire medium. DIGEST §7 is explicit: "a physical
difference, a machine, characters, a hash, and an agreed seed." None of that is
derived. The seed's claim is to *minimise and document* those conditions, not to
make them disappear.

### Step 1 — given: the mark

**Assumption:** that a distinction can be drawn at all — that there is a domain Ω
to cut, and that cutting it yields exactly two sides with nothing left over.
**What is smuggled in:** Ω itself, and the idea that a cut is clean (no third side,
no remainder). The Genesis notes keep ∅, 0, ⊥ and *unknown* distinct for exactly
this reason: the unmarked side is a contextual complement, not a void.

### Step 2 — cross: direction

**Assumption:** that the two sides of a boundary are traversable — that "going from
one side to the other" is a meaningful act, and that the two directions (into, out
of) are the *only* directions. **What is smuggled in:** movement. The mark is
static; crossing adds a dynamics the mark does not contain. Crossing twice returns
you — but that is a law *asserted* about crossing, not something the mark proves.

### Step 3 — call: assertion

**Assumption:** that a boundary can be *said* — that there is a language in which
"is" and "is not" can be uttered, and that saying it twice is saying it once.
**What is smuggled in:** a speaker and a language. Call is the first operation
that produces a *claim* rather than a state, and a claim needs someone to make it
and something to make it about. Neither is established by steps 1–2.

### Steps 0–3 follow naturally — and here is why

Morgen's prompt: steps 0–3 follow naturally. They do, and the reason is worth
stating: each of them uses only what the previous step handed it. Step 1 needs a
domain (supplied, step 0). Step 2 needs a boundary (step 1). Step 3 needs a boundary
(step 1) and nothing else. No step reaches forward for a meaning that has not been
introduced yet. The operations are applied to their own output, in order, with no
new kind of thing smuggled in beyond the medium itself. That is what "follows
naturally" means here — and it is the standard the later steps are judged against.

### Step 4 — the first combine: a different kind of act

**Assumption:** that two distinctions can be held together at once, and that their
product is a new distinction with four cells — and, crucially, that those four cells
are **in / is / may / to**.

This is where the derivation changes character, and Morgen is right to mark it.
Steps 1–3 each *use* one distinction. Step 4 *composes* two of them, and the
composition does two things at once that the earlier steps never did:

1. **It creates a product space.** Direction (into/out) × assertion (is/is not)
   gives four ordered pairs. The count is forced. But the product is a *new kind of
   object* — a cell in a 2×2 grid — and nothing in `cross` or `call` says what a
   cell *is*. Combine is, in the Genesis notes' words, "best treated as STREAM's
   description of composing/juxtaposing distinctions, not as a fifth theorem forced
   by the mere existence of a mark." The operation is stipulated; only the count is
   forced.
2. **It names the cells.** In/is/may/to are *interpretive conventions* attached by
   a table. The equations alone do not say that the mark means "is" in one operand
   position and "into" in another. The Genesis probe is explicit: the probe "forms
   the four ordered products P(assertion, direction) and applies X to each product,
   yielding eight distinct normal forms… It then attaches labels through a table.
   This is a finite formal construction, but the labels 'is / is not,' 'into / out,'
   the relation names, and the act names remain **interpretive conventions**."

**What "proto-established" means here.** At step 4, two things get *proto*-established
— settled in outline, open in detail:

- **Permission, proto-established.** The cell that will become MAY is the one where
  a *change* meets *membership*: is a change allowed inside a boundary? That
  question is now askable — the grid has a cell for it. But what is *not* settled
  is anything that makes permission work: who grants it, what its scope is, how
  deep delegation goes, what root it traces to, what a refusal is. Those arrive
  much later — delegation rules (BKL-03: child grant ⪯ parent by action subset,
  nested scope, contained validity, strictly smaller depth), GENESIS roots, refusal
  as a first-class transition (BKL-06). Step 4 establishes *that permission is a
  distinct kind of question*; it does not establish *how permission is decided*.
  The full MAY is a contract (a logic, a fold, a behaviour along containment),
  and the contract is written later, in the seed and the workbook — not derived
  at step 4.
- **Direction, proto-established.** The cell structure gives each relation an
  into/out-of orientation (step 5 makes this explicit as acts). But what "into"
  *means* is not yet settled per relation — and the direction-bit work (2026-11-29)
  shows it cannot be settled uniformly: D1b gives D a different meaning per
  relation (IN open/close, IS assert/withdraw, MAY grant/revoke, TO
  incoming/outgoing), and no single uniform meaning survives five observables.
  Step 4 establishes that each relation *has* a direction; it does not establish
  what that direction means. The D bit's per-relation meaning is a later naming
  decision, and ACT end is still undecided (corpus D=0, preset direction 1).

**How step 4 gets taken into the 128 positions.** Steps 5–9 do not revisit the
step-4 naming; they *vary* it. Step 5 crosses each relation (8 acts). Step 6
calls each act (fact/possible). Steps 7–9 re-enter and call again (frame/world,
sign/substance, self/other). Each later step takes the four relations as given and
multiplies them by a new binary choice. So the 128 positions are 4 relations × 2
(directions) × 2 (modality) × 2 (frame) × 2 (sign) × 2 (self) — the step-4 grid,
varied 32 ways. That is why the step-4 naming matters so much: an interpretive
choice made at step 4 is carried, unchanged, into all 128 cells. If the pairing
is wrong — if the four cells are not in/is/may/to — then all 128 positions inherit
the error. Conversely, the *count* (128) survives any renaming: it is forced by the
axes, and the axes are the steps. The numbers do not determine the meanings; the
meanings are carried by the naming map, and the naming map is a separate label pack
precisely so it can be corrected without changing the kernel's fingerprint.

### Step 5 — cross each relation: acts

**Assumption:** the recursion — every distinction begets its own into and out of.
Applied to relations, this yields 8 acts. **What is smuggled in:** that a *relation*
is the kind of thing that can be crossed the way a boundary can. A relation is not
a boundary; it is a cell in a product. Treating it as crossable is the recursion
asserted, not proved. (It is also the step that makes the D bit real: each act now
has a direction.)

### Step 6 — call an act: fact / possible

**Assumption:** that `call` can be applied to an *act*, not just to a mark — and
that calling an act asserts whether it happened. **What is smuggled in:** a notion
of *performance*: an act is the kind of thing that either happened or did not.
The mark had no performance; the act does. This is the first appearance of time
as "already happened vs not yet" — before phase (step 10) formalises it.

### Step 7 — re-enter the log's boundary: frame / world

**Assumption:** that the log has a boundary, and that the log is itself a thing in
the world it records — so the boundary can be re-entered. **What is smuggled in:**
the log as an object. Until now the derivation has been about distinctions in the
abstract; now it is about *this* log, with an inside (the record) and an outside
(the work). The observer is part of the system being observed, and every view has
a blind spot — the Genesis notes' warning applies here first.

### Step 8 — call what crosses: sign / substance

**Assumption:** that what crosses a boundary can be sorted into "a record of
something" versus "the thing itself." **What is smuggled in:** the distinction
between representation and reality — the very distinction the system is supposed
to be *about*. It is applied here as a sorting operation, but the system has no
independent way to tell a sign from a substance; it relies on the kind declaring
itself. This is why the kind tree (step 13) and the kind's declared unit matter so
much later: the sign/substance call is only as good as the kind's declaration.

### Step 9 — call `same`: self / other

**Assumption:** that there is a subject and an object for `same` to be applied to
— and that "self" means "within the actor's own boundary." **What is smuggled
in:** the actor, the subject, and the object. None of these has been introduced
yet: subject/object are only *named* at step 12, three steps later. Step 9 uses
them before they exist. This is the derivation's most honest gap, and the grading
says so: promising but newest. It is also the live dispute: the corpus behaves as
if self/other tracks the *verb* (same actor is self for ACT, other for QUERY),
while the naming map says it tracks the *operands*. Morgen's decision (2026-11-29
13:43 EST) is to keep both readings until the corpus is re-read — which is, in
effect, a decision to leave step 9's assumption open rather than to close it by
fiat.

### Step 10 — re-enter time: phase

**Assumption:** succession (step 0's `next`) plus re-entry yields phase — instant,
begin, end, sample. **What is smuggled in:** that phase is a property of a *fact*
rather than of the log, and that four phases are the right number. The DIGEST
grades it forced, but the Genesis grading calls re-entry → time interpretive:
"a specific state transition and succession rule are still needed." Phase is
also where the 13 non-position ZAKO verbs live (MEASURE/OBSERVE/PROGRESS/COMPARE
as sample-phase names; CLOSE as the end phase of OPEN) — a sign that phase is
doing work the position grid cannot.

### Step 11 — cross each context line: the five crossings

**Assumption:** that crossing a context line yields exactly five kinds — sensing,
actuating, realising, anticipating, recording. **What is smuggled in:** the list
itself. Nothing in `cross` yields five kinds; five is a *count of kinds we
recognise*, not a derived number. The Genesis notes flag this directly: "The
grid's crossings between rows deserve executable definitions… They are not merely
unexplained bit toggles." See §3 for the full unpacking.

### Step 12 — combine inside a fact: the four roles

**Assumption:** that a fact has exactly four roles — subject, object, kind,
measure — and that they are the product of direction × assertion applied *inside*
a fact. **What is smuggled in:** the fact shape itself, and the claim that these
four roles are exhaustive. See §3.

---

## 3. Step 11 → 12, unpacked: what is packed into the jump

Morgen's sense is right: this is the most packed jump in the derivation. Two
operations that look sequential — cross (11), then combine (12) — are in fact
almost independent, and the thing that connects them is never stated.

### What step 11 says, exactly

"Cross each context line" produces "crossings between rows: sensing, actuating,
realising, anticipating, recording — +5 kinds." A *context line* is one of the
axes built in steps 6–9 (modality, frame, sign, self/other) — a line separating
two contexts. Crossing it is moving from one context to the other: from possible
to fact (realising), from world to frame (recording), from fact to possible
(anticipating), from substance to sign (sensing), from frame to world
(actuating). The five names are, on this reading, *names for the five context
crossings* — but the derivation never says which crossing is which, and there are
more than five context lines (four axes give eight directed crossings, before
phase). Five is a list, not a count.

### What step 12 says, exactly

"Combine, inside a fact, direction × assertion" produces "roles: subject,
object, kind, measure — 4 per fact." This is the *same combine* as step 4
(direction × assertion), applied at a new level: inside a fact rather than
across the whole grid. The count is forced (2 × 2 = 4). The naming — that the
four cells are subject/object/kind/measure — is stipulated, exactly as the
step-4 naming was stipulated.

### The gap: why would crossing yield four roles?

Nothing in step 11 yields four roles, and nothing in step 12 needs step 11.
The two steps are presented in sequence, which *implies* that 12 follows from
11 — but on the face of it, 12 is a fresh application of `combine` that could
have been stated at any point after step 4. The implied argument, reconstructed,
goes like this:

> A crossing is an event. An event needs someone who does it, something it is
> done to, a type that says what kind of event it is, and an extent that says
> how much of it there was. Those are subject, object, kind, measure. So a
> crossing *decomposes* into four roles, and the four roles are the inside of
> the crossing — the fact that records it.

That argument is plausible, but every step of it is an assumption. Unpacked:

**What each crossing kind contributes to each role** — on the reconstructed
reading:

| Crossing kind | Subject | Object | Kind | Measure |
|---|---|---|---|---|
| **sensing** | the observer (who senses) | the observed (what is sensed) | the sense-type (what kind of sensing: sight, reading, measurement) | the reading (a quantity, text, or hash — the value observed) |
| **actuating** | the actor (who acts) | the target (what is acted on) | the act-type (what kind of act) | the force / amount / duration (how much was done) |
| **realising** | the realiser (who makes it real) | the claim or possibility (what becomes fact) | the realisation-type (what kind of making-real) | the evidence (what shows it became fact) |
| **anticipating** | the anticipator (who anticipates) | the future state (what is anticipated) | the anticipation-type (what kind of anticipation) | the lead time / likelihood (how far ahead, how likely) |
| **recording** | the recorder (who records) | the record (what is recorded) | the record-type (what kind of record) | the content / hash (what the record contains) |

Notice how uneven this table is. For sensing and actuating, all four roles are
natural. For realising, "measure as evidence" is already a stretch — evidence
is not a quantity in the way a reading is. For anticipating, "measure as lead
time or likelihood" is two different things, and likelihood is not a quantity
the Books can conserve. For recording, "measure as content/hash" makes measure
a *payload*, not an amount — which is exactly what DIGEST §4 allows ("measure:
a quantity, text or hash, as the kind declares"), but it shows that "measure"
is doing three different jobs (amount, evidence, payload) under one name.

### What is assumed

1. **That a fact has a subject at all.** Impersonal facts — "it rained", "the
   segment sealed", "5 kg moved" — have no obvious subject, yet the fact shape
   demands one. In the corpus the subject is usually the recorder (`rec`), which
   suggests the subject is often a *default* (the actor who recorded the fact)
   rather than a genuine participant. If the subject is a default, then step 12
   does not derive four roles from a crossing; it *imposes* a four-role shape on
   crossings that may have three, or five.
2. **That kind and measure are separable.** A kind is a code in a declared tree;
   a measure is a quantity/text/hash "as the kind declares." But some kinds *are*
   their measure ("a 5 kg weight", "a 2-hour delay") — the kind is defined by the
   amount. And some measures are meaningless without the kind (5 — 5 what?). The
   separation is a design choice, not a derivation. DIGEST §8's refinements admit
   this: "Better roles needed for `equals`, `refused`, `class`" — three cases
   where the four-role shape does not fit cleanly.
3. **That the four roles are exhaustive.** No time role (phase handles time — but
   phase is a property of the *fact*, and a crossing that takes time needs a
   duration, which the corpus records as `dur_s`, listed in DIGEST §6 as "not a
   field: the type or time"). No location role (in handles location — but a
   crossing *between* boundaries needs both endpoints, and the fact shape gives
   only one object). No instrument role (with what was the act performed?). The
   claim "four roles suffice" is really the claim "everything else is carried by
   the coordinate, the phase, or an attached fact" — which is a claim about the
   *whole* fact shape (main fact plus attached facts), not about the four roles
   alone.
4. **That roles are a consequence of crossing, rather than a second combine.**
   Step 12's operation is `combine`, not `cross`. If the roles come from
   combining direction × assertion inside a fact, then step 11 is irrelevant to
   them — the sequence 11 → 12 is a presentation order, not a derivation. If
   instead the roles come from *decomposing* a crossing, then the operation
   should be stated as a decomposition, and `combine` is the wrong operation
   name. Either way, something is unstated: either 11 is decorative, or 12's
   operation is mislabelled.

### Alternative readings

- **Roles as a second combine (not a consequence of crossing).** Step 12 is
  simply step 4 applied again at a smaller scale: direction × assertion inside
  a fact. On this reading, 11 and 12 are independent, and the table should say
  so. The cost: step 11's five crossings then have *no* connection to the fact
  shape, and need their own account of what they produce (if not roles, then
  what?).
- **Measure as optional rather than structural.** A fact may have no measure
  (a pure membership change: "X is now inside Y" — no amount). On this reading
  the fact shape is subject/object/kind, with measure present only when the
  kind declares a conserved quantity. The cost: the encoding's uniformity breaks
  — a fact's shape varies by kind, and the reader must know the kind before it
  can parse the fact.
- **Roles as a five-role shape.** If each crossing kind contributes a distinct
  role (e.g. an *instrument* for actuating, an *evidence* for realising), the
  honest count may be five or six, not four. The cost: the 2 × 2 combine no
  longer explains the count, and the roles need their own derivation.
- **The 13 non-position verbs as evidence for step 11.** MEASURE, OBSERVE,
  PROGRESS, COMPARE (sensing: sample-phase names), VERIFY (realising),
  TRIGGER/RECUR (realising: possible becomes fact), ALERT (anticipating),
  REPORT/RESPOND/TEACH (variants of SEND), TRAVEL (a variant of ACT),
  CLOSE (end phase of OPEN). These are the corpus's witnesses that the five
  crossings are *real kinds of act* — but note where they live: they are phase
  names and variants, not positions. That suggests the crossings belong to
  phase (step 10) as much as to context (step 11), and that step 11 may be
  double-counting work phase already does.

### What would have to be true for 12 to follow from 11

1. Every crossing decomposes into exactly (who, what, what-kind, how-much)
   with no residue — no crossing without an agent, no crossing without a
   measure, no crossing needing a fifth element.
2. The decomposition is the *same* four roles for all five crossing kinds —
   the table above must hold for realising and anticipating as cleanly as for
   sensing and actuating.
3. Kind and measure are always separable, and the kind always declares what
   the measure may be.
4. The roles so obtained are the *same* roles that step 12's combine produces
   — i.e. the decomposition of a crossing and the product of direction ×
   assertion coincide, rather than merely both having four cells.

### What breaks if it doesn't

- If (1) fails, the fact shape needs optional or variable roles, and the
  encoding must carry a shape flag per fact.
- If (2) fails, the roles are not uniform across crossings, and each crossing
  kind needs its own fact shape — the "one fact shape" claim collapses.
- If (3) fails, kind/measure conflation appears in the corpus (DIGEST §8
  already reports three such cases: `equals`, `refused`, `class`), and the
  reader needs ad-hoc rules for them.
- If (4) fails, steps 11 and 12 are independent, and the derivation has a
  presentation-order illusion: two adjacent steps that look connected but are
  not. The honest fix is to say so and to derive the roles from their own
  operation, not from the crossing.

**Status of this section:** interpretive. The unpacking above is a
reconstruction, not a quotation. The gap it names is real — the sources do not
state the connection between 11 and 12 — and the four conditions are the
cheapest statement of what closing it would require.

---

## 4. The verb question, afresh — batch of 4: positions 0–3

The standing verb table (51 ZAKO verbs at positions, 35 proposed names, 42 open)
is a good reference for universal actions within a system of action. It is not
the limit of the analysis. The question is asked afresh for each position:
**for this position, what universal verb or action makes the most sense?**

All four positions in this batch share the same context — **frame · sign ·
fact · self** (row 0x00 in the DIGEST table) — and differ only in relation and
direction. That is deliberate: this batch tests whether relation and direction
alone, with everything else held fixed, pick out distinct verbs.

The earning rule, from note 19 §7, applies to every proposal below: *two cases
alike in every other coordinate must differ in some calculable consequence.
Finding two different verbs is not enough.* Each proposal therefore states the
behaviour that earns it, and a discriminator: a human action and a machine action
at that position. Every fresh proposal is marked **CANDIDATE** — none is adopted.

### Position 0 — c = 0 · frame · sign · fact · self · in · into

**In words:** a fact, about the record, stated as a sign, by the recorder about
its own boundary — something of one's own *entering* a boundary of the record.

**Fresh proposal: OPEN.** The behaviour that earns it: a boundary is created,
and the recorder places itself (or its log) inside it — the boundary comes into
being *with* its first member. A human action: opening a workshop day-book at
the start of the day — the book did not exist as a working boundary until it
was opened, and opening it is what puts the day's work inside it. A machine
action: opening a log or segment — the corpus's first entry in every log is an
OPEN (11 OPEN entries; e.g. `OPEN log:acme {... "kind":"genesis" ...}`), and the
log's boundary, its roots, and its clock are established by that single act.

**Comparison with the existing name:** AGREE. The slot already holds OPEN
(ZAKO, unchanged), and the fresh analysis lands on the same verb for the same
reason: the position is about a boundary coming into being with its member
inside it. The nearest neighbour that would *split* the slot is ADMIT (a
candidate from file 08: a member enters a boundary *by decision of the
boundary*, not by movement). ADMIT is a different act — it joins a boundary
that already exists — and belongs to a different cell (a boundary that exists
before the act), not this one. OPEN creates; ADMIT joins. The distinction is
calculable: OPEN's effect is a new boundary with a first member; ADMIT's
effect is a new member in an old boundary.

**Discriminator:** a human opening a new ledger vs a human being admitted to
an existing club. The first creates the boundary; the second joins it. A
machine opening a segment vs a machine admitting a task into its queue. Same
split, same test.

### Position 1 — c = 1 · frame · sign · fact · self · in · out of

**In words:** a fact, about the record, stated as a sign, by the recorder about
its own boundary — something of one's own *leaving* a boundary of the record.

**Fresh proposal: SEAL.** The behaviour that earns it: a boundary's contents
are fixed, and the boundary is closed — its members leave the open, editable
state. A human action: closing and signing a ledger page at the end of the
day — the entries stop being amendable, and the page is sealed with a signature.
A machine action: sealing a segment with a chain hash — the corpus's COMMIT
entries (5 of them; e.g. `COMMIT seg-000001 {"chain":"2b6e3f…", "kind":"seal"}`)
are exactly this: the segment leaves the open state and its contents are fixed
by the seal.

**Comparison with the existing name:** AGREE IN BEHAVIOUR, DIFFER IN NAME.
The slot holds COMMIT (ZAKO, unchanged), and the fresh analysis agrees that
the act at this position is the sealing of a boundary. But "commit" names the
*promise* (to stand by the contents), while "seal" names the *act* (closing
the boundary). The difference matters because of the neighbour: CLOSE is
listed in DIGEST §5 as the *end phase* of OPEN, not a position — which means
the language already treats closing as a phase of opening, and the position
c=1 needs a name for the *act* of leaving the open state. SEAL says that
directly; COMMIT says it by convention.

**Discriminator:** a human leaving a room vs a human sealing a room's door
behind them. Leaving (EXIT/LEAVE) is a member departing with the boundary
unchanged; sealing is the boundary itself closing. The corpus evidence decides
which reading this slot carries: COMMIT entries are seals, not departures —
no COMMIT entry is a member leaving. So the slot is SEAL/COMMIT, not LEAVE.
But the strain is real and should be recorded: if a future corpus entry shows
a member *leaving* a frame boundary (self, fact), LEAVE would split this slot
— and LEAVE already exists at 0x48 (world · sign · fact · other), which is
the same act from the other side of the self/other line. That is a
discriminating test for the next batch: does LEAVE-at-self behave differently
from SEAL in any calculable consequence? If not, the slot is SEAL, and LEAVE
is its other-side twin.

### Position 2 — c = 2 · frame · sign · fact · self · is · into

**In words:** a fact, about the record, stated as a sign, by the recorder about
its own boundary — a property or value *asserted into* the Register, about
something of one's own.

**Fresh proposal: CREATE.** The behaviour that earns it: a new identity is
brought into the Register with stated properties — the thing did not have a
recorded standing before, and now it does. A human action: registering a new
member or a new asset — writing their name and properties into the book for
the first time. A machine action: creating an actor record — the corpus's most
frequent verb is CREATE (26 entries; e.g. `CREATE human:ops-lead
{"class":"person", "kind":"actor", "name":"Ops lead", ...}`), each one bringing
a new identity into the Register with its properties attached.

**Comparison with the existing name:** AGREE. The slot holds CREATE (ZAKO,
unchanged), and the fresh analysis lands on the same verb: the position is
precisely "a property asserted into the Register about something of one's own."
The nearest neighbour that would split it is DECLARE (a candidate: a claim
about a future state, stated as a possibility) — but DECLARE is possible, not
fact, so it belongs to the possible row (0x10), not here. REGISTER is the
other neighbour: it says the same act from the book's point of view (the book
receives) rather than the creator's (the creator brings). CREATE and REGISTER
differ only in voice, not in calculable consequence — so they are the same
slot, and CREATE is the better name because the act is the bringing, not the
receiving.

**Discriminator:** a human writing a new member's name into the membership
book (CREATE) vs a human correcting that member's address (AMEND, position 3).
The first asserts a new entry; the second supersedes an existing one. A
machine creating an actor record vs amending a task's wording — same split,
same test. The guard differs too: CREATE requires that no entry with that
identity already exists; AMEND requires that one does.

### Position 3 — c = 3 · frame · sign · fact · self · is · out of

**In words:** a fact, about the record, stated as a sign, by the recorder about
its own boundary — a property or value *leaving* the Register's current
standing, about something of one's own.

**Fresh proposal: SUPERSEDE.** The behaviour that earns it: a claim is removed
from current standing and replaced — the old claim stays in the record,
superseded, never erased, and the new claim takes its place. A human action:
striking a line in a ledger — the old text stays visible, struck through, and
the corrected text stands beside it. A machine action: amending a task's
wording with a reference to the earlier entry — the corpus's AMEND entries (3
of them; e.g. `AMEND task-83 {"ps":4, "reason":"wrong wording", "ref":"1:21",
"text":"importer test dr…'}`) do exactly this: they cite the earlier entry,
give a reason, and state the replacement.

**Comparison with the existing name:** SPLIT. The slot holds AMEND (ZAKO,
unchanged), and the fresh analysis says AMEND is a *compound* act that
straddles two positions. "Amend" as used in the corpus does two things at
once: it withdraws the old claim (is · out of — this position) *and* asserts
the new one (is · into — position 2). The out-of half is what this slot is:
the old claim leaving current standing. The honest name for that half is
SUPERSEDE (the old claim is displaced by a named successor) — or, for the
pure case with no replacement, WITHDRAW (a candidate from file 08: a claim
withdrawn from the active Register, not deleted, no longer current).
AMEND-the-verb covers both halves and therefore belongs to neither position
alone; it is a compound of c=3 (withdraw the old) + c=2 (assert the new).

**Discriminator:** a human correcting a ledger entry (SUPERSEDE: old text
struck through, new text beside it, both visible) vs a human retracting a
statement with no replacement (WITHDRAW: the statement leaves current
standing and nothing takes its place). A machine amending a task with a `ref`
to the earlier entry and a reason (SUPERSEDE — the corpus case) vs a machine
withdrawing a certification with no replacement (WITHDRAW — no corpus entry
yet). What would settle the split: a corpus entry that withdraws without
replacing. If one appears, WITHDRAW earns its own standing and AMEND is
confirmed as a compound; if none ever appears, SUPERSEDE is the slot's name
and AMEND is its common label. Either way, the position's verb is about a
claim *leaving* current standing while remaining in the record — never erased,
which is the Register's defining property ("superseded, never erased").

### Batch summary

| c | Position | Existing name | Fresh proposal | Verdict |
|---|---|---|---|---|
| 0 | frame · sign · fact · self · in · into | OPEN (ZAKO) | OPEN | AGREE |
| 1 | frame · sign · fact · self · in · out of | COMMIT (ZAKO) | SEAL | AGREE IN BEHAVIOUR, DIFFER IN NAME |
| 2 | frame · sign · fact · self · is · into | CREATE (ZAKO) | CREATE | AGREE |
| 3 | frame · sign · fact · self · is · out of | AMEND (ZAKO) | SUPERSEDE (WITHDRAW for the pure case) | SPLIT — AMEND is a compound of c=3 + c=2 |

Two of four agree cleanly. One agrees in behaviour but renames (SEAL for
COMMIT — the act is sealing, the name says promising). One splits (AMEND is
two acts in one verb). That is a useful result for a first batch: the ZAKO
table is a good reference, but asking afresh already finds one rename and one
compound in the first four positions — which is evidence that the remaining
124 positions should be asked the same way, four at a time, rather than
assumed from the table.

---

## Open items carried forward

1. **Step 9's forward reference.** Subject and object are used at step 9 and
   named at step 12. Either the steps are reordered, or step 9 is restated to
   use only what exists by then (e.g. "call `same` on the two sides of a
   distinction" rather than "on subject and object"). Owner decision: both
   readings of F/S/O kept until the corpus is re-read (2026-11-29 13:43 EST).
2. **Step 11's five kinds.** The list needs executable definitions, per the
   Genesis notes — and a count. Are there five crossings, eight (four axes ×
   two directions), or some other number? The answer decides whether step 11
   is a derivation or a list.
3. **Step 12's connection to step 11.** The four conditions in §3 are the
   cheapest statement of what closing the gap requires. Until they are met or
   the steps are declared independent, the derivation presents a
   presentation-order illusion.
4. **Step 4's naming.** The in/is/may/to pairing is interpretive. The 2×2
   product (thing/change × membership/evaluation) is a candidate explanation,
   not an established replacement. Any correction to the pairing propagates to
   all 128 positions.
5. **Next batch.** Positions 4–7 (frame · sign · fact · self · may/to, into/out)
   — the first MAY and TO positions, where permission and conservation first
   appear, and where the step-4 proto-establishment gets its first test.
