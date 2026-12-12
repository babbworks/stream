#!/usr/bin/env python3
"""Model exact Join-stage authorization, atomic exposure, and recovery.

Source basis: MAKE pipeline.release, regional_route.stage, and
services/join/integration.stage. This is a synthetic contract probe; it does
not invoke MAKE, a Join service, a Stream Reader, or live data.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "join-stage-recovery-001"
OUT.mkdir(exist_ok=True)
POSITIONS = {int(r["coordinate"]): r for r in
             csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))}


def sha(value):
    raw = value if isinstance(value, bytes) else json.dumps(
        value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def nature(c):
    p = POSITIONS[c]
    return tuple(p[k] for k in ("frame_world", "sign_substance", "fact_possible",
                                 "self_other", "relation", "direction"))


def record(c, actor, subject, target, evidence):
    return {"coordinate": c, "candidate_name": POSITIONS[c]["proposed_name"],
            "nature": nature(c), "phase": "instant", "phase_status": "proposed",
            "actor": actor, "subject": subject, "target": target,
            "evidence": evidence}


assert len(POSITIONS) == 128
assert nature(10) == ("frame", "sign", "fact", "other", "is", "into")
assert nature(12) == ("frame", "sign", "fact", "other", "may", "into")
assert nature(80) == ("world", "sign", "possible", "self", "in", "into")

actor = "service:join"
proposal = {"id": "join:exact-1", "bytes": "proposal bytes v1",
            "source_workspace": {"events.csv": "before-A"},
            "writes": {"events.csv": "after-A"}}
proposal_hash = sha({k: proposal[k] for k in ("id", "source_workspace", "writes")})
source_hash = sha(proposal["source_workspace"])
review = {"decision": "accept", "reviewer": "reviewer:owner",
          "reviewed_sha256": proposal_hash}
authorization = {"schema": 1, "join": proposal["id"], "proposal_sha256": proposal_hash,
                 "source_hashes": source_hash, "review": review,
                 "destination": "staged-bay-only"}
auth_hash = sha(authorization)
grant = {"coordinate": 12, "action": "stage", "proposal_sha256": proposal_hash,
         "source_hashes": source_hash, "grantee": actor}
attestation = record(10, "reviewer:owner", proposal["id"], "review-status",
                     {"decision": "accept", "proposal_sha256": proposal_hash})
grant_row = record(12, "principal:owner", actor, "isolated-bay",
                   {"action": "stage", "proposal_sha256": proposal_hash,
                    "source_hashes": source_hash})

# The native route re-derives the authorization and writes it once before
# invoking the Join service. The service then exposes only a complete tree.
visible_bays = {}
records = [attestation, grant_row]


def stage(proposal_value, auth_value, grant_value, current_source, *,
          interrupted_before_rename=False, interrupted_after_rename=False):
    current_proposal_hash = sha({k: proposal_value[k] for k in ("id", "source_workspace", "writes")})
    current_auth_hash = sha(auth_value)
    if (auth_value.get("destination") != "staged-bay-only"
            or auth_value.get("review", {}).get("decision") != "accept"
            or auth_value.get("review", {}).get("reviewed_sha256") != current_proposal_hash
            or auth_value.get("proposal_sha256") != current_proposal_hash):
        return "refused-exact-review"
    if (grant_value.get("coordinate") != 12 or grant_value.get("action") != "stage"
            or grant_value.get("proposal_sha256") != current_proposal_hash
            or grant_value.get("source_hashes") != auth_value.get("source_hashes")):
        return "refused-stage-grant-scope"
    if auth_value.get("source_hashes") != current_source:
        return "refused-changed-source"

    prior = visible_bays.get(proposal_value["id"])
    if prior:
        if prior["authorization_sha256"] != current_auth_hash:
            return "refused-different-authorization-at-destination"
        if prior["output_sha256"] != sha(proposal_value["writes"]):
            return "refused-staged-bytes-changed"
        return "replayed-same-bay"

    if interrupted_before_rename:
        return "interrupted-unexposed-temp-cleaned"
    receipt = {"join": proposal_value["id"], "authorization_sha256": current_auth_hash,
               "proposal_sha256": current_proposal_hash,
               "output_sha256": sha(proposal_value["writes"]),
               "state": "staged; production merge remains separate"}
    visible_bays[proposal_value["id"]] = receipt
    records.append(record(80, actor, proposal_value["id"], "isolated-bay",
                          {**receipt, "production_store_changed": False}))
    if interrupted_after_rename:
        return "interrupted-after-rename-before-route-return"
    return "staged"


def routed_stage(proposal_value, auth_value, grant_value, current_source, **fault):
    """Model regional_route.stage + pipeline.release(write_once) + Join stage."""
    expected_proposal_hash = sha({k: proposal_value[k] for k in ("id", "source_workspace", "writes")})
    expected = {"schema": 1, "join": proposal_value["id"],
                "proposal_sha256": expected_proposal_hash,
                "source_hashes": source_hash,
                "review": {"decision": "accept", "reviewer": "reviewer:owner",
                           "reviewed_sha256": expected_proposal_hash},
                "destination": "staged-bay-only"}
    # release(..., apply=False) derives this authorization from the immutable
    # native review; write_once refuses a pre-existing different artifact.
    if auth_value != expected:
        return "refused-native-authorization-mismatch"
    return stage(proposal_value, auth_value, grant_value, current_source, **fault)


pre_rename = routed_stage(proposal, authorization, grant, source_hash,
                          interrupted_before_rename=True)
assert pre_rename == "interrupted-unexposed-temp-cleaned"
assert proposal["id"] not in visible_bays
assert not any(r["coordinate"] == 80 for r in records)

changed_workspace = {"events.csv": "changed-after-review"}
changed_source_result = routed_stage(proposal, authorization, grant, sha(changed_workspace))
assert changed_source_result == "refused-changed-source"
assert proposal["id"] not in visible_bays

post_rename = routed_stage(proposal, authorization, grant, source_hash,
                           interrupted_after_rename=True)
assert post_rename == "interrupted-after-rename-before-route-return"
assert proposal["id"] in visible_bays

replay = routed_stage(proposal, authorization, grant, source_hash)
assert replay == "replayed-same-bay"
assert sum(r["coordinate"] == 80 for r in records) == 1

changed_auth = {**authorization, "review": {**review, "reviewer": "reviewer:other"}}
wrong_auth = routed_stage(proposal, changed_auth, grant, source_hash)
assert wrong_auth == "refused-native-authorization-mismatch"

tampered_proposal = {**proposal, "writes": {"events.csv": "tampered"}}
tampered = stage(tampered_proposal, authorization, grant, source_hash)
assert tampered == "refused-exact-review"

assert len(records) == 3
assert all(r["phase"] == "instant" and r["phase_status"] == "proposed" for r in records)
results = {
    "experiment": "join-stage-recovery-001",
    "status": "synthetic source-grounded contract probe passed",
    "source_basis": ["MAKE assembly.pipeline.release", "assembly.regional_route.stage",
                     "services.join.integration.stage"],
    "checks": {
        "pre_rename_interruption_leaves_no_visible_bay_or_stage_record": pre_rename == "interrupted-unexposed-temp-cleaned",
        "changed_source_after_review_is_refused_without_effect": changed_source_result == "refused-changed-source",
        "post_rename_interruption_leaves_receipted_bay": post_rename == "interrupted-after-rename-before-route-return",
        "exact_retry_recovers_existing_bay_without_duplicate_stage": replay == "replayed-same-bay" and sum(r["coordinate"] == 80 for r in records) == 1,
        "changed_authorization_refused_by_native_release_write_once": wrong_auth == "refused-native-authorization-mismatch",
        "proposal_byte_change_breaks_review_hash": tampered == "refused-exact-review",
        "full_candidate_natures_retained": [r["nature"] for r in records] == [nature(10), nature(12), nature(80)],
        "phase_kept_separate": all(r["phase"] == "instant" for r in records),
        "stage_has_no_production_store_effect": not visible_bays[proposal["id"]].get("production_store_changed", False),
    },
    "observed_model": {"attempt_results": [pre_rename, changed_source_result, post_rename, replay, wrong_auth, tampered],
                       "visible_bay_count": len(visible_bays), "positioned_record_count": len(records)},
    "limits": "The probe models route/service contracts from source; it does not execute MAKE or fault-inject filesystem operations. Python cleanup after an ordinary exception is modeled; SIGKILL cleanup of an orphaned temp directory is unspecified.",
}
assert all(results["checks"].values()), results
(OUT / "records.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in records), encoding="utf-8")
(OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, indent=2))
