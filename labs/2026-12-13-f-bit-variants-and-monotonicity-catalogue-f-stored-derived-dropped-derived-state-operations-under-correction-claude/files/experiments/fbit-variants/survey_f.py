"""Survey: what does the stored F bit carry that src presence and the cited item do not?

Standard library only. Run: python3 -I experiments/fbit-variants/survey_f.py [--json]

Every entry that Legal() judges, over the 52 vectors (and the other kernel vector files), the 3,192
phase-pairing probes and the 1,043 probe-corpus logs, is described by:
  F stored          bit 6 of c
  src               whether the entry carries a source (extras.src): the only wire-visible mark of "reported"
  cited F           F of the item the entry continues (None for a fresh act)
  crossing link     whether the entry carries records/actuates/realises (a legitimate frame crossing)
No verdict is changed here: this only counts, so that the three F variants can be judged against what the
corpora actually contain. A fresh act (no cited item) has no stratum to inherit; only src can tell it apart.
"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402
import classify_corpora as cc  # noqa: E402

k01c = lc.k01c
CROSS = ("records", "actuates", "realises")


def describe(k, entry):
    facts = entry.get("facts", [])
    if len(facts) != 1:
        return None
    f = facts[0]
    x = f.get("extras", {})
    if "genesis" in x or "context" in x:
        return None
    c = f["c"]
    cited_pos = k01c.Kernel._cited(f)
    cited = k.items.get(cited_pos) if cited_pos is not None else None
    links = [l["kind"] for l in f.get("links", [])]
    return {
        "F": c >> 6 & 1,
        "src": 1 if "src" in x else 0,
        "rel": lc.REL[c >> 1 & 3],
        "D": c & 1,
        "fresh": cited is None,
        "cited_F": None if cited is None or cited.kind == "genesis" else cited.c >> 6 & 1,
        "cross": any(l in CROSS for l in links),
    }


def collect():
    rows = {"vectors": [], "phase probes": [], "corpora": []}
    orig = lc.legal
    cur = {"set": None}

    def spy(k, pos, entry):
        d = None
        try:
            d = describe(k, entry)
        except Exception:
            d = None
        if d is not None:
            rows[cur["set"]].append(d)
        return orig(k, pos, entry)

    lc.legal = spy
    try:
        cur["set"] = "vectors"
        lc.run()
        cur["set"] = "phase probes"
        cp.run()
        cur["set"] = "corpora"
        cc.run()
    finally:
        lc.legal = orig
    return rows


def crosstab(rows):
    out = {}
    for name, rs in rows.items():
        t = collections.Counter()
        for r in rs:
            key = (f"F={r['F']}", f"src={r['src']}", "fresh" if r["fresh"] else f"cites F={r['cited_F']}",
                   "crossing link" if r["cross"] else "no crossing link")
            t[key] += 1
        out[name] = t
    return out


if __name__ == "__main__":
    rows = collect()
    tabs = crosstab(rows)
    if "--json" in sys.argv:
        print(json.dumps({n: {" | ".join(k): v for k, v in sorted(t.items())} for n, t in tabs.items()}, indent=1))
    else:
        for n, t in tabs.items():
            print(f"\n{n}: {sum(t.values())} judged entries")
            for k, v in sorted(t.items()):
                print(f"  {v:6}  " + " | ".join(k))
