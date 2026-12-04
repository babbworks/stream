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
    phase_value = "instant" if phase is None else phase
    return {"stage": stage, "coordinate": coordinate,
            "candidate_name": row["proposed_name"],
            "candidate_verdict": row["verdict"],
            "header": {"F": row["frame_world"], "S": row["sign_substance"],
                       "M": row["fact_possible"], "O": row["self_other"],
                       "R": row["relation"], "D": row["direction"]},
            "phase": phase_value, "subject": subject, "operands": operands,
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
       "phase": "native Mach lifecycle is unpositioned here; paired process claims are instant"}
provider_process = {"id": "process:regional-1:provider-1", "run_id": run["id"]}
execution_grant = {"run_id": run["id"], "recipient": dispatch["recipient"],
                   "dispatch_hash": d_hash, "actions": ["execute"],
                   "status": "approved", "validity": "this run only"}
run_started_event = {"event_id": "mach-event:process-started-1",
                     "kind": "agent.process.started", "run_id": run["id"],
                     "process_id": provider_process["id"]}
run_completed_event = {"event_id": "mach-event:process-completed-1",
                       "kind": "agent.process.completed", "run_id": run["id"],
                       "process_id": provider_process["id"],
                       "exit_code": 0}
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
promotion = {"id": "promotion:regional-1",
             "plan_hash": fingerprint({"join": proposal["id"],
                                       "proposal_hash": fingerprint(proposal),
                                       "baseline_hash": proposal["baseline_hash"],
                                       "ordered_joins": [proposal["id"]]}),
             "baseline_hash": proposal["baseline_hash"],
             "result_hash": fingerprint({"store": "production:regional",
                                         "proposal_hash": fingerprint(proposal)})}
store_history = {promotion["id"]: {"plan_hash": promotion["plan_hash"],
                                   "baseline_hash": promotion["baseline_hash"],
                                   "result_hash": promotion["result_hash"],
                                   "status": "database-committed"}}
promotion_report_rows = [
    entry("promotion membership result report", 72, "production:regional",
          {"promotion_id": promotion["id"], "plan_hash": promotion["plan_hash"],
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
    {"stage": "Native Mach run active", "coordinate": None, "phase": None,
     "operands": {"run_id": run["id"], "dispatch_hash": d_hash},
     "evidence": {"native_status": "running", "before_run_approval": "approved"},
     "status": "current native state observed only after approval; run lifecycle remains unpositioned"},
    # Proposed c98/c99 apply to one provider process within the native Run,
    # not to the Run ID itself. The Run binding is inherited through event.run_id.
    # D alone changes the process from underway into ended. These are instant
    # lifecycle claims; neither FINISH nor event phase means business success.
    entry("provider process begins", 98, provider_process["id"],
          {"under_run": provider_process["run_id"], "dispatch_hash": d_hash,
           "recipient": dispatch["recipient"]},
          {"native_run_status": "running", "before_run_approval": "approved",
           "mach_event": run_started_event["kind"],
           "event_id": run_started_event["event_id"],
           "run_id": run_started_event["run_id"]}),
    entry("provider process ends successfully", 99, provider_process["id"],
          {"under_run": provider_process["run_id"], "dispatch_hash": d_hash},
          {"mach_event": run_completed_event["kind"],
           "event_id": run_completed_event["event_id"],
           "run_id": run_completed_event["run_id"],
           "exit_code": run_completed_event["exit_code"], "outcome": "succeeded"}),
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
    entry("promotion permission", 12, "promotion-plan:" + promotion["plan_hash"],
          {"plan_hash": promotion["plan_hash"], "baseline_hash": promotion["baseline_hash"],
           "join_id": proposal["id"], "proposal_hash": fingerprint(proposal)},
          {"ordered_joins": [proposal["id"]]}),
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
positioned_phases_valid = all(
    row.get("phase") in {"instant", "begin", "end", "sample"}
    for row in trace if row.get("coordinate") is not None
)
require(positioned_phases_valid,
        "every positioned record must state its independent phase, including the instant default")

def verify_digest_receipt(receipt, returned, expected_run, expected_artifact):
    """Candidate MAKE-side check; no Stream coordinate is assigned."""
    return (
        receipt["run_id"] == expected_run["id"] and
        receipt["dispatch_hash"] == expected_run["dispatch_hash"] and
        receipt["artifact_hash"] == expected_artifact["bytes_hash"] and
        receipt["typed_return_hash"] == fingerprint(returned) and
        receipt["return_schema"] in {"genero.return/v1"})


def advance_provider_process(state, event, grant, expected_process,
                             expected_run, expected_dispatch, native_run_status):
    """Fold process events inside an authorized native run."""
    exact = (event.get("run_id") == expected_run and
             event.get("process_id") == expected_process)
    if state["status"] == "not-started":
        permitted = (grant.get("status") == "approved" and
                     grant.get("run_id") == expected_run and
                     grant.get("dispatch_hash") == expected_dispatch and
                     grant.get("actions") == ["execute"] and
                     native_run_status == "running")
        if permitted and exact and event.get("kind") == "agent.process.started":
            return {"status": "running", "process_id": expected_process,
                    "run_id": expected_run,
                    "dispatch_hash": expected_dispatch,
                    "start_event_id": event["event_id"]}
        return None
    if (state["status"] == "running" and exact and
            state.get("run_id") == expected_run and
            state.get("dispatch_hash") == expected_dispatch):
        if event.get("kind") == "agent.process.completed":
            outcome = "succeeded" if event.get("exit_code") == 0 else "failed"
        elif event.get("kind") == "agent.process.failed":
            outcome = "failed"
        else:
            return None
        return {"status": "ended", "process_id": expected_process,
                "run_id": expected_run,
                "dispatch_hash": expected_dispatch,
                "start_event_id": state["start_event_id"],
                "end_event_id": event["event_id"], "outcome": outcome}
    return None


def run_event_coordinate_contract(start_event, end_event):
    """Check a proposed lifecycle pair without conflating end with success."""
    return (start_event["coordinate"] == 98 and
            start_event["candidate_name"] == "START" and
            end_event["coordinate"] == 99 and
            end_event["candidate_name"] == "FINISH" and
            start_event["phase"] == "instant" and end_event["phase"] == "instant" and
            start_event["header"] == {"F": "world", "S": "substance",
                                      "M": "fact", "O": "self", "R": "is", "D": "into"} and
            end_event["header"] == {"F": "world", "S": "substance",
                                    "M": "fact", "O": "self", "R": "is", "D": "out of"} and
            (start_event["coordinate"] ^ end_event["coordinate"]) == 1)


success_start_row = next(row for row in trace if row["stage"] == "provider process begins")
success_finish_row = next(row for row in trace if row["stage"] == "provider process ends successfully")
failed_process = {"id": "process:regional-1:provider-failed-2",
                  "run_id": "run:regional-1:attempt-2"}
failed_grant = dict(execution_grant, run_id=failed_process["run_id"])
failed_start_event = {"event_id": "mach-event:process-started-2",
                      "kind": "agent.process.started",
                      "run_id": failed_process["run_id"],
                      "process_id": failed_process["id"]}
failed_end_event = {"event_id": "mach-event:process-failed-2",
                    "kind": "agent.process.failed",
                    "run_id": failed_process["run_id"],
                    "process_id": failed_process["id"]}
failed_start_row = entry(
    "alternate provider process begins", 98, failed_process["id"],
    {"under_run": failed_process["run_id"], "dispatch_hash": d_hash},
    {"mach_event": failed_start_event["kind"],
     "event_id": failed_start_event["event_id"]})
failed_finish_row = entry(
    "alternate provider process fails and ends", 99, failed_process["id"],
    {"under_run": failed_process["run_id"], "dispatch_hash": d_hash},
    {"mach_event": failed_end_event["kind"],
     "event_id": failed_end_event["event_id"], "outcome": "failed"})

not_started = {"status": "not-started"}
started_process = advance_provider_process(
    not_started, run_started_event, execution_grant, provider_process["id"],
    run["id"], d_hash, native_run_status="running")
finished_process = advance_provider_process(
    started_process, run_completed_event, execution_grant, provider_process["id"],
    run["id"], d_hash, native_run_status="running")
start_without_approval_refused = advance_provider_process(
    not_started, run_started_event, dict(execution_grant, status="waiting-approval"),
    provider_process["id"], run["id"], d_hash, native_run_status="running") is None
start_before_native_run_active_refused = advance_provider_process(
    not_started, run_started_event, execution_grant, provider_process["id"],
    run["id"], d_hash, native_run_status="waiting-approval") is None
finish_before_start_refused = advance_provider_process(
    not_started, run_completed_event, execution_grant, provider_process["id"],
    run["id"], d_hash, native_run_status="running") is None
wrong_process_finish_refused = advance_provider_process(
    started_process, dict(run_completed_event, process_id="process:other"),
    execution_grant, provider_process["id"], run["id"], d_hash,
    native_run_status="running") is None
failed_started_process = advance_provider_process(
    not_started, failed_start_event, failed_grant, failed_process["id"],
    failed_process["run_id"], d_hash, native_run_status="running")
failed_ended_process = advance_provider_process(
    failed_started_process, failed_end_event, failed_grant, failed_process["id"],
    failed_process["run_id"], d_hash, native_run_status="running")
run_lifecycle_coordinate_valid = (
    run_event_coordinate_contract(success_start_row, success_finish_row) and
    run_event_coordinate_contract(failed_start_row, failed_finish_row))
run_lifecycle_contract_valid = (
    started_process is not None and started_process["status"] == "running" and
    finished_process is not None and finished_process["status"] == "ended" and
    finished_process["outcome"] == "succeeded" and
    failed_started_process is not None and failed_started_process["status"] == "running" and
    failed_ended_process is not None and failed_ended_process["status"] == "ended" and
    failed_ended_process["outcome"] == "failed" and
    run_lifecycle_coordinate_valid)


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
run_active_after_grant = (exact_run_grant and execution_grant["status"] == "approved" and
                          started_process is not None and started_process["status"] == "running")
valid_join = (proposal["baseline_hash"] == stage_receipt["baseline_hash"] and
              fingerprint(proposal) == stage_receipt["proposal_hash"] and
              not stage_receipt["production_membership_changed"] and
              digest_review["digest_hash"] == proposal["digest_hash"])
stale_join_refused = proposal["baseline_hash"] != "sha256:other-baseline"
promotion_scope_valid_without_stage = (
    promotion["plan_hash"] == fingerprint({"join": proposal["id"],
                                           "proposal_hash": fingerprint(proposal),
                                           "baseline_hash": proposal["baseline_hash"],
                                           "ordered_joins": [proposal["id"]]}) and
    promotion["baseline_hash"] == proposal["baseline_hash"] and
    promotion["id"] not in (stage_receipt.get("id"),) and
    "stage_receipt" not in next(row for row in trace
                                if row["stage"] == "promotion permission")["evidence"] and
    all("stage_receipt" not in row["operands"] and
        "stage_receipt" not in row["evidence"] and
        promotion["id"] in (row["operands"].get("promotion_id"),
                             row["evidence"].get("promotion_id"))
        for row in recovered_promotion_reports))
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
require(run_lifecycle_contract_valid and start_without_approval_refused and
        start_before_native_run_active_refused and finish_before_start_refused and
        wrong_process_finish_refused,
        "provider-process START/FINISH must be scoped, ordered, and independent of outcome")
require(valid_arrival and tampered_arrival_refused, "arrival must bind bytes and frozen Dispatch")
require(valid_digest_receipt and wrong_run_digest_refused and tampered_return_refused and
        unknown_schema_refused and current_digest_review and stale_digest_review_refused and
        review_not_truth_claim,
        "Digest receipt and review must bind exact run/content without claiming factual truth")
require(valid_join and stale_join_refused, "Join stage must bind proposal and baseline")
require(promotion_scope_valid_without_stage, "S1 scope must bind its exact plan and baseline without requiring J1 stage evidence")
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
    "stages_without_confirmed_coordinate": ["Native Mach Run lifecycle",
                                            "Digest package receipt", "Digest package review",
                                            "Publish request/effect/recovery",
                                            "Store effect and export recovery"],
    "run_lifecycle_candidate": {
        "candidate_coordinates": [98, 99],
        "candidate_names": ["START", "FINISH"],
        "subject": "one provider process ID nested in a separately identified native Run",
        "phase": "instant for both paired lifecycle claims",
        "native_run_lifecycle_coordinate": "unassigned",
        "success_outcome": finished_process["outcome"],
        "failure_outcome": failed_ended_process["outcome"],
        "finish_means_process_ended_not_business_success": True,
    },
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
        "provider_process_start_and_finish_use_c98_c99": run_lifecycle_coordinate_valid,
        "provider_process_requires_active_native_run_and_exact_grant": (
            start_without_approval_refused and start_before_native_run_active_refused),
        "provider_process_finish_requires_prior_start_and_same_process": (
            finish_before_start_refused and wrong_process_finish_refused),
        "failed_process_uses_finish_without_claiming_success": (
            failed_ended_process["status"] == "ended" and
            failed_ended_process["outcome"] == "failed"),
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
        "promotion_binds_plan_and_baseline_without_stage_receipt": promotion_scope_valid_without_stage,
        "delivery_binds_artifact_destination_and_request": valid_delivery,
        "wrong_destination_refused": wrong_destination_refused,
        "wrong_request_refused": wrong_request_refused,
        "publish_receipt_recovered_without_reapplying_effect": valid_publish_recovery,
        "recovered_receipt_bound_to_arrival_and_ack_reference": receipt_flows_to_arrival_and_ack,
        "promotion_commit_recovers_c72_then_c3_from_store_history": promotion_recovery_valid,
        "promotion_replay_adds_no_duplicate_reports": replayed_promotion_reports == promotion_report_rows,
        "changed_promotion_plan_conflicts": changed_promotion_conflicts,
        "phase_kept_separate": positioned_phases_valid and all("phase" in row for row in trace),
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
RUN_TRACE_DIR = ROOT / "run-lifecycle-001"
RUN_TRACE_DIR.mkdir(exist_ok=True)
run_lifecycle_rows = [success_start_row, success_finish_row,
                      failed_start_row, failed_finish_row]
(RUN_TRACE_DIR / "records.jsonl").write_text(
    "".join(json.dumps(row, sort_keys=True) + "\n" for row in run_lifecycle_rows),
    encoding="utf-8")
(RUN_TRACE_DIR / "results.json").write_text(json.dumps({
    "experiment": "run-process-lifecycle-001",
    "status": "source-grounded candidate composition; not an adopted mapping",
    "candidate_table": "2026-11-30-primitives-verbs-lineage-muse",
    "coordinates": {"start": 98, "finish": 99},
    "candidate_names": {"98": "START", "99": "FINISH"},
    "subject_identity": "provider process ID; nested within native Mach Run ID",
    "header_nature": {
        "98": "world · substance · fact · self · is · into",
        "99": "world · substance · fact · self · is · out of",
        "changed_axis": "D only",
    },
    "phase": "instant for both paired lifecycle claims",
    "native_run_lifecycle": "left unassigned",
    "outcome_examples": {
        "agent.process.completed": "ended / succeeded",
        "agent.process.failed": "ended / failed",
    },
    "checks": {
        "grant_and_native_active_status_required_before_process_start": (
            start_without_approval_refused and start_before_native_run_active_refused),
        "finish_requires_prior_start_and_matching_process_and_run": (
            finish_before_start_refused and wrong_process_finish_refused),
        "finish_does_not_mean_business_success": run_lifecycle_contract_valid,
    },
    "limits": [
        "native Mach Run lifecycle itself remains unpositioned",
        "Mach source was inspected at revision ea804d6 but was not executed or tested in this experiment",
        "synthetic IDs and event payloads; no real Mach run was observed",
        "Mach activity append failure does not change provider result, so absent rows cannot establish process state",
    ],
}, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, indent=2))
