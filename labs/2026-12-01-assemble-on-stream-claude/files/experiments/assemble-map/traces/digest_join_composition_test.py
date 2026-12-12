#!/usr/bin/env python3
"""Compose accepted Digest handoff with J1 staging authority and S1 boundary.

The model follows MAKE's documented Join request/propose/release contract.
It has no Store, Join-service, Stream Reader, or external side effects.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSITIONS = {int(row["coordinate"]): row for row in
             csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))}
OUT = ROOT / "digest-join-composition-001"
OUT.mkdir(exist_ok=True)


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def nature(c):
    row = POSITIONS[c]
    return (row["frame_world"], row["sign_substance"], row["fact_possible"],
            row["self_other"], row["relation"], row["direction"])


def row(identifier, coordinate, recorder, actor, subject_owner, subject, operands, evidence):
    phase_basis = {
        10: "proposed instant: a discrete factual claim; v0.1b §5.7 says is sets or withdraws",
        12: "proposed instant: a discrete grant; v0.1b §5.7 says may opens or closes a grant",
    }.get(coordinate, "not assessed")
    return {"id": identifier, "coordinate": coordinate,
            "candidate_name": POSITIONS[coordinate]["proposed_name"],
            "nature": nature(coordinate), "recorder": recorder,
            "phase": "instant", "phase_status": "proposed",
            "phase_basis": phase_basis,
            "actor": actor, "subject_owner": subject_owner, "subject": subject,
            "operands": operands, "evidence": evidence}


def grant_record_right(identifier, root, recorder, scope, action):
    if action != "record":
        raise ValueError("writer permission must include record")
    return row(identifier, 12, root, root, recorder, recorder,
               {"scope": scope, "action": "record"},
               {"granted_by": root, "for_actor": scope})


def require_record_rights(recorder, actor, log_id, grants, roots):
    if recorder not in roots and not any(
            g["subject"] == recorder and g["operands"]["scope"] == log_id
            and g["operands"]["action"] == "record" for g in grants):
        raise ValueError("709: recorder has no record right on this log")
    if recorder != actor and not any(
            g["subject"] == recorder and g["operands"]["scope"] == actor
            and g["operands"]["action"] == "record" for g in grants):
        raise ValueError("706: recorder has no record grant for this actor")


def accepted_digest_request(digest_id, dispatch_id, manifest_hash, result_hash,
                            digest_review, status):
    if status != "accepted":
        raise ValueError("digest must be accepted before Join")
    if digest_review.get("decision") != "accept" or digest_review.get("reviewed_sha256") != manifest_hash:
        raise ValueError("accepted review must bind the exact Digest manifest")
    return {"schema": 1, "digest": digest_id, "dispatch": dispatch_id,
            "digest_sha256": manifest_hash, "result_sha256": result_hash,
            "digest_review": digest_review, "mode": "propose-only",
            "record_approval": "Existing record review decisions remain required."}


def attest_join_proposal(proposal_id, proposal_hash, baseline_hash,
                         reviewer_actor, subject_owner, decision):
    if decision != "accept":
        raise ValueError("proposal must be accepted for staging")
    if reviewer_actor == subject_owner:
        raise ValueError("c10 requires an actor other than the proposal owner")
    return row("attest:" + proposal_id, 10, "service:make-writer", reviewer_actor,
               subject_owner,
               proposal_id, {"decision": decision},
               {"proposal_sha256": proposal_hash, "baseline_sha256": baseline_hash})


def grant_stage(proposal_id, proposal_hash, baseline_hash, granter, grantee,
                grantee_owner, action):
    if action != "stage" or grantee != grantee_owner:
        raise ValueError("c12 scope must name the stage grantee and stage action")
    # The c12 subject is the holder/grantee. O=other requires owner(s) != actor.
    if granter == grantee_owner:
        raise ValueError("c12 other-side grant requires a different grant actor")
    return row("grant-stage:" + proposal_id, 12, granter, granter, grantee_owner,
               grantee, {"scope": "proposal:" + proposal_hash,
                         "baseline_sha256": baseline_hash, "action": action},
               {"proposal_sha256": proposal_hash, "baseline_sha256": baseline_hash})


def stage(proposal_hash, baseline_hash, grant):
    if not grant or grant["coordinate"] != 12:
        raise ValueError("a separate c12 stage grant is required")
    operands = grant["operands"]
    if (operands["action"] != "stage" or operands["scope"] != "proposal:" + proposal_hash
            or operands["baseline_sha256"] != baseline_hash):
        raise ValueError("stage grant does not match exact proposal and baseline")
    return {"destination": "isolated-bay", "proposal_sha256": proposal_hash,
            "baseline_sha256": baseline_hash, "store_write": False}


def production_store_write(plan_hash, promotion_grant):
    # MAKE's S1 path consumes an accepted Join and exact Store plan; it does
    # not require the optional J1 bay receipt. Stage authority remains separate.
    if not promotion_grant or promotion_grant.get("action") != "promote-to-store":
        raise ValueError("production Store write requires a separate S1 grant")
    if promotion_grant.get("plan_sha256") != plan_hash:
        raise ValueError("S1 grant must bind the exact promotion plan")
    return True


require(len(POSITIONS) == 128, "fresh candidate table must contain 128 rows")
require(nature(10) == ("frame", "sign", "fact", "other", "is", "into"),
        "c10 must preserve all bit-defined axes")
require(nature(12) == ("frame", "sign", "fact", "other", "may", "into"),
        "c12 must preserve all bit-defined axes")

root = "principal:stream-root"
writer = "service:make-writer"
reviewer = "unix:test-host:4242:reviewer"
log_id = "log:genero"
root_set = {root}
write_log_grant = grant_record_right("grant-log-writer", root, writer,
                                     log_id, "record")
record_for_grant = grant_record_right("grant-writer-for-reviewer", root,
                                      writer, reviewer, "record")
recording_grants = [write_log_grant, record_for_grant]
require_record_rights(writer, reviewer, log_id, recording_grants, root_set)

digest_id = "digest:attempt-1"
dispatch_id = "dispatch:attempt-1"
manifest_hash = digest({"digest": digest_id, "result": "sha256:return-1"})
result_hash = "sha256:return-1"
digest_review = {"decision": "accept", "reviewer": "unix:test-host:4242:reviewer",
                 "reviewed_sha256": manifest_hash}
request = accepted_digest_request(digest_id, dispatch_id, manifest_hash,
                                  result_hash, digest_review, "accepted")
request_hash = digest(request)

# Join's proposal is exact, but its profile remains in-review. Its c10 review
# and c12 stage grant are separate from the Digest's earlier c10 candidate.
proposal = {"id": "join-proposal:1", "dispatch": dispatch_id,
            "digest": digest_id, "digest_sha256": manifest_hash,
            "request_sha256": request_hash,
            "proposal_sha256": "sha256:join-proposal-1",
            "baseline_sha256": "sha256:store-baseline-1",
            "state": "in-review", "planned_writes": 3}
proposal_claim = attest_join_proposal(
    proposal["id"], proposal["proposal_sha256"], proposal["baseline_sha256"],
    reviewer_actor="unix:test-host:4242:reviewer",
    subject_owner="service:join", decision="accept")
stage_grant = grant_stage(
    proposal["id"], proposal["proposal_sha256"], proposal["baseline_sha256"],
    granter="principal:owner", grantee="service:join",
    grantee_owner="service:join", action="stage")
stage_result = stage(proposal["proposal_sha256"], proposal["baseline_sha256"],
                     stage_grant)
promotion_plan_hash = "sha256:promotion-plan-1"
direct_promotion_authorized = production_store_write(
    promotion_plan_hash,
    {"action": "promote-to-store", "plan_sha256": promotion_plan_hash})

refusals = []
for label, call, expected in [
    ("unaccepted Digest", lambda: accepted_digest_request(
        digest_id, dispatch_id, manifest_hash, result_hash, digest_review, "rework"),
     "must be accepted"),
    ("stale reviewed Digest", lambda: accepted_digest_request(
        digest_id, dispatch_id, "sha256:changed", result_hash, digest_review, "accepted"),
     "exact Digest manifest"),
    ("missing J1 stage grant", lambda: stage(
        proposal["proposal_sha256"], proposal["baseline_sha256"], None),
     "separate c12"),
    ("wrong baseline in stage grant", lambda: stage(
        proposal["proposal_sha256"], "sha256:other-baseline", stage_grant),
     "does not match"),
    ("reuse stage grant for production", lambda: production_store_write(
        "plan:1", {"action": "stage", "stage_receipt": "stage-receipt:1"}),
     "separate S1 grant"),
    ("missing recorder log grant", lambda: require_record_rights(
        writer, reviewer, log_id, [record_for_grant], root_set),
     "709:"),
    ("missing record-for grant", lambda: require_record_rights(
        writer, reviewer, log_id, [write_log_grant], root_set),
     "706:"),
]:
    try:
        call()
    except ValueError as exc:
        require(expected in str(exc), f"{label}: unexpected refusal: {exc}")
        refusals.append({"case": label, "result": "refused", "reason": str(exc)})
    else:
        raise AssertionError(f"{label}: invalid transition was accepted")

# A successful c10+c12 J1 composition authorizes only an isolated bay stage.
# It carries no direct production Store write, no effect happens in this probe,
# and S1 needs another grant tied to the exact stage result.
records = [write_log_grant, record_for_grant, proposal_claim, stage_grant]
require(all(r["phase"] == "instant" and r["phase_status"] == "proposed"
            for r in records),
        "phase must remain a separate, explicitly proposed field")
(OUT / "records.jsonl").write_text("".join(
    json.dumps(item, sort_keys=True) + "\n" for item in records), encoding="utf-8")
summary = {
    "status": "candidate composition passed",
    "scope": "source-grounded synthetic contract; no MAKE, Join, Store, Reader, or Pack execution",
    "digest_join_request": request,
    "join_proposal": proposal,
    "positioned_composition": [
        {"coordinate": r["coordinate"], "candidate_name": r["candidate_name"],
         "nature": r["nature"], "subject": r["subject"], "operands": r["operands"],
         "evidence": r["evidence"]} for r in records],
    "stage_result": stage_result,
    "production_store_write": "not authorized or performed",
    "direct_s1_grant_shape_passes_without_stage_receipt": direct_promotion_authorized,
    "separate_s1_grant_required": True,
    "refusal_count": len(refusals), "refusals": refusals,
    "findings": [
        "Digest acceptance produces a hash-bound proposal-only Join request; it is not the later J1 proposal review.",
        "A non-root service recorder acting for the authenticated reviewer first needs separate c12 log-write (709) and record-for (706) authority.",
        "J1 c10 ATTEST and its c12 GRANT are distinct positions with their full bit-defined natures; the stage grant binds proposal and baseline hashes and is separate from the two recorder grants.",
        "J1 c12 permits only isolated-bay staging in this contract; production Store promotion is S1 and requires a separate c12 scope/grant bound to its plan, without requiring a stage receipt in MAKE's current path.",
        "The proposal's planned writes remain proposals; no writes are executed by this fixture.",
        "Phase is kept separate from F/S/M/O/R/D; discrete c10 claims and c12 grants carry proposed instant phase, not an assigned Stream implementation value."
    ]
}
(OUT / "results.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
print(f"PASS: Digest→proposal-only Join; J1 c10+c12; stage is separate from Store promotion; {len(refusals)} refusals")
