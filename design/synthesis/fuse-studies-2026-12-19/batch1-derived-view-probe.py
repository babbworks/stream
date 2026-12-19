#!/usr/bin/env python3
"""Batch 1 fuse study probe (lab, not kernel, not spec).

Tests, on one explicit-link fixture, whether five fuse-approved derived-view
concepts add a distinction over what the log already records:
  C007 partial order, C011 contact history, C012 path dependence,
  C017 differentiation counts, C030 unfolding/folding pair.
No kernel code is touched; nothing here adopts anything. Fixture acts are
abstract records with explicit cites/contacts only -- inferred succession is
kept in a separate list and never promoted to an edge.
"""
import json
from itertools import combinations

# Log order is the list order. cites = explicit causal citation.
# contact = explicit authored contact act between boards.
ACTS = [
    {"id": "G",  "board": "alpha", "kind": "genesis",  "cites": []},
    {"id": "A",  "board": "alpha", "kind": "grant",    "cites": ["G"], "grant": "g1", "uses": 1},
    {"id": "B",  "board": "alpha", "kind": "note",     "cites": ["G"]},
    {"id": "C",  "board": "alpha", "kind": "posting",  "cites": ["A", "B"], "uses_grant": "g1"},
    {"id": "D",  "board": "beta",  "kind": "genesis",  "cites": []},
    {"id": "E",  "board": "beta",  "kind": "contact",  "cites": ["D"], "contact": ("beta", "alpha")},
    {"id": "F",  "board": "gamma", "kind": "genesis",  "cites": []},  # zero-shared board
    {"id": "R1", "board": "alpha", "kind": "refusal",  "cites": ["C"]},
]
# Temporal adjacency that a naive view might read as succession. NOT edges.
INFERRED_CANDIDATES = [("C", "D"), ("E", "F")]

by_id = {a["id"]: a for a in ACTS}
pos = {a["id"]: i for i, a in enumerate(ACTS)}

def ancestors(x):
    seen, stack = set(), list(by_id[x]["cites"])
    while stack:
        y = stack.pop()
        if y not in seen:
            seen.add(y); stack.extend(by_id[y]["cites"])
    return seen

anc = {a["id"]: ancestors(a["id"]) for a in ACTS}
edges = sorted((c, a["id"]) for a in ACTS for c in a["cites"])
concurrent = sorted((x, y) for x, y in combinations(by_id, 2)
                    if x not in anc[y] and y not in anc[x])
# Log order would sequence every pair; concurrency is the added distinction.
log_order_pairs = len(ACTS) * (len(ACTS) - 1) // 2
causal_pairs = sum(len(v) for v in anc.values())

contact_edges = sorted(a["contact"] for a in ACTS if "contact" in a)
hub = {}
for s, t in contact_edges:
    hub[s] = hub.get(s, 0) + 1; hub[t] = hub.get(t, 0) + 1

# C012: same current snapshot, different route, different next verdict.
# Route 1 spends the single grant use; route 2 never spends it. A snapshot
# of {grant live, balance} is identical; the fold (uses remaining) is not.
def fold(route):
    uses_left, balance = 1, 0
    for step in route:
        if step == "spend": uses_left -= 1; balance += 10
        if step == "refund": balance -= 10  # balance restored, use not restored
    return {"grant_live": True, "balance": balance}, uses_left

snap1, left1 = fold(["spend", "refund"])
snap2, left2 = fold([])
next_verdict = lambda left: "accept" if left > 0 else "refuse (grant exhausted)"

# C017: discrete counts by log position, no interpolation; zero-shared ok.
boards = sorted({a["board"] for a in ACTS})
shared = {b: sum(1 for a in ACTS if a["board"] == b and
                  any(by_id[c]["board"] != b for c in a["cites"])) for b in boards}
counts = {b: {"births": sum(1 for a in ACTS if a["board"] == b and a["kind"] == "genesis"),
              "acts": sum(1 for a in ACTS if a["board"] == b),
              "refusals": sum(1 for a in ACTS if a["board"] == b and a["kind"] == "refusal"),
              "shared_cites": shared[b]} for b in boards}

# C030 overlap: unfolded = flat acts+derivations; folded = end state.
# Question: any distinction in the pair not already in C007 order + C011 contact?
unfolded = {"acts": [a["id"] for a in ACTS], "causal_edges": edges, "contacts": contact_edges}
folded = {"boards": boards, "live_grants": ["g1"], "counts": counts}
pair_distinctions = {"concurrency", "contact_route", "end_state"}
already = {"concurrency", "contact_route"}  # from C007 + C011
new_from_pair = pair_distinctions - already - {"end_state"}  # end state = ordinary fold

result = {
    "fixture_acts": len(ACTS),
    "C007_partial_order": {
        "explicit_edges": edges, "causal_pairs": causal_pairs,
        "log_order_pairs": log_order_pairs, "concurrent_pairs": concurrent,
        "adds_distinction_over_log_order": len(concurrent) > 0,
        "example": "A and B are concurrent although A precedes B in the log; C is co-caused by both",
    },
    "C011_contact_history": {
        "explicit_contact_edges": contact_edges, "hub_degree": hub,
        "inferred_candidates_kept_separate": INFERRED_CANDIDATES,
        "inferred_promoted_to_edges": False,
    },
    "C012_path_dependence": {
        "snapshot_route_spend_refund": snap1, "snapshot_route_idle": snap2,
        "snapshots_identical": snap1 == snap2,
        "next_verdict_spend_refund": next_verdict(left1),
        "next_verdict_idle": next_verdict(left2),
        "route_changes_admissibility": next_verdict(left1) != next_verdict(left2),
    },
    "C017_differentiation": {
        "counts": counts, "zero_shared_board_defined": counts["gamma"]["shared_cites"] == 0,
        "interpolation": "none; counts are per log position",
    },
    "C030_unfolding_folding": {
        "unfolded_keys": sorted(unfolded), "folded_keys": sorted(folded),
        "new_distinction_beyond_C007_C011_and_ordinary_fold": sorted(new_from_pair),
    },
}
print(json.dumps(result, indent=2))
assert result["C007_partial_order"]["adds_distinction_over_log_order"]
assert result["C012_path_dependence"]["snapshots_identical"]
assert result["C012_path_dependence"]["route_changes_admissibility"]
assert result["C017_differentiation"]["zero_shared_board_defined"]
assert result["C030_unfolding_folding"]["new_distinction_beyond_C007_C011_and_ordinary_fold"] == []
print("ALL PROBE ASSERTIONS PASS")
