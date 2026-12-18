"""Generate census + crosswalk CSVs. Proposal/lab only, 2026-12-17.

Signature source is relation-level (kernel v2 _validate_m_for_relation,
Q53/Q57; deep-analysis relation census). Per-verb exceptions: none
evidenced, none claimed -- that is the honest denominator Q54 gates.
Endpoint kind-class applies to `to` positions only (pairs layer).
"""
import csv
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stream_kernel.kernel import RELATIONS, VERBS, coord_of
from stream_kernel.pairs import ARCHETYPES, CONTROLS, PAIRS14, WORKBOOK

SIG = {
    # relation: (s, o, k, m, typed_value, endpoint_kind_class)
    "in": ("required", "required", "optional", "optional-or-explicit-open",
           "text|digest|enum|ordinal|void|quantity if present", ""),
    "is": ("required", "required", "optional", "required-typed",
           "text|digest|enum|ordinal|void (explicit-open refuses; void is the shape)", ""),
    "may": ("required", "required", "required", "optional-limit-or-explicit-open",
            "ordinal|quantity|void limit if present", ""),
    "to": ("required", "required", "required", "required-quantity",
           "quantity int>=1, or typed quantity incl. typed zero (explicit-open refuses)",
           "s/o book endpoint categories declared (7 workbook categories); "
           "pair code computed, claimed code must match"),
}

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    rows = []
    for c in range(128):
        co = coord_of(c)
        rel = RELATIONS[co.r]
        s, o, k, m, typed, endpoint = SIG[rel]
        rows.append({
            "c": c, "verb": VERBS[c], "F": co.f, "S": co.s, "M": co.m,
            "O": co.o, "R": rel, "D": co.d,
            "reachable": "yes" if co.reachable else "no (M=1,D=1)",
            "s": s, "o": o, "k": k, "m": m, "typed_value": typed,
            "endpoint_kind_class": endpoint,
            "signature_evidence": "relation-level (kernel v2 Q53/Q57); "
                                  "per-verb exception none evidenced",
        })
    with open(os.path.join(HERE, "data/signature-census-128.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

    xw = []
    for rid, (a, b, group, code, u) in WORKBOOK.items():
        xw.append({"from_layer": "workbook28", "from_id": rid,
                   "to_layer": "pairs14+controls", "to_id": code or "UNMAPPED",
                   "relation": f"{a} / {b} ({group}); U {u[0]}->{u[1]}, D reversed",
                   "status": "candidate" if code else "unmapped: closing has no BitLedger code",
                   "evidence": "crosswalk 2026-12-09 §3"})
        xw.append({"from_layer": "workbook28", "from_id": rid + "-U/D",
                   "to_layer": "stream-to", "to_id": "to s=credit-book o=debit-book k=currency m=quantity",
                   "relation": "signed-posting candidate; D reverses endpoints",
                   "status": "candidate, adapter not kernel",
                   "evidence": "crosswalk §3; balance convention undecided"})
    for code, (normal, reversal, edge, normal_dir) in PAIRS14.items():
        xw.append({"from_layer": "pairs14", "from_id": code + " normal",
                   "to_layer": "workbook56", "to_id": "directional phrase",
                   "relation": normal,
                   "status": "candidate" if normal_dir else
                             "UNMAPPED/conflict: app normal vs workbook phrase",
                   "evidence": "pairs.py PAIRS; crosswalk §4"})
        xw.append({"from_layer": "pairs14", "from_id": code + " reversal",
                   "to_layer": "workbook56", "to_id": "opposite directional phrase",
                   "relation": reversal,
                   "status": "candidate" if normal_dir else "UNMAPPED/conflict (with normal)",
                   "evidence": "pairs.py PAIRS; crosswalk §4"})
        xw.append({"from_layer": "pairs14", "from_id": code + " edge",
                   "to_layer": "stream", "to_id": "named profile event, never derived",
                   "relation": edge, "status": "unmapped as derivation; named only",
                   "evidence": "crosswalk §4: must not infer edge from account types"})
    for code, meaning in CONTROLS.items():
        xw.append({"from_layer": "controls", "from_id": code,
                   "to_layer": "stream", "to_id": "1110 correction/netting rows B01-B04,R01-R06"
                   if code == "1110" else "compound entry / linked cites",
                   "relation": meaning, "status": "candidate; two 1110 meanings "
                   "(netting vs correction) need separate named operations",
                   "evidence": "crosswalk §§3,5"})
    for code, (name, status) in ARCHETYPES.items():
        xw.append({"from_layer": "archetypes16", "from_id": code + " " + name,
                   "to_layer": "stream", "to_id": "see crosswalk §5 construction",
                   "relation": "separate layer; no pair-code equivalence",
                   "status": status, "evidence": "crosswalk §5"})
    with open(os.path.join(HERE, "data/pairs-crosswalk.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(xw[0]))
        w.writeheader(); w.writerows(xw)

    print("census rows", len(rows),
          "reachable", sum(r["reachable"] == "yes" for r in rows),
          "by relation", dict(Counter(r["R"] for r in rows)),
          "to reachable", sum(r["R"] == "to" and r["reachable"] == "yes" for r in rows))
    print("crosswalk rows", len(xw),
          "unmapped/conflict", sum("UNMAPPED" in r["status"] or "unmapped" in r["status"]
                                   for r in xw))


if __name__ == "__main__":
    main()
