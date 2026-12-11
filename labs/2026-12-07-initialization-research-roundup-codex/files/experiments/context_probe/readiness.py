"""Check completeness of the candidate first-entry readiness assessment.

This validates the assessment table and its conjunction rule. It does not
verify the cited evidence or establish readiness of a canonical STREAM reader.
"""

import csv
from pathlib import Path


ASSESSMENT = Path(__file__).with_name("first_entry_readiness.csv")
EXPECTED_GATES = {f"R{number:02}" for number in range(1, 12)}
STATUSES = {"open", "partial", "verified"}


def load_assessment(path: Path = ASSESSMENT) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def assess(rows: list[dict[str, str]]) -> str:
    ids = [row.get("gate_id", "") for row in rows]
    if len(ids) != len(set(ids)):
        raise ValueError("gate identifiers must be unique")
    if set(ids) != EXPECTED_GATES:
        raise ValueError("assessment must contain exactly gates R01 through R11")
    if any(row.get("required") != "yes" for row in rows):
        raise ValueError("all candidate readiness gates are required")
    for row in rows:
        if row.get("required") not in {"yes", "no"}:
            raise ValueError(f"{row['gate_id']}: required must be yes or no")
        if row.get("current_status") not in STATUSES:
            raise ValueError(f"{row['gate_id']}: unknown evidence status")
        for field in ("gate", "source_basis", "current_evidence", "current_gap"):
            if not row.get(field, "").strip():
                raise ValueError(f"{row['gate_id']}: {field} must be recorded")
    required = [row for row in rows if row["required"] == "yes"]
    return "candidate-ready-demonstrated" if all(
        row["current_status"] == "verified" for row in required
    ) else "not-demonstrated"


def main() -> int:
    rows = load_assessment()
    result = assess(rows)
    counts = {status: sum(row["current_status"] == status for row in rows) for status in STATUSES}
    print(f"candidate_first_entry_readiness={result}")
    print("gates=" + ",".join(f"{status}:{counts[status]}" for status in sorted(counts)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
