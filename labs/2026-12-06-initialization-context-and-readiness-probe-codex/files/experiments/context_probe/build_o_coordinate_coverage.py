"""Enumerate step-9 coordinate/phase pairs present or absent in the archive.

The source O probe is evidence only for rows it actually constructed. This
script enumerates the target grid and never infers semantics for missing rows.
"""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "research-archive" / "stream-2026-12-05" / "muse-launch-extract"
O_PROBE = ARCHIVE / "labs" / "2026-12-03-stream-launch-paths-muse" / "traces" / "derive-function-o-64pair-results-001.csv"
OUT = Path(__file__).resolve().parent / "o_step9_coordinate_coverage.csv"
METRICS_OUT = Path(__file__).resolve().parent / "o_step9_coordinate_coverage_metrics.csv"

RELATIONS = (("in", 0), ("is", 1), ("may", 2), ("to", 3))
PHASES = ("sample", "begin", "end", "instant")
FIELDS = (
    "pair_id", "F", "S", "M", "R", "D", "phase", "coordinate_o0",
    "coordinate_o1", "prior_probe_status", "prior_fact_kind",
    "candidate_consequence", "consequence_strength", "missing_witness_need",
    "oracle_limit",
)
METRIC_FIELDS = ("metric", "value", "evidence_scope")


def read_prior() -> dict[tuple[int, int, int, str, int, str], dict[int, dict[str, str]]]:
    with O_PROBE.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 128:
        raise ValueError(f"expected 128 archived side entries, found {len(rows)}")
    grouped = {}
    for row in rows:
        r = (int(row["exp_F"]), int(row["exp_S"]), int(row["M"]), row["R"], int(row["D"]), row["phase"])
        side = int(row["exp_O"])
        sides = grouped.setdefault(r, {})
        if side in sides:
            raise ValueError(f"duplicate O side {side} in archived pair {r}")
        sides[side] = row
    if any(set(sides) != {0, 1} for sides in grouped.values()):
        raise ValueError("each archived coordinate/phase pair must have both O sides")
    return grouped


def consequence(relation: str, modality: int, phase: str) -> tuple[str, str]:
    if relation in ("in", "is"):
        return "authorization path", "strong in archived fixture"
    if relation == "may":
        return "effect holder", "strong in archived fixture"
    if modality == 0 and phase in ("instant", "end"):
        return "inside-boundary total delta", "strong in archived fixture"
    return "recorded legs' side", "record-level; weaker in archived fixture"


def write(path: Path, fields: tuple[str, ...], rows: list[dict[str, str]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def generate() -> tuple[int, int, int, int]:
    prior = read_prior()
    rows = []
    for f in range(2):
        for s in range(2):
            for m in range(2):
                for relation, r_code in RELATIONS:
                    for d in range(2):
                        pair_id = f"F{f}S{s}M{m}-{relation}-D{d}"
                        base = 64 * f + 32 * s + 16 * m + 2 * r_code + d
                        for phase in PHASES:
                            key = (f, s, m, relation, d, phase)
                            prior_sides = prior.get(key)
                            tested = prior_sides is not None
                            if tested and not all(r["fully_correct"] == "True" for r in prior_sides.values()):
                                raise ValueError(f"archived pair {key} did not fully pass")
                            consequence_name, strength = consequence(relation, m, phase)
                            rows.append({
                                "pair_id": pair_id,
                                "F": str(f), "S": str(s), "M": str(m), "R": relation, "D": str(d),
                                "phase": phase,
                                "coordinate_o0": str(base),
                                "coordinate_o1": str(base + 8),
                                "prior_probe_status": "tested_pass" if tested else "not_tested",
                                "prior_fact_kind": prior_sides[0]["fact_kind"] if tested else "",
                                "candidate_consequence": consequence_name if tested else "expected per source rule; not exercised",
                                "consequence_strength": strength if tested else "not established for missing witness",
                                "missing_witness_need": "" if tested else "Supply a domain-valid anchor-relation and kind/effect definition for this F/S/R combination; preserve same F/S/M/R/D across O sides.",
                                "oracle_limit": "Derived by separate state/authority machinery, but test rules are authored and fixture uses root actor; not an independent oracle." if tested else "No case constructed; do not infer pass, fail, or semantic accessibility from arithmetic enumeration.",
                            })

    prior_pair_count = len(prior)
    represented_coordinates = {
        (int(k[0]), int(k[1]), int(k[2]), k[3], int(k[4])) for k in prior
    }
    prior_strengths = [consequence(k[3], k[2], k[5])[1] for k in prior]
    all_coordinates = 2 * 2 * 2 * 4 * 2
    write(OUT, FIELDS, rows)
    metrics = [
        {"metric": "target_coordinate_pairs", "value": str(all_coordinates), "evidence_scope": "Arithmetic enumeration of F/S/M/R/D only."},
        {"metric": "prior_coordinate_pairs_represented", "value": str(len(represented_coordinates)), "evidence_scope": "Distinct coordinate tuples present in archived probe results."},
        {"metric": "coordinate_pairs_missing", "value": str(all_coordinates - len(represented_coordinates)), "evidence_scope": "No archived constructed witness; not a semantic failure."},
        {"metric": "phase_expanded_target_pairs", "value": str(len(rows)), "evidence_scope": "All target coordinates × four phases; phase is outside c."},
        {"metric": "prior_phase_pairs_passed", "value": str(prior_pair_count), "evidence_scope": "Both O sides fully correct in archived per-entry result."},
        {"metric": "phase_pairs_unrepresented", "value": str(len(rows) - prior_pair_count), "evidence_scope": "Unrepresented coordinate/phase pairs."},
        {"metric": "prior_strong_consequence_pairs", "value": str(sum(v.startswith("strong") for v in prior_strengths)), "evidence_scope": "Reclassified from the archived result note's per-relation consequence descriptions."},
        {"metric": "prior_record_level_consequence_pairs", "value": str(sum(v.startswith("record-level") for v in prior_strengths)), "evidence_scope": "TO nonposting consequences; weaker than a balance or authority change."},
        {"metric": "semantic_duplicate_or_unreachable", "value": "unassessed", "evidence_scope": "Requires term equality, domain-valid witnesses, and a semantic oracle."},
    ]
    write(METRICS_OUT, METRIC_FIELDS, metrics)
    return all_coordinates, len(represented_coordinates), len(rows), prior_pair_count


if __name__ == "__main__":
    coordinates, represented, phase_pairs, prior_pairs = generate()
    print(
        f"enumerated {coordinates} coordinate pairs ({represented} represented), "
        f"{phase_pairs} phase pairs ({prior_pairs} previously tested)"
    )
