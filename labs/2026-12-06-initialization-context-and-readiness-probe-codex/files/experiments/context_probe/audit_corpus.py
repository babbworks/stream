"""Write a privacy-minimized, row-level audit of the checked-in 75-entry corpus.

The existing model maps verb labels to seven-bit positions. This audit reports
that lookup and its round trip separately from role-derived context, which this
model does not implement.
"""

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL_DIR = ROOT / "docs" / "kernel-model" / "test"
sys.path.insert(0, str(MODEL_DIR))
from model import PH, ROLE, bits, decode, encode  # noqa: E402
from role_binding import candidate_is_attachment_subject, resolve_role  # noqa: E402


FIELDS = (
    "corpus_row",
    "source_group",
    "verb",
    "phase",
    "placement_method",
    "seven_bit_position",
    "F_lookup",
    "S_lookup",
    "O_lookup",
    "M",
    "relation",
    "relation_code",
    "direction_bit",
    "semantic_fact_count",
    "label_required_for_roundtrip",
    "roundtrip_exact",
    "roundtrip_json_semantic",
    "context_derivation_status",
    "context_coordinate_source",
    "typed_context_fields_consumed",
    "candidate_main_cell",
)
ROLE_FIELDS = (
    "corpus_row",
    "source_group",
    "legacy_emission_ordinal",
    "fact_kind",
    "relation",
    "direction_bit",
    "required_roles",
    "explicit_roles",
    "missing_required_roles",
    "extra_roles",
    "entry_anchor_available",
    "interpretation_status",
    "attachment_marker",
    "subject_binding_status",
    "inherited_candidate_roles",
    "candidate_missing_required_roles",
    "candidate_signature_complete",
    "binding_policy_assumption",
    "fact_expansion_origin",
    "relation_origin",
    "subject_origin",
    "object_origin",
    "kind_origin",
    "measure_origin",
    "direction_origin",
)
CELL_FIELDS = (
    "cell_id", "relation", "direction", "modality", "phase", "source_entry_count",
    "explicit_main_signature_complete", "explicit_main_signature_incomplete",
    "source_groups", "example_verbs", "evidence_class",
)
REQUIRED_ROLES = {
    "in": ("subject", "object"),
    "is": ("subject", "kind", "measure"),
    "may": ("subject", "object", "kind"),
    "to": ("subject", "object", "kind", "measure"),
}


def inspect_row(index: int, row: list[str]) -> dict[str, str | int]:
    source, line = row
    _t, ty, _obj, _payload_text = line.split(" ", 3)
    _, _, rest = ty.rpartition(":") if ":" in ty else ("", "", ty)
    mark = rest[-1] if rest[-1] in "()*" else ""
    verb = rest[: len(rest) - len(mark)]
    PH[mark]  # Validate that the source phase marker is recognized.
    encoded, placement, _defaulted = encode(line)
    coordinate = bits(encoded["code"])
    decoded = decode(encoded)
    decoded_t, decoded_ty, decoded_obj, decoded_payload = decoded.split(" ", 3)
    source_t, source_ty, source_obj, source_payload = line.split(" ", 3)
    json_semantic_match = (
        source_t == decoded_t
        and source_ty == decoded_ty
        and source_obj == decoded_obj
        and same_json_value(json.loads(source_payload), json.loads(decoded_payload))
    )
    attached_count = len(encoded["facts"])
    # The main fact is part of the canonical shape even when its payload has
    # no attached fact. This count reports AST shape, not semantic adequacy.
    return {
        "corpus_row": index,
        "source_group": source,
        "verb": verb,
        "phase": encoded["phase"],
        "placement_method": placement,
        "seven_bit_position": f"0x{encoded['code']:02X}",
        "F_lookup": coordinate["F"],
        "S_lookup": coordinate["S"],
        "O_lookup": coordinate["O"],
        "M": coordinate["M"],
        "relation": coordinate["rel"],
        "relation_code": {"in": 0, "is": 1, "may": 2, "to": 3}[coordinate["rel"]],
        "direction_bit": coordinate["D"],
        "semantic_fact_count": 1 + attached_count,
        "label_required_for_roundtrip": int("label" in encoded),
        "roundtrip_exact": int(decoded == line),
        "roundtrip_json_semantic": int(json_semantic_match),
        "context_derivation_status": "lookup-only; role derivation not implemented",
        "context_coordinate_source": (
            "verb/phase position lookup" if placement == "position"
            else "special sensing mapping"
        ),
        "typed_context_fields_consumed": "none; no context derivation function",
        "candidate_main_cell": candidate_main_cell(coordinate, encoded["phase"]),
    }


def same_json_value(left, right) -> bool:
    """Compare parsed JSON values ignoring object order but preserving types."""

    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(
            same_json_value(left[key], right[key]) for key in left
        )
    if isinstance(left, list):
        return len(left) == len(right) and all(
            same_json_value(a, b) for a, b in zip(left, right)
        )
    return left == right


def candidate_main_cell(coordinate: dict, phase: str) -> str:
    """Apply the proposed coordinate labels to a looked-up main position."""
    direction = "into" if coordinate["D"] == 0 else "out"
    modality = "actual" if coordinate["M"] == 0 else "possible"
    return f"{coordinate['rel']}.{direction}.{modality}.{phase}"


def build_audit() -> list[dict[str, str | int]]:
    corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
    rows = [inspect_row(index, row) for index, row in enumerate(corpus, start=1)]
    return rows


def build_role_audit() -> list[dict[str, str | int]]:
    corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
    result = []
    for row_index, (source, line) in enumerate(corpus, start=1):
        encoded, _, _ = encode(line)
        _timestamp, _type, entry_target, payload_text = line.split(" ", 3)
        payload = json.loads(payload_text)
        verb = _type.rpartition(":")[-1].rstrip("()*")
        entry_anchor_available = int(bool(entry_target))
        facts = [("main", encoded["main"])] + [
            ("attached", fact) for fact in encoded["facts"]
        ]
        for ordinal, (fact_kind, fact) in enumerate(facts, start=1):
            relation = fact["rel"]
            required = set(REQUIRED_ROLES[relation])
            explicit = {role for role in REQUIRED_ROLES[relation] if role in fact}
            all_explicit = {
                role for role in ("subject", "object", "kind", "measure") if role in fact
            }
            attachment_marker = (
                "set" if "_set" in fact
                else "key" if "_key" in fact
                else "legs" if "_legs" in fact
                else "use" if "_use" in fact
                else "none"
            )
            candidates = candidate_is_attachment_subject(
                relation=relation,
                fact_kind=fact_kind,
                attachment_marker=attachment_marker,
                entry_target=entry_target,
                effective_from_address=1,
            )
            subject_binding = resolve_role(
                explicit_present="subject" in fact,
                explicit_value=fact.get("subject"),
                candidates=candidates,
                entry_address=row_index,
            )
            bound_roles = set(all_explicit)
            inherited_roles = set()
            if subject_binding.status.value == "inherited":
                bound_roles.add("subject")
                inherited_roles.add("subject")
            candidate_missing = sorted(required - bound_roles)
            origins = role_origins(
                fact_kind=fact_kind,
                fact=fact,
                relation=relation,
                verb=verb,
                payload=payload,
                inherited_subject=subject_binding.status.value == "inherited",
            )
            result.append({
                "corpus_row": row_index,
                "source_group": source,
                "legacy_emission_ordinal": ordinal,
                "fact_kind": fact_kind,
                "relation": relation,
                "direction_bit": fact.get("dir", encoded["code"] & 1),
                "required_roles": "+".join(REQUIRED_ROLES[relation]),
                "explicit_roles": "+".join(sorted(all_explicit)),
                "missing_required_roles": "+".join(sorted(required - explicit)),
                "extra_roles": "+".join(sorted(all_explicit - required)),
                "entry_anchor_available": entry_anchor_available,
                "interpretation_status": "explicit presence plus one conditional candidate rule",
                "attachment_marker": attachment_marker,
                "subject_binding_status": subject_binding.status.value,
                "inherited_candidate_roles": "+".join(sorted(inherited_roles)),
                "candidate_missing_required_roles": "+".join(candidate_missing),
                "candidate_signature_complete": int(not candidate_missing),
                "binding_policy_assumption": (
                    "is-attachment-target-subject-active-from-entry-1"
                    if candidates else "no-candidate-rule-applied"
                ),
                "fact_expansion_origin": expansion_origin(fact_kind, fact),
                "relation_origin": (
                    "verb/phase position mapping" if fact_kind == "main"
                    else "model attached-fact expansion rule"
                ),
                **origins,
            })
    return result


def build_cell_coverage() -> list[dict[str, str | int]]:
    corpus = json.loads((MODEL_DIR / "corpus.json").read_text(encoding="utf-8"))
    grouped: dict[str, list[dict]] = {}
    for _index, (source, line) in enumerate(corpus, start=1):
        encoded, _, _ = encode(line)
        coordinate = bits(encoded["code"])
        cell_id = candidate_main_cell(coordinate, encoded["phase"])
        required = set(REQUIRED_ROLES[encoded["main"]["rel"]])
        explicit = {
            role for role in REQUIRED_ROLES[encoded["main"]["rel"]]
            if role in encoded["main"]
        }
        verb = line.split(" ", 3)[1].rpartition(":")[-1].rstrip("()*")
        grouped.setdefault(cell_id, []).append({
            "source": source,
            "verb": verb,
            "complete": required <= explicit,
        })

    rows = []
    for relation in ("in", "is", "may", "to"):
        for direction in ("into", "out"):
            for modality in ("actual", "possible"):
                for phase in ("instant", "begin", "end", "sample"):
                    cell_id = f"{relation}.{direction}.{modality}.{phase}"
                    entries = grouped.get(cell_id, [])
                    rows.append({
                        "cell_id": cell_id,
                        "relation": relation,
                        "direction": direction,
                        "modality": modality,
                        "phase": phase,
                        "source_entry_count": len(entries),
                        "explicit_main_signature_complete": sum(item["complete"] for item in entries),
                        "explicit_main_signature_incomplete": sum(not item["complete"] for item in entries),
                        "source_groups": "+".join(sorted({item["source"] for item in entries})),
                        "example_verbs": "+".join(sorted({item["verb"] for item in entries})),
                        "evidence_class": "legacy position lookup only; not derived cell semantics",
                    })
    return rows


def expansion_origin(fact_kind: str, fact: dict) -> str:
    if fact_kind == "main":
        return "model main-fact constructor"
    if "_legs" in fact:
        return f"model legs expansion ({fact['_legs']})"
    if "_use" in fact:
        return "model use/pool expansion"
    if "_set" in fact:
        return "model set expansion"
    if "_key" in fact:
        return f"model payload-key expansion ({fact['_key']})"
    return "model attached-fact expansion"


def role_origins(
    *, fact_kind: str, fact: dict, relation: str, verb: str,
    payload: dict, inherited_subject: bool,
) -> dict[str, str]:
    """Return source paths/rules for present roles without copying values."""
    origins = {role: "absent" for role in ("subject", "object", "kind", "measure")}
    if fact_kind == "main":
        if "subject" in fact:
            if relation == "is":
                origins["subject"] = "entry object token (main IS subject)"
            elif verb in {"GRANT", "REVOKE"}:
                origins["subject"] = "payload.to"
            elif "actor" in payload:
                origins["subject"] = "payload.actor"
        if "object" in fact:
            origins["object"] = "entry object token (main relation object)"
        if "kind" in fact:
            origins["kind"] = "payload.may" if verb in {"GRANT", "REVOKE"} else "payload.u"
        if "measure" in fact:
            origins["measure"] = "payload.q"
    elif "_legs" in fact:
        if "subject" in fact:
            origins["subject"] = "payload.legs[].a"
        if "object" in fact:
            origins["object"] = "payload.legs[].a"
        if "kind" in fact:
            origins["kind"] = "payload.legs[].u"
        if "measure" in fact:
            origins["measure"] = "payload.legs[].q"
    elif "_use" in fact:
        origins["subject"] = "payload.pool"
        if "object" in fact:
            origins["object"] = "payload.account or entry object fallback"
        origins["kind"] = "payload.use[unit-key]"
        origins["measure"] = "payload.use[unit-key] value"
    elif "_set" in fact:
        origins["kind"] = "payload.set key"
        origins["measure"] = "payload.set value"
    elif "_key" in fact:
        key = fact["_key"]
        if key in ROLE:
            _rel, mapped_role, _kind = ROLE[key]
            origins[mapped_role] = f"payload.{key}"
            origins["kind"] = f"model ROLE[{key!r}] constant"
        else:
            origins["kind"] = "payload key name"
            origins["measure"] = f"payload.{key} value"
    if inherited_subject and origins["subject"] == "absent":
        origins["subject"] = "candidate only: enclosing entry object token"
    origins["direction"] = (
        "verb/phase position mapping" if fact_kind == "main"
        else "model fact expansion literal" if "dir" in fact
        else "fallback to main position direction; candidate semantics unresolved"
    )
    return {
        "subject_origin": origins["subject"],
        "object_origin": origins["object"],
        "kind_origin": origins["kind"],
        "measure_origin": origins["measure"],
        "direction_origin": origins["direction"],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--roles-output", type=Path, required=True)
    parser.add_argument("--coverage-output", type=Path, required=True)
    args = parser.parse_args()
    rows = build_audit()
    role_rows = build_role_audit()
    coverage_rows = build_cell_coverage()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for path, fields, data in (
        (args.output, FIELDS, rows),
        (args.roles_output, ROLE_FIELDS, role_rows),
        (args.coverage_output, CELL_FIELDS, coverage_rows),
    ):
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(data)
    exact = sum(row["roundtrip_exact"] == 1 for row in rows)
    semantic = sum(row["roundtrip_json_semantic"] == 1 for row in rows)
    complete = sum(row["candidate_signature_complete"] == 1 for row in role_rows)
    inherited = sum(bool(row["inherited_candidate_roles"]) for row in role_rows)
    print(
        f"rows={len(rows)} exact_roundtrips={exact} "
        f"semantic_roundtrips={semantic} byte_mismatches={len(rows) - exact} "
        f"semantic_facts={len(role_rows)} explicit_signature_complete="
        f"{sum(not row['missing_required_roles'] for row in role_rows)} "
        f"candidate_complete={complete} inherited_subject={inherited}"
    )
    print("context_derivation=not tested by label-to-position model")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
