#!/usr/bin/env python3
"""Build the draft 128-row Verb Table working table.

Sources (all already on main, nothing invented here):
- design/mathematical-atlas/data/verb-occupancy.csv
  attempt 1 = DIGEST grid (51 named / 35 proposed / 42 open),
  attempt 2 = seed labels (127 labelled, position 117 unlabeled).
- design/focus-verb-map/positions.csv: axis bits, relation, stem.
- design/mathematical-atlas/data/continuation-edges.csv: lawful
  continuation neighbours (768 edges).
- design/mathematical-atlas/data/refusal-sweep.csv: first refusal
  code per c x phase under the naive template sweep. This charts
  pipeline masking, NOT reachability; see README caveat.

Per-verb argument signatures and replayed examples do not exist yet
for any position; those columns say "undefined" honestly.
"""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "verb-table-draft.csv"

PHASE_BEHAVIOUR = (
    "instant establishes; begin opens interval; end cites begin "
    "same c; sample is gauge reading (cites begin inside open "
    "interval, lone sample stands alone, posts no quantity); "
    "per-verb phase restrictions undefined"
)


def read_csv(rel):
    with open(ROOT / rel, newline="") as f:
        return list(csv.DictReader(f))


def main():
    occupancy = {int(r["position"]): r for r in read_csv(
        "design/mathematical-atlas/data/verb-occupancy.csv")}
    positions = {int(r["position"]): r for r in read_csv(
        "design/focus-verb-map/positions.csv")}
    neighbours = defaultdict(list)
    for r in read_csv("design/mathematical-atlas/data/continuation-edges.csv"):
        neighbours[int(r["from"])].append(int(r["to"]))
    refusal = defaultdict(set)
    for r in read_csv("design/mathematical-atlas/data/refusal-sweep.csv"):
        code = int(r["first_code"])
        if code:
            refusal[int(r["c"])].add(code)

    rows = []
    for c in range(128):
        occ, pos = occupancy[c], positions[c]
        attempt1 = occ["digest_name"]
        attempt2 = occ["seed_label"]
        if attempt1 and attempt2 and attempt1 == attempt2:
            agreement = "agree"
        elif attempt1 and attempt2:
            agreement = "disagree"
        elif attempt2:
            agreement = "attempt1_open_attempt2_labelled"
        else:
            agreement = "both_unlabelled"
        if agreement == "disagree":
            status = "contested"
        elif agreement == "both_unlabelled":
            status = "open"
        elif occ["digest_class"] == "named":
            status = "named"
        else:
            status = "proposed"
        bits = "F{F}S{S}M{M}O{O}R{R}({rel})D{D}".format(
            rel=pos["relation"], **pos)
        rows.append({
            "c": c,
            "bits": bits,
            "stem": pos["stem_label"],
            "attempt1_name": attempt1,
            "attempt2_name": attempt2,
            "agreement": agreement,
            # Attempt 2 is the stronger proposal and the draft base;
            # neither attempt is definitive (owner, 2026-12-12).
            "proposed_v1_name": attempt2,
            "signature_s": "undefined",
            "signature_o": "undefined",
            "signature_k": "undefined",
            "signature_m": "undefined",
            "phase_behaviour": PHASE_BEHAVIOUR,
            "continuation_neighbours": " ".join(
                str(n) for n in sorted(neighbours[c])),
            "refusal_codes": " ".join(
                str(n) for n in sorted(refusal[c])),
            "example": "undefined",
            "status": status,
        })

    fields = ["c", "bits", "stem", "attempt1_name", "attempt2_name",
              "agreement", "proposed_v1_name", "signature_s",
              "signature_o", "signature_k", "signature_m",
              "phase_behaviour", "continuation_neighbours",
              "refusal_codes", "example", "status"]
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    from collections import Counter
    print("rows", len(rows))
    print("agreement", dict(Counter(r["agreement"] for r in rows)))
    print("status", dict(Counter(r["status"] for r in rows)))
    print("stems", len({r["stem"] for r in rows}))


if __name__ == "__main__":
    main()
