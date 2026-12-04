#!/usr/bin/env python3
"""Test a source-grounded c2 → c66 → c10 Digest candidate composition.

The fixture models MAKE's current receive/review contract. It does not execute
MAKE, authenticate a worker, or claim that the proposed 128 verbs are adopted.
"""
import csv
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
POSITIONS = {
    int(row["coordinate"]): row
    for row in csv.DictReader((HERE / "positions-128.csv").open(encoding="utf-8"))
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def nature(c):
    row = POSITIONS[c]
    return (row["frame_world"], row["sign_substance"], row["fact_possible"],
            row["self_other"], row["relation"], row["direction"])


def sha(value):
    raw = value if isinstance(value, bytes) else json.dumps(
        value, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def require_recorder_rights(recorder, for_actor=None, rights=None):
    rights = rights if rights is not None else state["grants"]
    if not any(g["kind"] == "709" and g["holder"] == recorder and
               g["scope"] == log_id and g["active"] for g in rights):
        raise ValueError("709 log-write grant is required for this log")
    if for_actor is not None and not any(
            g["kind"] == "706" and g["holder"] == recorder and
            g["scope"] == for_actor and g["active"] for g in rights):
        raise ValueError("706 record-for grant is required for this reviewer")


def setup_grant(identifier, kind, root, holder, scope, action):
    if kind not in ("706", "709"):
        raise ValueError("setup grant must be 706 or 709")
    return {"c": 12, "name": "GRANT", "nature": nature(12), "kind": kind,
            "rec": root, "actor": root, "subject": holder,
            "subject_owner": holder, "holder": holder, "scope": scope,
            "action": action,
            "active": True, "phase": "instant (proposed)", "id": identifier}


def capture_arrival(dispatch_id, recorder, source_actor, artifact_sha, boundary):
    require_recorder_rights(recorder)
    if not source_actor:
        raise ValueError("c64 world nature requires a named source")
    prior = state["arrivals"].get(dispatch_id)
    if prior:
        if prior["artifact_sha256"] != artifact_sha:
            raise ValueError("arrival changed on same Dispatch attempt")
        return {**prior, "replay": True}
    arrival = {"c": 64, "name": "CAPTURE", "nature": nature(64),
               "rec": recorder, "actor": recorder,
               "subject": "arrival:" + dispatch_id,
               "subject_owner": recorder, "boundary": boundary,
               "src": source_actor, "artifact_sha256": artifact_sha,
               "source_authentication": "not established by MAKE receive",
               "phase": "instant (proposed)"}
    state["arrivals"][dispatch_id] = arrival
    return arrival


def create_digest_identity(identifier, recorder, dispatch, owner=None, source=None):
    actor = recorder
    if identifier in state["identities"]:
        raise ValueError("Digest identity already exists")
    if dispatch not in state["arrivals"]:
        raise ValueError("c2 requires a captured return for this Dispatch")
    if source is not None:
        raise ValueError("c2 CREATE is frame-side; no world source belongs on this step")
    owner = owner or actor
    if owner != actor:
        raise ValueError("c2 self nature requires the creating actor to own the new identity")
    require_recorder_rights(recorder)
    entry = {"c": 2, "name": "CREATE", "nature": nature(2), "rec": recorder,
             "actor": actor,
             "subject": identifier, "subject_owner": owner, "dispatch": dispatch,
             "src": None, "phase": "instant (proposed)"}
    state["identities"][identifier] = {"owner": owner, "dispatch": dispatch}
    return entry


def journal_digest(identifier, recorder, manifest, source_actor):
    actor = recorder
    identity = state["identities"].get(identifier)
    if not identity:
        raise ValueError("c66 requires the Digest identity created at c2")
    if identity["owner"] != actor:
        raise ValueError("c66 self nature requires actor to own the Digest subject")
    if not source_actor:
        raise ValueError("c66 world nature requires a named source")
    arrival = state["arrivals"].get(identity["dispatch"])
    if not arrival:
        raise ValueError("c66 requires the prior c64 arrival")
    if arrival["src"] != source_actor:
        raise ValueError("c66 source differs from the captured arrival")
    if arrival["artifact_sha256"] != manifest["result_sha256"]:
        raise ValueError("c66 evidence differs from captured return bytes")
    require_recorder_rights(recorder)
    manifest_sha = sha(manifest)
    prior = state["journal"].get((identifier, "manifest_sha256"))
    if prior and prior != manifest_sha:
        raise ValueError("immutable Digest manifest changed; create a new attempt")
    entry = {"c": 66, "name": "JOURNAL", "nature": nature(66), "rec": recorder,
             "actor": actor,
             "subject": identifier, "subject_owner": identity["owner"],
             "property": "manifest_sha256", "value": manifest_sha,
             "src": source_actor, "src_authentication": "not established by MAKE receive",
             "evidence": manifest["result_sha256"], "phase": "instant (proposed)"}
    state["journal"][(identifier, "manifest_sha256")] = manifest_sha
    return entry


def attest_digest(identifier, recorder, reviewer, authenticated_reviewer,
                  manifest_sha, rights=None):
    identity = state["identities"].get(identifier)
    if not identity:
        raise ValueError("c10 requires an existing Digest identity")
    if reviewer != authenticated_reviewer:
        raise ValueError("for must equal the authenticated reviewer principal")
    if reviewer == identity["owner"]:
        raise ValueError("c10 other nature forbids self-review")
    if state["journal"].get((identifier, "manifest_sha256")) != manifest_sha:
        raise ValueError("review must cite the exact immutable Digest manifest")
    require_recorder_rights(recorder, reviewer, rights)
    return {"c": 10, "name": "ATTEST", "nature": nature(10), "rec": recorder,
            "actor": reviewer,
            "subject": identifier, "subject_owner": identity["owner"],
            "for": reviewer, "reviewed_sha256": manifest_sha,
            "phase": "instant (proposed)"}


require(len(POSITIONS) == 128, "candidate table must contain 128 positions")
require(nature(2) == ("frame", "sign", "fact", "self", "is", "into"),
        "c2 candidate nature must stay exact")
require(nature(66) == ("world", "sign", "fact", "self", "is", "into"),
        "c66 candidate nature must stay exact")
require(nature(10) == ("frame", "sign", "fact", "other", "is", "into"),
        "c10 candidate nature must stay exact")
require(nature(64) == ("world", "sign", "fact", "self", "in", "into"),
        "c64 candidate nature must stay exact")
require(nature(12) == ("frame", "sign", "fact", "other", "may", "into"),
        "c12 candidate nature must stay exact")
require(sum(a != b for a, b in zip(nature(2), nature(66))) == 1,
        "c2 and c66 must differ only by F: frame/world")
require(sum(a != b for a, b in zip(nature(64), nature(66))) == 1,
        "c64 and c66 must differ only by R: in/is")

actor = "service:make-writer@deb"
root = "principal:stream-root"
reviewer = "unix:deb:4242:reviewer"
log_id = "log:genero-main"
digest_id = "digest:dispatch-001"
dispatch = {"id": "dispatch:001", "sha256": "sha256:dispatch-001",
            "selected_actor": "agent:researcher"}
result = {"dispatch": dispatch["id"], "result_sha256": "sha256:return-001",
          "files": [{"path": "mapping.csv", "sha256": "sha256:mapping-001"}],
          "status": "complete", "limitations": ["reported actor not authenticated"]}
manifest = {"schema": 1, "digest": digest_id, "dispatch": dispatch["id"],
            "dispatch_sha256": dispatch["sha256"], "result_sha256": sha(result),
            "status": result["status"], "files": result["files"],
            "limitations": result["limitations"]}
state = {"arrivals": {}, "identities": {}, "journal": {}, "grants": []}
grant_709 = setup_grant("setup:709", "709", root, actor, log_id, "append")
grant_706 = setup_grant("setup:706", "706", root, actor, reviewer, "record")
state["grants"] = [grant_709, grant_706]

arrival = capture_arrival(dispatch["id"], actor, dispatch["selected_actor"],
                          sha(result), "boundary:make-intake")
require(digest_id not in state["identities"],
        "c64 CAPTURE records arrival but does not create Digest identity")
created = create_digest_identity(digest_id, actor, dispatch["id"])
journaled = journal_digest(digest_id, actor, manifest, dispatch["selected_actor"])
manifest_sha = sha(manifest)
review = attest_digest(digest_id, actor, reviewer, reviewer, manifest_sha)

cases = []


def refusal(label, fn, prefix):
    try:
        fn()
    except ValueError as error:
        require(str(error).startswith(prefix), f"{label}: unexpected refusal: {error}")
        cases.append({"case": label, "result": "refuse: " + str(error)})
    else:
        raise AssertionError(label + ": expected refusal")


refusal("c66 without source", lambda: journal_digest(digest_id, actor, manifest, None),
        "c66 world nature")
refusal("c2 before arrival", lambda: create_digest_identity(
    "digest:missing-arrival", actor, "dispatch:missing"), "c2 requires a captured return")
refusal("c66 without created identity", lambda: journal_digest(
    "digest:missing-identity", actor, manifest, dispatch["selected_actor"]),
    "c66 requires the Digest identity")
refusal("c64 changed return on same attempt", lambda: capture_arrival(
    dispatch["id"], actor, dispatch["selected_actor"], "sha256:changed",
    "boundary:make-intake"), "arrival changed")
refusal("c66 source differs from arrival", lambda: journal_digest(
    digest_id, actor, manifest, "agent:other"), "c66 source differs")
refusal("c66 under non-owner actor", lambda: journal_digest(
    digest_id, "service:other", manifest, dispatch["selected_actor"]), "c66 self nature")
refusal("c66 changed bytes on same attempt", lambda: journal_digest(
    digest_id, actor, {**manifest, "status": "partial"}, dispatch["selected_actor"]),
    "immutable Digest manifest changed")
refusal("c10 self-review", lambda: attest_digest(
    digest_id, actor, actor, actor, manifest_sha), "c10 other nature")
refusal("c10 forged for actor", lambda: attest_digest(
    digest_id, actor, "unix:deb:5252:other", reviewer, manifest_sha), "for must equal")
refusal("c10 changed manifest hash", lambda: attest_digest(
    digest_id, actor, reviewer, reviewer, "sha256:changed"), "review must cite")
refusal("c10 without 706", lambda: attest_digest(
    digest_id, actor, reviewer, reviewer, manifest_sha, [grant_709]), "706 record-for")
refusal("c10 without 709", lambda: attest_digest(
    digest_id, actor, reviewer, reviewer, manifest_sha, [grant_706]), "709 log-write")

cases.extend([
    {"case": "c64 captures return without creating Digest identity", "result":
     "accept; c2 is a separate identity-creation step"},
    {"case": "c2 creates MAKE-owned Digest identity", "result": "accept"},
    {"case": "c66 writes immutable source-backed Digest hash", "result": "accept"},
    {"case": "c10 reviews exact Digest as a different actor", "result": "accept"},
    {"case": "selected worker source field", "result":
     "present from frozen Dispatch; actual worker/tool authentication is not established"},
])

print(json.dumps({
    "experiment": "digest-identity-journal-composition-001",
    "status": "source-grounded synthetic candidate composition; not owner-adopted",
    "positions": {str(c): {"name": POSITIONS[c]["proposed_name"],
                             "nature": nature(c)} for c in (2, 66, 10)},
    "trace": [{"step": "BIND declarations", "position": "unassigned",
               "effect": "declarations only; no activation or writer rights"},
              grant_709, grant_706, arrival, created, journaled, review],
    "make_source_contract": {
        "receive": "profile creates/uses one Digest identity per Dispatch attempt; immutable manifest is written and its hash bound",
        "replay": "same input returns the same Digest; changed input on that attempt is refused",
        "review": "decision binds reviewed_sha256; terminal review is immutable",
        "source_authentication": "verify_result checks Dispatch binding and file hashes, not actual worker identity",
    },
    "cases": cases,
}, indent=2, sort_keys=True))
