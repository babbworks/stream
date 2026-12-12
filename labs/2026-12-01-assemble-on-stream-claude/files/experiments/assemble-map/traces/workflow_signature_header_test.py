#!/usr/bin/env python3
"""Check every positioned workflow signature against the 128-row bit table."""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NOTE = ROOT.parent / "notes" / "workflow-signatures-001.md"
POSITIONS = {
    int(row["coordinate"]): row
    for row in csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))
}
pattern = re.compile(r"\bc(\d+)\s+(?:candidate\s+)?[A-Z]+\s*=\s*([^;|]+)")
text = NOTE.read_text(encoding="utf-8")
matches = pattern.findall(text)
if not matches:
    raise AssertionError("no positioned signatures found")

checked = []
for coordinate_text, nature_text in matches:
    coordinate = int(coordinate_text)
    row = POSITIONS[coordinate]
    expected = "/".join(row[key] for key in (
        "frame_world", "sign_substance", "fact_possible", "self_other",
        "relation", "direction",
    ))
    nature_text = nature_text.split(" with `acknowledges`", 1)[0]
    actual = re.sub(r"\s+", "", nature_text).lower().replace("out-of", "outof")
    expected_normalized = re.sub(r"\s+", "", expected).lower().replace("out-of", "outof")
    if actual != expected_normalized:
        raise AssertionError(
            f"c{coordinate}: signature says {nature_text.strip()!r}; "
            f"table requires {expected!r}"
        )
    checked.append(coordinate)

print(f"checked {len(checked)} positioned signature mentions; "
      f"all natures match the 128-row table")
