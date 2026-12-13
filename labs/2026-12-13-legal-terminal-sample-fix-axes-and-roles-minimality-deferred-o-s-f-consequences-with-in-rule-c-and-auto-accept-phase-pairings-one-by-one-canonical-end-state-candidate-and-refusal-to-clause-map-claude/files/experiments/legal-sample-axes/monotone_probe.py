"""Item 2 (card 5): which derived state grows, and which shrinks, as entries are accepted.

Standard library only. Run: python3 -I experiments/fbit-variants/monotone_probe.py [--json]

The unchanged v0.1c kernel replays the 52 vectors (and the other kernel vector files), the phase-pairing probes and
the probe corpora. Around every ACCEPTED entry the probe snapshots each derived-state projection and classifies the
change as grow (every part kept or increased, something added), shrink (every part kept or decreased, something lost),
both (something added and something lost) or same. Counts are per projection and per kind of entry, so a cell
that is ever 'shrink' or 'both' is a counterexample to "this state only grows under this operation", and the first
such entry is kept as the example. A log replayed twice is counted once (keyed by a hash of the entries so far).

What this is not: a proof that a cell never shrinks (the corpora are finite; a clean cell is "not seen to shrink in N
entries"), and nothing about Reader views, which are not implemented in the repository (see the catalogue README).
Quantities are exact integers; a grant with unlimited uses (None) is skipped in the uses comparison.
"""
import collections
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402
import classify_corpora as cc  # noqa: E402

k01c = lc.k01c


def projections(k):
    """Every derived-state projection, as plain comparable values. ('num' dicts compare per key; 'set's by inclusion.)"""
    live = frozenset(g["pos"] for g in k.grants if g["live"])
    edges = set()
    for pos, it in k.items.items():
        try:
            c = k01c.Kernel._cited(it.fact)
        except Exception:
            c = None
        if c is not None:
            edges.add((pos, c))
    return {
        "balance, enacted (books.auth)": ("num", dict(k.books["auth"])),
        "balance, reported (books.obs)": ("num", dict(k.books["obs"])),
        "reserved amount": ("num", dict(k.reserved)),
        "grants ever made": ("set", frozenset(g["pos"] for g in k.grants)),
        "grants live": ("set", live),
        "grant uses remaining": ("num", {g["pos"]: g["uses"] for g in k.grants if g["uses"] is not None}),
        "grant actions allowed": ("set", frozenset((g["pos"], a) for g in k.grants for a in g["actions"])),
        "membership, enacted": ("set", frozenset((s, o) for s, d in k.members["auth"].items() for o in d)),
        "membership, reported": ("set", frozenset((s, o) for s, d in k.members["obs"].items() for o in d)),
        "register properties, enacted": ("set", frozenset((key, repr(v)) for key, v in k.reg["auth"].items() if v is not None)),
        "register properties, reported": ("set", frozenset((key, repr(v)) for key, v in k.reg["obs"].items() if v is not None)),
        "items ever": ("set", frozenset(k.items)),
        "items closed (state not live)": ("set", frozenset(p for p, it in k.items.items() if it.state != "live")),
        "evidence used": ("set", frozenset(k.used)),
        "kernel clock": ("num", {"t": k.time if isinstance(k.time, (int, float)) else 0}),
        "contact edges (cites)": ("set", frozenset(edges)),
    }


def grant_view(k):
    return {g["pos"]: (frozenset(g["actions"]), g["uses"], g["live"]) for g in k.grants}


def widenings(before, after):
    """Per existing grant: did an entry widen it (more actions, more uses, unlimited from limited) or bring a dead one back?"""
    out = []
    for pos, (acts_b, uses_b, live_b) in before.items():
        if pos not in after:
            continue
        acts_a, uses_a, live_a = after[pos]
        if acts_a - acts_b:
            out.append("actions added")
        if uses_b is not None and (uses_a is None or uses_a > uses_b):
            out.append("uses raised")
        if live_a and not live_b:
            out.append("dead grant live again")
    return out


def direction(kind, a, b):
    if kind == "set":
        added, lost = b - a, a - b
    else:
        keys = set(a) | set(b)
        added = {x for x in keys if b.get(x, 0) > a.get(x, 0)}
        lost = {x for x in keys if b.get(x, 0) < a.get(x, 0)}
    if not added and not lost:
        return "same"
    return "grow" if added and not lost else ("shrink" if lost and not added else "both")


def op_kind(entry):
    facts = entry.get("facts", [])
    if len(facts) != 1:
        return "compound entry" if facts else "empty"
    f = facts[0]
    x = f.get("extras", {})
    if "genesis" in x:
        return "genesis"
    if "context" in x:
        return "context entry"
    c = f["c"]
    rel = lc.REL[c >> 1 & 3]
    D, M = c & 1, c >> 4 & 1
    links = sorted({l["kind"] for l in f.get("links", [])} - {"cites"})
    if "move" in f:
        base = "move " + "+".join(f["move"] if isinstance(f["move"], list) else [str(f["move"])])
    else:
        base = f"{rel} {'undo' if D else 'do'} {f['phase']}{' pending' if M else ''}"
    if x.get("adjust"):
        base += " adjust"
    if "src" in x:
        base += " reported"
    return base + (" [" + ",".join(links) + "]" if links else "")


def collect():
    cells = collections.defaultdict(collections.Counter)      # (op kind, projection) -> direction counts
    examples = {}                                            # (op kind, projection, direction) -> first example
    seen_prefix = set()
    stats = collections.Counter()
    orig = k01c.Kernel.submit
    cur = {"set": None, "log": 0}

    def spy(k, entry):
        before = projections(k)
        gv_before = grant_view(k)
        verdict = orig(k, entry)
        h = getattr(k, "_mhash", "")
        h = hashlib.sha256((h + repr(entry)).encode()).hexdigest()
        k._mhash = h
        if not verdict.accepted or h in seen_prefix:
            return verdict
        seen_prefix.add(h)
        after = projections(k)
        kind = op_kind(entry)
        stats[cur["set"]] += 1
        stats["grant-widening checks"] += len(gv_before)
        for w in widenings(gv_before, grant_view(k)):
            cells[(kind, "existing grant widened or revived: " + w)]["both"] += 1
            examples.setdefault((kind, "existing grant widened or revived: " + w, "both"), {"set": cur["set"], "pos": entry.get("pos"), "hash": h[:12]})
        for name, (typ, a) in before.items():
            d = direction(typ, a, after[name][1])
            cells[(kind, name)][d] += 1
            if d in ("shrink", "both") and (kind, name, d) not in examples:
                examples[(kind, name, d)] = {"set": cur["set"], "pos": entry.get("pos"), "hash": h[:12]}
        return verdict

    k01c.Kernel.submit = spy
    try:
        for name, fn in (("vectors", lc.run), ("phase probes", cp.run), ("corpora", cc.run)):
            cur["set"] = name
            fn()
    finally:
        k01c.Kernel.submit = orig
    return cells, examples, stats


def summarise(cells):
    """projection -> {direction: total, kinds that shrink or go both ways}"""
    out = collections.defaultdict(lambda: {"counts": collections.Counter(), "breaks": {}})
    for (kind, name), cnt in cells.items():
        out[name]["counts"].update(cnt)
        bad = {d: n for d, n in cnt.items() if d in ("shrink", "both")}
        if bad:
            out[name]["breaks"][kind] = bad
    return out


def automaton_check():
    """Exhaustive: the item chain-state automaton (phase_relation) has no path that returns to a state it left (sample self-loops aside)."""
    import phase_relation as pr
    edges = {(s_, pr.step(s_, e)[0]) for s_ in pr.STATES for e in pr.ALPHABET if pr.step(s_, e) is not None and e != "s"}
    succ = collections.defaultdict(set)
    for a, b in edges:
        succ[a].add(b)
    reach = {s_: set() for s_ in pr.STATES}
    changed = True
    while changed:
        changed = False
        for s_ in pr.STATES:
            new = set(succ[s_])
            for t in list(succ[s_]):
                new |= reach[t]
            if new != reach[s_]:
                reach[s_], changed = new, True
    cyclic = sorted(s_ for s_ in pr.STATES if s_ in reach[s_])
    terminal = sorted(s_ for s_ in pr.STATES if not succ[s_])
    effect = {f"{st}-{e}->{pr.step(st, e)[0]}": pr.step(st, e)[1] for st in pr.STATES for e in pr.ALPHABET if pr.step(st, e) and pr.step(st, e)[1] < 0}
    return {"transitions (sample excluded)": len(edges), "states on a cycle": cyclic, "terminal states": terminal,
            "transitions whose relation effect is negative": effect}


if __name__ == "__main__":
    print("chain-state automaton:", json.dumps(automaton_check()))
    cells, examples, stats = collect()
    summ = summarise(cells)
    if "--json" in sys.argv:
        print(json.dumps({"accepted entries counted": dict(stats),
                          "projections": {n: {"counts": dict(s["counts"]), "breaks": s["breaks"]} for n, s in summ.items()},
                          "examples": {" | ".join(k): v for k, v in examples.items()}}, indent=1, sort_keys=True))
    else:
        print("accepted entries counted:", dict(stats))
        for name, s in summ.items():
            c = s["counts"]
            print(f"\n{name}: grow {c['grow']}  same {c['same']}  shrink {c['shrink']}  both {c['both']}")
            for kind, bad in sorted(s["breaks"].items()):
                print(f"    {kind:44} {bad}")
