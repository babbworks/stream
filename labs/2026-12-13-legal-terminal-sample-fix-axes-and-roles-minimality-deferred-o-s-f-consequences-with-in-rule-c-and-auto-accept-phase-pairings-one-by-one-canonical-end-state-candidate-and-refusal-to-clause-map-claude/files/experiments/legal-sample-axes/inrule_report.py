"""Aggregate the in-act variant measurements into the tables of the lab README. Standard library only.

Run: python3 -I experiments/in-rule-variants/report.py [--json]
"""
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import in_matrix as im  # noqa: E402

V = "ABC"
V4 = ("A", "B", "C", "C1")


def acc(x):
    return x == "accepted"


def tables():
    base = im.build_world()
    rows = im.measure()
    out = {}
    # 1. verdicts versus v0.1c (kernel A, unchanged), by Legal() under each variant and by the patched kernel
    t1 = {}
    for v in V:
        c = collections.Counter()
        for r in rows:
            k_a, lg = acc(r["kernel_A"]), r[f"legal_{v}"] == "legal"
            c["same" if k_a == lg else ("tighter: v0.1c accepts, variant refuses" if k_a else "looser: v0.1c refuses, variant accepts")] += 1
        c["Legal() agrees with its patched kernel"] = sum(1 for r in rows if (r[f"legal_{v}"] == "legal") == acc(r[f"kernel_{v}"]))
        t1[v] = dict(c)
    out["t1_vs_v01c"] = {"situations": len(rows), **t1,
                         "C1 verdicts equal C (the no-new-check patch)": sum(1 for r in rows if r["kernel_C1"] == r["kernel_C"])}
    # 2. O twins: same boundary owner and boundary grant, member owned by P (O=0) versus foreign and ungranted (O=1)
    t2 = {v: {"twin_pairs": 0, "verdict_differs": 0, "where": []} for v in V}
    for r0 in rows:
        if r0["member_owner"] != "P" or r0["grant"] not in ("none", "boundary"):
            continue
        for mo in ("Q", "boss"):
            r1 = next(r for r in rows if r["boundary_owner"] == r0["boundary_owner"] and r["member_owner"] == mo and r["grant"] == r0["grant"])
            for v in V:
                t2[v]["twin_pairs"] += 1
                if r0[f"kernel_{v}"] != r1[f"kernel_{v}"]:
                    t2[v]["verdict_differs"] += 1
                    t2[v]["where"].append(f"B:{r0['boundary_owner']} grant:{r0['grant']} O0 {r0[f'kernel_{v}']} / M:{mo} O1 {r1[f'kernel_{v}']}")
    out["t2_o_twins"] = t2
    # 3. cost
    t3 = {}
    for v in V4:
        per = {}
        for O in (0, 1):
            sel = [r for r in rows if r["O"] == O]
            per[f"O{O}"] = {"acts": len(sel), "kernel_owns_calls_mean": round(sum(r[f"owns_{v}"] for r in sel) / len(sel), 2),
                            "kernel_holds_calls_mean": round(sum(r[f"holds_{v}"] for r in sel) / len(sel), 2)}
        chk = collections.Counter()
        for r in rows:
            chk.update(r[f"legal_checks_{v}"])
        per["legal_standing_checks_per_act"] = {k: round(n / len(rows), 2) for k, n in sorted(chk.items())}
        # author declarations: fewest grants that make each (boundary owner, member owner) pair accepted
        need = {}
        for bo in im.OWNERS:
            for mo in im.OWNERS:
                best = None
                for g, n in (("none", 0), ("boundary", 1), ("member", 1), ("both", 2)):
                    r = next(x for x in rows if x["boundary_owner"] == bo and x["member_owner"] == mo and x["grant"] == g)
                    if acc(r[f"kernel_{v}"]):
                        best = n if best is None else min(best, n)
                        break
                need[f"B:{bo} M:{mo}"] = best
        per["min_grants_to_accept"] = need
        per["grants_total"] = sum(n for n in need.values() if n is not None)
        t3[v] = per
    out["t3_cost"] = t3
    # 4. attacks
    def row(bo, mo, g):
        return next(r for r in rows if r["boundary_owner"] == bo and r["member_owner"] == mo and r["grant"] == g)
    atk = {
        "admit foreign member to own boundary (P places Q's member in P's boundary, no grant)": ("P", "Q", "none"),
        "admit root's member to own boundary (no grant)": ("P", "boss", "none"),
        "place own member in foreign boundary (P's member into Q's boundary, no grant)": ("Q", "P", "none"),
        "place own member in the root's boundary (no grant)": ("boss", "P", "none"),
        "third party puts Q's member in a boundary Q does not own (P's), no grant": ("P", "Q", "none"),
        "grant over boundary only: foreign member, foreign boundary": ("Q", "Q", "boundary"),
        "grant over member only: foreign member, foreign boundary": ("Q", "Q", "member"),
        "grant over both: foreign member, foreign boundary": ("Q", "Q", "both"),
        "grant over boundary only: own member, foreign boundary": ("Q", "P", "boundary"),
        "grant over member only: foreign member, own boundary": ("P", "Q", "member"),
    }
    out["t4_attacks"] = {k: {v: row(*a)[f"kernel_{v}"] for v in V} for k, a in atk.items()}
    pend = im.pending_settlement(base)
    ps = {v: collections.Counter() for v in V}
    for r in pend:
        for v in V:
            ps[v][("pend accepted; settle " + r[f"settle_{v}"]) if r["pending"][v] == "accepted" else "pend " + r["pending"][v]] += 1
    out["t4_pending_settlement"] = {"scenarios": len(pend), **{v: dict(c) for v, c in ps.items()}}
    out["t4_pending_settlement_P_settles"] = [{k: r[k] for k in ("boundary_owner", "member_owner", "settle_A", "settle_B", "settle_C")}
                                              for r in pend if r["settler"] == "P"]
    out["t4_withdraw_D1"] = im.withdraw(base)
    out["rows"] = rows
    return out


if __name__ == "__main__":
    t = tables()
    if "--json" in sys.argv:
        print(json.dumps(t, indent=1, sort_keys=True, default=str))
    else:
        for k, v in t.items():
            if k != "rows":
                print(f"\n## {k}")
                print(json.dumps(v, indent=1, sort_keys=True, default=str))
