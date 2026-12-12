#!/usr/bin/env python3
"""Primitive computations over STREAM's mathematical spaces.

Stdlib only. Reads repo data (positions.csv, kernel source, workshop log)
and writes CSV/JSON outputs beside this script's parent data/ folder.
Standing: lab/baseline enumeration, not spec. Definitions follow
kernel/v0.1c/tests/test_laws.py (continuation rule, moves) and
c = 64F + 32S + 16M + 8O + 2R + D.
"""
import csv, itertools, json, re
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = Path(__file__).resolve().parent.parent / "data"
D, O, M, F, S = 1, 8, 16, 64, 32
POS = list(range(128))

def mu(c): return c ^ D
def nu(c): return c ^ O
def sigma(c): return c & ~M
MOVES = {"1": lambda c: c, "mu": mu, "nu": nu, "sigma": sigma}

def legal(a, b):
    d = a ^ b
    if d & ~(D | O | M):
        return False
    return not (d & M) or (a & M and not b & M)

def write_csv(name, rows, fields):
    with open(DATA / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

summary = {}

# --- 1. Continuation graph atlas ---
edges = [(a, b) for a in POS for b in POS if legal(a, b)]
out_adj = defaultdict(list); in_adj = defaultdict(list)
for a, b in edges:
    out_adj[a].append(b); in_adj[b].append(a)
summary["continuation_edges"] = len(edges)
summary["out_degree_distribution"] = dict(sorted(Counter(len(out_adj[a]) for a in POS).items()))
summary["in_degree_distribution"] = dict(sorted(Counter(len(in_adj[a]) for a in POS).items()))
summary["self_loops"] = sum(1 for a, b in edges if a == b)
summary["symmetric_pairs"] = sum(1 for a, b in edges if a < b and legal(b, a))
summary["asymmetric_pairs"] = sum(1 for a, b in edges if a != b and not legal(b, a))
# SCC via Kosaraju
visited, order = set(), []
def dfs(v, adj, seen, stack):
    work = [(v, 0)]
    while work:
        node, i = work.pop()
        if i == 0:
            if node in seen: continue
            seen.add(node); work.append((node, 1))
            for w in adj[node]: work.append((w, 0))
        else:
            stack.append(node)
for v in POS: dfs(v, out_adj, visited, order)
comp, comps = {}, []
for v in reversed(order):
    if v in comp: continue
    stack, members = [v], []
    comp[v] = len(comps)
    while stack:
        node = stack.pop(); members.append(node)
        for w in in_adj[node]:
            if w not in comp:
                comp[w] = len(comps); stack.append(w)
    comps.append(sorted(members))
summary["scc_count"] = len(comps)
summary["scc_sizes"] = sorted((len(c) for c in comps), reverse=True)
# BFS diameter over reachable pairs
max_dist, unreachable, dist_hist = 0, 0, Counter()
for src in POS:
    dist = {src: 0}; q = deque([src])
    while q:
        node = q.popleft()
        for w in out_adj[node]:
            if w not in dist:
                dist[w] = dist[node] + 1; q.append(w)
    unreachable += 128 - len(dist)
    for node, d in dist.items():
        if node != src: dist_hist[d] += 1
    max_dist = max(max_dist, max(dist.values()))
summary["diameter_reachable"] = max_dist
summary["unreachable_ordered_pairs"] = unreachable
summary["distance_histogram"] = dict(sorted(dist_hist.items()))
rows = [{"position": a, "out_degree": len(out_adj[a]), "in_degree": len(in_adj[a]),
         "scc": comp[a], "scc_size": len(comps[comp[a]]),
         "reachable": sum(1 for _ in [0]) and None} for a in POS]
# reachable counts
for r in rows:
    src = r["position"]; seen = {src}; q = deque([src])
    while q:
        node = q.popleft()
        for w in out_adj[node]:
            if w not in seen: seen.add(w); q.append(w)
    r["reachable"] = len(seen)
write_csv("continuation-graph.csv", rows,
          ["position", "out_degree", "in_degree", "scc", "scc_size", "reachable"])
write_csv("continuation-edges.csv",
          [{"from": a, "to": b} for a, b in edges], ["from", "to"])

# --- 2. Position pair twins + verb occupancy ---
positions = {}
with open(ROOT / "design/focus-verb-map/positions.csv") as f:
    for row in csv.DictReader(f):
        positions[int(row["position"])] = row
summary["verb_labels_present"] = sum(1 for r in positions.values() if r["verb_label"].strip())
summary["position_semantic_status"] = dict(Counter(r["position_semantic_status"] for r in positions.values()))
summary["stems"] = len({r["stem_key"] for r in positions.values()})
twin_rows = []
for name, bit in [("direction_D", D), ("other_O", O), ("possible_M", M), ("sign_S", S), ("frame_F", F)]:
    pairs = [(a, a ^ bit) for a in POS if a < (a ^ bit)]
    both = sum(1 for a, b in pairs if positions[a]["verb_label"].strip() and positions[b]["verb_label"].strip())
    one = sum(1 for a, b in pairs if bool(positions[a]["verb_label"].strip()) != bool(positions[b]["verb_label"].strip()))
    twin_rows.append({"twin_axis": name, "pairs": len(pairs), "both_labelled": both,
                      "one_labelled": one, "neither_labelled": len(pairs) - both - one})
write_csv("position-twins.csv", twin_rows,
          ["twin_axis", "pairs", "both_labelled", "one_labelled", "neither_labelled"])
summary["twins"] = twin_rows

# --- 3. Monoid action: 8 maps, orbits, fixed points ---
maps = {}
for word in itertools.product(MOVES, repeat=4):
    def apply(c, word=word):
        for name in reversed(word): c = MOVES[name](c)
        return c
    maps.setdefault(tuple(apply(c) for c in POS), "".join(word))
summary["monoid_maps"] = len(maps)
map_rows = []
for table, word in sorted(maps.items(), key=lambda kv: kv[1]):
    fixed = [c for c in POS if table[c] == c]
    image = sorted(set(table))
    map_rows.append({"word_example": word, "image_size": len(image),
                     "fixed_points": len(fixed),
                     "fixed_positions": " ".join(map(str, fixed))})
write_csv("monoid-action.csv", map_rows,
          ["word_example", "image_size", "fixed_points", "fixed_positions"])
# orbits under full monoid action (undirected reachability via generators)
parent = list(range(128))
def find(x):
    while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
    return x
for a in POS:
    for fn in (mu, nu, sigma):
        ra, rb = find(a), find(fn(a))
        if ra != rb: parent[ra] = rb
orbits = defaultdict(list)
for a in POS: orbits[find(a)].append(a)
summary["monoid_orbits"] = len(orbits)
summary["monoid_orbit_sizes"] = sorted((len(v) for v in orbits.values()), reverse=True)

# --- 4. Refusal code inventory from kernel source ---
src = (ROOT / "kernel/v0.1c/kernel/kernel01c.py").read_text()
codes = Counter(int(m) for m in re.findall(r"Refusal\((\d+)", src))
def family(code):
    if code < 200: return "form/wire-adjacent (1xx)"
    if code < 300: return "state/time (2xx)"
    if code < 500: return "quantity/step (4xx)"
    if code < 600: return "derivation (5xx)"
    if code < 700: return "continuation/link (6xx)"
    if code < 800: return "authority/guard (7xx)"
    return "policy (8xx)"
ref_rows = [{"code": c, "raise_sites_in_kernel": n, "family_by_hundred": family(c)}
            for c, n in sorted(codes.items())]
write_csv("refusal-codes.csv", ref_rows, ["code", "raise_sites_in_kernel", "family_by_hundred"])
summary["refusal_codes_in_kernel"] = sorted(codes)
summary["refusal_families"] = dict(Counter(family(c) for c in codes))
summary["refusal_note"] = ("Raise-site inventory only; reachability by position/phase "
                           "requires generated-entry sweeps (staged).")

# --- 5. Anchor state enumeration, abstract, depth <= 6 ---
# State: tuple of live anchor times (sorted), clock = max or None.
# Actions: anchor(t) for t in {1,2,3} if t >= clock; reverse(t) if t live.
# Abstracts authority away; enumerates clock-state shape only.
start = ()
seen_states = {start}; frontier = {start}
for depth in range(6):
    nxt = set()
    for state in frontier:
        clock = max(state) if state else None
        for t in (1, 2, 3):
            if clock is None or t >= clock:
                nxt.add(tuple(sorted(state + (t,))))
            if t in state:
                lst = list(state); lst.remove(t); nxt.add(tuple(lst))
    frontier = nxt - seen_states
    seen_states |= nxt
summary["anchor_abstract_states_depth6"] = len(seen_states)
summary["anchor_note"] = "Authority abstracted away; clock-state shape only."

# --- 6. Workshop contact graph (explicit fields only, v0.1b log) ---
workshop = ROOT / ("labs/2026-12-01-mixed-synthetic-stream-workload-codex/"
                   "files/experiments/mixed-workload/data/workshop.stream")
entries, cites, subjects, recorders, books = 0, 0, Counter(), Counter(), Counter()
cite_targets = Counter()
if workshop.exists():
    for line in workshop.read_text(errors="replace").splitlines():
        parts = line.split(" ", 1)
        if len(parts) < 2 or not parts[1].startswith("{"): continue
        try: obj = json.loads(parts[1])
        except json.JSONDecodeError: continue
        entries += 1
        if "cites" in obj: cites += 1; cite_targets[obj["cites"]] += 1
        if "s" in obj: subjects[obj["s"]] += 1
        if "rec" in obj: recorders[obj["rec"]] += 1
        o = obj.get("o", "")
        if isinstance(o, str) and o.startswith("book:"): books[o] += 1
summary["workshop"] = {
    "entries_parsed": entries, "cites_entries": cites,
    "distinct_subjects": len(subjects), "distinct_recorders": len(recorders),
    "distinct_books_touched": len(books),
    "top_subjects": subjects.most_common(5),
    "top_recorders": recorders.most_common(5),
    "top_cite_targets": cite_targets.most_common(5),
    "note": "Explicit fields only; v0.1b synthetic log; no refusals in source.",
}

summary["staged"] = [
    "F/S/O derivation census: needs generated entries with role context; position alone does not determine derivation.",
    "Quantity conservation sweep: needs generated settlement traces against native kernel.",
    "Refusal reachability by position/phase: needs generated-entry sweep per code.",
    "Authority reachability: grant attenuation/revocation enumeration needs scenario generator.",
    "View composition/hiding: parked, undefined.",
    "Trait space Q3: undefined until freeze.",
]

DATA.mkdir(parents=True, exist_ok=True)
with open(DATA / "summary.json", "w") as f:
    json.dump(summary, f, indent=2, sort_keys=True)
print(json.dumps(summary, indent=2, sort_keys=True))
