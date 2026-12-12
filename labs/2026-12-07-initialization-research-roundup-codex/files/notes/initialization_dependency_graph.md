# Conditional dependency graphs for first-log readiness

## Purpose and status

A-073–A-076 separated the first post-Genesis milestones, first-balance constraints, shared transition envelope, and retry/refusal rules. This audit makes selected bootstrap dependencies explicit as directed graphs, so a cycle is attributed to named assumptions instead of reported as an unconditional “Genesis problem.” It is not a chosen initialization sequence or complete type/authority model.

The generator is [`initialization_dependency_models.py`](../experiments/context_probe/initialization_dependency_models.py); edge and model-result tables are [`initialization_dependency_edges.csv`](../experiments/context_probe/initialization_dependency_edges.csv) and [`initialization_dependency_models.csv`](../experiments/context_probe/initialization_dependency_models.csv).

## Conditional cycle results

Two candidate prerequisite sets are cyclic:

1. **Register-only first-kind self-typing:** the first `IS` requires an active Register kind-sort, while that same `IS` is the only event that establishes the sort. The graph is `IS₁ → active sort → IS₁`. This cycle disappears if the seed supplies a meta-sort/primitive, if a special bootstrap typing rule is defined, or if another prior constructor is allowed. The sources do not choose among these.
2. **Genesis balance uses a future Unit definition:** Genesis is first; the two candidate IS definitions follow; the Unit becomes active only at the later definition; and Genesis must already carry a balance typed by that active Unit. The graph is `Genesis → IS₁(kind-kind) → IS₂(kind-cross) → Unit → Genesis`. This cycle is conditional on all four premises. A seed Unit or explicit forward-reference/Genesis constructor rule changes it.

These are proof-by-dependency cycles for the listed assumptions. They do not establish that either assumption set is the intended reading.

## Conditional acyclic paths

The graph enumerates three ways to order the dependencies without those cycles:

- **Seed Unit, Genesis balance:** seed activation supplies typed Unit and book identities; authenticated Genesis installs the opening balance; later IS definitions and ordinary TO follow.
- **Seed-native balance handoff:** seed activation supplies a typed balance, and Genesis commits or references it before ordinary definitions and transfers.
- **Post-IS boundary issuance:** Genesis establishes roots/profile but no quantity; first IS definitions make the Unit available; an explicitly authorized source event creates the initial balance; ordinary conserved TO follows.

All three are **analytic alternatives**, not source-selected contracts. Their acyclic graphs prove only that the listed dependency ordering is possible. They do not define the missing seed/Genesis bytes, identity continuity, authority proof, issuance law, or replay projection.

A fourth proposal—ordinary internal TO creates nonzero total quantity from all-zero Books—is not a graph cycle but conflicts with the proposed TO conservation equation. For each unit, an internal transfer changes balances by `−q e_i + q e_j`, whose total is zero. A source/boundary event or preexisting balance is required.

## Evidence grading and limitations

The outer order (Segment 0/seed before working-log Genesis, Genesis first, ordinary IS/TO under a prefix) is drawn from proposed Plan 12 and candidate owner/workshop directions. Direction 006 and workshop answers 001/002 are preserved candidate sources, not adopted contract. Edges that introduce a seed Unit, seed balance, root-book constructor, or boundary issuance are explicitly labeled analytic alternatives. `bootstrap_authority` is represented as an input prerequisite; this graph does not resolve the credential, Root, domain `Ref`, or MAY adapter identity problem described in the separate Genesis root-mapping audit.

The generated topological order is one valid order for the listed edges, not a unique order, semantic proof, or runtime trace. The graphs omit unrelated parser, canonicalization, address, integrity, refusal, and two-reader gates. CSV parsing and graph-result consistency were checked for the six declared models; no tests were run.

## Decision

Use conditional cycle results as a discriminator for the next initialization profile review. Preserve the three acyclic routes until the owner/source chooses a contract. Keep Stage D partial; do not call the existence of an acyclic graph “ready.” No canonical semantics or owner decision is changed.
