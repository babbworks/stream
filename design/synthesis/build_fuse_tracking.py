#!/usr/bin/env python3
"""Validate fuse-tracking joins and generate the gen-spec re-mine view.

Canonical records stay in their home files:
- sources/observations/work: design/outside-comparisons/*.csv
- concepts: design/synthesis/concept-register.csv
- findings: design/registers/findings.csv
- fuse decision/cost/test tracking: design/synthesis/fuse-tracking.csv

This script never rewrites fuse-tracking.csv. It validates that sheet
against the canonical registers and can regenerate the human-readable
re-mine view from it.
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TRACKING = ROOT / "design/synthesis/fuse-tracking.csv"
REMINE = ROOT / "design/synthesis/gen-spec-remine-52.md"

REQUIRED_FIELDS = [
    "concept_id", "concept_name", "source_ids", "source_standing",
    "observation_ids", "work_ids", "finding_ids", "gen_spec_section",
    "law_strengthened", "verdict", "principle_or_patch", "proposed_rule",
    "alternatives", "invariants", "declared_break", "checks_per_act",
    "author_steps_per_act", "setup_declarations", "wire_bytes",
    "state_growth", "reader_cost", "latency_class", "who_pays", "benefit",
    "failure_if_omitted", "settling_test", "falsifier", "reversibility",
    "migration", "owner_gate", "owner_decision", "status", "evidence_type",
    "evidence_links", "remine_note", "earlier_principle",
    "existing_adjustment", "additional_element_necessity", "removal_condition",
]
EXPECTED_VERDICTS = {"fused": 9, "fuse": 14, "fuse-test": 14, "park": 9, "guardrail": 6}


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def split_ids(value: str) -> list[str]:
    return [item.strip() for item in value.split(";") if item.strip()]


def expand_ids(value: str) -> list[str]:
    """Expand inherited register shorthand without rewriting canonical rows.

    Concept-register rows contain forms such as ``EXT-SRC-006..018 cluster``
    and ``none``. Fuse-tracking preserves the shorthand for fidelity; this
    validator expands ranges and treats explicit none/no-join markers as
    empty joins.
    """
    expanded: list[str] = []
    for item in split_ids(value):
        if item in {"none", "none-recorded", "none-joined-in-phase5"}:
            continue
        match = re.fullmatch(r"(EXT-(?:SRC|OBS|WORK)-)(\d+)\.\.(\d+)(?:\s+.*)?", item)
        if match:
            prefix, start, end = match.groups()
            expanded.extend(f"{prefix}{number:03d}" for number in range(int(start), int(end) + 1))
            continue
        work = re.fullmatch(r"EXT-WORK-(\d+)", item)
        if work:
            expanded.append(f"EXT-WORK-{int(work.group(1)):03d}")
            continue
        expanded.append(item)
    return expanded


def validate(rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    concepts = read_csv(ROOT / "design/synthesis/concept-register.csv")
    sources = {row["source_id"] for row in read_csv(ROOT / "design/outside-comparisons/sources.csv")}
    observations = {row["observation_id"] for row in read_csv(ROOT / "design/outside-comparisons/observations.csv")}
    work = {ident for row in read_csv(ROOT / "design/outside-comparisons/suggested-work.csv") for ident in expand_ids(row["work_id"])}
    findings = {row["id"] for row in read_csv(ROOT / "design/registers/findings.csv")}

    if [row["concept_id"] for row in rows] != [row["concept_id"] for row in concepts]:
        errors.append("fuse-tracking concept ids/order differ from concept-register.csv")
    if Counter(row["verdict"] for row in rows) != EXPECTED_VERDICTS:
        errors.append(f"verdict counts differ: {dict(Counter(row['verdict'] for row in rows))}")

    concept_by_id = {row["concept_id"]: row for row in concepts}
    for row in rows:
        cid = row["concept_id"]
        for field in REQUIRED_FIELDS:
            if not row.get(field, "").strip():
                errors.append(f"{cid}: empty {field}")
        concept = concept_by_id.get(cid)
        if concept:
            for field in ("source_ids", "observation_ids", "work_ids"):
                if expand_ids(row[field]) != expand_ids(concept[field]):
                    errors.append(f"{cid}: {field} differs from concept-register.csv")
            if row["concept_name"] != concept["canonical_name"]:
                errors.append(f"{cid}: concept_name differs from concept-register.csv")
        for field, known in (
            ("source_ids", sources),
            ("observation_ids", observations),
            ("work_ids", work),
            ("finding_ids", findings),
        ):
            for ident in expand_ids(row[field]):
                if ident not in known:
                    errors.append(f"{cid}: unknown {field} id {ident}")

    c006 = next((row for row in rows if row["concept_id"] == "SYN-C006"), None)
    if c006 is None:
        errors.append("SYN-C006 row missing")
    else:
        exact = {
            "status": "candidate-not-adopted-owner-looks-good",
            "owner_decision": "candidate-approved-in-dialogue-2026-12-12",
            "author_steps_per_act": "0 per act",
            "wire_bytes": "0",
        }
        for field, expected in exact.items():
            if c006[field] != expected:
                errors.append(f"SYN-C006 {field} must be {expected!r}, got {c006[field]!r}")
        for phrase in (
            "Composition only by legal move",
            "absence kinds are positions, not missing values",
            "authored contact/promotion",
            "annotation-only form is patch risk",
            "local composition/legality check",
            "Reader annotates no-supremum",
            "homomorphism preserves incomparability",
        ):
            haystack = " ".join(c006.values())
            if phrase not in haystack:
                errors.append(f"SYN-C006 missing recorded phrase: {phrase}")
    return errors


def render_remine(rows: list[dict[str, str]]) -> str:
    counts = Counter(row["verdict"] for row in rows)
    lines = [
        "# Re-mine: 52 outside concepts vs gen-spec-1 — 2026-12-12",
        "",
        "Research guidance, never normative. Owner-queued. Mesh changed from Phase 5 (fix a finding?) to gen-spec (strengthen a law, supply a test, challenge a break?).",
        "",
        "Generated view: `python3 design/synthesis/build_fuse_tracking.py --write-remine`.",
        "Canonical decision/cost/test tracking is `design/synthesis/fuse-tracking.csv`; concepts remain canonical in `concept-register.csv`, sources/observations/work in `design/outside-comparisons/`, findings in `design/registers/findings.csv`. Nothing here is adopted.",
        "",
        f"Verdicts: {counts['fused']} fused, {counts['fuse']} fuse, {counts['fuse-test']} fuse-test, {counts['park']} park, {counts['guardrail']} guardrail.",
        "",
    ]
    for row in rows:
        lines.append(
            f"- **{row['concept_id']} {row['concept_name']}** — {row['gen_spec_section']}; "
            f"{row['verdict']}. {row['remine_note']} "
            f"Law: {row['law_strengthened']}. Status: {row['status']}."
        )
    lines.extend([
        "",
        "## Headline",
        "",
        "Gold was in test-supplying concepts Phase 5 parked for lack of a finding: C001/C004 tier-S probes now gate Legal(); C028 move-table completeness joins generator; C019 marking gives variant deadlock definition; C032 cascade termination for closure offers; C026 policy semantics for grants. Reader-view concepts C006-C009/C017/C033/C034 form one deferred family. Nothing adopted.",
        "",
        "Fuse candidates are decided one by one against `fuse-tracking.csv`: principle versus patch, checks per act, author steps per act, setup declarations, wire bytes, state growth, Reader cost, latency class, who pays, settling test, falsifier, reversibility, migration, and owner gate. A re-mine verdict is not adoption.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-remine", action="store_true", help="regenerate gen-spec-remine-52.md")
    parser.add_argument("--check", action="store_true", help="validate joins and generated view")
    args = parser.parse_args()
    rows = read_csv(TRACKING)
    errors = validate(rows)
    rendered = render_remine(rows)
    if args.write_remine and not errors:
        REMINE.write_text(rendered, encoding="utf-8")
    if args.check or not args.write_remine:
        if not REMINE.exists() or REMINE.read_text(encoding="utf-8") != rendered:
            errors.append("gen-spec-remine-52.md is stale; run --write-remine")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"fuse-tracking OK: {len(rows)} concepts, verdicts {dict(Counter(r['verdict'] for r in rows))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
