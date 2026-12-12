# Lean 4 verification brief: STREAM v0.1c

Proposed by Codex, 2026-12-09; prepared for owner review. This is a proof plan, not a change to the standard or a claim of completed verification. Base: eb09c645c84736b9d76dbc216797555382d1f8ae.

## Objective and source of truth

Formalize the unfolding first, then use its definitions to state and prove selected properties of the v0.1c kernel. Lean checks definitions and theorems encoded in its language: submitting prose, tests, or code to Lean does not automatically prove them correct or prove that the encoding faithfully represents the spec. For normative priority use `spec/versions/v0.1c.md`, especially §§2–6 and 13, and its stated fallback to v0.1b. Track each modeled rule to its exact spec element and decision; record assumptions and mismatches explicitly. Owner decisions govern changes in meaning.

## Starting point: the unfolding

The existing project is `kernel/v0.1c2/lean/`, pinned to Lean 4.15.0, core Lean only. Its modules S0–S9 express the two marks, four relations, functions, stipulated axes, positions, moves and table-level laws. `Stream/Stipulations.lean` identifies key choices; audit it against all nine stipulations in `kernel/v0.1c2/seed/a1/seed.py`, including choices encoded elsewhere. Distinguish what follows from those choices from what is independently forced.

Build and review the existing project before extending it. In particular, the present proofs state:

1. Six axes F, S, M, O, R, D, with R two bits, give 128 cells. The numeric encoding is `64F + 32S + 16M + 8O + 2R + D`.
2. Four phase values per cell yield **512 entry types**. These are cell/phase combinations, not continuations.
3. The three specified moves μ (toggle D), ν (toggle O), σ (clear M) generate eight distinct functions on the 128 cells, including identity. Closure is checked.
4. There are **768 distinct ordered (source, destination) pairs** reachable by these functions, with identity pairs included. This is not the number of functions, phase-bearing entry types, or a count of all possible 128×128 pairs.
5. Moves preserve the stem; there are 16 stems of eight positions and eight roots. The table-level relation and one-way commitment properties are stated in S8.

Check the claimed connection to seed A1 and v0.1c, not just the counts. In particular S9 declares a hash string, but does not compute SHA-256 or prove the Lean definitions generate the hashed seed bytes. State how that correspondence is independently checked; do not present the string as a verified hash theorem. `native_decide` relies on compiled evaluation; document that trust boundary and consider kernel-checked alternatives for critical finite results.

## Proposed proof stages

| Stage | Formalization and proposed obligations | Evidence or limit |
|---|---|---|
| 0. Build | Run pinned `lake build`; resolve compiler errors while preserving semantics. Audit `sorry`, axioms, `native_decide`, imports and the complete build target. | Capture exact Lean version, commands and result. Do not claim the existing project is proved until it builds and assumptions are reviewed. |
| 1. Unfolding | Review S0–S9 and prove the counts above, including equality of the enumerated move relation with the spec's bit-based continuation rule, not merely the same count. Make phase independent and state exactly where phase changes legality. | Map each theorem to seed stipulations and v0.1c §§5, 13.5 and the inherited v0.1b rules. Cross-check all finite pairs with existing law vectors. |
| 2. State and effects | Define identities, facts, state, `in`, `is`, `may`, `to`, and acceptance/refusal as precise mathematical objects. Prove applicable invariants: containment, idempotent property assignment, transfer conservation per unit, and exact inversion, with explicit preconditions. | A typed abstract model; no claim about codec, implementation, clocks or all policies. |
| 3. Continuations and authority | Formalize same-subject/object/kind requirements, pending-to-committed direction, begin/end pairing and relevant guards; prove authorization cannot be bypassed within the formal model, under stated assumptions on genesis and grants. | Separate evidence links from move continuations. Identify open policy choices; don't invent semantics. |
| 4. Wire and implementation | Define an abstract encoding/decoding contract and prove round-trip and rejection properties as scoped; relate model transitions to Python/Rust via explicit refinement or a validated translation. | Existing matching test vectors give useful evidence, but are not a refinement proof. Hash collision resistance and external systems require stated assumptions. |

Each stage should specify the theorem, exact source rule, definitions, assumptions, proof method, counterexamples or gaps, and reviewer. If the statement cannot be shown, preserve the counterexample and distinguish a spec ambiguity from an implementation defect or a mistaken formalization. Avoid `sorry` in accepted proof artifacts.

## First handoff to the Lean implementer

- Read `spec/versions/v0.1c.md`, the inherited provisions in v0.1b, `kernel/v0.1c2/lean/README.md`, all S0–S9 modules and the A1 seed implementation. Do not treat older narrative descriptions as overriding the normative text.
- Compile existing files with the pinned toolchain. Report failures before asserting proof success. Record a machine-readable build log and theorem/assumption inventory.
- Produce a table mapping each unfolding theorem and stipulation to exact spec/seed locations, including whether it is encoded, compiled and checked, or still planned.
- Establish the exact relationship between the 768 generated pairs and the continuation rule. Check edge cases including σ applied to already committed positions, identity, and legal direction. Keep entry-phase pairing and stateful authority guards distinct from this finite table.
- Review the definition of the axes and compare outputs with seed generation and v0.1c rather than assuming agreement from matching totals.
- Report any discrepancy without silently editing the spec or choosing a policy. No owner approval or version change is implied by a proof or a passing build.

## Current environment and evidence

As of this lab, `lean`, `lake` and `elan` are not on PATH and no `~/.elan/toolchains` installation was found. `lake build` returned exit 127 (`lake: command not found`); the pre-existing Lean project remains uncompiled here. The repository's Python move-law test was run via the lab evidence tool and passed; this is executable test evidence, not a Lean proof. The machine had 8.6 GB available when checked. Installing the pinned toolchain remains a separate environment step; rerun `lake build` from `kernel/v0.1c2/lean` once it is present.

## Update: first Lean build (2026-12-09)

Lean 4.15.0 and Lake are now installed. The first build failed on a target-name collision with an existing `Stream` declaration. Renaming the library target to `StreamSeed` and specifying `Stream` as its root in the isolated lab made `lake build` succeed, compiling all unfolding modules. The lab records both runs and saves the one-file fix. This replaces the earlier environment status above, not the remaining semantic and trust-boundary review.
