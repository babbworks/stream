"""Generate the complete 64-cell Stage A candidate matrix.

Only instant cells receive candidate operations from the proposed codeable
defaults. Begin/end/sample cells stay visibly unsupported pending a phase and
direction rule. Nothing in this file changes the canonical Stream design.
"""

import argparse
import csv
from pathlib import Path


RELATIONS = {
    "in": {
        "signature": "subject:member, object:boundary",
        "guards": "subject/object references exist; target is a declared boundary",
        "into": "open membership occurrence with effective time and provenance",
        "out": "close one named matching live membership occurrence",
        "refusal": "unknown endpoint; unmatched close; forbidden cycle; policy violation",
        "evidence": "recorder and effective-time provenance; source claim remains attributed",
        "example": "actor:A in workspace:W",
    },
    "is": {
        "signature": "subject:referent, kind:property-kind, measure:value",
        "guards": "subject/kind references and value type satisfy the kind definition",
        "into": "append immutable attributed claim; update only the selected projection",
        "out": "append a withdrawal/supersession naming the exact prior claim",
        "refusal": "ill-typed value; absent named prior claim; forbidden unresolved conflict",
        "evidence": "retain author, evidence, confidence, and conflict policy; no overwrite",
        "example": "unit:J is dimension energy",
    },
    "may": {
        "signature": "subject:principal, object:action-or-scope, kind:policy",
        "guards": "authenticated issuer has effective authority; scope and policy are valid",
        "into": "append grant occurrence with scope, delegability, expiry, and root path",
        "out": "revoke one named grant occurrence under the active revocation policy",
        "refusal": "unauthorized issuer; excessive delegation; unknown grant; policy violation",
        "evidence": "bind authenticated issuer and authorization evidence; preserve grant lineage",
        "example": "principal:A may action:record under policy:P",
    },
    "to": {
        "signature": "subject:anchor-account, object:counterparty, kind:unit, measure:q",
        "guards": "accounts/unit exist; q is exact and positive; unit and boundary are compatible",
        "into": "post q from object to subject; paired postings balance in selected book/unit",
        "out": "post q from subject to object; paired postings balance in selected book/unit",
        "refusal": "invalid amount/unit; incomplete pair; unbalanced closed boundary; unauthorized effect",
        "evidence": "retain transaction identity, recorder, measurements/estimates, and book boundary",
        "example": "account:A to account:B quantity 5 unit:J",
    },
}

FIELDS = (
    "cell_id", "relation", "direction", "modality", "phase", "status",
    "role_signature", "projection", "guard_candidate", "effect_candidate",
    "refusal_candidate", "evidence_candidate", "example_shape",
    "unresolved_issue", "source_basis",
)


def build_rows() -> list[dict[str, str]]:
    rows = []
    for relation, definition in RELATIONS.items():
        for direction in ("into", "out"):
            for modality in ("actual", "possible"):
                for phase in ("instant", "begin", "end", "sample"):
                    cell_id = f"{relation}.{direction}.{modality}.{phase}"
                    if phase == "instant":
                        rows.append({
                            "cell_id": cell_id,
                            "relation": relation,
                            "direction": direction,
                            "modality": modality,
                            "phase": phase,
                            "status": "candidate-instant-default",
                            "role_signature": definition["signature"],
                            "projection": (
                                "actual-state" if modality == "actual"
                                else "planning/possible-state; never actual state or authority"
                            ),
                            "guard_candidate": definition["guards"],
                            "effect_candidate": definition[direction],
                            "refusal_candidate": definition["refusal"],
                            "evidence_candidate": definition["evidence"],
                            "example_shape": definition["example"],
                            "unresolved_issue": (
                                "Validate this relation/direction's exact effect and refusal details"
                                if relation != "to" or modality == "possible"
                                else "Pair identity and closed-boundary selection need domain policy"
                            ),
                            "source_basis": "12-codeable-unfolding-kernel-plan.md §4, §4.1",
                        })
                    else:
                        issue = (
                            "Sample has a candidate observation meaning, but this relation's "
                            "evidence, target time, and projection effect are not specified"
                            if phase == "sample"
                            else "Begin/end span identity, pairing, and interaction with into/out "
                            "are not specified"
                        )
                        rows.append({
                            "cell_id": cell_id,
                            "relation": relation,
                            "direction": direction,
                            "modality": modality,
                            "phase": phase,
                            "status": "unsupported-open",
                            "role_signature": definition["signature"],
                            "projection": "unresolved",
                            "guard_candidate": "unresolved",
                            "effect_candidate": "no state change in this probe",
                            "refusal_candidate": "candidate: UNSUPPORTED_PHASE; no state change",
                            "evidence_candidate": "unresolved; retain source evidence without promotion",
                            "example_shape": "unresolved",
                            "unresolved_issue": issue,
                            "source_basis": "12-codeable-unfolding-kernel-plan.md §4.1",
                        })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = build_rows()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(
        f"cells={len(rows)} candidate_instant_defaults="
        f"{sum(row['status'] == 'candidate-instant-default' for row in rows)} "
        f"unsupported_open={sum(row['status'] == 'unsupported-open' for row in rows)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
