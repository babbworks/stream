"""Item 1: the strict Legal default as a candidate, run through the PROTOTYPE on its own state, over the vectors, the probes and the corpora.

Standard library only. Run from the repo root: python3 -I experiments/gen-spec-kernel/strict_report.py [--json]

Two modes of the same prototype:
  strict   the candidate default: the sample rows (a sample reading changes nothing; it may cite a terminal item: rows 8.3-r4b and 8.3-r5b, proposed) plus
           the eight phase laws as a check (an event coordinate no law admits is refused; rows LEGAL-GAP-1 to 3, proposed)
  lenient  the same without the strict phase-law check (Legal() as the Legal() lab had it, with the sample fix)
For each mode and each of the vectors (213 judged entries), the 3,192 phase-pairing probes and the corpora (1,043 logs): the bucket counts, the not-modelled
reasons, the divergences that remain undeclared, and the DOWNSTREAM rows (judged after an earlier entry of their log made the prototype's state differ from
v0.1c's, so not independently classified). Then the per-entry EFFECT audit: where both accept, does the effect section of the two end states agree?
"""
import collections
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import shadow as sh  # noqa: E402
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402
import classify_corpora as cc  # noqa: E402
import gen_legal as gl  # noqa: E402

SETS = ("vectors", "probes", "corpora")


def run_mode(strict):
    gl.STRICT_COORDINATES = strict
    sh.SH.log.clear()
    sh.SH.seen.clear()
    saved = sh.install()
    try:
        _, vec = lc.run()
        probes = cp.run()
        rows, _ = cc.run()
    finally:
        sh.uninstall(saved)
        gl.STRICT_COORDINATES = True
    for rs in (vec, probes, rows):
        sh.relabel(rs)
    return {"vectors": vec, "probes": probes, "corpora": rows}, list(sh.SH.log)


def tidy(why):
    return re.sub(r"\d+", "N", why)[:100]


def summarise(sets, log):
    out = {"buckets": {n: dict(collections.Counter(r["bucket"] for r in sets[n])) for n in SETS}}
    nm = collections.Counter()
    for n in SETS:
        for r in sets[n]:
            if r["bucket"] == "not modelled":
                nm[tidy(r["why"])] += 1
    out["not modelled, by reason"] = dict(nm.most_common())
    down = collections.Counter()
    for n in SETS:
        for r in sets[n]:
            if r["bucket"].startswith("downstream"):
                down[re.sub(r"DOWNSTREAM of a divergence at position \d+: ", "", r["why"])] += 1
    out["downstream, by the divergence that caused it"] = dict(down.most_common())
    und = [r for r in sets["probes"] + sets["corpora"] + sets["vectors"] if r["bucket"] == "undeclared divergence"]
    out["undeclared divergences"] = len(und)
    out["undeclared, listed"] = [{"family": r.get("family") or r.get("corpus"), "why": r["why"][:140]} for r in und[:40]]
    # effect audit over distinct log prefixes where both accepted and the prototype modelled the entry
    both = [x for x in log if x["effect_changed"] is not None]
    cls = collections.Counter()
    unattributed = collections.Counter()
    for x in both:
        keys = tuple(x["effect_changed"])
        if x["downstream"] and keys:
            cls["differs, but downstream of an earlier divergence in the same log (not classified)"] += 1
        elif not keys:
            cls["effect agrees"] += 1
        elif x["phase"] == "sample" and "item_state" in keys:
            cls["differs: a sample changed an item's state in v0.1c (proposed row 8.3-r4b)"] += 1
        elif keys == ("grants_effect",):
            cls["differs: grant uses only (the prototype consumes a use at the completing act only)"] += 1
        elif x["phase"] == "begin":
            cls["differs: a begin-phase settlement or undo that lenient Legal() allows (LEGAL-GAP-2 and 3; the strict check refuses it)"] += 1
        else:
            rel = ["in", "is", "may", "to"][x["c"] >> 1 & 3]
            cls["differs: other, first difference in its log (not yet attributed)"] += 1
            unattributed[f"{rel} {x['phase']} M{x['c'] >> 4 & 1} D{x['c'] & 1}: {', '.join(keys)}"] += 1
    out["unattributed first effect differences, by shape"] = dict(unattributed.most_common())
    out["effect audit (both accept, prototype modelled)"] = dict(cls.most_common())
    out["entries recorded"] = len(log)
    out["entries where only one side refused"] = collections.Counter(
        ("prototype refuses, v0.1c accepts" if (x["gen"].modelled and x["gen"].accepted is False and x["v01c_accepted"]) else
         "prototype accepts, v0.1c refuses" if (x["gen"].modelled and x["gen"].accepted and not x["v01c_accepted"]) else None) for x in log
        if x["gen"].modelled and x["gen"].accepted is not None and bool(x["gen"].accepted) != bool(x["v01c_accepted"])).most_common()
    out["entries where only one side refused"] = {str(k): v for k, v in out["entries where only one side refused"]}
    return out


def run():
    out = {}
    for name, strict in (("strict (candidate default)", True), ("lenient (without the strict phase-law check)", False)):
        sets, log = run_mode(strict)
        out[name] = summarise(sets, log)
    return out


if __name__ == "__main__":
    res = run()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1, default=str))
    else:
        for mode, d in res.items():
            print("\n==", mode)
            for k, v in d.items():
                print(f"{k}: {json.dumps(v, default=str) if isinstance(v, (dict, list)) else v}")
