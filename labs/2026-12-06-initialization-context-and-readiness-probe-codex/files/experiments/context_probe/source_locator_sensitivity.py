"""Measure how legacy source locators behave under bounded input edits.

This is a provenance stability probe, not an identity or canonical-address
proposal. It intentionally separates locator persistence from fact equality.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "docs" / "kernel-model" / "test"
EXPERIMENT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(MODEL_DIR))
sys.path.insert(0, str(EXPERIMENT_DIR))
from model import encode  # noqa: E402
from source_fact_lineage import source_for_fact  # noqa: E402

ENTRY_OUTPUT = EXPERIMENT_DIR / "source_locator_sensitivity.csv"
VECTOR_OUTPUT = EXPERIMENT_DIR / "source_locator_identity_vectors.csv"
ENTRY_FIELDS = (
    "corpus_row", "source_group", "emitted_facts", "unique_locators",
    "object_reorder_same_locator_set", "object_reorder_same_fact_by_locator",
    "attached_order_changed", "facts_whose_legacy_ordinal_changed",
    "locator_semantics",
)
VECTOR_FIELDS = (
    "vector_id", "transformation", "locator_result", "fact_content_result",
    "occurrence_identity_result", "evidence_scope", "interpretation_limit",
)


def reverse_members(value: Any) -> Any:
    if isinstance(value, dict):
        return {key: reverse_members(value[key]) for key in reversed(list(value))}
    if isinstance(value, list):
        return [reverse_members(item) for item in value]
    return value


def encode_rows(line: str) -> tuple[list[dict], dict[str, str]]:
    _timestamp, type_text, entry_target, payload_text = line.split(" ", 3)
    payload = json.loads(payload_text)
    verb = type_text.rpartition(":")[-1].rstrip("()*")
    encoded, _placement, _defaulted = encode(line)
    facts = [("main", encoded["main"], None)] + [
        ("attached", fact, index) for index, fact in enumerate(encoded["facts"])
    ]
    sequence: list[dict] = []
    by_locator: dict[str, str] = {}
    for ordinal, (fact_kind, fact, attached_index) in enumerate(facts, start=1):
        _rule, locator, _origins = source_for_fact(
            fact_kind=fact_kind, fact=fact, entry_target=entry_target,
            verb=verb, payload=payload, attached_index=attached_index,
        )
        fingerprint = json.dumps(fact, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        if locator in by_locator:
            raise ValueError(f"source locator collision at {locator}")
        by_locator[locator] = fingerprint
        sequence.append({"locator": locator, "fingerprint": fingerprint, "ordinal": ordinal, "kind": fact_kind})
    return sequence, by_locator


def rebuild_line(line: str, payload: Any) -> str:
    timestamp, type_text, target, _payload = line.split(" ", 3)
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return f"{timestamp} {type_text} {target} {encoded}"


def build_entry_rows() -> list[dict[str, str | int]]:
    corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
    rows = []
    for row_number, (group, line) in enumerate(corpus, start=1):
        original_sequence, original_map = encode_rows(line)
        timestamp, type_text, target, payload_text = line.split(" ", 3)
        reversed_payload = reverse_members(json.loads(payload_text))
        reordered_line = rebuild_line(line, reversed_payload)
        reordered_sequence, reordered_map = encode_rows(reordered_line)
        original_attached = [item["locator"] for item in original_sequence if item["kind"] == "attached"]
        reordered_attached = [item["locator"] for item in reordered_sequence if item["kind"] == "attached"]
        original_positions = {item["locator"]: item["ordinal"] for item in original_sequence}
        reordered_positions = {item["locator"]: item["ordinal"] for item in reordered_sequence}
        rows.append({
            "corpus_row": row_number,
            "source_group": group,
            "emitted_facts": len(original_sequence),
            "unique_locators": int(len(original_sequence) == len(original_map)),
            "object_reorder_same_locator_set": int(set(original_map) == set(reordered_map)),
            "object_reorder_same_fact_by_locator": int(original_map == reordered_map),
            "attached_order_changed": int(original_attached != reordered_attached),
            "facts_whose_legacy_ordinal_changed": sum(
                original_positions[locator] != reordered_positions[locator]
                for locator in original_positions.keys() & reordered_positions.keys()
            ),
            "locator_semantics": "source path only; does not assert occurrence identity",
        })
    return rows


def synthetic_vectors(entry_rows: list[dict[str, str | int]]) -> list[dict[str, str]]:
    base = "2026-01-01T00:00:00Z demo:PAY book-A "
    one = {"x": "first"}
    changed = {"x": "second"}
    seq_one, map_one = encode_rows(base + json.dumps(one))
    seq_changed, map_changed = encode_rows(base + json.dumps(changed))
    if set(map_one) != set(map_changed) or map_one == map_changed:
        raise ValueError("same source locator should carry changed content after value edit")

    legs = [
        {"a": "account-A", "q": "1", "u": "unit-A", "source_marker": "left"},
        {"a": "account-A", "q": "1", "u": "unit-A", "source_marker": "right"},
    ]
    leg_line = base + json.dumps({"legs": legs})
    reverse_leg_line = base + json.dumps({"legs": list(reversed(legs))})
    leg_sequence, leg_map = encode_rows(leg_line)
    reversed_sequence, reversed_map = encode_rows(reverse_leg_line)
    leg_facts = [item["fingerprint"] for item in leg_sequence if item["kind"] == "attached"]
    reversed_leg_facts = [item["fingerprint"] for item in reversed_sequence if item["kind"] == "attached"]
    reversed_legs = json.loads(reverse_leg_line.split(" ", 3)[3])["legs"]
    if len(leg_facts) != 2 or leg_facts[0] != leg_facts[1] or leg_facts != reversed_leg_facts:
        raise ValueError("synthetic legs must emit duplicate facts invariant under permutation")
    if [leg["source_marker"] for leg in reversed_legs] != ["right", "left"]:
        raise ValueError("synthetic source markers did not exchange array slots")
    if set(leg_map) != set(reversed_map) or leg_map != reversed_map:
        raise ValueError("duplicate output locator/content map should be slot-invariant")

    added_line = base + json.dumps({"x": "first", "y": "new"})
    added_sequence, added_map = encode_rows(added_line)
    base_attached = {item["locator"]: item["fingerprint"] for item in seq_one if item["kind"] == "attached"}
    added_attached = {item["locator"]: item["fingerprint"] for item in added_sequence if item["kind"] == "attached"}
    if not set(base_attached) < set(added_attached) or not all(
        added_attached.get(key) == value for key, value in base_attached.items()
    ):
        raise ValueError("additive payload member changed or removed an existing locator mapping")

    return [
        {
            "vector_id": "SL-01", "transformation": "Reverse every JSON object's member order; preserve array order",
            "locator_result": "same locator set and same fact per locator in all corpus rows" if all(r["object_reorder_same_fact_by_locator"] for r in entry_rows) else "counterexample found",
            "fact_content_result": "unchanged by locator in the checked corpus",
            "occurrence_identity_result": "not established; reordering changed legacy emission positions in some rows",
            "evidence_scope": "75 checked corpus entries; recursive object-member reversal",
            "interpretation_limit": "does not establish arbitrary JSON canonicalization or array-order semantics",
        },
        {
            "vector_id": "SL-02", "transformation": "Change a payload value at the same source key",
            "locator_result": "same /payload/x locator" if set(map_one) == set(map_changed) else "locator set changed",
            "fact_content_result": "changed at that locator" if map_one != map_changed else "unchanged",
            "occurrence_identity_result": "a source path alone is not immutable occurrence identity",
            "evidence_scope": "synthetic one-key payload",
            "interpretation_limit": "does not specify edit/version identity policy",
        },
        {
            "vector_id": "SL-03", "transformation": "Reverse an array containing two equal emitted leg facts",
            "locator_result": "slot locators remain /0,/1 while distinct source markers swap slots" if json.loads(reverse_leg_line.split(" ", 3)[3])["legs"][0]["source_marker"] == "right" else "unexpected slot result",
            "fact_content_result": "both source legs emit equal facts; source_marker is discarded" if leg_facts == reversed_leg_facts else "emitted fact content changed",
            "occurrence_identity_result": "the locator follows the array slot, not the source member through permutation; duplicate output occurrences remain equal",
            "evidence_scope": "synthetic per-leg expansion with two equal emitted facts and distinct ignored source markers",
            "interpretation_limit": "does not decide whether source array order is semantically significant",
        },
        {
            "vector_id": "SL-04", "transformation": "Add a separate payload key after an existing key",
            "locator_result": "existing source path remains and a new locator appears" if set(base_attached) < set(added_attached) else "unexpected locator result",
            "fact_content_result": "existing locator-to-fact mappings remain unchanged" if all(added_attached.get(k) == v for k, v in base_attached.items()) else "existing fact changed",
            "occurrence_identity_result": "source paths survive this additive edit, but edit stability is not a universal identity rule",
            "evidence_scope": "synthetic payload with one preexisting and one added property",
            "interpretation_limit": "does not establish addresses for inserted/reordered arrays or repeated occurrences",
        },
    ]


def write_csv(path: Path, fields: tuple[str, ...], rows: list[dict[str, Any]]) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    entries = build_entry_rows()
    if not all(int(row["unique_locators"]) and int(row["object_reorder_same_fact_by_locator"]) for row in entries):
        raise ValueError("corpus locator uniqueness or object-member reorder invariant failed")
    vectors = synthetic_vectors(entries)
    write_csv(ENTRY_OUTPUT, ENTRY_FIELDS, entries)
    write_csv(VECTOR_OUTPUT, VECTOR_FIELDS, vectors)
    print(f"entries={len(entries)} facts={sum(int(row['emitted_facts']) for row in entries)}")
    print(f"unique_locator_entries={sum(int(row['unique_locators']) for row in entries)}/{len(entries)}")
    print(f"same_map_after_object_reorder={sum(int(row['object_reorder_same_fact_by_locator']) for row in entries)}/{len(entries)}")
    print(f"entries_with_attached_order_change={sum(int(row['attached_order_changed']) for row in entries)}")
    print(f"vectors={len(vectors)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
