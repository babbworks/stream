#!/usr/bin/env python3
"""Synthetic conformance vector for Pack-version and prefix replay semantics.

The v0.1b Reader does not run conditional Pack rules. This small pure evaluator
tests the candidate Genero rule contract against the published 128 table.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "genero-pack-rule-replay-001"
POSITIONS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}


def canonical_hash(value):
    data = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(data).hexdigest()


def nature(c):
    row = POSITIONS[c]
    return tuple(row[key] for key in ("frame_world", "sign_substance",
        "fact_possible", "self_other", "relation", "direction"))


def active_pack(entries, position):
    binds = [entry for entry in entries
        if entry["kind"] == "bind" and entry["position"] <= position]
    if not binds:
        return None
    bind = max(binds, key=lambda entry: entry["position"])
    return PACKS[bind["pack_hash"]], bind


def evaluate(entry, entries):
    pack_choice = active_pack(entries, entry["position"])
    if not pack_choice:
        return {"verdict": "unavailable", "reason": "no-pack-bound"}
    pack, bind = pack_choice
    prefix = [item for item in entries if item["position"] < entry["position"]]
    by_position = {item["position"]: item for item in prefix}
    if entry.get("coordinate") != 8:
        return {"verdict": "not-an-admission", "pack_hash": bind["pack_hash"]}

    invite = by_position.get(entry.get("invite_position"))
    grant = by_position.get(entry.get("grant_position"))
    if not invite or invite.get("coordinate") != 24 or (
            invite.get("release"), invite.get("collaboration")) != (
            entry.get("release"), entry.get("collaboration")):
        return {"verdict": "refuse", "reason": "prior-matching-invite-required",
                "pack_hash": bind["pack_hash"], "bind_position": bind["position"]}
    if (not grant or grant.get("coordinate") != 12 or
            (entry["operator"], entry["collaboration"], 8) != (
                grant.get("holder"), grant.get("scope"), grant.get("action"))):
        return {"verdict": "refuse", "reason": "prior-scoped-grant-required",
                "pack_hash": bind["pack_hash"], "bind_position": bind["position"]}
    if pack["require_exact_release_approval"]:
        approvals = [item for item in prefix if item.get("coordinate") == 10
            and item.get("release") == entry["release"]
            and item.get("collaboration") == entry["collaboration"]
            and item.get("owner") == "collaboration-owner"]
        if not approvals:
            return {"verdict": "refuse", "reason": "prior-exact-release-approval-required",
                    "pack_hash": bind["pack_hash"], "bind_position": bind["position"]}
    identities = [item for item in prefix if item.get("coordinate") == 2
        and item.get("release") == entry["release"]
        and item.get("manifest_sha256") == entry.get("manifest_sha256")]
    if not identities:
        return {"verdict": "refuse", "reason": "prior-matching-release-identity-required",
                "pack_hash": bind["pack_hash"], "bind_position": bind["position"]}
    return {"verdict": "accept", "reason": "all-pack-predicates-pass",
            "pack_hash": bind["pack_hash"], "bind_position": bind["position"],
            "evidence_positions": [entry["invite_position"], entry["grant_position"],
                *([approvals[-1]["position"]] if pack["require_exact_release_approval"] else []),
                identities[-1]["position"]]}


PACKS = {
    canonical_hash({"name": "system-admission", "version": 1,
                    "require_exact_release_approval": False}): {
        "name": "system-admission", "version": 1,
        "require_exact_release_approval": False},
    canonical_hash({"name": "system-admission", "version": 2,
                    "require_exact_release_approval": True}): {
        "name": "system-admission", "version": 2,
        "require_exact_release_approval": True},
}
PACK_V1, PACK_V2 = list(PACKS)
COLLAB = "boundary:collaboration:pilot"
OPERATOR = "principal:system-operator"

entries = [
    {"kind": "bind", "position": 1, "pack_hash": PACK_V1},
    {"kind": "record", "position": 2, "coordinate": 2,
     "release": "system:release:v1", "manifest_sha256": "sha256:manifest-v1"},
    {"kind": "record", "position": 3, "coordinate": 12,
     "holder": OPERATOR, "scope": COLLAB, "action": 8},
    {"kind": "record", "position": 4, "coordinate": 24,
     "release": "system:release:v1", "collaboration": COLLAB},
    {"kind": "record", "position": 5, "coordinate": 8,
     "release": "system:release:v1", "manifest_sha256": "sha256:manifest-v1",
     "collaboration": COLLAB, "operator": OPERATOR,
     "invite_position": 4, "grant_position": 3},
    {"kind": "bind", "position": 6, "pack_hash": PACK_V2},
    {"kind": "record", "position": 7, "coordinate": 2,
     "release": "system:release:v2", "manifest_sha256": "sha256:manifest-v2"},
    {"kind": "record", "position": 8, "coordinate": 10,
     "release": "system:release:v2", "manifest_sha256": "sha256:manifest-v2",
     "collaboration": COLLAB, "owner": "collaboration-owner"},
    {"kind": "record", "position": 9, "coordinate": 24,
     "release": "system:release:v2", "collaboration": COLLAB},
    {"kind": "record", "position": 10, "coordinate": 8,
     "release": "system:release:v2", "manifest_sha256": "sha256:manifest-v2",
     "collaboration": COLLAB, "operator": OPERATOR,
     "invite_position": 9, "grant_position": 3},
    {"kind": "record", "position": 11, "coordinate": 2,
     "release": "system:release:v3", "manifest_sha256": "sha256:manifest-v3"},
    {"kind": "record", "position": 12, "coordinate": 24,
     "release": "system:release:v3", "collaboration": COLLAB},
    {"kind": "record", "position": 13, "coordinate": 8,
     "release": "system:release:v3", "manifest_sha256": "sha256:manifest-v3",
     "collaboration": COLLAB, "operator": OPERATOR,
     "invite_position": 12, "grant_position": 3},
]

assert len(POSITIONS) == 128
assert nature(24) == ("frame", "sign", "possible", "other", "in", "into")
assert nature(8) == ("frame", "sign", "fact", "other", "in", "into")
assert 24 ^ 8 == 16
assert nature(2) == ("frame", "sign", "fact", "self", "is", "into")
assert nature(10) == ("frame", "sign", "fact", "other", "is", "into")
assert 2 ^ 10 == 8

admissions = [entry for entry in entries if entry.get("coordinate") == 8]
first_evaluation = [evaluate(entry, entries) for entry in admissions]
reopened_evaluation = [evaluate(entry, json.loads(json.dumps(entries)))
                       for entry in admissions]
assert first_evaluation == reopened_evaluation
assert [item["verdict"] for item in first_evaluation] == ["accept", "accept", "refuse"]
assert first_evaluation[0]["pack_hash"] == PACK_V1
assert first_evaluation[1]["pack_hash"] == PACK_V2
assert first_evaluation[2]["reason"] == "prior-exact-release-approval-required"

# A newer Pack can be used for a separate retrospective Lens, but it does not
# replace the historical verdict computed under the Pack active at position 5.
audit_entry = {**admissions[0], "position": 5}
audit_entries = [{**entry, "pack_hash": PACK_V2}
    if entry["kind"] == "bind" else entry
    for entry in entries if entry["position"] < 5]
retrospective_audit = evaluate(audit_entry, audit_entries)
assert retrospective_audit["verdict"] == "refuse"
assert first_evaluation[0]["verdict"] == "accept"

result = {
    "experiment": "genero-pack-rule-replay-001",
    "status": "synthetic evaluator vectors; not current Stream Pack enforcement",
    "packs": [{"hash": PACK_V1, **PACKS[PACK_V1]},
              {"hash": PACK_V2, **PACKS[PACK_V2]}],
    "fixed_natures": {str(c): {"candidate_name": POSITIONS[c]["proposed_name"],
        "nature": list(nature(c))} for c in (2, 8, 10, 12, 24)},
    "admissions": [{"position": entry["position"], "release": entry["release"],
        "active_pack_hash": verdict["pack_hash"], "verdict": verdict["verdict"],
        "reason": verdict["reason"], "evidence_positions": verdict.get("evidence_positions", [])}
        for entry, verdict in zip(admissions, first_evaluation)],
    "append_reopen_equal": first_evaluation == reopened_evaluation,
    "historical_admission_position_5": first_evaluation[0],
    "retrospective_lens_under_v2": retrospective_audit,
    "historical_verdict_rewritten": False,
    "limits": ["Pack BIND sequence is synthetic and not written through the v0.1b Reader",
        "no current Stream Pack runtime evaluates these conditional rules",
        "the trace demonstrates proposed version/prefix semantics, not deployed behavior"],
}
OUT.mkdir(exist_ok=True)
(OUT / "results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"experiment": result["experiment"],
    "outcomes": [item["verdict"] for item in first_evaluation],
    "versions_pinned_by_position": [first_evaluation[0]["pack_hash"],
        first_evaluation[1]["pack_hash"], first_evaluation[2]["pack_hash"]],
    "append_reopen_equal": result["append_reopen_equal"],
    "historical_verdict_rewritten": result["historical_verdict_rewritten"]}, indent=2))
