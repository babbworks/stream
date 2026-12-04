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
PACK_DIR = ROOT.parent / "packs"
VECTOR_FILE = OUT / "vectors.json"
POSITIONS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}


def nature(c):
    row = POSITIONS[c]
    return tuple(row[key] for key in ("frame_world", "sign_substance",
        "fact_possible", "self_other", "relation", "direction"))


def active_pack(entries, position):
    binds = [entry for entry in entries
        if entry["kind"] == "bind" and entry["position"] <= position]
    if not binds:
        return None
    current = None
    for bind in sorted(binds, key=lambda entry: entry["position"]):
        candidate = PACKS[bind["pack_hash"]]
        if current and candidate["name"] == current[0]["name"]:
            expected = {"name": current[0]["name"], "version": current[0]["version"]}
            if candidate.get("supersedes") != expected:
                raise ValueError("Pack version replacement must explicitly supersede the active version")
        elif current and candidate.get("supersedes"):
            raise ValueError("Pack declares a superseded version that is not active")
        current = candidate, bind
    return current


def pack_requires_release_approval(pack):
    return any(predicate.get("id") == "prior-exact-release-approval"
        for rule in pack["rules"] for predicate in rule["predicates"])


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
    approvals = []
    if pack_requires_release_approval(pack):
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
                *([approvals[-1]["position"]] if approvals else []),
                identities[-1]["position"]]}


PACKS = {}
PACK_PATHS = {}
for pack_path in sorted(PACK_DIR.glob("genero-system-admission-v*.json")):
    raw = pack_path.read_bytes()
    pack_hash = "sha256:" + hashlib.sha256(raw).hexdigest()
    definition = json.loads(raw)
    assert definition["format"] == "GENERO-PACK-RULES/1"
    assert definition["evaluator"] == "genero-rule-evaluator/1"
    PACKS[pack_hash] = definition
    PACK_PATHS[str(pack_path.relative_to(ROOT.parent))] = pack_hash
PACK_V1 = next(h for h, d in PACKS.items() if d["version"] == 1)
PACK_V2 = next(h for h, d in PACKS.items() if d["version"] == 2)
history = json.loads((OUT / "history.json").read_text(encoding="utf-8"))
assert history["format"] == "GENERO-PACK-REPLAY-HISTORY/1"
entries = []
for source_event in history["events"]:
    event = dict(source_event)
    if event["kind"] == "bind":
        pack_path = (OUT / event.pop("pack_file")).resolve()
        event["pack_hash"] = "sha256:" + hashlib.sha256(pack_path.read_bytes()).hexdigest()
    entries.append(event)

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

vectors = json.loads(VECTOR_FILE.read_text(encoding="utf-8"))
assert vectors["format"] == "GENERO-PACK-CONFORMANCE-VECTORS/1"
assert len(vectors["vectors"]) == len(admissions)
for vector, entry, verdict in zip(vectors["vectors"], admissions, first_evaluation):
    expected = vector["expected"]
    replay = evaluate(entry, json.loads(json.dumps(entries)))
    pack_path = str((OUT / vector["active_pack"]).resolve().relative_to(ROOT.parent))
    assert vector["position"] == entry["position"]
    assert verdict["pack_hash"] == PACK_PATHS[pack_path]
    assert (verdict["verdict"], verdict["reason"]) == (
        expected["verdict"], expected["reason"])
    assert verdict.get("evidence_positions", []) == expected["evidence_positions"]
    assert replay["verdict"] == expected["replay_verdict"]
    expected_delta = "member-added" if verdict["verdict"] == "accept" else "no-change"
    assert expected_delta == expected["projection_delta"]

# Mutations probe whether identity and authority operands are actually bound to
# their cited prefix records, rather than merely present somewhere in history.
mutation_outcomes = []
for vector in vectors.get("mutation_vectors", []):
    target = next(entry for entry in admissions
        if entry["position"] == vector["target_position"])
    mutated_entry = dict(target)
    mutated_history = json.loads(json.dumps(entries))
    mutation = vector["mutation"]
    if mutation["scope"] == "entry":
        mutated_entry[mutation["field"]] = mutation["value"]
    else:
        source = next(item for item in mutated_history
            if item["position"] == mutation["position"])
        source[mutation["field"]] = mutation["value"]
    actual = evaluate(mutated_entry, mutated_history)
    assert (actual["verdict"], actual["reason"]) == (
        vector["expected"]["verdict"], vector["expected"]["reason"]), vector["id"]
    mutation_outcomes.append({"id": vector["id"], "verdict": actual["verdict"],
        "reason": actual["reason"]})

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
    "pack_files": {path: pack_hash for path, pack_hash in PACK_PATHS.items()},
    "fixed_natures": {str(c): {"candidate_name": POSITIONS[c]["proposed_name"],
        "nature": list(nature(c))} for c in (2, 8, 10, 12, 24)},
    "admissions": [{"position": entry["position"], "release": entry["release"],
        "active_pack_hash": verdict["pack_hash"], "verdict": verdict["verdict"],
        "reason": verdict["reason"], "evidence_positions": verdict.get("evidence_positions", []),
        "projection_delta": "member-added" if verdict["verdict"] == "accept" else "no-change"}
        for entry, verdict in zip(admissions, first_evaluation)],
    "append_reopen_equal": first_evaluation == reopened_evaluation,
    "historical_admission_position_5": first_evaluation[0],
    "retrospective_lens_under_v2": retrospective_audit,
    "historical_verdict_rewritten": False,
    "conformance_vectors": vectors,
    "mutation_outcomes": mutation_outcomes,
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
