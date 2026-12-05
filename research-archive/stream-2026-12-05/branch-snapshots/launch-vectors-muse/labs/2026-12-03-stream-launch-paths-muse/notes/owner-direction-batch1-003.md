# Owner direction — Unfoldment: genesis and system setup (2026-12-03)

Follow-on from `owner-direction-batch1-001.md` and `-002.md`. Not an
exact instruction on what to do; an illustration for weighing the total
requirements and character of genesis and system setup. Recorded as
principle P11 in `notes/principles-001.md` (owner-stated; adoption as a
lab principle is the owner's call).

## 1. Pull books and kinds out of genesis, into sequential development

As much as possible of the creation of books and kinds comes out of the
genesis process and into sequential development. The illustration: if a
kind gets named, then a book can be named based on the kind name, and so
on — each thing named in sequence, each naming depending on the namings
before it.

What this means against the current design: GENESIS today carries roots,
seed, policy, clock, log, time-unit, tz — no books or kinds are *in*
genesis already (births happen by first mention). What changes is the
sequence and its explicitness. Today a book or kind can be born at first
mention anywhere, in any order, with no required chain. Under unfoldment
the naming is chained: a kind is named first, then books of that kind are
named based on the kind, then quantities move in those books. The
canonical name form already has this structure — `[kind:]local`, the kind
is part of the name — so naming a book *is* naming it in terms of a kind;
the sequential version makes the dependency explicit: no book of kind X
before kind X exists in the log.

Worked as an unfolding, a log's opening would read: GENESIS (the first
mark, the first quantity, one unit named "cross" or the like) → the first
kind is named → the first book of that kind is named, based on the kind →
the first quantity moves into that book → the first transfer, hold,
grant, and so on, each step valid only because the previous step
happened. The log is a chain of dependencies, each link forged by the
previous one.

## 2. Unfoldment as the governing principle

"Following our principle of unfoldment as much as possible, continually
return back to the principle to compress processes and eliminate
dependencies. This guides everything in the whole system not just
genesis."

Two operations, applied continually:

- **Compress processes.** Fewer steps; each step derives more. The
  genesis-as-quantity is compression (the funding collapses into
  genesis). The relational amounts are compression (one rule — half,
  double, +1 — replaces a table of constants). The fixture unfolding from
  genesis is compression (one definition replaces 45 repeated lines).
- **Eliminate dependencies.** Each step needs less from outside the log.
  Amounts depend on the log's own state, not on external constants.
  Names depend on prior namings, not on a front-loaded declaration.
  Units are named from the log's own first act, not imported.

The test for any design decision: can this be derived from what came
before, or does it need something from outside? If from outside, it is a
dependency to eliminate or a front-load to compress.

## 3. What must be in genesis, weighed against unfoldment

Genesis is the smallest possible declaration the rest can unfold from.
Weighed against the principle, what cannot be derived and so must be
declared:

- **Identity** — the log's name. Nothing to derive it from; it is the
  first distinction the log makes about itself.
- **Trust anchor** — the roots. Authority has to start somewhere; the
  first root is a declaration. Unfoldment can minimise it to the smallest
  possible declaration, not eliminate it.
- **Kernel** — the descriptor hash. The log must name the kernel that
  can read it; a log cannot derive its own reader.
- **Policy, by reference** — the starter profile named, not its rules
  inlined. A name is the minimal form (this is V-A1's design 3, and the
  dense-naming direction: the reference should be short).
- **Time source** — clock, time-unit, tz. How time is known is a
  declaration about the world outside the log.
- **First quantity** — one unit, named at the conclusion of the genesis
  process ("cross" or the like). The mark itself; whether it is a field
  in the GENESIS line or the first entry after it is an implementation
  detail.

Everything else — books, kinds, units beyond the first, quantities
beyond the first, grants, holds — unfolds sequentially. That is the
character of genesis under unfoldment: the smallest declaration the rest
can be derived from.

## 4. The principle applied across the system

- **Launch (this lab).** The profiles are unfoldings of different
  depths: minimal unfolds the least (preamble only), exhaustive the
  most. Each profile unfolds exactly as far as it needs, no further.
  The law checks at construction are the math unfolding first (P5).
- **Reader pipeline.** Each stage depends only on previous stages
  (bytes → chain → header → names/births → derive → links → guards →
  effect → commit-or-refusal). The principle says: keep it that way, and
  treat any stage that needs something from outside the log as a defect
  to compress away.
- **Vectors.** The fixture unfolds from genesis; amounts derive from the
  log's own state (relational amounts, 002). A vector that front-loads a
  constant the log could have derived is a vector that violates the
  principle.
- **Derivation itself.** The math path *is* unfoldment: steps 1–13 unfold
  from the mark, each step adding one distinction, each depending only on
  previous steps, nothing imported. The system should unfold the way the
  derivation unfolds. That is the model the principle points back to.

## 5. The kernel-design turn

This thread is kernel design and coding, a step away from the vector
focus — and all related, as the owner noted. The vectors test the kernel;
the kernel's design determines what the vectors can express. The
consequence for the operation: Batch 2's missing-vector drafts should be
written in the new form (genesis-as-quantity, relational amounts,
sequential naming, minimal genesis) once the kernel direction is settled
enough to draft against — or drafted as proposals in that form now, with
the kernel questions marked open. The two threads stay together; the
kernel direction feeds the vector drafts, and the vector drafts test
whether the kernel direction is expressible.

## Correction, 2026-12-03 — kind-before-book is NOT settled

The owner corrected §1 the same day it was filed: he did **not** mean to
imply that kind must come before a book of the same spelling, and he is
unsure of the necessity or validity of that approach. The kind-then-book
sequence in §1 is an **illustration and an open question, not a
direction**. Nothing in this note should be read as settling an ordering
of kind vs book. P11 in `notes/principles-001.md` is corrected the same
way.

## The deeper shape — mark begets unit begets kind

What the owner did state, as the shape behind the illustration: the act
of the mark begets the reality of the unit, which brings to be the notion
internally of a kind — a unit without a name — which then has its name
given to it as a unit named "cross" perhaps. The sequence is
mark → unit (real, unnamed) → kind (the notion of it, internal) → name
("cross"). The kind is not declared first; it arises from the unit, and
the naming makes it explicit.

A competing direction, also the owner's: code things so that the first
cross is itself the **"platonic" kind form** which all other kinds
follow. That enforces an ultimate root hierarchy of the things that
exist in the system — one root kind, everything else descending from it.
The same root-hierarchy shape may be achievable elsewhere for primitives,
**if it best serves the system — not sacrificing performance for
idealistic presentation and process**. The gate on the idea is
performance and fit, not the beauty of the hierarchy.

The self-referential payoff, in the owner's words: if the first mark
created kind named "kind", then the book becomes kind and the book then
tracks the existence of types of kinds — therefore we have birthed the
tracking file for kinds using just the elements of the system. The kind
registry is not a separate external file; it is a book, built from the
system's own elements (entries, books, kinds). Open: which book (the
log's Books generally, or a specific book of kinds), and whether "the
book becomes kind" means the book is itself an instance of kind "kind".

## Yardsticks, not laws

The owner added the same day: the unfolding/compression principles as
stated (P11's radical formulations) are **guiding yardsticks** by which
design and code are attempted — with compromise admitted when
application of a principle proves impossible or would greatly disfigure
the system. P11 is corrected to carry this qualification. The principles
are the measure, not an absolute; a design that cannot meet one without
being disfigured is a design that compromises openly, with the
compromise recorded — not a design that quietly drops the principle.
