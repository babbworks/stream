"""Generate a source-attributed candidate graph for derivation steps 1–13.

This graph encodes reported ordering and unresolved alternatives. It does not
infer semantic necessity, compatibility of forks, or equivalence of leaves.
"""

import csv
from pathlib import Path


HERE = Path(__file__).resolve().parent
STEP_SOURCE = HERE / "derivation_step_ledger.csv"

NODE_FIELDS = (
    "node_id", "node_kind", "label", "grade_or_status", "evidence_scope",
)
EDGE_FIELDS = (
    "from_node", "to_node", "edge_kind", "evidence_grade", "claim", "source_basis",
)
FORK_FIELDS = (
    "fork_id", "option_id", "option_label", "status", "consequence_or_limit", "source_basis",
)
METRIC_FIELDS = ("metric", "value", "interpretation")

MACRO = [
    ("M0", "mark", "owner-confirmed order", "order only"),
    ("M1", "four primitive operations", "owner-confirmed order", "operation semantics remain partly open"),
    ("M2", "link monoid", "owner-confirmed order", "selected legacy move model; candidate transfer remains unproved"),
    ("M3", "steps 1–13", "owner-confirmed order", "expanded below; semantic grades are not upgraded"),
    ("M4", "co-derived laws and 128", "owner-confirmed order", "co-derivation claim is not independently proved"),
    ("M5", "cached table", "owner-confirmed order", "cache is downstream of generation"),
    ("M6", "encoding and naming", "owner-confirmed order", "coordinate arithmetic does not prove unique meanings"),
]

FORKS = [
    ("F01", "A", "full F/S/O coordinate stored", "proposed", "Matches the corpus-as-verb-class reading; does not settle meanings.", "derivation-competing-versions-001.md §§Steps 6–9"),
    ("F01", "B", "F/S/O derived as role views", "owner-leaning; not decided", "Strict old-corpus probe 0/75; H-prime 6/75; verb-keyed ceiling 15/75. Results identify missing inputs; redesign remains untested.", "owner-direction-batch1-004.md; derive-function-b-results-001.md"),
    ("F01", "C", "construction-order mapping", "proposed", "Requires deterministic replay history and versioned verb mapping; foreign/handwritten/migrated inputs lack that history.", "derivation-competing-versions-001.md §§Steps 6–9"),
    ("F02", "O1", "per-act O-relevant principal against owner boundary", "owner-accepted working function; not spec adoption", "Correctness unproved; archived earn-its-bit probe covers only 16/64 coordinate pairs.", "o-rule-accepted-001.md; derive-function-o-64pair-results-001.md"),
    ("F02", "O2", "self/other as verb-class label", "historical alternative; not current working O rule", "Corpus correlation alone does not establish an intended operator distinction.", "derivation-competing-versions-001.md §Step 9; owner-direction-batch1-004.md"),
    ("F02", "O3", "self/other is read from construction history", "proposed; not selected", "Compatibility with owner-accepted per-act O rule and F01-C is unassessed.", "derivation-competing-versions-001.md §Step 9"),
    ("F03", "K1", "separate kind hierarchy/tree", "candidate; necessity ungraded", "Requires a non-circular bootstrap identity and authority rule.", "derivation-competing-versions-001.md §Step 13; first_kind_identity_space_audit.md"),
    ("F03", "K2", "first cross establishes generative kind form", "owner alternative; not adopted", "Requires identity, performance and fit criteria; no canonical form is specified.", "owner-direction-batch1-003.md; derivation-competing-versions-001.md §Step 13"),
    ("F04", "L5", "step 11 says +5 kinds", "heading only; unresolved", "May count additions to an unstated baseline; source does not explain the relationship to the body list.", "derivation-competing-versions-001.md §Step 11"),
    ("F04", "L6", "step 11 enumerates six evidence-link names", "body enumeration; count scope unresolved", "Names records, actuates, anticipates, realises, senses, under; taxonomy and relation to +5 need reconciliation.", "derivation-competing-versions-001.md §Step 11"),
    ("F05", "S-KIND", "S follows k kind definition and conserved-unit property", "later owner-directed candidate; unselected", "Needs relation-specific k semantics, predicate, and unknown-definition behavior.", "owner-direction-batch1-005.md; derive-function-b-001.md C2"),
    ("F05", "S-ACT", "S follows fact-kind/act effect class", "earlier draft probe spec; undecided", "Requires explicit act-class declaration without verb-name lookup.", "derive-function-b-001.md; derive-function-b-results-001.md"),
    ("F05", "S-HPRIME", "S follows prior entity-kind effect_class table", "historical control", "H-prime scored 6/75; C2 contradicts the conserved-unit expectation.", "derive-function-b-results-001.md"),
]


def read_step_rows() -> list[dict[str, str]]:
    with STEP_SOURCE.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def write_csv(path: Path, fields: tuple[str, ...], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def generate() -> tuple[int, int, int, int]:
    steps = read_step_rows()
    if [row["step"] for row in steps] != [str(n) for n in range(1, 14)]:
        raise ValueError("step ledger must contain exactly steps 1 through 13 in order")

    nodes = [
        {"node_id": node_id, "node_kind": "macro", "label": label,
         "grade_or_status": status, "evidence_scope": scope}
        for node_id, label, status, scope in MACRO
    ]
    nodes.extend(
        {"node_id": f"S{int(row['step']):02}", "node_kind": "semantic_step",
         "label": row["distinction_or_operation"], "grade_or_status": row["source_grade"],
         "evidence_scope": row["source_status"]}
        for row in steps
    )

    order_source = "monoid-steps-laws-128-001.md (owner-confirmed restatement)"
    edges = [
        {"from_node": left[0], "to_node": right[0], "edge_kind": "macro_order",
         "evidence_grade": "owner-confirmed order; not semantic proof",
         "claim": f"Reported construction order: {left[1]} precedes {right[1]}.",
         "source_basis": order_source}
        for left, right in zip(MACRO, MACRO[1:])
    ]
    edges.append({
        "from_node": "M3", "to_node": "S01", "edge_kind": "decomposition",
        "evidence_grade": "source organization",
        "claim": "Macro step node expands into the reported numbered sequence.",
        "source_basis": "derivation-competing-versions-001.md",
    })
    edges.extend(
        {"from_node": f"S{n:02}", "to_node": f"S{n + 1:02}",
         "edge_kind": "reported_numbered_order",
         "evidence_grade": "quoted sequence; necessity unproved",
         "claim": f"Step {n} is listed before step {n + 1}; this is not by itself a dependency proof.",
         "source_basis": "derivation-competing-versions-001.md; relations-and-matrix.md"}
        for n in range(1, 13)
    )
    edges.append({
        "from_node": "S13", "to_node": "M4", "edge_kind": "reported_macro_boundary",
        "evidence_grade": "owner-confirmed order; derivation not proved",
        "claim": "The numbered-step block precedes the co-derived laws and 128 in the restated chain.",
        "source_basis": order_source,
    })
    write_csv(HERE / "derivation_graph_nodes.csv", NODE_FIELDS, nodes)
    write_csv(HERE / "derivation_graph_edges.csv", EDGE_FIELDS, edges)
    write_csv(HERE / "derivation_graph_forks.csv", FORK_FIELDS, [
        dict(zip(FORK_FIELDS, row)) for row in FORKS
    ])

    node_ids = {row["node_id"] for row in nodes}
    if len(node_ids) != len(nodes) or any(
        edge["from_node"] not in node_ids or edge["to_node"] not in node_ids
        for edge in edges
    ):
        raise ValueError("graph node IDs must be unique and every edge endpoint must exist")
    adjacency = {node_id: [] for node_id in node_ids}
    for edge in edges:
        adjacency[edge["from_node"]].append(edge["to_node"])

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node_id: str) -> None:
        if node_id in visiting:
            raise ValueError("candidate ordering graph contains a cycle")
        if node_id in visited:
            return
        visiting.add(node_id)
        for child in adjacency[node_id]:
            visit(child)
        visiting.remove(node_id)
        visited.add(node_id)

    for node_id in node_ids:
        visit(node_id)

    reachable: set[str] = set()

    def mark_reachable(node_id: str) -> None:
        if node_id in reachable:
            return
        reachable.add(node_id)
        for child in adjacency[node_id]:
            mark_reachable(child)

    mark_reachable("M0")

    memo: dict[str, int] = {}

    def path_count(node_id: str) -> int:
        if node_id == "M6":
            return 1
        if node_id not in memo:
            memo[node_id] = sum(path_count(child) for child in adjacency[node_id])
        return memo[node_id]

    route_count = path_count("M0")
    metrics = [
        {"metric": "nodes", "value": str(len(nodes)), "interpretation": "7 macro nodes plus 13 numbered-step nodes."},
        {"metric": "attributed_edges", "value": str(len(edges)), "interpretation": "Reported macro ordering, step sequence, and expansion/boundary links."},
        {"metric": "reachable_core_nodes", "value": str(len(reachable)), "interpretation": "Structural reachability from M0; does not establish semantic accessibility."},
        {"metric": "routes_M0_to_M6", "value": str(route_count), "interpretation": "Two structural routes: macro summary and expanded numbered sequence; not semantic duplicates."},
        {"metric": "unreachable_core_nodes", "value": str(len(node_ids - reachable)), "interpretation": "Zero means all nodes are reachable in this graph encoding only."},
        {"metric": "fork_options", "value": str(len(FORKS)), "interpretation": "Options are grouped by question; no Cartesian product or compatibility assumption is made."},
        {"metric": "semantic_duplicate_or_inaccessible_leaves", "value": "unassessed", "interpretation": "Requires semantic equivalence and admissibility rules absent from sources."},
    ]
    write_csv(HERE / "derivation_graph_metrics.csv", METRIC_FIELDS, metrics)
    return len(nodes), len(edges), len(FORKS), route_count


if __name__ == "__main__":
    node_count, edge_count, fork_count, route_count = generate()
    print(
        f"generated {node_count} nodes, {edge_count} attributed edges, "
        f"{fork_count} fork options, {route_count} structural routes"
    )
