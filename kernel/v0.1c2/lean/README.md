# Seed A1 in Lean 4: the unfolding, proved

One module per step of the unfolding, each importing only the one before it:

| Module | Step | What is proved |
|---|---|---|
| `S0Void` | S0 | nothing; the import chain starts empty |
| `S1Distinction` | S1 | the carrier has exactly two marks |
| `S2Crossing` | S2 | X(X(x)) = x; crossing changes the state; call is idempotent and commutative |
| `S3Comparison` | S3 | q(d, r) = eq(X(d), r) gives exactly four relations |
| `S4Change` | S4 | the state before is recovered from the state after and the change |
| `S5Functions` | S5 | every function on the carrier is one of identity, set, clear, toggle; the four differ |
| `Stipulations` | ST | the axes, R's two bits and ST07 (which function acts on which axis), stated openly |
| `S6Positions` | S6 | 128 cells; read in product order they are exactly 0..127, so the weights 64 32 16 8 2 1 are forced; 512 entry types |
| `S7Moves` | S7 | μ, ν, σ generate 8 distinct elements, closed under composition; 768 continuations; moves keep the stem (mask 0x66); 16 stems of 8; 8 roots |
| `S8Laws` | S8 | a continuation keeps its relation; commitment is one way; μ and ν undo themselves |
| `S9Seal` | S9 | the counts seed A1 records; the seed hash (SHA-256 is checked by the seed programs, not here) |
| `Names` | N1-N9 | labels only; no proof imports this module |

Core Lean 4 only (no Mathlib). Small facts are proved by `decide` and case analysis; the checks over
all 128 cells and 8 elements use `native_decide`, which runs compiled code and so trusts the compiler.
Moving those to `decide` needs a larger recursion limit, or Mathlib's finite-set lemmas.

```sh
cd kernel/v0.1c2/lean
lake build
```

Status (2026-12-08): written in the claude session; not yet built, because that session's network
policy blocked downloading the Lean toolchain. A first local build may need small syntax fixes for
the toolchain in `lean-toolchain` (v4.15.0).
