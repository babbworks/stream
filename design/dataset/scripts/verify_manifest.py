#!/usr/bin/env python3
"""Check internal consistency of ../manifest.json and tier/label
CSVs. Stdlib only; reads only this dataset folder. This verifies
arithmetic and labelling discipline, not kernel replay verdicts,
which are recorded verdicts with named sources."""
import csv
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []


def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        errors.append(msg)


manifest = json.loads((ROOT / "manifest.json").read_text())
layers = {entry["layer"]: entry for entry in manifest["layers"]}
check(sorted(layers) == [1, 2, 3], "three layers present")
check(layers[1]["label"] == "curated", "layer 1 labelled curated")
check(layers[2]["label"] == "synthetic", "layer 2 labelled synthetic")
check(layers[3]["label"] == "synthetic", "layer 3 labelled synthetic")
check(manifest["real_data"].startswith("none"),
      "real data labelled none, separate from synthetic/curated")

reader, vectors = layers[1]["sources"]
check(reader["accepted"] + reader["refused"] == reader["entries"] == 33,
      "reader study 32 accepted + 1 refused = 33")
check(vectors["vectors"] == 52 and vectors["entries"] == 213
      and vectors["refused_verdicts"] == 48,
      "native vectors 52 / 213 entries / 48 refused verdicts")

workshop, handoffs = layers[2]["sources"]
check(sum(workshop["event_counts"].values())
      == workshop["event_counts_sum_excluding_genesis"] == 9107,
      "workshop explicit-field counts sum 9107 + genesis = 9108")
check(workshop["records_including_genesis"] == 9108
      and workshop["seed"] == 20261201
      and workshop["version"] == "v0.1b"
      and workshop["replay_refusals"] == 0,
      "workshop 9108 records, seed 20261201, v0.1b, 0 refusals")
tiers = workshop["tiers"]
check([(t["jobs"], t["entries"], t["cites"]) for t in tiers]
      == [(100, 760, 192), (300, 2277, 576), (1200, 9108, 2307)],
      "workshop tiers 100/300/1200 jobs, entries and cites")
check(sum(handoffs["event_counts"].values())
      == handoffs["event_counts_sum_excluding_genesis"] == 2326
      and handoffs["entries"] == 2327 and handoffs["episodes"] == 150,
      "handoffs counts sum 2326 + genesis = 2327, 150 episodes")
check(all("unmeasured" in str(t["entries"])
          for t in handoffs["tiers"][:2]),
      "handoffs reduced tiers labelled unmeasured, not invented")

gap_rows = [json.loads(line) for line in
            (ROOT / "layer3-gap-scenarios.jsonl").read_text().splitlines()
            if line.strip()]
check(len(gap_rows) == 9, "nine gap scenario families")
check(all(r["status"] == "expected_not_measured" for r in gap_rows),
      "gap scenarios all expected_not_measured")
check(not any("outside:credit" in r["scenario"]
              and "replacing" not in r["scenario"] for r in gap_rows),
      "no generic outside:credit catch-all affirmed")

for name in ("tiers.csv", "correctness-labels.csv"):
    rows = list(csv.DictReader((ROOT / name).open()))
    check(len(rows) > 0, f"{name} parses, {len(rows)} rows")

print(f"\n{len(errors)} failure(s)")
sys.exit(1 if errors else 0)
