"""Item 5b: the map from each v0.1c refusal code to a Legal() clause, statically and as observed.

Standard library only. Run from the repo root: python3 -I experiments/legal-sample-axes/refusal_map.py [--json] [--csv]

Static: every Refusal(code, "...") in kernel/v0.1c/kernel/kernel01c.py and every code row of the refusal table in spec/versions/v0.1c.md, with the
Legal() clause legal_core.clause_of_refusal assigns (None = outside the modelled clauses 1 to 6).
Observed: for every entry v0.1c REFUSED in the vectors, the phase probes and the probe corpora, the clause Legal() decided on (or that it allowed
the entry, or did not model it). A code is MAPPED when every observed refusal of it lands on one clause, SPLIT when on several, UNCOVERED when
Legal() never judges it, UNOBSERVED when no replayed entry meets it. d-094 (refusal totality) asks that every illegal shape be refused with a
typed code; a map with UNCOVERED and UNOBSERVED rows is the list of where that cannot yet be checked by Legal().
"""
import collections
import csv
import io
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402
import classify_corpora as cc  # noqa: E402

CLAUSE = {1: "1 address", 2: "2 roles", 3: "3 phase", 4: "4 authority", 5: "5 stratum", 6: "6 conservation"}


def static_codes():
    src = (ROOT / "kernel/v0.1c/kernel/kernel01c.py").read_text(encoding="utf-8")
    codes = collections.defaultdict(set)
    for m in re.finditer(r'Refusal\(\s*(\d{3})\s*,\s*(?:f?"([^"]*)"|\w+)', src):
        codes[int(m.group(1))].add((m.group(2) or "")[:90])
    spec = (ROOT / "spec/versions/v0.1c.md").read_text(encoding="utf-8")
    table = {}
    for m in re.finditer(r"^\|\s*(\d{3})\s*\|\s*([^|]+?)\s*\|\s*$", spec, flags=re.M):
        table[int(m.group(1))] = m.group(2)
    return codes, table


def refusals():
    """(code, clause or marker, set name) for every entry v0.1c refused, where the harness observed it."""
    out = []
    _, vec = lc.run()
    for r in vec:
        if not r["accepted"] and r["code"] is not None:
            out.append((r["code"], _marker(r["legal"]), "vectors", r["reason"]))
    for r in cp.run():
        if r["v0.1c"].startswith("refused"):
            out.append((int(r["v0.1c"].split()[1]), _marker((r["legal"], r["clause"])), "phase probes", ""))
    rows, _ = cc.run()
    for r in rows:
        v = r["v0.1c"]
        if isinstance(v, str) and v.startswith("refused"):
            out.append((int(v.split()[1]), _marker((r["legal"], r["clause"])), "corpora", r.get("reason", "")))
    return out


def _marker(legal):
    verdict = legal[0]
    if verdict == "illegal":
        cl = legal[1]
        return CLAUSE.get(cl, f"clause {cl}")
    return "Legal() allows" if verdict == "legal" else "not modelled"


def build():
    codes, table = static_codes()
    obs = refusals()
    by = collections.defaultdict(collections.Counter)
    for code, marker, _s, _r in obs:
        by[code][marker] += 1
    rows = []
    for code in sorted(set(codes) | set(table) | set(by)):
        reasons = sorted(codes.get(code, []))
        cl = lc.clause_of_refusal(code, reasons[0] if reasons else "")
        static = ("" if cl is None else (CLAUSE.get(cl, str(cl)) if isinstance(cl, int) else "/".join(CLAUSE[c] for c in sorted(cl))))
        seen = by.get(code, collections.Counter())
        markers = {m for m in seen if m not in ("Legal() allows", "not modelled")}
        if not seen:
            status = "UNOBSERVED"
        elif not markers:
            status = "UNCOVERED"
        elif len(markers) == 1:
            status = "MAPPED"
        else:
            status = "SPLIT"
        rows.append({"code": code, "in kernel": bool(codes.get(code)), "in v0.1c table": table.get(code, ""), "static clause": static or "outside 1 to 6",
                     "observed refusals": sum(seen.values()), "Legal() clause (observed)": "; ".join(f"{m} {n}" for m, n in seen.most_common()),
                     "status": status, "kernel reason": " | ".join(reasons)[:120]})
    return rows


# design/init-sketch/stream.c legal(): one refusal code per clause, in Legal()'s own order (a proposal sketch, not adopted)
SKETCH = {500: "1 address", 704: "2 roles", 603: "3 phase", 705: "4 authority", 601: "5 stratum", 703: "6 conservation", 707: "4 authority"}


def sketch_alignment(rows):
    """For each code the init sketch uses: the share of v0.1c's observed refusals of that code that Legal() puts on the sketch's clause."""
    out = []
    for code, clause in SKETCH.items():
        r = next((x for x in rows if x["code"] == code), None)
        seen = {}
        if r:
            for part in r["Legal() clause (observed)"].split("; "):
                if part:
                    name, n = part.rsplit(" ", 1)
                    seen[name] = int(n)
        judged = sum(n for m, n in seen.items() if m not in ("Legal() allows", "not modelled"))
        on = seen.get(clause, 0)
        out.append({"code": code, "sketch clause": clause, "observed refusals": r["observed refusals"] if r else 0, "judged by a clause": judged,
                    "on the sketch's clause": on, "share": (round(on / judged, 2) if judged else None), "all clauses seen": seen})
    return out


def csv_text(rows):
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()


if __name__ == "__main__":
    rows = build()
    if "--sketch" in sys.argv:
        for r in sketch_alignment(rows):
            print(r)
    elif "--csv" in sys.argv:
        sys.stdout.write(csv_text(rows))
    elif "--json" in sys.argv:
        print(json.dumps(rows, indent=1))
    else:
        print(collections.Counter(r["status"] for r in rows))
        for r in rows:
            print(f"{r['code']:4} {r['status']:10} obs {r['observed refusals']:4}  static {r['static clause']:16} legal: {r['Legal() clause (observed)'][:70]}")
