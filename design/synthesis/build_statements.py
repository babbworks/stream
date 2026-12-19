#!/usr/bin/env python3
"""Validate the pure-statement tracker and generate its classical-story view.

Canonical: design/synthesis/statements.csv — English expressions of the
mathematical operations, laws and rules STREAM is composed of, as points
and subpoints, each with a standing marker. Concepts stay canonical in
concept-register.csv, findings in design/registers/findings.csv, fuse
decisions in fuse-tracking.csv. This script never rewrites statements.csv;
it validates joins/markers/parentage and regenerates statements.md.
"""

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TRACKER = ROOT / "design/synthesis/statements.csv"
VIEW = ROOT / "design/synthesis/statements.md"

FIELDS = [
    "statement_id", "parent_id", "group", "level", "statement",
    "formal_expression", "marker", "source_refs", "concept_ids",
    "finding_ids", "spec_sections", "earlier_principle",
    "existing_adjustment", "cost", "test_or_falsifier", "status_history",
    "notes", "hierarchy", "statement_type", "source_standing",
]
MARKERS = {"adopted", "adopted-in-part", "candidate", "not-adopted", "parked", "rejected"}
HIERARCHIES = {"primary", "secondary", "tertiary"}
STATEMENT_TYPES = {"mechanics", "admittance", "derived", "commentary"}
GROUP_TITLES = OrderedDict([
    ("genesis-address", "Genesis and address"),
    ("laws-legality", "Laws and legality"),
    ("initiation-boards", "Initiation and boards"),
    ("strata-absence", "Strata and absence"),
    ("phase-lifecycle", "Phase and lifecycle"),
    ("authority", "Authority"),
    ("quantities", "Quantities"),
    ("causality-contact", "Causality and contact"),
    ("transmission-replay", "Transmission, seals and replay"),
    ("reader-views", "Reader and views"),
    ("naming-profiles", "Naming and profiles"),
    ("guardrails", "Guardrails"),
    ("method-adoption", "Method and adoption"),
    ("secondary-reachable", "Secondary-reachable positions"),
    ("kernel-holes-fix", "Kernel holes fix"),
    ("authority-order", "Authority order"),
    ("canonical-history", "Canonical history"),
    ("typed-values", "Typed values"),
    ("vocabulary", "Vocabulary"),
    ("bridge-data", "Bridge data"),
    ("facets", "Facets"),
    ("outcomes", "Outcomes"),
])


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def split_ids(value: str) -> list[str]:
    return [item.strip() for item in value.split(";") if item.strip()]


def validate(rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    concepts = {row["concept_id"] for row in read_csv(ROOT / "design/synthesis/concept-register.csv")}
    findings = {row["id"] for row in read_csv(ROOT / "design/registers/findings.csv")}
    ids = [row["statement_id"] for row in rows]
    if len(ids) != len(set(ids)):
        errors.append("duplicate statement_id values")
    by_id = {row["statement_id"]: row for row in rows}
    for row in rows:
        sid = row["statement_id"]
        for field in FIELDS:
            if field in ("parent_id", "concept_ids", "finding_ids"):
                continue
            if not row.get(field, "").strip():
                errors.append(f"{sid}: empty {field}")
        if row["marker"] not in MARKERS:
            errors.append(f"{sid}: marker {row['marker']!r} not in {sorted(MARKERS)}")
        if row["hierarchy"] not in HIERARCHIES:
            errors.append(f"{sid}: hierarchy {row['hierarchy']!r} unknown")
        if row["statement_type"] not in STATEMENT_TYPES:
            errors.append(f"{sid}: statement_type {row['statement_type']!r} unknown")
        if row["group"] not in GROUP_TITLES:
            errors.append(f"{sid}: unknown group {row['group']!r}")
        parent = row["parent_id"].strip()
        if parent:
            if parent not in by_id:
                errors.append(f"{sid}: parent {parent} missing")
            # Cross-group subpoints are legitimate: a statement's children
            # may live in another group and render under the parent.
            if row["level"] != "subpoint":
                errors.append(f"{sid}: has parent but level is {row['level']!r}")
            # acyclicity
            seen, cursor = {sid}, parent
            while cursor:
                if cursor in seen:
                    errors.append(f"{sid}: parent cycle at {cursor}")
                    break
                seen.add(cursor)
                cursor = by_id.get(cursor, {}).get("parent_id", "").strip()
        elif row["level"] != "point":
            errors.append(f"{sid}: no parent but level is {row['level']!r}")
        for ident in split_ids(row["concept_ids"]):
            if ident not in concepts:
                errors.append(f"{sid}: unknown concept {ident}")
        for ident in split_ids(row["finding_ids"]):
            if ident not in findings:
                errors.append(f"{sid}: unknown finding {ident}")
    return errors


def render(rows: list[dict[str, str]]) -> str:
    markers = Counter(row["marker"] for row in rows)
    lines = [
        "# STREAM statements — the story in classical terms",
        "",
        "Generated view: `python3 design/synthesis/build_statements.py --write`.",
        "Canonical tracker: `design/synthesis/statements.csv`. Pure statements:",
        "English expressions of the mathematical operations, laws and rules the",
        "system is composed of, as points and subpoints. Several statements may",
        "come from one source. Markers record standing for later reference —",
        "`adopted`, `adopted-in-part`, `candidate`, `not-adopted`, `parked`,",
        "`rejected` — and a marker is not adoption unless it says `adopted`.",
        "Concepts remain canonical in `concept-register.csv`, findings in",
        "`design/registers/findings.csv`, fuse decisions in `fuse-tracking.csv`.",
        "",
        f"{len(rows)} statements: " + ", ".join(
            f"{markers[m]} {m}" for m in
            ["adopted", "adopted-in-part", "candidate", "not-adopted", "parked", "rejected"]
            if markers[m]) + ".",
        "",
        "Hierarchy: `primary` quintessential law, `secondary` supporting rule,",
        "`tertiary` detail/variant. Type: `mechanics` how it operates,",
        "`admittance` logic of what is let in/refused, `derived` resulting",
        "nature/view, `commentary` framing/guardrail. Outside-source statements",
        "carry source standing; an outside source alone never adopts.",
        "",
        "How to add: append a row to `statements.csv` (next `STMT-` id, parent",
        "for a subpoint, marker, source/concept/finding joins, earlier principle",
        "and existing-element adjustment, cost, test or falsifier, dated status",
        "history), then regenerate this view. Prefer adjusting an existing law",
        "over adding an element; say in `existing_adjustment` what earlier logic",
        "could remove the need for a new element.",
        "",
    ]
    children: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        children.setdefault(row["parent_id"].strip(), []).append(row)

    def emit(row: dict[str, str], depth: int) -> None:
        indent = "  " * depth
        joins = "; ".join(x for x in [row["concept_ids"], row["finding_ids"]] if x.strip())
        lines.append(f"{indent}- **{row['statement']}** `[{row['marker']}; {row['hierarchy']}; {row['statement_type']}]` ({row['statement_id']})")
        lines.append(f"{indent}  - Formal: `{row['formal_expression']}`")
        lines.append(f"{indent}  - Source: {row['source_refs']} ({row['source_standing']}); spec: {row['spec_sections']}"
                     + (f"; joins: {joins}" if joins else ""))
        lines.append(f"{indent}  - Earlier principle: {row['earlier_principle']}. "
                     f"Adjustment: {row['existing_adjustment']}. Cost: {row['cost']}.")
        lines.append(f"{indent}  - Test/falsifier: {row['test_or_falsifier']}")
        lines.append(f"{indent}  - History: {row['status_history']}")
        for child in children.get(row["statement_id"], []):
            emit(child, depth + 1)

    for group, title in GROUP_TITLES.items():
        group_rows = [r for r in rows if r["group"] == group and not r["parent_id"].strip()]
        if not group_rows:
            continue
        lines.extend([f"## {title}", ""])
        for row in group_rows:
            emit(row, 0)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate only")
    parser.add_argument("--write", action="store_true", help="validate and regenerate statements.md")
    args = parser.parse_args()
    rows = read_csv(TRACKER)
    errors = validate(rows)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    markers = Counter(row["marker"] for row in rows)
    print(f"statements OK: {len(rows)} rows, markers {dict(markers)}, "
          f"hierarchy {dict(Counter(r['hierarchy'] for r in rows))}, "
          f"types {dict(Counter(r['statement_type'] for r in rows))}")
    if args.write:
        VIEW.write_text(render(rows), encoding="utf-8")
        print(f"wrote {VIEW.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
