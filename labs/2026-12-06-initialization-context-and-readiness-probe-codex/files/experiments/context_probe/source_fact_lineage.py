"""Trace legacy corpus source paths into emitted facts without copying values.

The output is provenance for this encoder and corpus. Legacy ordinals and JSON
pointers are not candidate STREAM fact identities or canonical addresses.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "docs" / "kernel-model" / "test"
sys.path.insert(0, str(MODEL_DIR))
from model import ROLE, bits, encode  # noqa: E402

OUTPUT = Path(__file__).with_name("source_fact_lineage.csv")
FIELDS = (
    "corpus_row", "source_group", "legacy_emission_ordinal", "fact_kind",
    "relation", "expansion_rule", "source_locator", "subject_origin",
    "object_origin", "kind_origin", "measure_origin", "direction_origin",
    "identity_status",
)
ROLES = ("subject", "object", "kind", "measure")


def source_for_fact(
    *, fact_kind: str, fact: dict[str, Any], entry_target: str,
    verb: str, payload: dict[str, Any],
    attached_index: int | None,
) -> tuple[str, str, dict[str, str]]:
    origins = {role: "absent" for role in ROLES}
    if fact_kind == "main":
        locator = "/entry/verb+phase + /entry/target + /entry/payload"
        rule = "main fact from position lookup and entry fields"
        if fact["rel"] == "is":
            origins["subject"] = "/entry/target"
        else:
            origins["object"] = "/entry/target"
        if "actor" in payload and fact["rel"] != "is":
            origins["subject"] = "/payload/actor"
        if verb in {"GRANT", "REVOKE"}:
            if "subject" in fact:
                origins["subject"] = "/payload/to"
            if "kind" in fact:
                origins["kind"] = "/payload/may"
        if "q" in payload:
            origins["measure"] = "/payload/q"
        if "u" in payload:
            origins["kind"] = "/payload/u"
        origins["direction"] = "/entry/verb+phase position lookup"
        return rule, locator, origins

    assert attached_index is not None
    if "_legs" in fact:
        legs = payload["legs"]
        if fact["_legs"] == "pair":
            neg_i, pos_i = (0, 1) if legs[0]["q"].startswith("-") else (1, 0)
            base = f"/payload/legs/{neg_i} + /payload/legs/{pos_i}"
            origins.update({
                "subject": f"/payload/legs/{neg_i}/a",
                "object": f"/payload/legs/{pos_i}/a",
                "kind": f"/payload/legs/{neg_i}/u",
                "measure": f"/payload/legs/{pos_i}/q",
            })
            rule = "two source legs collapsed to paired TO fact"
        else:
            leg_i = attached_index
            base = f"/payload/legs/{leg_i}"
            origins.update({
                "subject": f"{base}/a", "kind": f"{base}/u",
                "measure": f"{base}/q",
            })
            rule = "one source leg expanded to TO fact"
        locator = base
    elif "_use" in fact:
        unit = fact["kind"]
        locator = f"/payload/use/{pointer_token(str(unit))}"
        origins.update({
            "subject": "/payload/pool",
            "object": "/payload/account" if "account" in payload else "/entry/target",
            "kind": locator,
            "measure": locator,
        })
        rule = "use map member expanded to TO fact"
    elif "_set" in fact:
        key = str(fact["kind"])
        locator = f"/payload/set/{pointer_token(key)}"
        origins.update({"kind": "payload set member name", "measure": locator})
        rule = "set map member expanded to IS fact"
    else:
        key = fact["_key"]
        locator = f"/payload/{pointer_token(str(key))}"
        if key in ROLE:
            _relation, role, _kind = ROLE[key]
            origins[role] = locator
            origins["kind"] = "payload key's model ROLE constructor"
        else:
            origins["kind"] = "payload key name"
            origins["measure"] = locator
        rule = "payload member expanded by model ROLE or default-IS rule"
    origins["direction"] = (
        "literal direction in model expansion" if "dir" in fact
        else "/entry/verb+phase position lookup"
    )
    return rule, locator, origins


def pointer_token(value: str) -> str:
    return value.replace("~", "~0").replace("/", "~1")


def build_rows() -> list[dict[str, str | int]]:
    corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
    rows: list[dict[str, str | int]] = []
    for row_number, (group, line) in enumerate(corpus, start=1):
        _timestamp, type_text, entry_target, payload_text = line.split(" ", 3)
        payload = json.loads(payload_text)
        verb = type_text.rpartition(":")[-1].rstrip("()*")
        encoded, _placement, _defaulted = encode(line)
        items = [("main", encoded["main"], None)] + [
            ("attached", fact, index) for index, fact in enumerate(encoded["facts"])
        ]
        for ordinal, (fact_kind, fact, attached_index) in enumerate(items, start=1):
            rule, locator, origins = source_for_fact(
                fact_kind=fact_kind, fact=fact, entry_target=entry_target,
                verb=verb, payload=payload, attached_index=attached_index,
            )
            # Ensure every emitted role has a traced source/constructor and no
            # absent role is accidentally presented as source-backed.
            for role in ROLES:
                if role in fact and origins[role] == "absent":
                    raise ValueError(f"row {row_number} fact {ordinal}: untraced {role}")
                if role not in fact and origins[role] != "absent":
                    raise ValueError(f"row {row_number} fact {ordinal}: spurious {role} origin")
            rows.append({
                "corpus_row": row_number, "source_group": group,
                "legacy_emission_ordinal": ordinal, "fact_kind": fact_kind,
                "relation": fact["rel"], "expansion_rule": rule,
                "source_locator": locator,
                "subject_origin": origins["subject"], "object_origin": origins["object"],
                "kind_origin": origins["kind"], "measure_origin": origins["measure"],
                "direction_origin": origins["direction"],
                "identity_status": "legacy provenance locator; not canonical fact identity",
            })
    return rows


def main() -> int:
    rows = build_rows()
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"source_rows={len({row['corpus_row'] for row in rows})}")
    print(f"emitted_facts={len(rows)}")
    print(f"output={OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
