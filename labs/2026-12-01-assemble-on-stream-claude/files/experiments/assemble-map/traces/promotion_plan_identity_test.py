#!/usr/bin/env python3
"""Probe a plan-hash-derived capability principal with the v0.1b Reader.

The proposal is a candidate alternative to putting plan identity in a Pack
sidecar: c12 grants a hash-named principal, which acts on c72. The hash and
plan body here are synthetic; Store and Pack behavior are not implemented.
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


def digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def append(log, label, **fields):
    result = log.append([fields])[-1]
    row = {"label": label, "accepted": result.accepted, "code": result.code,
           "reason": result.reason, "position": result.pos, "c": result.c}
    if result.accepted:
        decoded = header.decode(log.lines()[-1].split(" ", 1)[0])
        row["nature"] = {"F": "world" if decoded.F else "frame",
                         "S": "substance" if decoded.S else "sign",
                         "M": "possible" if decoded.M else "fact",
                         "O": "other" if decoded.O else "self",
                         "R": decoded.R, "D": decoded.D}
    return row


def run():
    proposal = "sha256:" + digest({"join": "JN-0401", "proposal": "proposal-A"})
    baseline = "sha256:" + digest("store-v0")
    plan_hash = "sha256:" + digest({"start_state": baseline,
                                    "ordered_joins": [{"join": "JN-0401",
                                                       "proposal_sha256": proposal,
                                                       "base_state": baseline}],
                                    "resolutions": {}, "unreviewed": False})
    # Local names are limited to 256 UTF-8 bytes. The plan principal's local
    # name includes the full digest so a changed plan has a different identity.
    plan_actor = "service:store-promote-" + plan_hash.removeprefix("sha256:")
    changed_actor = "service:store-promote-" + digest({"changed": plan_hash})
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        log = LogFile(Path(tmp) / "plan.log")
        log.init("principal:reviewer", log_name="boundary:genero-test")

        for subject, over in (("service:genero-adapter", "boundary:genero-test"),
                              ("service:genero-adapter", "principal:reviewer"),
                              ("service:join", "boundary:genero-test"),
                              ("service:store", "boundary:genero-test")):
            rows.append(append(log, "recorder-authority", R="may", D=0, M=0,
                               phase="instant", rec="principal:reviewer", s=subject,
                               o=over, k=["record"]))
        rows.append(append(log, "join-authors-proposal", R="is", D=0, M=0,
                           phase="instant", rec="service:join", s="join:JN-0401",
                           o="thing:proposal-hash", k="kind:sha256", m=proposal))

        # Native c12 uses s as a plan-specific principal, while o/k still grant
        # the existing production boundary and actions. No header bit changes.
        rows.append(append(log, "plan-bound-c12", R="may", D=0, M=0,
                           phase="instant", rec="service:genero-adapter",
                           **{"for": "principal:reviewer"}, s=plan_actor,
                           o="boundary:store-production", k=[72]))
        rows.append(append(log, "adapter-may-record-for-plan-actor", R="may", D=0, M=0,
                           phase="instant", rec="service:genero-adapter",
                           **{"for": "principal:reviewer"}, s="service:genero-adapter",
                           o=plan_actor, k=["record"]))
        rows.append(append(log, "plan-bound-c72", R="in", D=0, M=0,
                           phase="instant", rec="service:genero-adapter",
                           **{"for": plan_actor}, s="join:JN-0401",
                           o="boundary:store-production", k="kind:join",
                           src="service:store"))

        # A different full-plan identity gets a distinct actor. Give the
        # recorder right so the refusal isolates Store authority, not 706/709.
        rows.append(append(log, "recorder-for-changed-plan-actor", R="may", D=0, M=0,
                           phase="instant", rec="service:genero-adapter",
                           **{"for": "principal:reviewer"}, s="service:genero-adapter",
                           o=changed_actor, k=["record"]))
        changed = append(log, "changed-plan-c72", R="in", D=0, M=0,
                         phase="instant", rec="service:genero-adapter",
                         **{"for": changed_actor}, s="join:JN-0401",
                         o="boundary:store-production", k="kind:join",
                         src="service:store")
        rows.append(changed)

    accepted = [r for r in rows if r["label"] != "changed-plan-c72"]
    expected = {"plan-bound-c12": 12, "plan-bound-c72": 72}
    nature_checks = {name: next(r["c"] for r in rows if r["label"] == name) == c
                     for name, c in expected.items()}
    summary = {"experiment": "promotion-plan-identity-001", "plan_sha256": plan_hash,
               "plan_actor": plan_actor, "changed_plan_actor": changed_actor,
               "rows": rows,
               "accepted_plan_records": all(r["accepted"] for r in accepted),
               "changed_plan_actor_refused_for_store_effect":
                   not changed["accepted"] and changed["code"] == 705,
               "candidate_natures_preserved": nature_checks,
               "limits": [
                   "synthetic plan digest; not MAKE's production plan serializer",
                   "a Pack/service must authenticate the hash-named principal and ensure each c72 Join is in its committed plan",
                   "the test does not claim the generic Reader understands plan hashes or capability names",
                   "c3 remains Store-owned and follows the committed state change separately",
               ]}
    out = Path(__file__).resolve().parent / "promotion-plan-identity-001"
    out.mkdir(parents=True, exist_ok=True)
    (out / "results.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return (summary["accepted_plan_records"]
            and summary["changed_plan_actor_refused_for_store_effect"]
            and all(nature_checks.values()))


if __name__ == "__main__" and not run():
    raise SystemExit(1)
