#!/usr/bin/env python3
"""Derive exact bit relationships among source-grounded composition positions.

This tests coordinate relationships, not whether a proposed verb label is
adopted or whether one record mechanically transforms into another.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSITIONS = {
    int(row["coordinate"]): row
    for row in csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))
}
COMPOSITIONS = list(csv.DictReader(
    (ROOT / "assemble-128-compositions.csv").open(encoding="utf-8", newline="")
))
OUT = ROOT / "composition-axis-calculus-001.json"

AXES = {
    "F": (64, "frame/world"),
    "S": (32, "sign/substance"),
    "M": (16, "fact/possible"),
    "O": (8, "self/other"),
    "R": (6, "relation"),
    "D": (1, "into/out-of"),
}
RELATION_INDEX = {"in": 0, "is": 1, "may": 2, "to": 3}


def vector(coordinate):
    row = POSITIONS[coordinate]
    return {
        "F": row["frame_world"], "S": row["sign_substance"],
        "M": row["fact_possible"], "O": row["self_other"],
        "R": row["relation"], "D": row["direction"],
    }


def diff(left, right):
    a, b = vector(left), vector(right)
    return [axis for axis in AXES if a[axis] != b[axis]]


def require(condition, message):
    if not condition:
        raise AssertionError(message)


require(len(POSITIONS) == 128 and set(POSITIONS) == set(range(128)),
        "the current position table must contain all 128 coordinates")

# Each comparison comes from a source-grounded workflow relationship. The
# labels are explanatory context; the check is the exact coordinate delta.
contrasts = [
    ("Q2/J1", 10, 12, "review claim paired with a scoped permission"),
    ("B1", 2, 3, "new bundle identity paired with old-standing withdrawal"),
    ("B1 ↔ S1", 8, 12, "bundle membership compared with execution/promotion permission"),
    ("D1/P1 ↔ S1", 64, 72, "self-side arrival compared with other-side Store membership"),
    ("Digest candidate", 64, 66, "captured arrival compared with MAKE-authored journal fact"),
]

rows = []
for context, left, right, interpretation in contrasts:
    changed = diff(left, right)
    left_row, right_row = POSITIONS[left], POSITIONS[right]
    rows.append({
        "context": context,
        "left": {"coordinate": left, "candidate": left_row["proposed_name"],
                 "nature": vector(left)},
        "right": {"coordinate": right, "candidate": right_row["proposed_name"],
                  "nature": vector(right)},
        "changed_axes": changed,
        "changed_axis_names": [AXES[axis][1] for axis in changed],
        "interpretation": interpretation,
    })

expected = {
    (10, 12): ["R"],
    (2, 3): ["D"],
    (8, 12): ["R"],
    (64, 72): ["O"],
    (64, 66): ["R"],
}
for row in rows:
    pair = (row["left"]["coordinate"], row["right"]["coordinate"])
    require(row["changed_axes"] == expected[pair],
            f"c{pair[0]} / c{pair[1]}: expected {expected[pair]}, got {row['changed_axes']}")

# Verify that identical contrasts recur in the source-confirmed cases where
# appropriate, rather than being invented solely for this report.
confirmed = {row["case"] for row in COMPOSITIONS
             if row["status"] == "Confirmed composition"}
require(confirmed == {"Q2", "B1", "D1", "J1", "S1", "P1"},
        f"unexpected confirmed composition cases: {sorted(confirmed)}")
for coordinate in {2, 3, 8, 10, 12, 64, 66, 72}:
    require(coordinate in POSITIONS, f"missing coordinate c{coordinate}")

result = {
    "experiment": "composition-axis-calculus-001",
    "source": "positions-128.csv and assemble-128-compositions.csv",
    "contrasts": rows,
    "findings": [
        "c10/c12 differs only on R: assertion and permission are distinct relation slots.",
        "c2/c3 differs only on D: establishment and withdrawal point in opposite directions.",
        "c8/c12 differs only on R: membership does not encode permission.",
        "c64/c72 differs only on O: arrival and Store membership reverse self/other orientation.",
        "c64/c66 differs only on R: arrival and a service-authored property claim are distinct relations.",
    ],
    "limits": [
        "A coordinate contrast does not make either entry the input or output of the other.",
        "Composition validity still requires typed subjects, evidence, authority, hashes, and service guards.",
        "Candidate verb names and earning rules remain proposals; phase remains separate from F/S/M/O/R/D.",
    ],
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": result["experiment"],
                  "contrasts": [{"pair": f"c{r['left']['coordinate']}/c{r['right']['coordinate']}",
                                 "changed_axes": r["changed_axes"]} for r in rows]}, indent=2))
