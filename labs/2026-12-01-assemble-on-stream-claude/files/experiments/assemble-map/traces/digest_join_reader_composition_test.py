#!/usr/bin/env python3
"""Reference-Reader probe from returned Digest through J1 staging and S1.

MAKE gates are source-grounded but modeled here; Stream acceptance, authority,
continuations, and exact coordinate natures run through the v0.1b Reader.
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b import header  # noqa: E402
from stream01b.logfile import LogFile  # noqa: E402

ROOT_ACTOR = "principal:work-system-owner"
WRITER = "service:make-writer"
PLAN_SERVICE = "service:promotion-plan-builder"
JOIN = "service:join"
STORE = "service:store"
PUBLISH = "service:publish"
REVIEWER = "unix:test-host:4242:reviewer"
WORKER = "agent:researcher"
MACH_MONITOR = "service:mach-process-monitor"
LOG_ID = "boundary:genero-digest-join"
INTAKE = "boundary:make-intake"
STAGING = "boundary:join-isolated-bay"
PRODUCTION = "boundary:store-production"
OUT = Path(__file__).resolve().parent / "digest-join-reader-001"


def sha(value):
    raw = value if isinstance(value, bytes) else json.dumps(
        value, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def nature(c):
    return {"F": "world" if c & 64 else "frame",
            "S": "substance" if c & 32 else "sign",
            "M": "possible" if c & 16 else "fact",
            "O": "other" if c & 8 else "self",
            "R": ("in", "is", "may", "to")[(c >> 1) & 3],
            "D": "out of" if c & 1 else "into"}


def append(log, label, body):
    result = log.append([body])[-1]
    row = {"label": label, "accepted": result.accepted, "code": result.code,
           "reason": result.reason, "position": result.pos, "c": result.c,
           "link": result.link}
    if result.accepted:
        row["nature"] = nature(result.c)
    return row


def append_batch(log, entries):
    results = log.append([body for _, body in entries])
    lines = log.lines()[-len(results):]
    return [{"label": label, "accepted": result.accepted, "code": result.code,
             "reason": result.reason, "position": result.pos, "c": result.c,
             **({"nature": nature(result.c)} if result.accepted else {})}
            for (label, _), result in zip(entries, results)]


def root_grant(log, holder, over, actions, uses=None, batch_id=None):
    body = {"R": "may", "D": 0, "M": 0, "phase": "instant",
            "rec": ROOT_ACTOR, "for": ROOT_ACTOR, "s": holder,
            "o": over, "k": actions}
    if uses is not None:
        body["uses"] = uses
    if batch_id:
        body["batch"] = batch_id
    return append(log, "root-grants-" + str(actions), body)


def decode_rows(log):
    rows = []
    for line in log.lines():
        if line.startswith("STREAM/"):
            continue
        head, text = line.split(" ", 1)
        h = header.decode(head)
        rows.append((h, json.loads(text)))
    return rows


def plan_identity(log, plan_id, plan_hash):
    return append(log, "store-plan-c2", {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": PLAN_SERVICE, "for": PLAN_SERVICE,
        "s": plan_id, "o": "property:plan-sha256", "k": "kind:sha256",
        "m": plan_hash})


def report_standing(log, c12_pos, join_id, old_hash, old_pos, new_hash):
    batch_id = "s1-effects:" + join_id
    return append_batch(log, [
        ("store-reports-production-membership-c72", {
            "R": "in", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
            "for": STORE, "s": join_id, "o": PRODUCTION, "k": "kind:join",
            "src": STORE, "ev": {"under": [c12_pos]}, "batch": batch_id}),
        ("store-withdraws-old-current-hash-c3", {
            "R": "is", "D": 1, "M": 0, "phase": "instant", "rec": WRITER,
            "for": STORE, "s": "thing:store-standing",
            "o": "property:current-promotion", "k": "kind:sha256",
            "m": old_hash, "cites": old_pos, "batch": batch_id}),
        ("store-asserts-new-current-hash-c2", {
            "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
            "for": STORE, "s": "thing:store-standing",
            "o": "property:current-promotion", "k": "kind:sha256",
            "m": new_hash, "batch": batch_id}),
    ])


with tempfile.TemporaryDirectory() as tmp:
    log = LogFile(Path(tmp) / "digest-join.log")
    log.init(ROOT_ACTOR, log_name=LOG_ID)

    # Establish each actor as a principal by making it the holder (s) of a
    # root grant before it first appears as another party's target.
    setup = [
        root_grant(log, WRITER, LOG_ID, ["record"]),
        root_grant(log, PLAN_SERVICE, LOG_ID, ["record"]),
        root_grant(log, JOIN, LOG_ID, ["record"]),
        root_grant(log, STORE, LOG_ID, ["record"]),
        root_grant(log, PUBLISH, LOG_ID, ["record"]),
        root_grant(log, REVIEWER, LOG_ID, ["record"]),
        root_grant(log, WRITER, ROOT_ACTOR, ["record"]),
        root_grant(log, WRITER, REVIEWER, ["record"]),
        root_grant(log, WRITER, JOIN, ["record"]),
        root_grant(log, WRITER, STORE, ["record"]),
        # The process monitor writes for the assigned worker. These distinct
        # log-write (709) and record-for (706) grants do not make the monitor
        # the process actor or prove its observation is trustworthy.
        root_grant(log, MACH_MONITOR, LOG_ID, ["record"]),
        root_grant(log, MACH_MONITOR, WORKER, ["record"]),
    ]

    # D1 receipt: c64 captures returned bytes from the Dispatch-selected
    # worker. It records the asserted source; MAKE's receive does not
    # authenticate the worker process itself.
    dispatch_id = "dispatch:attempt-1"
    digest_id = "thing:digest-attempt-1"
    result = {"dispatch": dispatch_id, "status": "complete",
              "files": [{"path": "packets/packet.json", "sha256": sha("packet bytes"),
                         "role": "packet"},
                        {"path": "mapping.json", "sha256": sha("mapping bytes"),
                         "role": "mapping"}],
              "limitations": ["synthetic returned work"]}
    returned_files = result["files"]
    result_hash = sha(result)
    manifest = {"schema": 1, "dispatch": dispatch_id,
                "dispatch_sha256": sha("frozen dispatch"),
                "result_sha256": result_hash, "status": "complete",
                "files": result["files"], "limitations": result["limitations"]}
    manifest_hash = sha(manifest)

    # Future per-invocation contract: the process itself is a resource owned
    # by the assigned worker (`for`). The separate monitor (`rec` and `src`)
    # needs both 709 and 706. c98 instantaneously establishes its `underway`
    # property; c99 instantaneously withdraws that same property by citing
    # c98. Phase is not being used as a long-running begin/end pair.
    run_id = "mach-run:attempt-1"
    route_hash = sha("frozen route")
    invocation_id = "mach-run:attempt-1:step-3:invocation-1"
    process_subject = "item:" + invocation_id
    start_event_id = invocation_id + ":started"
    terminal_event_id = invocation_id + ":completed"
    process_envelope = {
        "dispatch": dispatch_id, "dispatch_sha256": manifest["dispatch_sha256"],
        "route_sha256": route_hash, "run_id": run_id,
        "invocation_id": invocation_id, "step_id": "flow-step-3",
        "host_id": "host:deb", "boot_id": "boot:example-1",
        "pid": 4412, "process_start_ticks": 991002,
        "actual_tool": "codex", "executable_sha256": sha("codex executable"),
        "start_event_id": start_event_id, "terminal_event_id": terminal_event_id,
        "manifest_sha256": manifest_hash,
        "artifacts": [{"path": "packets/packet.json",
            "sha256": returned_files[0]["sha256"],
            "producer_invocation_id": invocation_id,
            "input_hashes": []}],
        "recorder_assurance": {"identity": MACH_MONITOR,
            "host_enrolled": True, "event_chain_valid": True,
            "host_signature_valid": True},
    }
    process_start = append(log, "invocation-underway-c98", {
        "R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": MACH_MONITOR, "for": WORKER, "s": process_subject,
        "o": "thing:underway", "m": "true", "src": MACH_MONITOR,
    })
    assert process_start["accepted"] and process_start["c"] == 98, process_start
    process_finish = append(log, "invocation-no-longer-underway-c99", {
        "R": "is", "D": 1, "M": 0, "phase": "instant",
        "rec": MACH_MONITOR, "for": WORKER, "s": process_subject,
        "o": "thing:underway", "src": MACH_MONITOR,
        "cites": process_start["position"],
        "outcome": "succeeded",
    })
    assert process_finish["accepted"] and process_finish["c"] == 99, process_finish
    assert process_finish["link"] == "undo"
    assert process_start["nature"] == nature(98)
    assert process_finish["nature"] == nature(99)
    assert process_finish["c"] ^ process_start["c"] == 1
    repeated_finish = append(log, "duplicate-c99-refused", {
        "R": "is", "D": 1, "M": 0, "phase": "instant",
        "rec": MACH_MONITOR, "for": WORKER, "s": process_subject,
        "o": "thing:underway", "src": MACH_MONITOR,
        "cites": process_start["position"], "outcome": "succeeded"})
    assert not repeated_finish["accepted"] and repeated_finish["code"] == 602
    mismatched_finish = append(log, "c99-cites-another-subject-refused", {
        "R": "is", "D": 1, "M": 0, "phase": "instant",
        "rec": MACH_MONITOR, "for": WORKER, "s": "item:other-invocation",
        "o": "thing:underway", "src": MACH_MONITOR,
        "cites": process_start["position"], "outcome": "succeeded"})
    assert not mismatched_finish["accepted"] and mismatched_finish["code"] == 601

    # A nonzero exit also withdraws `underway`; failure remains a separate
    # outcome, on a distinct subject/attempt.
    failed_subject = "item:mach-run:attempt-1:step-4:invocation-2"
    failed_start = append(log, "failed-invocation-underway-c98", {
        "R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": MACH_MONITOR, "for": WORKER, "s": failed_subject,
        "o": "thing:underway", "m": "true", "src": MACH_MONITOR})
    failed_finish = append(log, "failed-invocation-no-longer-underway-c99", {
        "R": "is", "D": 1, "M": 0, "phase": "instant",
        "rec": MACH_MONITOR, "for": WORKER, "s": failed_subject,
        "o": "thing:underway", "src": MACH_MONITOR,
        "cites": failed_start["position"], "outcome": "failed"})
    assert failed_start["accepted"] and failed_start["c"] == 98
    assert failed_finish["accepted"] and failed_finish["c"] == 99
    assert failed_finish["link"] == "undo" and failed_subject != process_subject

    # Exercise real Reader refusal behavior for a c99 without the required
    # c98 continuation. It cannot stand as an unlinked completion label.
    unlinked_finish = append(log, "c99-without-c98-refused", {
        "R": "is", "D": 1, "M": 0, "phase": "instant",
        "rec": MACH_MONITOR, "for": WORKER,
        "s": "item:unlinked-process", "o": "thing:underway",
        "src": MACH_MONITOR, "outcome": "succeeded",
    })
    assert not unlinked_finish["accepted"] and unlinked_finish["code"] == 600

    # Receipt attribution is an additional Pack/service predicate. The Stream
    # c98/c99 relationship alone cannot prove that these returned bytes came
    # from that invocation.
    def correlated_return(envelope):
        expected = {
            "dispatch": dispatch_id,
            "dispatch_sha256": manifest["dispatch_sha256"],
            "route_sha256": route_hash,
            "run_id": run_id,
            "invocation_id": invocation_id,
            "start_event_id": start_event_id,
            "terminal_event_id": terminal_event_id,
            "manifest_sha256": manifest_hash,
        }
        return all(envelope.get(key) == value for key, value in expected.items())

    capture = append(log, "dispatch-return-arrives-c64", {
        "R": "in", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": "thing:arrival-attempt-1", "o": INTAKE,
        "k": "kind:return", "src": WORKER})
    process_envelope["stream_entries"] = {
        "start": {"position": process_start["position"], "c": process_start["c"],
                  "subject": process_subject, "phase": "instant"},
        "terminal": {"position": process_finish["position"], "c": process_finish["c"],
                     "subject": process_subject, "phase": "instant",
                     "cites": process_start["position"]},
        "capture": {"position": capture["position"], "c": capture["c"],
                    "manifest_sha256": manifest_hash},
    }
    process_envelope_hash = sha(process_envelope)

    # v0.1b permits only its standard body keys. Carry detailed process IDs,
    # host/PID and event attestations in a canonical external envelope; record
    # its hash as a frame fact and a world report. records links bind c66 to
    # c2 structurally; the Genero predicate checks c64/c98/c99 against the
    # envelope because the generic Reader cannot link these coordinates.
    correlation_journal = append(log, "c66-process-correlation-envelope", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": digest_id, "o": "property:execution-correlation-sha256",
        "k": "kind:sha256", "m": process_envelope_hash, "src": MACH_MONITOR})
    correlation_fact = append(log, "c2-process-correlation-envelope-hash", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": digest_id, "o": "property:execution-correlation-sha256",
        "k": "kind:sha256", "m": process_envelope_hash,
        "ev": {"records": [correlation_journal["position"]]}})
    assert correlation_journal["accepted"] and correlation_journal["c"] == 66
    assert correlation_fact["accepted"] and correlation_fact["c"] == 2
    reader_state = log.reader()[0]
    assert reader_state.items[correlation_fact["position"]].body["m"] == process_envelope_hash
    assert reader_state.items[correlation_journal["position"]].body["m"] == process_envelope_hash

    digest_fact = append(log, "digest-manifest-hash-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash})
    c66_records_c64 = append(log, "c66-records-c64-relation-mismatch", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash, "src": WORKER,
        "ev": {"records": [capture["position"]]}})
    assert not c66_records_c64["accepted"] and c66_records_c64["code"] == 610
    digest_journal = append(log, "digest-world-journal-c66", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash, "src": WORKER})
    assert all(x["accepted"] for x in (capture, correlation_journal,
        correlation_fact, digest_fact, digest_journal)), (
        capture, digest_fact, digest_journal)

    assert correlation_fact["nature"] == nature(2)
    assert correlation_journal["nature"] == nature(66)
    assert correlation_fact["c"] ^ correlation_journal["c"] == 64
    assert correlation_fact["c"] == correlation_journal["c"] ^ 64

    def correlated_return(envelope):
        expected = {
            "dispatch": dispatch_id,
            "dispatch_sha256": manifest["dispatch_sha256"],
            "route_sha256": route_hash,
            "run_id": run_id,
            "invocation_id": invocation_id,
            "start_event_id": start_event_id,
            "terminal_event_id": terminal_event_id,
            "manifest_sha256": manifest_hash,
        }
        return (all(envelope.get(key) == value for key, value in expected.items()) and
                sha(envelope) == process_envelope_hash and
                envelope.get("artifacts") == [{"path": "packets/packet.json",
                    "sha256": returned_files[0]["sha256"],
                    "producer_invocation_id": invocation_id, "input_hashes": []}] and
                envelope.get("stream_entries", {}).get("capture", {}).get("position") == capture["position"] and
                envelope.get("stream_entries", {}).get("start", {}).get("position") == process_start["position"] and
                envelope.get("stream_entries", {}).get("terminal", {}).get("position") == process_finish["position"])

    attribution_cases = []
    for case_name, envelope, expected in [
        ("exact return envelope", process_envelope, True),
        ("wrong Run", {**process_envelope, "run_id": "mach-run:other"}, False),
        ("wrong invocation", {**process_envelope, "invocation_id": "other"}, False),
        ("wrong terminal event", {**process_envelope, "terminal_event_id": "other"}, False),
        ("wrong returned manifest", {**process_envelope, "manifest_sha256": sha("other")}, False),
        ("wrong artifact producer", {**process_envelope, "artifacts": [{
            "path": "packets/packet.json", "sha256": returned_files[0]["sha256"],
            "producer_invocation_id": "other", "input_hashes": []}]}, False),
        ("wrong Dispatch", {**process_envelope, "dispatch": "dispatch:other"}, False),
    ]:
        accepted = correlated_return(envelope)
        assert accepted is expected, (case_name, envelope)
        attribution_cases.append({"case": case_name, "accepted": accepted,
                                 "expected": expected})

    def provenance_grade(envelope):
        if not (envelope.get("artifact_hash_valid") and
                envelope.get("dispatch") == dispatch_id and
                envelope.get("dispatch_sha256") == manifest["dispatch_sha256"] and
                envelope.get("manifest_sha256") == manifest_hash):
            return "G0-byte-verified"
        if not (envelope.get("run_id") == run_id and
                envelope.get("route_sha256") == route_hash):
            return "G1-dispatch-bound"
        corr = envelope.get("correlation_envelope") or {}
        if not (correlated_return(corr) and
                sha(corr) == envelope.get("correlation_envelope_sha256") == process_envelope_hash and
                corr.get("recorder_assurance", {}).get("host_enrolled") is True and
                corr.get("recorder_assurance", {}).get("event_chain_valid") is True and
                corr.get("recorder_assurance", {}).get("host_signature_valid") is True and
                correlation_fact["accepted"] and correlation_journal["accepted"] and
                correlation_fact["nature"] == nature(2) and
                correlation_journal["nature"] == nature(66) and
                correlation_fact["c"] ^ correlation_journal["c"] == 64 and
                reader_state.items[correlation_fact["position"]].body["m"] == process_envelope_hash and
                reader_state.items[correlation_journal["position"]].body["m"] == process_envelope_hash and
                process_start["accepted"] and process_finish["accepted"] and
                process_finish["link"] == "undo" and
                process_finish["c"] == process_start["c"] ^ 1):
            return "G2-run-bound"
        return "G3-process-attributed"

    def artifact_grade_vector(files, process_bound):
        """Grade each returned file from its own hash and evidence bindings."""
        manifest_files = {item["path"]: item["sha256"] for item in manifest["files"]}
        grades = []
        for item in files:
            path, digest = item["path"], item["sha256"]
            artifact_bytes = {"packets/packet.json": "packet bytes",
                              "mapping.json": "mapping bytes"}
            grade = ("G0-byte-verified" if path in artifact_bytes and
                     digest == sha(artifact_bytes[path]) else "UNVERIFIED")
            if (manifest_files.get(path) == digest and
                    process_bound.get("dispatch") == dispatch_id and
                    process_bound.get("dispatch_sha256") == manifest["dispatch_sha256"] and
                    process_bound.get("manifest_sha256") == manifest_hash):
                grade = "G1-dispatch-bound"
            run = process_bound.get("run_by_artifact", {}).get(path, {})
            if (grade == "G1-dispatch-bound" and run.get("run_id") == run_id and
                    run.get("route_sha256") == route_hash):
                grade = "G2-run-bound"
            corr = process_bound.get("correlation_envelope") or {}
            correlated_paths = {artifact.get("path") for artifact in corr.get("artifacts", [])}
            if (grade == "G2-run-bound" and path in correlated_paths and
                    provenance_grade(process_bound) == "G3-process-attributed"):
                grade = "G3-process-attributed"
            grades.append({"path": path, "sha256": digest, "grade": grade})
        return grades

    current_make_envelope = {
        "artifact_hash_valid": True, "dispatch": dispatch_id,
        "dispatch_sha256": manifest["dispatch_sha256"],
        "manifest_sha256": manifest_hash,
    }
    run_bound_envelope = {**current_make_envelope, "run_id": run_id,
                          "route_sha256": route_hash}
    full_process_envelope = {**run_bound_envelope,
        "correlation_envelope": process_envelope,
        "correlation_envelope_sha256": process_envelope_hash,
        "run_by_artifact": {"packets/packet.json": {"run_id": run_id,
            "route_sha256": route_hash}}}
    assert provenance_grade(current_make_envelope) == "G1-dispatch-bound"
    assert provenance_grade(run_bound_envelope) == "G2-run-bound"
    assert provenance_grade(full_process_envelope) == "G3-process-attributed"
    assert provenance_grade({**full_process_envelope, "correlation_envelope": {
        **process_envelope, "invocation_id": "another-invocation"}}) == "G2-run-bound"
    assert provenance_grade({**full_process_envelope, "correlation_envelope": {
        **process_envelope, "pid": 4413}}) == "G2-run-bound"
    assert provenance_grade({**full_process_envelope, "correlation_envelope": {
        **process_envelope, "recorder_assurance": {"host_enrolled": True,
            "event_chain_valid": True, "host_signature_valid": False}}}) == "G2-run-bound"
    assert provenance_grade({**full_process_envelope,
                             "dispatch": "dispatch:other"}) == "G0-byte-verified"
    per_file_grades = artifact_grade_vector(result["files"], full_process_envelope)
    assert per_file_grades == [
        {"path": "packets/packet.json", "sha256": returned_files[0]["sha256"],
         "grade": "G3-process-attributed"},
        {"path": "mapping.json", "sha256": returned_files[1]["sha256"],
         "grade": "G1-dispatch-bound"},
    ], per_file_grades
    tampered_vector = artifact_grade_vector(
        [result["files"][0], {**result["files"][1], "sha256": sha("tampered mapping bytes")}],
        full_process_envelope)
    assert tampered_vector[0]["grade"] == "G3-process-attributed"
    assert tampered_vector[1]["grade"] == "UNVERIFIED"

    def operation_grade_gate(grade_vector, files, consumed_roles, minimum_grade):
        """Candidate Pack guard: grade only the artifacts this operation consumes."""
        ranks = {"G0-byte-verified": 0, "G1-dispatch-bound": 1,
                 "G2-run-bound": 2, "G3-process-attributed": 3,
                 "G4-provider-correlated": 4}
        by_path = {item["path"]: item["grade"] for item in grade_vector}
        consumed = [item for item in files if item.get("role") in consumed_roles]
        missing = [item["path"] for item in consumed if item["path"] not in by_path]
        below = [item["path"] for item in consumed
                 if ranks.get(by_path.get(item["path"]), -1) < ranks[minimum_grade]]
        return {"accepted": bool(consumed) and not missing and not below,
                "consumed_paths": [item["path"] for item in consumed],
                "minimum_grade": minimum_grade,
                "missing_grade_paths": missing, "below_minimum_paths": below}

    # Current MAKE Join selects role=packet as integration input, while its
    # source contract checks hashes and accepted Digest state but no grade.
    # This proposed Genero Pack rule scopes G3 only to those actual inputs.
    join_packet_gate = operation_grade_gate(
        per_file_grades, result["files"], ["packet"], "G3-process-attributed")
    assert join_packet_gate["accepted"]
    assert join_packet_gate["consumed_paths"] == ["packets/packet.json"]
    degraded_packet_vector = [{**per_file_grades[0], "grade": "G1-dispatch-bound"},
                              per_file_grades[1]]
    degraded_packet_gate = operation_grade_gate(
        degraded_packet_vector, result["files"], ["packet"], "G3-process-attributed")
    assert not degraded_packet_gate["accepted"]
    assert degraded_packet_gate["below_minimum_paths"] == ["packets/packet.json"]

    # A reviewer gets a bounded c10 right over this Digest. The manifest hash
    # claim cites c2: c10 and c2 differ only in O. c66 is retained as a
    # world-side journal observation; the Reader allows no direct c66-to-c64
    # link because the relation bits differ.
    digest_review_auth = root_grant(log, REVIEWER, digest_id, [10], uses=1)
    digest_review_bad = append(log, "c10-cannot-continue-world-c66", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": REVIEWER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash, "cites": digest_journal["position"],
        "ev": {"under": [digest_review_auth["position"]]}})
    assert not digest_review_bad["accepted"] and digest_review_bad["code"] == 601
    digest_review = append(log, "reviewer-attests-digest-hash-c10", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": REVIEWER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash, "cites": digest_fact["position"],
        "ev": {"under": [digest_review_auth["position"]],
               "records": sorted([correlation_journal["position"],
                                  digest_journal["position"]])}})
    assert digest_review["accepted"], digest_review

    # MAKE's native gate remains an external service condition: verify_digest
    # recomputes receipt bindings; review requires accepted status and a
    # reviewed_sha256 equal to the current immutable digest record hash.
    candidate_digest = {"status": "accepted", "manifest_sha256": manifest_hash,
                        "artifact_provenance": per_file_grades,
                        "execution_correlation_sha256": process_envelope_hash,
                        "review": {"decision": "accept", "reviewer": REVIEWER,
                                   "reviewed_sha256": manifest_hash}}
    assert (candidate_digest["status"] == "accepted" and
            candidate_digest["review"]["reviewed_sha256"] == manifest_hash)
    request = {"schema": 1, "digest": digest_id, "dispatch": dispatch_id,
               "digest_sha256": manifest_hash, "result_sha256": result_hash,
               "mode": "propose-only",
               "record_approval": "Existing record review decisions remain required."}
    request_hash = sha(request)

    # J1: Join creates a proposal from that request. The two c2 properties
    # keep the exact proposal and Store baseline as facts; c10 reviews each.
    # The transform receipt carries per-file input grades through the actual
    # packet-stage manifest and on to the proposed Store rows.
    join_id = "thing:join-proposal-1"
    packet_stage_manifest = {
        "schema": 1, "state": "ready",
        "inputs": [{"sha256": returned_files[0]["sha256"],
            "packet_path": "research/news/packets/2026-W49/packet.json",
            "raw_path": "research/news/raw-packets/packet-sha.json",
            "refs": {"article:one": "ART-1", "event:one": "EVT-1"}}],
    }
    packet_stage_hash = sha(packet_stage_manifest)
    workspace_source_hashes = {
        "packet-stage.json": packet_stage_hash,
        "research/news/inbox/articles.csv": sha("staged article rows"),
        "intel/entities.csv": sha("store seed rows"),
    }
    output_writes = [{"path": "intel/entities.csv",
        "before_sha256": workspace_source_hashes["intel/entities.csv"],
        "after_sha256": sha("joined entity rows"),
        "row_lineage": [{"row_key": "ENT-1", "packet_sha256": returned_files[0]["sha256"],
                         "packet_refs": ["article:one", "event:one"]}]}]
    transform_envelope = {
        "schema": 1, "operation": "join.propose", "dispatch": dispatch_id,
        "digest": digest_id, "request_sha256": request_hash,
        "inputs": [{"path": "packets/packet.json",
            "sha256": returned_files[0]["sha256"], "role": "packet",
            "grade": per_file_grades[0]["grade"],
            "execution_envelope_sha256": process_envelope_hash,
            "stream_positions": {"start": process_start["position"],
                "terminal": process_finish["position"], "capture": capture["position"]}}],
        "packet_stage_manifest_sha256": packet_stage_hash,
        "workspace_source_hashes": workspace_source_hashes,
        "writes": output_writes,
    }
    transform_envelope_hash = sha(transform_envelope)
    candidate_join_proposal = {
        "schema": 1, "request_sha256": request_hash,
        "source_hashes": workspace_source_hashes, "writes": output_writes,
        "source_provenance_sha256": transform_envelope_hash,
    }
    proposal_hash = sha(candidate_join_proposal)
    assert transform_envelope_hash == sha(transform_envelope)
    assert candidate_join_proposal["source_provenance_sha256"] == transform_envelope_hash
    changed_transform = {**transform_envelope, "inputs": [{
        **transform_envelope["inputs"][0], "grade": "G1-dispatch-bound"}]}
    changed_proposal = {**candidate_join_proposal,
        "source_provenance_sha256": sha(changed_transform)}
    assert sha(changed_proposal) != proposal_hash
    baseline_hash = sha("store-seed-v0")
    request_fact = append(log, "join-proposal-binds-propose-only-request-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": JOIN,
        "for": JOIN, "s": join_id, "o": "property:request-sha256",
        "k": "kind:sha256", "m": request_hash})
    proposal_journal = append(log, "join-reports-exact-proposal-c66", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": JOIN,
        "for": JOIN, "s": join_id, "o": "property:proposal-sha256",
        "k": "kind:sha256", "m": proposal_hash, "src": JOIN})
    proposal_fact = append(log, "join-proposal-hash-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": JOIN,
        "for": JOIN, "s": join_id, "o": "property:proposal-sha256",
        "k": "kind:sha256", "m": proposal_hash,
        "ev": {"records": [proposal_journal["position"]]}})
    baseline_fact = append(log, "join-proposal-baseline-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": JOIN,
        "for": JOIN, "s": join_id, "o": "property:baseline-sha256",
        "k": "kind:sha256", "m": baseline_hash})
    assert all(x["accepted"] for x in (request_fact, proposal_journal,
        proposal_fact, baseline_fact)), (request_fact, proposal_journal,
        proposal_fact, baseline_fact)
    assert proposal_journal["c"] == 66 and proposal_fact["c"] == 2
    assert proposal_fact["c"] ^ proposal_journal["c"] == 64
    join_review_auth = root_grant(log, REVIEWER, join_id, [10], uses=2)
    j1_batch = "j1-review:" + proposal_hash
    proposal_claim = {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": REVIEWER, "s": join_id,
        "o": "property:proposal-sha256", "k": "kind:sha256", "m": proposal_hash,
        "cites": proposal_fact["position"],
        "ev": {"under": [join_review_auth["position"]]}, "batch": j1_batch}
    baseline_claim = {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": REVIEWER, "s": join_id,
        "o": "property:baseline-sha256", "k": "kind:sha256", "m": baseline_hash,
        "cites": baseline_fact["position"],
        "ev": {"under": [join_review_auth["position"]]}, "batch": j1_batch}
    stage_grant_body = {"R": "may", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": ROOT_ACTOR, "s": JOIN, "o": STAGING,
        "k": [80], "uses": 1, "batch": j1_batch}
    j1_rows = append_batch(log, [("reviewer-attests-proposal-c10", proposal_claim),
                                 ("reviewer-attests-baseline-c10", baseline_claim),
                                 ("root-grants-isolated-stage-c12", stage_grant_body)])
    assert all(x["accepted"] for x in j1_rows), j1_rows
    stage_c12 = j1_rows[2]["position"]
    stage_effect = append(log, "join-service-records-possible-stage-c80", {
        "R": "in", "D": 0, "M": 1, "phase": "instant", "rec": WRITER,
        "for": JOIN, "s": join_id, "o": STAGING, "k": "kind:join",
        "src": JOIN, "ev": {"under": [stage_c12]}})
    assert stage_effect["accepted"], stage_effect
    assert not log.reader()[0].members["auth"].get(join_id, {}).get(STAGING)

    # S1 is independent of the J1 stage receipt. The demo includes J1 staging,
    # then makes a new exact Store plan and obtains a separate c10/c12 review.
    # Keep the immutable proposal identity as the c72 subject: it was born
    # under the Join service and therefore correctly yields O=other for Store.
    store_join_id = join_id
    s1_plan = {"join": store_join_id, "proposal_sha256": proposal_hash,
               "baseline_sha256": baseline_hash, "start_state": baseline_hash}
    s1_plan_hash = sha(s1_plan)
    changed_s1_plan = {**s1_plan, "proposal_sha256": sha(changed_proposal)}
    assert sha(changed_s1_plan) != s1_plan_hash
    s1_plan_id = "thing:s1-plan-" + s1_plan_hash.removeprefix("sha256:")
    standing_hash = sha("store-state-current")
    standing0 = append(log, "store-current-standing-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": STORE, "s": "thing:store-standing",
        "o": "property:current-promotion", "k": "kind:sha256", "m": standing_hash})
    s1_plan_record = plan_identity(log, s1_plan_id, s1_plan_hash)
    assert standing0["accepted"] and s1_plan_record["accepted"]
    s1_review_auth = root_grant(log, REVIEWER, s1_plan_id, [10], uses=1)
    s1_batch_id = "s1-review:" + s1_plan_hash
    s1_claim = {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": REVIEWER, "s": s1_plan_id,
        "o": "property:plan-sha256", "k": "kind:sha256", "m": s1_plan_hash,
        "cites": s1_plan_record["position"],
        "ev": {"under": [s1_review_auth["position"]]}, "batch": s1_batch_id}
    s1_grant = {"R": "may", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": ROOT_ACTOR, "s": STORE, "o": PRODUCTION,
        "k": [72], "uses": 1, "batch": s1_batch_id}
    s1_review_rows = append_batch(log, [("reviewer-attests-s1-plan-c10", s1_claim),
                                        ("root-grants-store-promotion-c12", s1_grant)])
    assert all(x["accepted"] for x in s1_review_rows), s1_review_rows
    s1_c12 = s1_review_rows[1]["position"]
    new_standing = sha("store-state-after-promotion")
    s1_effects = report_standing(log, s1_c12, store_join_id, standing_hash,
                                 standing0["position"], new_standing)
    assert all(x["accepted"] for x in s1_effects), s1_effects
    final_register = log.reader()[0].reg["auth"].get(
        ("thing:store-standing", "property:current-promotion"))
    assert final_register == new_standing

    # Publish boundary: bind private lineage to the sanitized edition and the
    # exact rendered outputs. This models evidence only; it does not release.
    public_manifest = {
        "schema": 1, "join_id": join_id, "dispatch_id": dispatch_id,
        "digest_id": digest_id, "proposal_sha256": proposal_hash,
        "scope_sha256": sha("public scope"), "state": "unpublished",
        "records": [{"id": "EVT-1", "review_state": "A",
            "publish_status": "eligible", "public_copy": "Approved copy",
            "source_urls": ["https://example.invalid/source"]}],
    }
    public_manifest_hash = sha(public_manifest)
    channel_receipt = {
        "state": "unpublished", "edition_manifest_sha256": public_manifest_hash,
        "baseline_commit": "publish-baseline", "renderer_sha256": sha("renderer"),
        "outputs": [{"path": "index.html", "sha256": sha("rendered output")}],
    }
    channel_receipt_hash = sha(channel_receipt)
    publication_evidence = {
        "schema": 1, "s1_plan_sha256": s1_plan_hash,
        "source_provenance_sha256": transform_envelope_hash,
        "row_lineage": output_writes[0]["row_lineage"],
        "input_grade_vector": per_file_grades,
        "edition_manifest_sha256": public_manifest_hash,
        "channel_receipt_sha256": channel_receipt_hash,
        "output_hashes": channel_receipt["outputs"],
    }
    publication_evidence_hash = sha(publication_evidence)
    publish_journal = append(log, "publish-reports-unpublished-evidence-c66", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": PUBLISH,
        "for": PUBLISH, "s": "thing:publication-build-1",
        "o": "property:publication-evidence-sha256", "k": "kind:sha256",
        "m": publication_evidence_hash, "src": PUBLISH})
    publish_fact = append(log, "publish-asserts-unpublished-evidence-hash-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": PUBLISH,
        "for": PUBLISH, "s": "thing:publication-build-1",
        "o": "property:publication-evidence-sha256", "k": "kind:sha256",
        "m": publication_evidence_hash,
        "ev": {"records": [publish_journal["position"]]}})
    assert publish_journal["accepted"] and publish_journal["c"] == 66, publish_journal
    assert publish_fact["accepted"] and publish_fact["c"] == 2, publish_fact
    assert publish_fact["c"] ^ publish_journal["c"] == 64
    assert nature(publish_journal["c"]) == nature(66)
    assert nature(publish_fact["c"]) == nature(2)
    assert public_manifest["state"] == channel_receipt["state"] == "unpublished"
    assert not any("grade" in row or "provenance" in row
                   for row in public_manifest["records"])
    # These records attest to generated evidence, not permission to release.
    assert not log.reader()[0].members["auth"].get(
        "thing:publication-build-1", {}).get("public:release")

    def publication_lens(provenance_grade_value):
        """Candidate analysis keeps provenance, review, eligibility and lifecycle distinct."""
        return {
            "lens_id": "lens:publication-evidence-and-release-boundary:v1",
            "attribution": {"status": "unassigned",
                "note": "No inventor/engineer attribution is inferred without a source."},
            "scope": {"edition_manifest_sha256": public_manifest_hash,
                "channel_receipt_sha256": channel_receipt_hash},
            "record_projection": [{
                "record_id": "EVT-1",
                "provenance_grade": provenance_grade_value,
                "evidence_review": "A",
                "editorial_eligibility": "eligible",
                "publication_lifecycle": "unpublished",
                "external_delivery": "not-attempted",
            }],
            "lens_routes_actions": False,
        }

    lens_projection = publication_lens("G3-process-attributed")
    downgraded_lens_projection = publication_lens("G1-dispatch-bound")
    assert lens_projection["record_projection"][0] == {
        "record_id": "EVT-1", "provenance_grade": "G3-process-attributed",
        "evidence_review": "A", "editorial_eligibility": "eligible",
        "publication_lifecycle": "unpublished", "external_delivery": "not-attempted"}
    assert downgraded_lens_projection["record_projection"][0]["provenance_grade"] == "G1-dispatch-bound"
    assert {k: v for k, v in lens_projection["record_projection"][0].items()
            if k != "provenance_grade"} == {
        k: v for k, v in downgraded_lens_projection["record_projection"][0].items()
        if k != "provenance_grade"}
    assert lens_projection["lens_routes_actions"] is False

    expected = {
        2: ("frame", "sign", "fact", "self", "is", "into"),
        3: ("frame", "sign", "fact", "self", "is", "out of"),
        10: ("frame", "sign", "fact", "other", "is", "into"),
        12: ("frame", "sign", "fact", "other", "may", "into"),
        13: ("frame", "sign", "fact", "other", "may", "out of"),
        64: ("world", "sign", "fact", "self", "in", "into"),
        66: ("world", "sign", "fact", "self", "is", "into"),
        72: ("world", "sign", "fact", "other", "in", "into"),
        80: ("world", "sign", "possible", "self", "in", "into"),
        98: ("world", "substance", "fact", "self", "is", "into"),
        99: ("world", "substance", "fact", "self", "is", "out of"),
    }
    checked_rows = [process_start, process_finish, failed_start, failed_finish,
        capture, correlation_journal, proposal_journal,
        correlation_fact, digest_fact, digest_journal, digest_review,
        *[r for r in (request_fact, proposal_fact, baseline_fact) if r["accepted"]],
        *j1_rows, stage_effect, standing0, s1_plan_record, *s1_review_rows,
        *s1_effects, publish_journal, publish_fact]
    for row in checked_rows:
        if row.get("c") in expected:
            assert tuple(row["nature"][key] for key in ("F", "S", "M", "O", "R", "D")) == expected[row["c"]], row

    result = {
        "experiment": "digest-join-reader-001",
        "status": "synthetic MAKE contracts; reference Reader executes Stream entries",
        "make_source_contracts": {
            "digest_receive": "verify frozen Dispatch/result, write immutable manifest, one arrival per Dispatch attempt",
            "digest_review": "accept/rework/reject is separate; acceptance pins reviewed_sha256 and is immutable",
            "join_request": "accepted Digest permits propose-only request; record-level approval remains required",
            "join_proposal": "proposal must match accepted Digest, request hash, and Dispatch; Join review is separate",
            "j1_release": "requires accepted Digest and exact accepted Join proposal; destination is staged-bay-only",
            "s1": "Store promotion uses its own plan/review/grant; current MAKE path does not require a c80 staging receipt",
        },
        "candidate_digest_projection": candidate_digest,
        "process_attribution": {
            "stream_status": "synthetic target contract; Stream Reader executed",
            "multi_file_digest": {
                "grade_vector": per_file_grades,
                "tampered_mapping_grade": tampered_vector[1]["grade"],
                "packet_grade_after_mapping_tamper": tampered_vector[0]["grade"],
                "digest_review_changes_grades": False,
                "current_make_join_grade_gate": "none; accepted Digest and packet hashes are checked",
                "candidate_join_pack_gate": join_packet_gate,
                "candidate_join_pack_gate_after_packet_grade_downgrade": degraded_packet_gate,
            },
            "candidate_coordinates": {
                "98": {"name": "START", "nature": nature(98),
                       "phase": "instant", "subject": process_subject,
                       "state": "underway"},
                "99": {"name": "FINISH", "nature": nature(99),
                       "phase": "instant", "subject": process_subject,
                       "effect": "undo c98 underway property",
                       "cites": process_start["position"], "outcome": "succeeded"},
                "failed_example": {"start_c": failed_start["c"],
                    "finish_c": failed_finish["c"], "outcome": "failed",
                    "finish_link": failed_finish["link"]},
            },
            "relationship": "c99 cites the live c98 fact; exact XOR is 1 (D only); phase remains separate",
            "failed_process": {"start_c": failed_start["c"],
                "finish_c": failed_finish["c"], "outcome": "failed",
                "finish_link": failed_finish["link"]},
            "evidence_envelope": process_envelope,
            "envelope_sha256": process_envelope_hash,
            "envelope_hash_records": {"c66": correlation_journal,
                                      "c2": correlation_fact},
            "correlation_cases": attribution_cases,
            "grade_cases": {"current_make_shape": provenance_grade(current_make_envelope),
                "persisted_run_link": provenance_grade(run_bound_envelope),
                "exact_invocation_and_manifest": provenance_grade(full_process_envelope),
                "mismatched_invocation": provenance_grade({**full_process_envelope,
                    "correlation_envelope": {**process_envelope,
                        "invocation_id": "another-invocation"}}),
                "tampered_process_identity": provenance_grade({**full_process_envelope,
                    "correlation_envelope": {**process_envelope, "pid": 4413}}),
                "unverified_recorder": provenance_grade({**full_process_envelope,
                    "correlation_envelope": {**process_envelope,
                        "recorder_assurance": {"host_enrolled": True,
                            "event_chain_valid": True, "host_signature_valid": False}}})},
        },
        "request": request,
        "j1": {"proposal_sha256": proposal_hash, "baseline_sha256": baseline_hash,
               "source_provenance_sha256": transform_envelope_hash,
               "packet_stage_manifest_sha256": packet_stage_hash,
               "row_lineage": output_writes[0]["row_lineage"],
               "proposal_c66_c2": {"c66": proposal_journal, "c2": proposal_fact},
               "transform_envelope": transform_envelope,
               "review_and_stage_records": j1_rows,
               "stage_result": "possible c80; no production membership or Store write"},
        "s1": {"plan_sha256": s1_plan_hash,
              "proposal_sha256": s1_plan["proposal_sha256"],
              "source_provenance_sha256": transform_envelope_hash,
              "promotion_record_pins": ["proposal_sha256", "plan_sha256", "digest_id", "dispatch_id"],
              "direct_provenance_hash_field_in_current_promotion_record": False,
              "proposal_hash_changes_if_lineage_changes": sha(changed_proposal) != proposal_hash,
              "plan_hash_changes_if_proposal_changes": sha(changed_s1_plan) != s1_plan_hash,
              "final_current_promotion_hash": final_register,
              "effects": s1_effects},
        "publish_candidate": {
            "public_manifest": public_manifest,
            "channel_receipt": channel_receipt,
            "private_lineage_envelope": publication_evidence,
            "private_envelope_sha256": publication_evidence_hash,
            "c66_c2": {"c66": publish_journal, "c2": publish_fact,
                       "xor": publish_fact["c"] ^ publish_journal["c"]},
            "release_authorized": False,
            "lens_projection": lens_projection,
            "lens_after_provenance_downgrade": downgraded_lens_projection,
            "view_boundary": {"can_present_lens_projection": True,
                "lens_routes_actions": False,
                "no_release_command_executed": True},
            "status_axes": {"provenance_grade": "per-input vector in private envelope",
                "evidence_review": "A/E/D per record", "editorial_eligibility": "publish_status",
                "publication_lifecycle": "unpublished; no release action modeled"},
        },
        "c10_cannot_cite_c66": digest_review_bad,
        "c66_cannot_records_link_c64": c66_records_c64,
        "c10_cites_c2_manifest_fact": digest_review,
        "checked_natures": {str(c): list(n) for c, n in expected.items()},
        "findings": [
            "c10 review of Digest bytes cites the frame-side c2 manifest fact; c10 cannot continue c66 because c66 changes F, outside v0.1b continuation bits",
            "c66 cannot cite c64 by continuation or ev.records because their relation axes differ; Pack/service must bind the manifest to the c64 arrival using hashes",
            "the c66 source label alone does not authenticate a worker",
            "c98 establishes the owned resource's underway property; c99 cites and withdraws that same live property (XOR=1), with success/failure kept outside the coordinate and phase instant on both facts",
            "the reference Reader accepts the exact c98/c99 continuation and refuses c99 without a cited c98; artifact-to-process identity is an additional Genero Pack/service predicate",
            "a nonzero-exit process also earns c99 to withdraw underway, with failure preserved separately; duplicate c99 and c99 for a different subject are refused",
            "current MAKE remains G1; the persisted Run envelope is a G2 target, and only the complete exact process/manifest binding reaches synthetic G3",
            "Digest acceptance is a MAKE service gate and yields only a propose-only request; record decisions and exact J1 proposal review remain separate",
            "J1 c12 permits only c80 isolated staging; its possible c80 does not alter actual production membership",
            "S1 has a distinct exact-plan c2/c10/c12 grant and c72/c3/c2 effect batch; c80 is not a prerequisite in current MAKE",
            "plan equality, accepted-state checks, and bindings among batch labels and hashes remain Pack/service rules, not generic Reader guarantees",
        ],
        "limitations": ["synthetic dispatch, digest and proposal files, hashes, process events, recorder assurance and Store state",
                        "no MAKE command, Join service, Pack, or live adapter executed",
                        "the synthetic recorder assurance is a contract fixture, not cryptographic or host-security verification",
                        "the `for` executor as process-resource owner is a candidate mapping requiring enrollment/706 authority",
                        "current MAKE Digest does not persist Mach Run or invocation IDs; current Mach does not emit this durable event pair",
                        "review decision=accept is checked against modeled MAKE state; the c10 native fact carries the reviewed hash"],
        "reader_log": log.lines(),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(result, indent=2) + "\n")
    (OUT / "records.jsonl").write_text("".join(line + "\n" for line in log.lines()))
    print(json.dumps({"experiment": result["experiment"],
                      "reader_positions": [98, 99, 64, 2, 66, 10, 12, 80, 72, 3],
                      "c10_c66_refused": digest_review_bad["code"] == 601,
                      "c99_undoes_c98": process_finish["link"] == "undo",
                      "c99_missing_c98_refused": unlinked_finish["code"] == 600,
                      "current_make_grade": provenance_grade(current_make_envelope),
                      "future_exact_process_grade": provenance_grade(full_process_envelope),
                      "j1_staging_only": not log.reader()[0].members["auth"].get(join_id, {}).get(STAGING),
                      "s1_final_hash_matches": final_register == new_standing,
                      "exact_natures_checked": len(expected)}, indent=2))
