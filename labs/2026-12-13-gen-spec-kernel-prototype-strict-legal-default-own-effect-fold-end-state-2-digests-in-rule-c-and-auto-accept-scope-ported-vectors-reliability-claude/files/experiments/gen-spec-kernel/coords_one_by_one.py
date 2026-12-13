"""Item 4: the 48 event-coordinate combinations and the derived phase relation, one by one against every phase-pairing probe.

Standard library only. Run from the repo root: python3 -I experiments/legal-sample-axes/coords_one_by_one.py [--json]

phase_laws.py derives, from eight laws, which of the 48 coordinate combinations (phase, M, D, reference) can be an event at all (11 admitted,
37 not) and which (chain state, event) pairings are defined. Here every probe candidate is given its coordinate, and:
  Table A  each of the 48 combinations: how many probes use it, what Legal() decided, what v0.1c did. Every probe on an unadmitted
           combination must be refused by Legal(); v0.1c accepting it is a break.
  Table B  every probe whose coordinate is admitted: does Legal()'s verdict agree with the derived relation on the probe's chain state?
           Legal() collapses a settled, retired or undone item to one state T; the derived relation keeps a settled pending as E. The
           disagreements that follow from that difference are listed apart, not hidden.
144 compound probes are refused at the wire (125) before any judgement; they carry no coordinate and are counted as such.
"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402
import phase_laws as pl  # noqa: E402

REF = {"none": "fresh", "cites": "cites", "retire": "retire"}
FLAGS = {v: k for k, v in pl.NAMES.items()}          # state name -> flags


def coordinate(r):
    c = r["c"]
    return (r["candidate_phase"], c >> 4 & 1, c & 1, REF[r["link"]])


def analyse(rows):
    _, trans = pl.admitted()
    admitted = {co for (_, co) in trans}
    obs = [r for r in rows if r["c"] is not None]
    out = {"probes": len(rows), "probes with an observed candidate": len(obs), "compound probes refused at the wire (no coordinate)": len(rows) - len(obs)}
    table_a = []
    for co in pl.COORDS:
        use = [r for r in obs if coordinate(r) == co]
        legal_ill = sum(1 for r in use if r["legal"] == "illegal")
        v_acc = sum(1 for r in use if r["v0.1c"] == "accepted")
        v_acc_legal_ill = sum(1 for r in use if r["v0.1c"] == "accepted" and r["legal"] == "illegal")
        table_a.append({"coordinate": "{} M{} D{} {}".format(*co), "admitted by the laws": co in admitted, "probes": len(use),
                        "Legal() refuses": legal_ill, "v0.1c accepts": v_acc, "v0.1c accepts what Legal() refuses (a break)": v_acc_legal_ill,
                        "Legal() allows": sum(1 for r in use if r["legal"] == "legal")})
    out["table A"] = table_a
    un = [t for t in table_a if not t["admitted by the laws"]]
    out["unadmitted combinations"] = len(un)
    out["unadmitted combinations used by at least one probe"] = sum(1 for t in un if t["probes"])
    out["unadmitted combinations never probed"] = [t["coordinate"] for t in un if not t["probes"]]
    out["probes on unadmitted combinations"] = sum(t["probes"] for t in un)
    out["of those, Legal() refuses"] = sum(t["Legal() refuses"] for t in un)
    out["of those, Legal() allows (a disagreement with the laws)"] = [t["coordinate"] for t in un if t["Legal() allows"]]
    out["of those, v0.1c accepts (breaks by coordinate)"] = sum(t["v0.1c accepts what Legal() refuses (a break)"] for t in un)
    # Table B
    agree = collections.Counter()
    dis = collections.Counter()
    for r in obs:
        co = coordinate(r)
        if co not in admitted or r["trace"] is None:
            continue
        state = r["trace"][0]
        verdict_clause3 = r["legal"] == "legal" or (r["legal"] == "illegal" and r["clause"] != 3)
        if state in FLAGS:
            derived = pl.step(FLAGS[state], co) is not None
            key = ("{} M{} D{} {}".format(*co), state)
            if r["legal"] == "unmodelled":
                agree[("unmodelled", state)] += 1
            elif derived == (r["legal"] == "legal"):
                agree[key] += 1
            else:
                dis[key + (("derived allows" if derived else "derived refuses"), r["legal"])] += 1
        elif state == "T":
            key = ("{} M{} D{} {}".format(*co), "T")
            derived_closed = pl.step(FLAGS["Rt"], co) is not None          # a retired or undone chain admits only a sample
            if r["legal"] == "unmodelled":
                agree[("unmodelled", "T")] += 1
            elif derived_closed == (r["legal"] == "legal"):
                agree[key] += 1
            else:
                dis[key + (("derived allows" if derived_closed else "derived refuses"), r["legal"])] += 1
        else:
            agree[("no chain state", str(state))] += 1
    out["table B: probes on admitted coordinates, Legal() agrees with the derived relation"] = sum(agree.values())
    out["table B: disagreements"] = {" | ".join(map(str, k)): n for k, n in sorted(dis.items(), key=lambda kv: str(kv[0]))}
    out["table B: disagreements total"] = sum(dis.values())
    return out


def run():
    lc.SAMPLE_ON_TERMINAL, lc.STRICT_COORDINATES = True, False
    res = analyse(cp.run())
    lc.STRICT_COORDINATES = True
    try:
        strict = analyse(cp.run())
    finally:
        lc.STRICT_COORDINATES = False
    res["with the laws as a Legal() check (strict coordinates)"] = {
        "probes on unadmitted combinations Legal() allows": strict["of those, Legal() allows (a disagreement with the laws)"],
        "probes on unadmitted combinations Legal() refuses": strict["of those, Legal() refuses"],
        "probes on unadmitted combinations": strict["probes on unadmitted combinations"],
        "table B disagreements": strict["table B: disagreements total"]}
    res["the probes Legal() allows on unadmitted combinations, by coordinate (as Legal() was)"] = {
        t["coordinate"]: t["Legal() allows"] for t in res["table A"] if not t["admitted by the laws"] and t["Legal() allows"]}
    return res


if __name__ == "__main__":
    res = run()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1))
    else:
        for k, v in res.items():
            if k == "table A":
                print("\ntable A:")
                for t in v:
                    print("  ", t)
            else:
                print(f"{k}: {v}")
