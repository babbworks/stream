"""Measure whether structural fact keys stabilize legacy child ordering.

This is a bounded corpus audit, not a canonical STREAM address rule. It keeps
payload arrays ordered and reverses object member order before re-encoding.
"""

import csv
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "docs" / "kernel-model" / "test"
CONTEXT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(MODEL_DIR))
sys.path.insert(0, str(CONTEXT_DIR))
from model import encode  # noqa: E402
from fact_ordering import canonical_fact_key  # noqa: E402


FIELDS = (
    "corpus_row",
    "source_group",
    "attached_fact_count",
    "distinct_structural_key_count",
    "duplicate_key_excess",
    "sorted_keys_match_after_object_reversal",
    "raw_emission_order_matches_after_object_reversal",
)


def reverse_object_members(value):
    if isinstance(value, dict):
        return {key: reverse_object_members(item) for key, item in reversed(list(value.items()))}
    if isinstance(value, list):
        return [reverse_object_members(item) for item in value]
    return value


def render_line(timestamp, type_label, target, payload):
    payload_text = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
    return f"{timestamp} {type_label} {target} {payload_text}"


def build_rows():
    corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
    rows = []
    for index, (source_group, line) in enumerate(corpus, start=1):
        timestamp, type_label, target, payload_text = line.split(" ", 3)
        original, _, _ = encode(line)
        reversed_line = render_line(
            timestamp, type_label, target,
            reverse_object_members(json.loads(payload_text)),
        )
        reordered, _, _ = encode(reversed_line)
        original_keys = [canonical_fact_key(fact) for fact in original["facts"]]
        reordered_keys = [canonical_fact_key(fact) for fact in reordered["facts"]]
        key_counts = Counter(original_keys)
        rows.append({
            "corpus_row": index,
            "source_group": source_group,
            "attached_fact_count": len(original_keys),
            "distinct_structural_key_count": len(key_counts),
            "duplicate_key_excess": sum(count - 1 for count in key_counts.values()),
            "sorted_keys_match_after_object_reversal": int(sorted(original_keys) == sorted(reordered_keys)),
            "raw_emission_order_matches_after_object_reversal": int(original_keys == reordered_keys),
        })
    return rows


def write_rows(path):
    rows = build_rows()
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(
        f"rows={len(rows)} attached={sum(int(r['attached_fact_count']) for r in rows)} "
        f"duplicate_excess={sum(int(r['duplicate_key_excess']) for r in rows)} "
        f"sorted_key_matches={sum(int(r['sorted_keys_match_after_object_reversal']) for r in rows)} "
        f"raw_order_matches={sum(int(r['raw_emission_order_matches_after_object_reversal']) for r in rows)}"
    )


if __name__ == "__main__":
    write_rows(CONTEXT_DIR / "fact_key_stability_audit.csv")
