# The monoid, in plain semi-technical terms (2026-12-03)

**Status: explanation, filed from the conversation so it sits with the
lab's other materials.** The plain semi-technical account of the
8-element link monoid, given in the chat on 2026-12-03 and gathered
here so another reader (or agent) can pick it up. Companion: the
worked example in `notes/monoid-walkthrough-001.md`.

## What a monoid is

A monoid, plainly, is a set of moves plus a way to combine them. You
can do one move then another (that is the combining), there is a
do-nothing move (the identity), and grouping doesn't matter — doing (A
then B) then C is the same as A then (B then C). That is all a monoid
is.

## Our monoid

Our monoid is the set of **link moves** — the ways one position can
step to the next.

**The positions.** A position is a number c from 0 to 127 (7 bits). It
encodes a coordinate: the relation R (in, is, may, or to) plus the bits
D, O, M, and F. A move takes one position and returns another.

**The three generators.** Everything in the monoid is built from three
basic moves:

- **μ (mu), undo** — `c ^ 1`. Flips the D bit. Apply it twice and
  you're back where you started.
- **ν (nu), the other side** — `c ^ 8`. Flips the O bit. Also twice
  and you're back.
- **σ (sigma), settle** — `c & ~16`. Clears the M bit. Apply it twice
  and it's the same as once — settling something already settled does
  nothing.

**The relations.** These three obey three laws, and the whole monoid
follows from them:

- μ and ν are *involutions* — μ(μ(c)) = c, ν(ν(c)) = c. An undo undone
  is nothing.
- σ is *idempotent* — σ(σ(c)) = σ(c). Settling twice is settling once.
- They all *commute* — μν = νμ, μσ = σμ, νσ = σν. The order you apply
  them in doesn't matter.

One more fact about σ: it's not invertible and it's not the identity.
You can settle, but you can't *unsettle* — clearing M loses
information, and there's no move that puts it back. That's why the
continuation rule only lets M go from set to clear, never the other
way.

**Why exactly 8.** Because the generators commute and μ and ν are
involutions and σ is idempotent, each generator is either on or off in
any sequence — and every sequence reduces to one of eight combinations:
do nothing, μ, ν, σ, μν, μσ, νσ, μνσ. That's 2 × 2 × 2 = 8. No more,
no fewer. Any long chain of moves collapses into one of those eight.

**The continuation rule is the monoid, seen as pairs.** From any
position a, you can step to b only if b is one of the eight moves
applied to a. The set of all such (a, b) pairs *is* the continuation
rule — it's the monoid's image, a consequence, not a separate list
someone wrote down. There are 768 such pairs. The arithmetic: 128
positions × 8 moves = 1,024 pairs, but for the 64 positions where M is
already clear, settling does nothing, so the four moves that include σ
collapse onto the four that don't — 64 × 4 = 256 duplicates, leaving
768 distinct steps. (The F flip, `c ^ 64`, is outside the monoid —
allowing it doubles the pairs to 1,536. It's a widening, not a link
move.)

## Why it matters

The monoid is the compressed seed. It's tiny — three generators, eight
moves — but it generates the large structure: the 128 positions and the
768-pair rule are both derived from it through the steps, not built
separately. That's the "monoid through steps gets us laws and the 128"
idea: the monoid is the seed, the steps unfold it, and the laws and the
128 come out together. Today the kernel checks the relations (at
construction) and enforces the rule (per entry, by bitmask) but doesn't
build the monoid itself — the rework we discussed would make the
monoid a live cached result in the kernel, generated from the
generators and carried, instead of only existing in the tests and in
Lean.
