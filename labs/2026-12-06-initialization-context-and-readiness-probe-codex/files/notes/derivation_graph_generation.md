# A-066 — Generated candidate derivation graph

## Purpose

Turn A-065's source-attributed ledger into a reproducible Stage B graph without claiming that reported order proves semantic necessity. The generator consumes `derivation_step_ledger.csv`; it does not infer new meanings from labels.

## Graph contract

- Seven macro nodes encode the owner-confirmed order: mark → operations → monoid → steps 1–13 → co-derived laws and 128 → cached table → encoding/naming.
- Thirteen step nodes carry the grades and source status from A-065.
- Edges distinguish macro ordering, numbered presentation order, decomposition, and the numbered block's boundary. The numbered edges explicitly say that sequence does not prove dependency.
- At A-066, ten fork options appeared in four separate question groups: F/S/O architecture, O meaning, kind bootstrap, and step-11 count scope. A-068 adds three distinct S-source options as F05; the current graph has 13 options across five groups. They are not multiplied into a Cartesian product because compatibility is unknown.

The generator also checks unique node IDs, edge endpoints and acyclicity, then counts structural reachability and paths. Current output has 20 nodes, 20 attributed edges, all 20 structurally reachable from M0, and two M0-to-M6 routes. The two routes are the macro summary edge and the expanded numbered-step route; this is representational redundancy, not a claim of semantically duplicate derivations. All thirteen current fork options remain separate. The original A-066 snapshot had ten.

## What the graph does not establish

`semantic_duplicate_or_inaccessible_leaves` is explicitly `unassessed`. Structural reachability follows graph edges; it does not show a semantic state is reachable or meaningful. The options are not a complete derivation grammar. No operation evaluator is present to compare alternate orders, no equality relation is specified for derivation terms, and the source does not define enough admissibility rules to prune leaves. Thus this is a reproducible ordering/evidence graph, not completion of the Stage B gate.

## Files

- Generator: `experiments/context_probe/build_derivation_graph.py`
- Nodes: `experiments/context_probe/derivation_graph_nodes.csv`
- Attributed edges: `experiments/context_probe/derivation_graph_edges.csv`
- Unresolved forks: `experiments/context_probe/derivation_graph_forks.csv`
- Structural metrics: `experiments/context_probe/derivation_graph_metrics.csv`

## Status

This candidate formalization records the source-confirmed order and makes unknown semantic edges visible. It does not change the standard, promote any option, claim the derivation is unique, or close Stage B. Next required work is to supply term equality and executable operation semantics from an approved or explicitly selected candidate grammar, then test alternative orders and semantic leaf reachability.
