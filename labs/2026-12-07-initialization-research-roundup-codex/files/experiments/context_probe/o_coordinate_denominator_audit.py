"""Aggregate archived O-probe evidence by base coordinate pair."""

import csv
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "experiments/context_probe/o_step9_coordinate_coverage.csv"
OUTPUT = ROOT / "experiments/context_probe/o_coordinate_pair_denominators.csv"
PHASE_ORDER = ("sample", "begin", "end", "instant")


def main() -> None:
    groups = defaultdict(list)
    with SOURCE.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        key = tuple(row[field] for field in ("F", "S", "M", "R", "D"))
        groups[key].append(row)

    fields = (
        "pair_id", "F", "S", "M", "R", "D", "coordinate_o0",
        "coordinate_o1", "phase_slots", "phases_with_candidate_witness",
        "archived_coverage", "interpretation_limit",
    )
    output = []
    for key in sorted(groups, key=lambda parts: tuple(map(int, parts[:3])) +
                      ({"in": 0, "is": 1, "may": 2, "to": 3}[parts[3]], int(parts[4]))):
        pair = groups[key]
        phases = {row["phase"]: row for row in pair}
        if set(phases) != set(PHASE_ORDER):
            raise ValueError(f"incomplete phase cross-product for {key}")
        witnessed = [phase for phase in PHASE_ORDER
                     if phases[phase]["prior_probe_status"] == "tested_pass"]
        first = pair[0]
        has_all = len(witnessed) == len(PHASE_ORDER)
        output.append({
            "pair_id": f"F{key[0]}S{key[1]}M{key[2]}-{key[3]}-D{key[4]}",
            "F": key[0], "S": key[1], "M": key[2], "R": key[3], "D": key[4],
            "coordinate_o0": first["coordinate_o0"],
            "coordinate_o1": first["coordinate_o1"],
            "phase_slots": len(PHASE_ORDER),
            "phases_with_candidate_witness": ";".join(witnessed),
            "archived_coverage": (
                "candidate_profile_witness_all_phases" if has_all
                else "no_archived_candidate_witness"
            ),
            "interpretation_limit": (
                "A-067 caveats apply; constructed profile cases, not independent or normative conformance."
                if has_all else
                "No case constructed; do not infer invalidity, inaccessibility, or impossibility from the gap."
            ),
        })

    if len(rows) != 256 or len(output) != 64:
        raise ValueError(f"expected 256 phase rows and 64 coordinate pairs; got {len(rows)} and {len(output)}")
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(output)

    witnessed_pairs = sum(row["archived_coverage"] == "candidate_profile_witness_all_phases"
                          for row in output)
    print(f"{len(rows)} phase-expanded rows -> {len(output)} base coordinate pairs; "
          f"{witnessed_pairs} have candidate witnesses across all four phases; "
          f"{len(output) - witnessed_pairs} have no archived witness")


if __name__ == "__main__":
    main()
