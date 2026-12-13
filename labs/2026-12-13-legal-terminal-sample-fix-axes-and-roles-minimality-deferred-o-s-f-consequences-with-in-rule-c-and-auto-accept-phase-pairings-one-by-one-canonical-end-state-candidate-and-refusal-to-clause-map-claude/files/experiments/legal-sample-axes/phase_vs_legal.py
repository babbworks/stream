"""Illegal pairings against Legal()'s declared breaks, and the sample-identity search on the real kernel.

Standard library only. Run from the repo root: python3 -I experiments/generator-phase/phase_vs_legal.py [--json]

Every judged entry of the 52 vectors, the 3,192 phase-pairing probes and the probe corpora is traced to the (chain state, event)
Legal() decided it on (legal_core.PHASE_TRACE), paired with what v0.1c did. From that:
  1. For each pairing the derived relation (phase_laws.py) leaves undefined: how often it was probed, and whether v0.1c refused
     it too or accepted it (a declared break when Legal() refuses it by alpha 8.3). The accepted ones in the phase probes are the
     822 declared breaks of the earlier lab; this ties them out by pairing and by rule.
  2. Sample identity on the kernel: every ACCEPTED entry in the sample phase is checked for any change of derived state.
A log replayed twice is counted once (hash of the entries so far). Counts are entries.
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
import monotone_probe as mp  # noqa: E402
import phase_relation as pr  # noqa: E402

k01c = lc.k01c
HISTORY = ("items ever", "contact edges (cites)")


def collect():
    recs, sample_changes = [], []
    last = {}
    seen = set()
    cur = {"set": None}
    orig_legal, orig_submit = lc.legal, k01c.Kernel.submit

    def spy_legal(k, pos, entry):
        r = orig_legal(k, pos, entry)
        last["t"] = (lc.PHASE_TRACE["last"], r)
        return r

    def inner(k, entry):
        before = mp.projections(k)
        v = orig_submit(k, entry)
        h = hashlib.sha256((getattr(k, "_phash", "") + repr(entry)).encode()).hexdigest()
        k._phash = h
        t = last.pop("t", None)
        if h in seen:
            return v
        seen.add(h)
        facts = entry.get("facts", [])
        phase = facts[0]["phase"] if len(facts) == 1 else None
        if t is not None:
            recs.append({"set": cur["set"], "trace": t[0], "legal": t[1], "accepted": v.accepted, "code": v.code, "phase": phase})
        if v.accepted and phase == "sample" and len(facts) == 1:
            after = mp.projections(k)
            changed = {n: mp.direction(typ, a, after[n][1]) for n, (typ, a) in before.items()}
            # the log's own record of the reading (a new item, a cites edge) is not an effect; "sample posts nothing" is about state
            changed = {n: d for n, d in changed.items() if d != "same" and n not in HISTORY}
            if changed:
                f = facts[0]
                sample_changes.append({"set": cur["set"], "kind": mp.op_kind(entry), "changed": changed,
                                       "legal": t[1][0] if t else None, "rule": t[1][3] if t else None, "pos": entry.get("pos"),
                                       "trace": t[0] if t else None})
        return v

    lc.legal, k01c.Kernel.submit = spy_legal, inner
    try:
        for name, fn in (("vectors", lc.run), ("phase probes", cp.run), ("corpora", cc.run)):
            cur["set"] = name
            fn()
    finally:
        lc.legal, k01c.Kernel.submit = orig_legal, orig_submit
    return recs, sample_changes


def analyse(recs, sample_changes):
    """The tie-out uses the 3,192 phase-pairing probe rows themselves (classify_probes), so its counts are the earlier lab's."""
    defined = {(s, e) for (s, e) in pr.T}
    probes = cp.run()
    rows = collections.defaultdict(collections.Counter)
    by_rule = collections.Counter()
    pair_of_break = collections.defaultdict(collections.Counter)
    for r in probes:
        tr = r["trace"]
        legal = r["legal"]
        acc = r["v0.1c"] == "accepted"
        if tr is None:                       # refused before the event step (a clause earlier than 3), so no (state, event)
            state, ev = "-", "before the phase step"
        else:
            state, ev = tr
        if tr is None:
            key = ("no phase step", legal and r["declared_as"] or "-")
        elif isinstance(ev, str) and ev.startswith("ILLEGAL:"):
            key = ("coordinates", ev.split(":", 2)[1])
        elif state == "?" or ev is None:
            key = ("not traced", "-")
        else:
            key = (state, ev)
        rows[key][(legal, "v0.1c accepts" if acc else "v0.1c refuses")] += 1
        if r["bucket"] == "declared break":
            by_rule[r["declared_as"]] += 1
            pair_of_break[r["declared_as"]][f"{key[0]}.{key[1]}"] += 1
    out = {"probe candidates": len(probes), "declared breaks (bucket) in the probes": sum(by_rule.values())}
    out["declared breaks by rule"] = dict(sorted(by_rule.items()))
    out["declared breaks by rule and pairing"] = {k: dict(v) for k, v in sorted(pair_of_break.items())}
    undefined = [(s, e) for s in pr.STATES for e in pr.ALPHABET if (s, e) not in defined]
    out["pairings (state, event) the derived relation defines"] = len(defined)
    out["pairings (state, event) it leaves undefined"] = len(undefined)
    out["undefined pairings probed at least once"] = sum(1 for k in undefined if k in rows)
    out["undefined pairings never probed"] = len([k for k in undefined if k not in rows])
    table = []
    for k in sorted(rows, key=str):
        c = rows[k]
        n = lambda lg, a: sum(v for (l_, a_), v in c.items() if l_ == lg and a_ == a)  # noqa: E731
        table.append({"pairing": f"{k[0]}.{k[1]}", "defined": k in defined,
                      "Legal() legal, v0.1c accepts": n("legal", "v0.1c accepts"),
                      "Legal() illegal, v0.1c accepts (a break)": n("illegal", "v0.1c accepts"),
                      "Legal() illegal, v0.1c refuses": n("illegal", "v0.1c refuses"),
                      "Legal() legal, v0.1c refuses (a relaxation)": n("legal", "v0.1c refuses"),
                      "Legal() unmodelled": n("unmodelled", "v0.1c accepts") + n("unmodelled", "v0.1c refuses")})
    out["table"] = table
    # sample identity
    kinds = collections.Counter((tuple(sorted(s["changed"])), s["legal"], s["rule"], "[retire]" in s["kind"], s["kind"].startswith("move")) for s in sample_changes)
    out["sample entries accepted by v0.1c that changed effect state (history excluded)"] = len(sample_changes)
    out["sample counterexamples by changed state, Legal() verdict and rule"] = [
        {"changed": list(k[0]), "Legal()": k[1], "rule": k[2], "has retire link": k[3], "is a move record": k[4], "entries": n}
        for k, n in sorted(kinds.items(), key=lambda kv: -kv[1])]
    sample_total = sum(1 for r in recs if r["accepted"] and r["phase"] == "sample")
    out["sample entries accepted by v0.1c (all sets)"] = sample_total
    return out


def sample_on_terminal_correction():
    """Alpha 8.3 rule 5 lets a sample reading cite a terminal item. Legal() refused it (state T, rule 8.3-r5). Re-classify the probes
    with that corrected and report what moves."""
    out = {}
    for flag in (False, True):
        lc.SAMPLE_ON_TERMINAL = flag
        try:
            rows = cp.run()
        finally:
            lc.SAMPLE_ON_TERMINAL = False
        out["corrected" if flag else "as in the earlier labs"] = dict(collections.Counter(r["bucket"] for r in rows))
    return out


if __name__ == "__main__":
    recs, changes = collect()
    out = analyse(recs, changes)
    out["sample on a terminal item (alpha 8.3 rule 5), probe buckets"] = sample_on_terminal_correction()
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1, default=str))
    else:
        for k, v in out.items():
            if k in ("table", "sample counterexamples by changed state, Legal() verdict and rule"):
                print(f"\n{k}:")
                for row in v:
                    print("  ", row)
            else:
                print(f"{k}: {v}")
