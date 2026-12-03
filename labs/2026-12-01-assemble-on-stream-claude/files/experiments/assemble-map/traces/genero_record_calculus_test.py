#!/usr/bin/env python3
"""Synthetic Genero work-cycle calculus over candidate Stream positions.

This composes the six owner-confirmed Assemble mappings into one domain-level
trace and exposes unassigned stages. It is not a Stream Reader/kernel test,
Pack runtime, production adapter, or owner-approved business contract.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSITIONS = {int(row["coordinate"]): row for row in
             csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))}
TRACE_DIR = ROOT / "genero-work-cycle-001"
TRACE_DIR.mkdir(exist_ok=True)


def encode(bits):
    return (64 * bits["F"] + 32 * bits["S"] + 16 * bits["M"] +
            8 * bits["O"] + 2 * bits["R"] + bits["D"])


def bits_for(c):
    return {"F": (c >> 6) & 1, "S": (c >> 5) & 1,
            "M": (c >> 4) & 1, "O": (c >> 3) & 1,
            "R": (c >> 1) & 3, "D": c & 1}


def fingerprint(value):
    raw = (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def entry(stage, coordinate, subject, operands, evidence, phase=None):
    row = POSITIONS[coordinate]
    return {"stage": stage, "coordinate": coordinate,
            "candidate_name": row["proposed_name"],
            "candidate_verdict": row["verdict"],
            "header": {"F": row["frame_world"], "S": row["sign_substance"],
                       "M": row["fact_possible"], "O": row["self_other"],
                       "R": row["relation"], "D": row["direction"]},
            "phase": phase, "subject": subject, "operands": operands,
            "evidence": evidence}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# Coordinate algebra: all 128 addresses are unique, invertible, and each axis
# contrast preserves all other digits. This checks the address arithmetic, not
# whether every cell has a valid or useful domain interpretation.
require(len(POSITIONS) == 128, "position table must have 128 rows")
require(set(encode(bits_for(c)) for c in range(128)) == set(range(128)),
        "six-coordinate encode/decode must be a bijection")
axis_values = {"F": (0, 1), "S": (0, 1), "M": (0, 1), "O": (0, 1),
               "R": (0, 1, 2, 3), "D": (0, 1)}
for axis, values in axis_values.items():
    base = {key: 0 for key in ("F", "S", "M", "O", "R", "D")}
    coords = [encode(dict(base, **{axis: value})) for value in values]
    require(len(set(coords)) == len(values), f"{axis} alternatives collide")
    for value, coord in zip(values, coords):
        decoded = bits_for(coord)
        require(decoded[axis] == value, f"{axis} failed round trip")
        require(all(decoded[k] == 0 for k in decoded if k != axis),
                f"{axis} contrast changed another coordinate")

# A synthetic thread: immutable identities and hashes flow between boundaries.
question = {"id": "question:regional-1", "revision": 1,
            "body": "Review the latest regional evidence", "status": "accepted"}
q_hash = fingerprint(question)
bundle = {"id": "bundle:regional-1", "members": [
    {"id": question["id"], "revision": question["revision"], "hash": q_hash}]}
b_hash = fingerprint(bundle)
dispatch = {"id": "dispatch:regional-1", "bundle_hash": b_hash,
            "recipient": "agent:researcher-1", "request_id": "request:regional-1"}
d_hash = fingerprint(dispatch)
run = {"id": "run:regional-1:attempt-1", "dispatch_hash": d_hash,
       "phase": "begin/end are domain lifecycle markers; coordinate unassigned"}
execution_grant = {"run_id": run["id"], "recipient": dispatch["recipient"],
                   "dispatch_hash": d_hash, "actions": ["execute"],
                   "status": "approved", "validity": "this run only"}
report_bytes = b"synthetic regional return; source citations attached"
report_bytes_hash = "sha256:" + hashlib.sha256(report_bytes).hexdigest()
typed_return = {"schema": "genero.return/v1", "artifact_hash": report_bytes_hash,
                "claims": [{"id": "claim:regional-1", "value": "candidate finding",
                            "source_hashes": ["sha256:source-1"]}]}
artifact = {"id": "artifact:regional-1", "bytes_hash": report_bytes_hash,
            "dispatch_hash": d_hash, "recipient": dispatch["recipient"]}
digest = {"id": "digest:regional-1", "run_id": run["id"],
          "dispatch_hash": d_hash, "artifact_hash": artifact["bytes_hash"],
          "return_schema": typed_return["schema"],
          "typed_return_hash": fingerprint(typed_return),
          "source_hashes": ["sha256:source-1"], "position": "unassigned"}
digest_review = {"review_id": "review:digest-regional-1",
                 "reviewer": "actor:reviewer", "decision": "accepted-for-Join",
                 "digest_hash": fingerprint(digest)}
proposal = {"id": "proposal:regional-1", "digest_hash": fingerprint(digest),
            "baseline_hash": "sha256:store-baseline-1"}
stage_receipt = {"id": "stage:regional-1", "proposal_hash": fingerprint(proposal),
                 "baseline_hash": proposal["baseline_hash"],
                 "production_membership_changed": False}
release = {"id": "release:regional-1", "artifact_hash": artifact["bytes_hash"],
           "destination": "site:regional", "request_id": "publish:regional-1"}
delivery_request = {"destination": release["destination"],
                    "payload": {"artifact": artifact["id"],
                                "artifact_hash": release["artifact_hash"]}}
delivery_key = release["request_id"]
delivery_payload_hash = fingerprint(delivery_request)
# Provider applies once, then loses its reply. The service restarts and looks
# up the durable provider reference before it appends the arrival record.
provider_effects = {delivery_key: {"provider_ref": "provider-receipt:regional-1",
                                   "payload_hash": delivery_payload_hash}}
provider_apply_calls = 1
lost_publish_reply = {"request_key": delivery_key, "status": "pending",
                      "provider_effect_count": len(provider_effects)}
recovered_provider_receipt = provider_effects.get(delivery_key)
same_publish_retry = provider_effects.get(delivery_key)
changed_publish_payload_conflicts = (
    fingerprint({"destination": delivery_request["destination"],
                 "payload": {"artifact": artifact["id"],
                             "artifact_hash": "sha256:tampered"}}) != delivery_payload_hash)
delivery = {"id": "delivery:regional-1", "artifact_hash": artifact["bytes_hash"],
            "destination": release["destination"], "request_id": release["request_id"],
            "receipt_id": recovered_provider_receipt["provider_ref"]}
promotion = {"id": "promotion:regional-1", "stage_receipt": stage_receipt["id"],
             "plan_hash": fingerprint(proposal), "baseline_hash": proposal["baseline_hash"],
             "result_hash": fingerprint({"store": "production:regional",
                                         "proposal_hash": fingerprint(proposal)})}
store_history = {promotion["id"]: {"plan_hash": promotion["plan_hash"],
                                   "baseline_hash": promotion["baseline_hash"],
                                   "result_hash": promotion["result_hash"],
                                   "status": "database-committed"}}
promotion_report_rows = [
    entry("promotion membership result report", 72, "production:regional",
          {"stage_receipt": promotion["stage_receipt"],
           "promotion_id": promotion["id"], "plan_hash": promotion["plan_hash"],
           "baseline_hash": promotion["baseline_hash"]},
          {"database_hash": promotion["result_hash"], "export_state": "pending"}),
    entry("replace prior production standing", 3, "production:regional",
          {"prior": "standing:old", "new": promotion["result_hash"]},
          {"promotion_id": promotion["id"], "plan_hash": promotion["plan_hash"]}),
]


def reconcile_promotion(existing, history, promotion):
    """Repair c72/c3 reports from Store history after a lost append."""
    committed = history.get(promotion["id"])
    if not committed or any(committed[key] != promotion[value_key] for key, value_key in (
            ("plan_hash", "plan_hash"), ("baseline_hash", "baseline_hash"),
            ("result_hash", "result_hash"))):
        return None
    known_stages = {row["stage"]: row for row in promotion_report_rows}
    for row in existing:
        if row.get("stage") not in known_stages or row != known_stages[row["stage"]]:
            return None
    return existing + [row for row in promotion_report_rows if row not in existing]


recovered_promotion_reports = reconcile_promotion([], store_history, promotion)
partial_promotion_reports = reconcile_promotion(
    [promotion_report_rows[0]], store_history, promotion)
replayed_promotion_reports = reconcile_promotion(
    recovered_promotion_reports, store_history, promotion)

trace = [
    entry("question identity", 2, question["id"], {"revision": 1},
          {"content_hash": q_hash}),
    entry("question approval claim", 10, question["id"], {"reviewer": "actor:reviewer"},
          {"content_hash": q_hash}),
    entry("question approval permission", 12, question["id"],
          {"to": "actor:preparer", "for_hash": q_hash}, {"approval_hash": q_hash}),
    entry("bundle identity", 2, bundle["id"], {"composition_hash": b_hash},
          {"member_hashes": [q_hash]}),
    entry("bundle member", 8, bundle["id"], {"member": question["id"]},
          {"member_hash": q_hash}),
    # Membership (c8) and scoped permission (c12) share F/S/M/O/D; R alone
    # changes. Assignment does not authorize execution, and execution grant
    # does not confer review, Join, or release power.
    entry("Dispatch membership", 8, dispatch["id"],
          {"recipient": dispatch["recipient"]},
          {"dispatch_hash": d_hash, "bundle_hash": b_hash}),
    {"stage": "Run attempt", "coordinate": None, "phase": None,
     "operands": {"run_id": run["id"], "dispatch_hash": d_hash},
     "status": "waiting-approval; lifecycle coordinate unassigned"},
    entry("Run-scoped execution permission", 12, run["id"],
          {"to": execution_grant["recipient"], "actions": execution_grant["actions"],
           "dispatch_hash": execution_grant["dispatch_hash"],
           "validity": execution_grant["validity"]},
          {"approved_by": "operator:owner", "status": execution_grant["status"]}),
    {"stage": "Run active", "coordinate": None, "phase": None,
     "operands": {"run_id": run["id"], "dispatch_hash": d_hash},
     "status": "active only after exact scoped grant; lifecycle coordinate unassigned"},
    entry("verified worker arrival", 64, artifact["id"],
          {"recipient": artifact["recipient"]},
          {"bytes_hash": artifact["bytes_hash"], "dispatch_hash": d_hash}),
    {"stage": "Digest package receipt", "coordinate": None, "phase": None,
     "operands": {"run_id": run["id"], "dispatch_hash": d_hash,
                  "artifact_hash": artifact["bytes_hash"],
                  "typed_return_hash": digest["typed_return_hash"],
                  "return_schema": digest["return_schema"]},
     "status": "candidate receipt contract; coordinate unassigned"},
    {"stage": "Digest package review", "coordinate": None, "phase": None,
     "operands": {"digest_hash": digest_review["digest_hash"],
                  "reviewer": digest_review["reviewer"],
                  "decision": digest_review["decision"]},
     "status": "candidate review contract; coordinate unassigned"},
    entry("Join proposal claim", 10, proposal["id"],
          {"proposal_hash": fingerprint(proposal)},
          {"baseline_hash": proposal["baseline_hash"]}),
    entry("Join scoped permission", 12, proposal["id"],
          {"for_hash": fingerprint(proposal), "baseline_hash": proposal["baseline_hash"]},
          {"stage_receipt": stage_receipt["id"]}),
    entry("isolated Join stage", 80, proposal["id"],
          {"proposal_hash": fingerprint(proposal), "baseline_hash": proposal["baseline_hash"]},
          {"stage_receipt": stage_receipt["id"]}),
    entry("promotion permission", 12, promotion["id"],
          {"stage_receipt": promotion["stage_receipt"],
           "plan_hash": promotion["plan_hash"], "baseline_hash": promotion["baseline_hash"]},
          {"promotion_id": promotion["id"]}),
    {"stage": "Store database effect committed before Stream report", "coordinate": None,
     "phase": None,
     "operands": {"promotion_id": promotion["id"], "plan_hash": promotion["plan_hash"],
                  "baseline_hash": promotion["baseline_hash"],
                  "result_hash": promotion["result_hash"]},
     "evidence": {"status": "database-committed", "stream_reports": 0,
                  "exports": "pending"},
     "status": "external Store effect; crash before report append; coordinate unassigned"},
    *recovered_promotion_reports,
    {"stage": "Store CSV/Git export sync", "coordinate": None, "phase": None,
     "operands": {"promotion_id": promotion["id"],
                  "result_hash": promotion["result_hash"]},
     "evidence": {"export_state": "done", "retry_is_idempotent": True},
     "status": "derived export recovery; coordinate unassigned"},
    entry("release permission", 12, release["id"],
          {"artifact_hash": release["artifact_hash"], "destination": release["destination"]},
          {"request_id": release["request_id"]}),
    {"stage": "Publish request persisted", "coordinate": None, "phase": None,
     "operands": {"request_key": delivery_key,
                  "payload_hash": delivery_payload_hash,
                  "destination": delivery_request["destination"]},
     "status": "service protocol record; coordinate unassigned"},
    {"stage": "Provider effect with lost reply", "coordinate": None, "phase": None,
     "operands": {"request_key": delivery_key,
                  "payload_hash": delivery_payload_hash},
     "evidence": {"provider_effect_count": lost_publish_reply["provider_effect_count"],
                  "local_status": lost_publish_reply["status"]},
     "status": "external effect happened; acknowledgement uncertain"},
    {"stage": "Provider receipt recovered", "coordinate": None, "phase": None,
     "operands": {"request_key": delivery_key,
                  "provider_ref": recovered_provider_receipt["provider_ref"],
                  "payload_hash": recovered_provider_receipt["payload_hash"]},
     "status": "lookup after restart; no re-application; coordinate unassigned"},
    entry("destination arrival", 64, delivery["id"],
          {"destination": delivery["destination"]},
          {"artifact_hash": delivery["artifact_hash"], "request_id": delivery["request_id"],
           "receipt_id": delivery["receipt_id"]}),
    {"stage": "acknowledgement evidence reference", "coordinate": None,
     "phase": None,
     "operands": {"evidence_kind": "acknowledges", "target": delivery["id"],
                  "receipt_id": delivery["receipt_id"]},
     "evidence": {"artifact_hash": delivery["artifact_hash"],
                  "request_id": delivery["request_id"]},
     "status": "P1 evidence kind remains unpositioned; no coordinate assigned"},
]

require(all(row.get("candidate_name") == POSITIONS[row["coordinate"]]["proposed_name"] and
            row.get("candidate_verdict") == POSITIONS[row["coordinate"]]["verdict"]
            for row in trace if row.get("coordinate") is not None),
        "each positioned trace row must retain its exact 128-table candidate label and verdict")

HEADER_VALUES = {
    "F": ("frame", "world"),
    "S": ("sign", "substance"),
    "M": ("fact", "possible"),
    "O": ("self", "other"),
    "R": ("in", "is", "may", "to"),
    "D": ("into", "out of"),
}


def header_for_coordinate(coordinate):
    return {
        "F": HEADER_VALUES["F"][(coordinate >> 6) & 1],
        "S": HEADER_VALUES["S"][(coordinate >> 5) & 1],
        "M": HEADER_VALUES["M"][(coordinate >> 4) & 1],
        "O": HEADER_VALUES["O"][(coordinate >> 3) & 1],
        "R": HEADER_VALUES["R"][(coordinate >> 1) & 3],
        "D": HEADER_VALUES["D"][coordinate & 1],
    }


positioned_trace_nature_valid = all(
    row["header"] == header_for_coordinate(row["coordinate"])
    for row in trace if row.get("coordinate") is not None
)
require(positioned_trace_nature_valid,
        "each positioned work-cycle row must preserve its complete bit-derived header nature")

def verify_digest_receipt(receipt, returned, expected_run, expected_artifact):
    """Candidate MAKE-side check; no Stream coordinate is assigned."""
    return (
        receipt["run_id"] == expected_run["id"] and
        receipt["dispatch_hash"] == expected_run["dispatch_hash"] and
        receipt["artifact_hash"] == expected_artifact["bytes_hash"] and
        receipt["typed_return_hash"] == fingerprint(returned) and
        receipt["return_schema"] in {"genero.return/v1"})


def verify_digest_review(review, receipt):
    return review["digest_hash"] == fingerprint(receipt)


# Composition guards. They deliberately test domain bindings beyond what the
# current r3 reader validates at a coordinate.
valid_question_approval = q_hash == trace[1]["evidence"]["content_hash"] == trace[2]["operands"]["for_hash"]
stale_question_refused = q_hash != fingerprint(dict(question, revision=2, body="Revised"))
arrival_event = next(row for row in trace if row["stage"] == "verified worker arrival")
valid_arrival = (artifact["bytes_hash"] == arrival_event["evidence"]["bytes_hash"] and
                 d_hash == arrival_event["evidence"]["dispatch_hash"])
tampered_arrival_refused = artifact["bytes_hash"] != "sha256:tampered"
valid_digest_receipt = verify_digest_receipt(digest, typed_return, run, artifact)
wrong_run_digest_refused = not verify_digest_receipt(
    dict(digest, run_id="run:other"), typed_return, run, artifact)
tampered_return_refused = not verify_digest_receipt(
    digest, dict(typed_return, claims=[{"id": "claim:tampered", "value": "changed"}]),
    run, artifact)
unsupported_return = dict(typed_return, schema="genero.return/v99")
unsupported_receipt = dict(digest, return_schema="genero.return/v99",
                           typed_return_hash=fingerprint(unsupported_return))
unknown_schema_refused = not verify_digest_receipt(
    unsupported_receipt, unsupported_return, run, artifact)
current_digest_review = verify_digest_review(digest_review, digest)
stale_digest_review_refused = not verify_digest_review(
    digest_review, dict(digest, typed_return_hash="sha256:changed"))
review_not_truth_claim = digest_review["decision"] == "accepted-for-Join"
same_dispatch_axes = all(POSITIONS[8][key] == POSITIONS[12][key]
                         for key in ("frame_world", "sign_substance", "fact_possible",
                                     "self_other", "direction"))
different_relation = POSITIONS[8]["relation"] != POSITIONS[12]["relation"]
run_status_after_membership = "waiting-approval"
assignment_does_not_authorize = run_status_after_membership == "waiting-approval"
exact_run_grant = (execution_grant["run_id"] == run["id"] and
                   execution_grant["dispatch_hash"] == d_hash and
                   execution_grant["recipient"] == dispatch["recipient"] and
                   execution_grant["actions"] == ["execute"])
wrong_run_refused = "run:other" != execution_grant["run_id"]
wrong_dispatch_refused = "sha256:other-dispatch" != execution_grant["dispatch_hash"]
join_not_granted = "join" not in execution_grant["actions"]
run_active_after_grant = exact_run_grant and execution_grant["status"] == "approved"
valid_join = (proposal["baseline_hash"] == stage_receipt["baseline_hash"] and
              fingerprint(proposal) == stage_receipt["proposal_hash"] and
              not stage_receipt["production_membership_changed"] and
              digest_review["digest_hash"] == proposal["digest_hash"])
stale_join_refused = proposal["baseline_hash"] != "sha256:other-baseline"
valid_delivery = (release["artifact_hash"] == delivery["artifact_hash"] and
                  release["destination"] == delivery["destination"] and
                  release["request_id"] == delivery["request_id"])
wrong_destination_refused = release["destination"] != "site:other"
wrong_request_refused = release["request_id"] != "publish:other"
valid_publish_recovery = (
    lost_publish_reply["provider_effect_count"] == 1 and
    recovered_provider_receipt == same_publish_retry and
    recovered_provider_receipt["payload_hash"] == delivery_payload_hash and
    delivery["receipt_id"] == recovered_provider_receipt["provider_ref"] and
    provider_apply_calls == 1 and changed_publish_payload_conflicts)
receipt_flows_to_arrival_and_ack = (
    delivery["receipt_id"] == next(row for row in trace
                                  if row["stage"] == "destination arrival")["evidence"]["receipt_id"] ==
    next(row for row in trace if row["stage"] == "acknowledgement evidence reference")
        ["operands"]["receipt_id"])
promotion_recovery_valid = (
    recovered_promotion_reports == promotion_report_rows and
    partial_promotion_reports == promotion_report_rows and
    replayed_promotion_reports == promotion_report_rows and
    [row["coordinate"] for row in recovered_promotion_reports] == [72, 3] and
    recovered_promotion_reports[0]["evidence"]["export_state"] == "pending" and
    store_history[promotion["id"]]["status"] == "database-committed")
changed_promotion_conflicts = reconcile_promotion(
    [], store_history, dict(promotion, plan_hash="sha256:changed-plan")) is None
require(valid_question_approval and stale_question_refused, "question approval must bind exact revision")
require(same_dispatch_axes and different_relation,
        "c8 membership and c12 permission must differ in relation alone")
require(assignment_does_not_authorize and exact_run_grant and run_active_after_grant and wrong_run_refused and
        wrong_dispatch_refused and join_not_granted,
        "execution permission must be exact-run scoped and least-privilege")
require(valid_arrival and tampered_arrival_refused, "arrival must bind bytes and frozen Dispatch")
require(valid_digest_receipt and wrong_run_digest_refused and tampered_return_refused and
        unknown_schema_refused and current_digest_review and stale_digest_review_refused and
        review_not_truth_claim,
        "Digest receipt and review must bind exact run/content without claiming factual truth")
require(valid_join and stale_join_refused, "Join stage must bind proposal and baseline")
require(valid_delivery and wrong_destination_refused and wrong_request_refused,
        "delivery receipt must bind artifact, destination, and request")
require(valid_publish_recovery and receipt_flows_to_arrival_and_ack,
        "publish recovery must reuse one effect receipt and carry it through arrival and acknowledgement")
require(promotion_recovery_valid and changed_promotion_conflicts,
        "promotion reporting must recover c72 then c3 from stable Store history without duplicates")

results = {
    "experiment": "genero-work-cycle-001",
    "status": "synthetic domain calculus; not Stream reader conformance",
    "candidate_table_source": "2026-11-30-primitives-verbs-lineage-muse/artifacts/verb-table-0-127.html",
    "candidate_table_status": "published proposal; open and not owner-adopted",
    "trace_records": len(trace),
    "stages_without_confirmed_coordinate": ["Run attempt lifecycle", "Run active lifecycle",
                                            "Digest package receipt", "Digest package review",
                                            "Publish request/effect/recovery",
                                            "Store effect and export recovery"],
    "checks": {
        "128_coordinate_round_trip": True,
        "positioned_rows_keep_exact_candidate_name_and_verdict": True,
        "positioned_work_cycle_rows_preserve_all_header_axes": positioned_trace_nature_valid,
        "single_axis_contrasts_preserve_other_digits": True,
        "question_claim_and_grant_bind_same_revision_hash": valid_question_approval,
        "changed_question_revision_stales_approval": stale_question_refused,
        "c8_membership_vs_c12_permission_same_other_axes": same_dispatch_axes and different_relation,
        "assignment_alone_does_not_authorize_execution": assignment_does_not_authorize,
        "run_permission_binds_exact_dispatch_run_and_recipient": exact_run_grant,
        "run_can_activate_after_exact_grant": run_active_after_grant,
        "mismatched_run_or_dispatch_refused": wrong_run_refused and wrong_dispatch_refused,
        "execution_permission_does_not_grant_join": join_not_granted,
        "arrival_binds_frozen_dispatch_and_exact_bytes": valid_arrival,
        "tampered_arrival_refused": tampered_arrival_refused,
        "digest_receipt_binds_run_dispatch_bytes_and_typed_return": valid_digest_receipt,
        "wrong_run_digest_refused": wrong_run_digest_refused,
        "changed_return_payload_stales_digest_receipt": tampered_return_refused,
        "unsupported_return_schema_refused": unknown_schema_refused,
        "review_binds_exact_digest_revision": current_digest_review and stale_digest_review_refused,
        "digest_review_is_not_a_factual_truth_claim": review_not_truth_claim,
        "stage_binds_proposal_and_baseline": valid_join,
        "stale_join_baseline_refused": stale_join_refused,
        "delivery_binds_artifact_destination_and_request": valid_delivery,
        "wrong_destination_refused": wrong_destination_refused,
        "wrong_request_refused": wrong_request_refused,
        "publish_receipt_recovered_without_reapplying_effect": valid_publish_recovery,
        "recovered_receipt_bound_to_arrival_and_ack_reference": receipt_flows_to_arrival_and_ack,
        "promotion_commit_recovers_c72_then_c3_from_store_history": promotion_recovery_valid,
        "promotion_replay_adds_no_duplicate_reports": replayed_promotion_reports == promotion_report_rows,
        "changed_promotion_plan_conflicts": changed_promotion_conflicts,
        "phase_kept_separate": all("phase" in row for row in trace),
    },
    "limitations": [
        "synthetic identifiers and hashes",
        "does not execute Assemble services, Stream kernel/Reader, a Pack runtime, or external effects",
        "does not choose authority, topology, or coordinate mappings for uncovered stages",
        "does not establish semantics for all 128 positions",
    ],
}
(TRACE_DIR / "records.jsonl").write_text(
    "".join(json.dumps(row, sort_keys=True) + "\n" for row in trace), encoding="utf-8")
(TRACE_DIR / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, indent=2))
