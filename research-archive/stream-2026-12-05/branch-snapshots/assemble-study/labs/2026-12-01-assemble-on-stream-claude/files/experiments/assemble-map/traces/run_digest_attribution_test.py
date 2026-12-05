#!/usr/bin/env python3
"""Probe a proposed Mach-run → process → return → Digest correlation contract.

This is a synthetic target-contract probe. It does not execute MAKE, Mach, or
Stream and does not upgrade the local best-effort activity file to proof.
"""
import copy
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "traces" / "run-digest-attribution-001"
REL = {"in": 0, "is": 1, "may": 2, "to": 3}


def nature(c):
    return {
        "F": "world" if c & 64 else "frame",
        "S": "substance" if c & 32 else "sign",
        "M": "possible" if c & 16 else "fact",
        "O": "other" if c & 8 else "self",
        "R": next(name for name, value in REL.items() if ((c >> 1) & 3) == value),
        "D": "out of" if c & 1 else "into",
    }


def sha(value):
    return "sha256:" + hashlib.sha256(value.encode()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def correlate(route, receipt, native, start, terminal, capture_status):
    executor = route["executor"]
    require(executor["actor"] == "agent:" + executor["tool"], "route actor/tool mismatch")
    require(route["work_owner"] == executor["actor"], "c98/c99 self owner is not the assigned actor")
    require(receipt["dispatch"] == route["dispatch"], "Run receipt Dispatch mismatch")
    require(receipt["route_sha256"] == route["route_sha256"], "Run receipt route mismatch")
    require(receipt["requested_executor"] == executor, "Run receipt executor mismatch")
    run_id = receipt["id"]
    require(native["id"] == run_id, "native status is for another Run")
    require(native["machine"] == executor["machine"] and native["writer"] == executor["machine"],
            "native Run machine/writer differs from frozen route")
    require(native["tool"] == executor["tool"] and native["actual_tool"] == executor["tool"],
            "native Run tool differs from frozen route")
    require(native["dispatch"] == route["dispatch"] and native["route_sha256"] == route["route_sha256"],
            "native Run does not identify the frozen route")
    require(native["approved_before_run"] is True, "exact before-run approval is absent")
    require(capture_status == "recorded", "process activity capture is unavailable")
    require(start["event_type"] == "agent.process.started", "no observed process start")
    require(terminal["event_type"] in ("agent.process.completed", "agent.process.failed"),
            "no observed terminal process event")
    activity = start["activity_ref"]
    require(isinstance(start.get("event_id"), str) and start["event_id"], "START event has no identity")
    require(isinstance(terminal.get("event_id"), str) and terminal["event_id"], "terminal event has no identity")
    require(start["event_id"] != terminal["event_id"], "START and terminal event IDs collide")
    for event in (start, terminal):
        require(event["run_ref"] == run_id and event["activity_ref"] == activity,
                "process events refer to different Run/activity identities")
        require(event["actor"] == {"kind": "provider_cli", "id": executor["tool"]},
                "observed provider tool differs from frozen route")
        require(event["observation_basis"] == "system_observed", "event is not collector-observed")
    subject = "work:%s:%s" % (route["dispatch"], activity)
    return {"run_id": run_id, "activity_ref": activity, "subject": subject,
            "subject_owner": route["work_owner"], "actor": executor["actor"],
            "outcome": "succeeded" if terminal["event_type"] == "agent.process.completed" else "failed",
            "authentication": "collector-observed; not individual-human proof or tamper-proof evidence"}


def return_is_bound(result_doc, route_doc, process_doc, start_doc, terminal_doc):
    envelope = result_doc.get("execution_correlation")
    if not isinstance(envelope, dict):
        return False
    expected_values = {
        "dispatch": route_doc["dispatch"],
        "dispatch_sha256": route_doc["dispatch_sha256"],
        "route_sha256": route_doc["route_sha256"],
        "run_id": process_doc["run_id"],
        "activity_ref": process_doc["activity_ref"],
        "start_event_id": start_doc["event_id"],
        "terminal_event_id": terminal_doc["event_id"],
        "manifest_sha256": result_doc["manifest_sha256"],
    }
    return all(envelope.get(key) == value for key, value in expected_values.items())


def row(c, name, subject, actor, *, source=None, evidence=None, phase="instant"):
    return {"c": c, "candidate": name, "nature": nature(c), "subject": subject,
            "actor": actor, "src": source, "phase": phase, "evidence": evidence or {}}


route = {
    "dispatch": "DP-0412",
    "dispatch_sha256": sha("frozen-dispatch"),
    "route_sha256": sha("frozen-route"),
    "executor": {"actor": "agent:codex", "tool": "codex", "machine": "deb"},
    "work_owner": "agent:codex",  # explicit candidate assumption for O=self
}
receipt = {"id": "mach-run-0412", "dispatch": route["dispatch"],
           "route_sha256": route["route_sha256"], "requested_executor": route["executor"]}
native = {"id": receipt["id"], "machine": "deb", "writer": "deb", "tool": "codex",
          "actual_tool": "codex", "dispatch": route["dispatch"],
          "route_sha256": route["route_sha256"], "approved_before_run": True}
start = {"event_type": "agent.process.started", "event_id": "mach:0412:act-77:started",
         "run_ref": receipt["id"], "activity_ref": "act-77",
         "actor": {"kind": "provider_cli", "id": "codex"}, "observation_basis": "system_observed"}
terminal = {"event_type": "agent.process.completed", "event_id": "mach:0412:act-77:completed",
            "run_ref": receipt["id"], "activity_ref": "act-77",
            "actor": {"kind": "provider_cli", "id": "codex"}, "observation_basis": "system_observed",
            "exit_code": 0}
expected = {
    98: {"F": "world", "S": "substance", "M": "fact", "O": "self", "R": "is", "D": "into"},
    99: {"F": "world", "S": "substance", "M": "fact", "O": "self", "R": "is", "D": "out of"},
    64: {"F": "world", "S": "sign", "M": "fact", "O": "self", "R": "in", "D": "into"},
    2: {"F": "frame", "S": "sign", "M": "fact", "O": "self", "R": "is", "D": "into"},
    66: {"F": "world", "S": "sign", "M": "fact", "O": "self", "R": "is", "D": "into"},
}
for coordinate, facets in expected.items():
    require(nature(coordinate) == facets, "candidate coordinate %d changed its encoded nature" % coordinate)

process = correlate(route, receipt, native, start, terminal, "recorded")
manifest_hash = sha("returned-manifest-and-artifacts")
result = {"dispatch": route["dispatch"], "result_sha256": sha("result-json"),
          "manifest_sha256": manifest_hash, "execution_correlation": {
              "dispatch": route["dispatch"], "dispatch_sha256": route["dispatch_sha256"],
              "route_sha256": route["route_sha256"], "run_id": process["run_id"],
              "activity_ref": process["activity_ref"], "start_event_id": start["event_id"],
              "terminal_event_id": terminal["event_id"], "manifest_sha256": manifest_hash}}
require(result["execution_correlation"]["run_id"] == receipt["id"], "return is not linked to exact Run")
require(result["execution_correlation"]["activity_ref"] == process["activity_ref"],
        "return is not linked to exact child process")
require(result["execution_correlation"]["manifest_sha256"] == manifest_hash,
        "process correlation is not linked to the exact returned manifest")
require(return_is_bound(result, route, process, start, terminal),
        "exact execution correlation should bind to the return")

# Proposed composition. The subject is the assigned work instance, owned by
# the frozen executor actor; activity_ref identifies the observed invocation.
# The parent Run is a separate operand. c64/c2/c66 retain their own distinct
# subjects and meanings; no verb stands in for another step.
digest_id = "DG-0412"
trace = [
    row(98, "START", process["subject"], process["actor"],
        source="provider-process:" + process["activity_ref"],
        evidence={"run_id": process["run_id"], "dispatch": route["dispatch"],
                  "event_id": start["event_id"], "observation": "system_observed"}),
    row(99, "FINISH", process["subject"], process["actor"],
        source="provider-process:" + process["activity_ref"],
        evidence={"run_id": process["run_id"], "dispatch": route["dispatch"],
                  "event_id": terminal["event_id"], "outcome": process["outcome"]}),
    row(64, "CAPTURE", "boundary:make-intake", "service:make",
        source=process["subject"], evidence={"dispatch": route["dispatch"],
                  "manifest_sha256": manifest_hash, "result_sha256": result["result_sha256"]}),
    row(2, "CREATE", digest_id, "service:make",
        evidence={"dispatch": route["dispatch"], "owner": "service:make"}),
    row(66, "JOURNAL", digest_id, "service:make", source=process["subject"],
        evidence={"manifest_sha256": manifest_hash, "result_sha256": result["result_sha256"],
                  "run_id": process["run_id"], "activity_ref": process["activity_ref"]}),
]
require(all(item["nature"] == expected[item["c"]] for item in trace),
        "a composed row contradicts its complete coordinate nature")
require(trace[0]["subject"] == trace[1]["subject"] and trace[0]["actor"] == trace[1]["actor"],
        "START/FINISH do not refer to the same owned work instance")
require(trace[2]["src"] == trace[4]["src"], "CAPTURE and JOURNAL disagree about the work source")
require(trace[2]["evidence"]["manifest_sha256"] == trace[4]["evidence"]["manifest_sha256"],
        "CAPTURE and JOURNAL do not bind the same manifest")

cases = []


def case(name, mutate, expect_pass, capture_status="recorded"):
    values = [copy.deepcopy(x) for x in (route, receipt, native, start, terminal)]
    changed = mutate(*values)
    if changed is not None:
        values = changed
    try:
        correlate(*values, capture_status)
        passed = True
        reason = "correlation accepted"
    except ValueError as error:
        passed = False
        reason = str(error)
    require(passed == expect_pass, "case result differs: " + name)
    cases.append({"case": name, "accepted": passed, "expected": expect_pass, "reason": reason})


case("exact route, native Run, child process and tool", lambda *v: None, True)
case("native Run changes machine", lambda r, p, n, s, t: (r, p, {**n, "machine": "other"}, s, t), False)
case("native Run changes actual tool", lambda r, p, n, s, t: (r, p, {**n, "actual_tool": "claude"}, s, t), False)
case("receipt names a different Dispatch", lambda r, p, n, s, t: (r, {**p, "dispatch": "DP-other"}, n, s, t), False)
case("terminal event names another process", lambda r, p, n, s, t: (r, p, n, s, {**t, "activity_ref": "act-other"}), False)
case("terminal event names another Run", lambda r, p, n, s, t: (r, p, n, s, {**t, "run_ref": "mach-other"}), False)
case("provider tool differs from selected executor", lambda r, p, n, s, t: (r, p, n, s, {**t, "actor": {"kind": "provider_cli", "id": "claude"}}), False)
case("exact before-run authority is absent", lambda r, p, n, s, t: (r, p, {**n, "approved_before_run": False}, s, t), False)
case("launch failure has no started process", lambda r, p, n, s, t: (r, p, n, {**s, "event_type": "agent.process.launch_failed"}, t), False)
case("best-effort recorder unavailable", lambda *v: None, False,
     capture_status="recorder-unavailable")
case("nonzero process still FINISHes with failure outcome",
     lambda r, p, n, s, t: (r, p, n, s, {**t, "event_type": "agent.process.failed", "exit_code": 1}), True)
cases[-1]["reason"] = "FINISH means process ended; outcome remains failed"

bad_run = copy.deepcopy(result)
bad_run["execution_correlation"]["run_id"] = "mach-other"
bad_manifest = copy.deepcopy(result)
bad_manifest["execution_correlation"]["manifest_sha256"] = sha("different-manifest")
bad_tool = copy.deepcopy(result)
bad_tool["execution_correlation"]["activity_ref"] = "act-other"
for name, value, expected_bound in [
        ("exact return correlation", result, True),
        ("correlation points to another Run", bad_run, False),
        ("correlation points to another manifest", bad_manifest, False),
        ("correlation points to another child process", bad_tool, False),
        ("return has no process correlation", {"dispatch": route["dispatch"]}, False)]:
    accepted = return_is_bound(value, route, process, start, terminal)
    require(accepted == expected_bound, "return linkage case differs: " + name)
    cases.append({"case": name, "accepted": accepted, "expected": expected_bound,
                  "reason": "exact correlation" if accepted else "unattributed to this child process"})

# The existing MAKE receive contract has no correlation field. This case is
# deliberately not made a hard receive refusal: bytes can still be verified,
# but an absent envelope must stay explicitly unattributed.
unattributed = {"dispatch": route["dispatch"], "result_sha256": result["result_sha256"],
                "manifest_sha256": manifest_hash}
require("execution_correlation" not in unattributed,
        "fixture should represent current byte-only return")
cases.append({"case": "hash-valid return without process correlation",
              "accepted": True, "expected": "byte-verified; executor unattributed",
              "reason": "do not invent a c98/c99 claim from absent Mach linkage"})

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "records.jsonl").write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in trace), encoding="utf-8")
report = {
    "experiment": "run-digest-attribution-001",
    "status": "synthetic target-contract probe; not current MAKE/Mach integration",
    "source_revisions": {"MAKE": "f670eb4", "Mach": "ea804d6"},
    "coordinates": {str(c): {"candidate": name, "nature": nature(c)} for c, name in
                     [(98, "START"), (99, "FINISH"), (64, "CAPTURE"), (2, "CREATE"), (66, "JOURNAL")]},
    "cases": cases,
    "composed_rows": len(trace),
    "full_coordinate_nature_preserved": True,
    "crosslinks": {"dispatch_to_run": True, "run_to_activity": True,
                   "activity_to_return_manifest": True, "capture_to_journal_hash": True},
    "limitations": [
        "no live MAKE/Mach/Stream code executed",
        "Mach activity JSONL is best-effort and not shown here to be tamper-proof",
        "O=self for c98/c99 depends on the explicit work_owner = frozen executor actor assumption",
        "actual MAKE route.receive does not currently bind Mach activity IDs/events into the Digest",
        "correlation does not authenticate an individual human or prove returned content truth",
    ],
}
(OUT / "results.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": report["experiment"], "cases": len(cases),
                  "composed_rows": len(trace), "coordinates_preserved": True}, indent=2))
