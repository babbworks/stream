#!/usr/bin/env python3
"""Compare optional J1 staging and direct S1 promotion on the same Join.

Source basis: MAKE pipeline.release/regional_route.stage,
services.join.integration.stage, and assembly.promote.build_plan/apply_plan.
This remains a synthetic Stream-record composition probe.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "stage-promotion-composition-001"
OUT.mkdir(exist_ok=True)
POSITIONS = {int(r["coordinate"]): r for r in
             csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))}


def digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def nature(c):
    p = POSITIONS[c]
    return tuple(p[k] for k in ("frame_world", "sign_substance", "fact_possible",
                                 "self_other", "relation", "direction"))


def entry(path, seq, c, actor, subject, target, operands, evidence):
    return {"path": path, "sequence": seq, "coordinate": c,
            "candidate_name": POSITIONS[c]["proposed_name"], "nature": nature(c),
            "phase": "instant", "phase_status": "proposed", "actor": actor,
            "subject": subject, "target": target, "operands": operands,
            "evidence": evidence}


assert len(POSITIONS) == 128
for c, expected in {
    10: ("frame", "sign", "fact", "other", "is", "into"),
    12: ("frame", "sign", "fact", "other", "may", "into"),
    80: ("world", "sign", "possible", "self", "in", "into"),
    72: ("world", "sign", "fact", "other", "in", "into"),
    3: ("frame", "sign", "fact", "self", "is", "out of"),
}.items():
    assert nature(c) == expected, (c, nature(c))

join_id = "JN-EXAMPLE"
proposal_hash = digest({"join": join_id, "reviewed_proposal": "exact bytes v1"})
baseline = {"entities": "state-A", "events": "state-B"}
ordered_joins = [{"join": join_id, "proposal_sha256": proposal_hash}]
promotion_plan = digest({"start_state": baseline, "ordered_joins": ordered_joins,
                         "resolutions": {}, "unreviewed": False})
stage_authorization = digest({"proposal_sha256": proposal_hash,
                              "destination": "staged-bay-only"})
stage_receipt = digest({"authorization_sha256": stage_authorization,
                        "output_hashes": {"events.csv": "bay-output-hash"}})
promotion_id = "generated-only-after-store-commit"

# Direct S1 path: MAKE can promote the accepted Join without first creating c80.
direct = [
    entry("direct-S1", 1, 12, "principal:owner", "service:make-promote",
          "store-plan:" + promotion_plan,
          {"action": "promote", "plan_sha256": promotion_plan},
          {"start_state": baseline, "ordered_joins": ordered_joins,
           "stage_receipt_required": False}),
    entry("direct-S1", 2, 72, "service:make-promote", "join:" + join_id,
          "Store", {"action": "join"},
          {"proposal_sha256": proposal_hash, "plan_sha256": promotion_plan,
           "base_state": baseline, "promotion_id": promotion_id}),
    entry("direct-S1", 3, 3, "service:make-promote", "prior-store-standing:" + join_id,
          "new-store-standing:" + join_id, {"action": "supersede"},
          {"plan_sha256": promotion_plan, "promotion_id": promotion_id}),
]

# Staged path: J1 c10/c12/c80 is a separate review effect. Its authorization
# cannot stand in for the second c12 that authorizes production promotion.
with_staging = [
    entry("J1-plus-S1", 1, 10, "reviewer:owner", "join:" + join_id,
          "review-status", {"decision": "accept"}, {"proposal_sha256": proposal_hash}),
    entry("J1-plus-S1", 2, 12, "principal:owner", "service:join", "isolated-bay",
          {"action": "stage", "proposal_sha256": proposal_hash},
          {"destination": "staged-bay-only"}),
    entry("J1-plus-S1", 3, 80, "service:join", "join:" + join_id,
          "isolated-bay", {"action": "stage"},
          {"proposal_sha256": proposal_hash, "stage_receipt": stage_receipt,
           "production_store_changed": False}),
    entry("J1-plus-S1", 4, 12, "principal:owner", "service:make-promote",
          "store-plan:" + promotion_plan,
          {"action": "promote", "plan_sha256": promotion_plan},
          {"start_state": baseline, "ordered_joins": ordered_joins,
           "stage_receipt_required": False}),
    entry("J1-plus-S1", 5, 72, "service:make-promote", "join:" + join_id,
          "Store", {"action": "join"},
          {"proposal_sha256": proposal_hash, "plan_sha256": promotion_plan,
           "base_state": baseline, "promotion_id": promotion_id}),
    entry("J1-plus-S1", 6, 3, "service:make-promote", "prior-store-standing:" + join_id,
          "new-store-standing:" + join_id, {"action": "supersede"},
          {"plan_sha256": promotion_plan, "promotion_id": promotion_id}),
]

# Keep the production permission specifically (grantee is make-promote), then
# compare S1's coordinates, exact plan identity and payloads across paths.
direct_s1 = direct
staged_s1 = with_staging[3:]
def s1_signature(rows):
    return [(r["coordinate"], r["actor"], r["subject"], r["target"], r["operands"], r["evidence"])
            for r in rows]


assert s1_signature(direct_s1) == s1_signature(staged_s1)
assert [r["coordinate"] for r in with_staging[:3]] == [10, 12, 80]
assert with_staging[1]["target"] != with_staging[3]["subject"]
assert with_staging[2]["evidence"]["production_store_changed"] is False
assert all(r["phase"] == "instant" for r in direct + with_staging)
assert all(r["nature"] == nature(r["coordinate"]) for r in direct + with_staging)

results = {
    "experiment": "stage-promotion-composition-001",
    "status": "synthetic dual-path composition passed",
    "source_basis": ["MAKE pipeline.release/regional_route.stage",
                     "services.join.integration.stage",
                     "assembly.promote.build_plan/apply_plan"],
    "checks": {
        "direct_s1_needs_no_c80": [r["coordinate"] for r in direct] == [12, 72, 3],
        "optional_j1_stage_precedes_separate_s1_grant": [r["coordinate"] for r in with_staging] == [10, 12, 80, 12, 72, 3],
        "stage_grant_and_promotion_grant_are_distinct": with_staging[1]["subject"] == "service:join" and with_staging[3]["subject"] == "service:make-promote",
        "both_paths_share_same_s1_plan_and_effect_identity": s1_signature(direct_s1) == s1_signature(staged_s1),
        "stage_receipt_is_not_a_promotion_plan_input": with_staging[2]["evidence"]["stage_receipt"] != promotion_plan and with_staging[3]["evidence"]["stage_receipt_required"] is False,
        "c80_does_not_claim_production_membership": with_staging[2]["evidence"]["production_store_changed"] is False,
        "all_positions_retain_exact_full_nature_and_phase": all(r["nature"] == nature(r["coordinate"]) and r["phase"] == "instant" for r in direct + with_staging),
    },
    "identities": {"proposal_sha256": proposal_hash, "stage_authorization_sha256": stage_authorization,
                   "stage_receipt": stage_receipt, "promotion_plan_sha256": promotion_plan,
                   "promotion_id": promotion_id},
    "limits": "This combines source-grounded contracts in a synthetic trace; it does not run Join or Store promotion and does not claim c80 is required or routinely executed before promotion.",
}
assert all(results["checks"].values()), results
(OUT / "records.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in direct + with_staging), encoding="utf-8")
(OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, indent=2))
