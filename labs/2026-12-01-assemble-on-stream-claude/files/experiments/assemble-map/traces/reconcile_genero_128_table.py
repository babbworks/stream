#!/usr/bin/env python3
"""Join Assemble's confirmed coordinate rows to the freshest published 128 table.

The source verb proposals remain open. This checks traceability and reporting,
not Stream semantics or owner adoption.
"""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TABLE = (ROOT.parents[2] / "labs/2026-11-30-primitives-verbs-lineage-muse"
         / "artifacts/verb-table-0-127.html")
COMPOSITIONS = ROOT / "assemble-128-compositions.csv"
OUT = ROOT / "genero-work-cycle-001"

html = TABLE.read_text(encoding="utf-8")
match = re.search(r"var ROWS = (\[)", html)
if not match:
    raise SystemExit(f"cannot locate position rows in {TABLE}")
rows, _ = json.JSONDecoder().raw_decode(html, match.start(1))
if len(rows) != 128 or {row["c"] for row in rows} != set(range(128)):
    raise AssertionError("published candidate table must have one row per coordinate")
fresh = {row["c"]: row for row in rows}
frames = ("frame", "world")
signs = ("sign", "substance")
modalities = ("fact", "possible")
parties = ("self", "other")
relations = ("in", "is", "may", "to")
directions = ("into", "out of")
for c, candidate in fresh.items():
    expected_position = " · ".join((
        frames[(c >> 6) & 1], signs[(c >> 5) & 1],
        modalities[(c >> 4) & 1], parties[(c >> 3) & 1],
        relations[(c >> 1) & 3], directions[c & 1],
    ))
    if candidate["pos"] != expected_position:
        raise AssertionError(
            f"c{c} candidate header {candidate['pos']!r} != {expected_position!r}")

source_rows = list(csv.DictReader(COMPOSITIONS.open(encoding="utf-8", newline="")))
mapped = []
for row in source_rows:
    if not row["coordinate"].isdigit():
        continue
    candidate = fresh[int(row["coordinate"])]
    mapped.append({
        "composition_id": row["composition_id"],
        "case": row["case"],
        "confirmed_status": row["status"],
        "step": row["step"],
        "component": row["component"],
        "coordinate": row["coordinate"],
        "header_position": candidate["pos"],
        "fresh_candidate": candidate["proposal"],
        "fresh_verdict": candidate["verdict"],
        "prior_table_reference": candidate["existing"],
        "earning_behavior": candidate["earn"],
        "candidate_orchestration_rule": candidate["rule"],
    })

counts = Counter(row["fresh_verdict"] for row in mapped)
expected = {
    2: ("CREATE", "Agree"),
    3: ("SUPERSEDE", "Split"),
    8: ("ADMIT", "Fills open"),
    10: ("ATTEST", "Agree"),
    12: ("GRANT", "Agree"),
    64: ("CAPTURE", "Agree"),
    72: ("JOIN", "Agree"),
}
for coord, pair in expected.items():
    got = (fresh[coord]["proposal"], fresh[coord]["verdict"])
    if got != pair:
        raise AssertionError(f"c{coord}: expected {pair}, got {got}")

# P1's acknowledges relation remains an evidence kind with no coordinate in
# the owner-confirmed composition. c10 is only used as an experimental carrier
# in the separate Reader fixture and must not silently become its position.
p1_ack = [r for r in source_rows if r["composition_id"] == "C-P1"
          and r["step"] == "evidence" and r["component"] == "acknowledges kind"]
if len(p1_ack) != 1 or p1_ack[0]["coordinate"]:
    raise AssertionError("P1 acknowledges kind must remain unpositioned")

OUT.mkdir(exist_ok=True)
with (OUT / "candidate-mapping.csv").open("w", encoding="utf-8", newline="") as f:
    fields = list(mapped[0])
    writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(mapped)

result = {
    "experiment": "genero-128-reconciliation-001",
    "source": "published lab 2026-11-30-primitives-verbs-lineage-muse, verb-table-0-127.html",
    "table_rows": len(rows),
    "header_nature_matches_coordinate": "128/128",
    "composition_coordinate_rows": len(mapped),
    "fresh_verdicts_for_composition_rows": dict(sorted(counts.items())),
    "confirmed_compositions": {
        "candidate_names_match_expected_at_c2_c8_c10_c12_c64_c72_c3": True,
        "all_six_header_dimensions_match_numeric_coordinates": True,
        "c8_admit_is_a_fresh_fill_of_an_open_cell": True,
        "c3_supersede_is_marked_split_against_amend": True,
        "ten_rows_agree_one_fills_open_two_are_split": counts == Counter(
            {"Agree": 10, "Fills open": 1, "Split": 2}),
        "P1_acknowledges_kind_remains_unpositioned": True,
    },
    "limits": [
        "candidate verbs and rules remain open and are not owner-adopted",
        "coordinate crosswalk does not prove operation signatures or composition guards",
        "the fresh table reports thin corpus support and unresolved twin/homonym decisions",
    ],
}
(OUT / "candidate-mapping-results.json").write_text(json.dumps(result, indent=2) + "\n",
                                                          encoding="utf-8")
print(json.dumps(result, indent=2))
