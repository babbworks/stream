# Sidebar — What a Lean formalization of the kernel would mean (2026-12-03)

**Status: sidebar note, a possibility, not a direction, not adopted.**
The owner asked what it might mean to put the kernel code into a form
Lean (the math proof language) could test, and whether that achieves the
purity of the start as intended. This note records the answer.

## What Lean is, for this purpose

Lean 4 is a dependently-typed programming language and theorem prover,
with Mathlib (the community mathematics library: monoids, groups, abelian
groups, partial orders, and more, already formalized). In Lean you write
definitions (the operations, the coordinate system, the fold) and theorems
about them (the laws hold, conservation holds, the O function is
well-defined), and the proof checker verifies the whole chain. A finite
check — the 768-comparison move-law check over all 128 values — can be a
proof by computation (`decide` / `native_decide`): Lean evaluates it and
the evaluation *is* the proof.

## What it would mean, concretely

**The derivation's grades become proof statuses.** "Forced" would mean
proved — no other choice satisfies the constraints. "Strong" would mean
proved under stated assumptions. "Promising" would mean conjectured, not
yet proved. The open questions (step 9, the O function, the trait set)
become explicit conjectures or axioms, not vague grades.

**The stipulations become an explicit axiom list.** The four operations
exist; trust in the roots; measure; time. In Lean these are either axioms
(stipulated — the "what stays stipulated" list, now literally the axiom
list of the file) or theorems derived from more primitive definitions.
The stipulation boundary becomes explicit: the axioms are the things we
cannot derive. That is the purity, made checkable — Lean makes "smuggled"
impossible to hide, because every assumption is an axiom in the file and
every derived fact is a theorem with a proof.

**The concrete theorems it would prove** (the list, not yet proved):
the move laws (μ, ν, σ) satisfy the 8-element monoid laws and the
continuation rule equals the image of the monoid (768 of 16,384 ordered
pairs); conservation — for every `to` entry the legs sum to zero per
(book, kind); the O function is well-defined (total) on entries carrying
the required roles and refused otherwise; the emergence order is forced
(you cannot have a Books entry before a Register entry — each structure
needs the one before); the 128 = 64 × 2 via the O function (the doubling
is a theorem: O is a function of operands, so the 128 positions are the
64 cells × the O bit, computed not stipulated); the header codec
round-trips (encode/decode are inverse); the fold is a homomorphism
(replaying a concatenation is the composition of the folds); the refusal
vocabulary is complete (every way to violate a law has a code, by case
analysis).

**Two forms, and the gap between them.** (a) The kernel *in* Lean: Lean
is a programming language, so the kernel could be written as Lean
definitions — then the code and the proof are the same artifact, no gap
between implementation and specification. (b) The kernel in Rust/Python
with a Lean *model* of it: Lean proves things about the model, and the
claim "the code matches the model" is itself unproved — a correspondence
gap. Form (a) is purer; form (b) is more practical given the existing
Rust kernel and Python reader. The pragmatic shape: Lean for the math
core (the derivation, the laws, the coordinate system, the O function,
conservation) and Rust/Python for the implementation (I/O, storage, CLI),
with the 27 vectors as the bridge — the executable checks that the
implementation matches the spec, while Lean is the proof that the spec
itself is coherent.

## Honest limits

Lean proves things about the *model*, not about the world. The axioms
are still stipulations — Lean cannot prove them; it can only make them
explicit. The purity is in the explicitness, not in eliminating
stipulation. Lean cannot prove the *names* are right (the labels are
interpretive — given after behaviour is established). That is consistent
with Q7 (unfold from operations, labels confirm): Lean is the operations'
side, not the labels' side. The correspondence gap in form (b) is real.
And the effort is real — formalizing the derivation is weeks of work, not
hours; it is not a quick test. Lean is also not a systems language (no
easy file I/O, no WASM, performance considerations), so form (a) would
not replace the Rust kernel for the running system — it would be the
kernel's proved core, with the running system built around it.

## The launch connection

P5 (the math path runs at launch): the law checks at construction could
be the Lean proofs — checked at build time rather than run time (or the
`decide` proofs compiled in). The launch contract would then cite the
Lean proofs as the evidence for the math path, instead of the 768
comparisons as a runtime check. The cost model changes: the law-check cost
moves from every launch to build time.

## Open

Whether this is a direction to pursue (a first step: formalize the move
laws + the 128 in Lean as a probe) or a sidebar to keep in mind. The
owner has not decided it.
