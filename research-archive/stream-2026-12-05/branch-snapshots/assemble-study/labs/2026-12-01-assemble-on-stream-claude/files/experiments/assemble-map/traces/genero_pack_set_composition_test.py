#!/usr/bin/env python3
"""Synthetic conjunction test for two Genero Packs constraining one c8 record."""
import copy
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PACK_DIR = ROOT.parent / "packs"
OUT = ROOT / "genero-pack-set-composition-001"
POSITIONS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}
NATURE_FIELDS = ("frame_world", "sign_substance", "fact_possible", "self_other", "relation", "direction")
assert tuple(POSITIONS[8][key] for key in NATURE_FIELDS) == (
    "frame", "sign", "fact", "other", "in", "into")
assert tuple(POSITIONS[10][key] for key in NATURE_FIELDS) == (
    "frame", "sign", "fact", "other", "is", "into")
assert tuple(POSITIONS[12][key] for key in NATURE_FIELDS) == (
    "frame", "sign", "fact", "other", "may", "into")
assert tuple(POSITIONS[24][key] for key in NATURE_FIELDS) == (
    "frame", "sign", "possible", "other", "in", "into")
assert tuple(POSITIONS[2][key] for key in NATURE_FIELDS) == (
    "frame", "sign", "fact", "self", "is", "into")
assert 24 ^ 8 == 16 and 2 ^ 10 == 8


def digest(path):
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()


profile = json.loads((PACK_DIR / "genero-system-admission-profile-v1.json").read_text())
profile_v2 = json.loads((PACK_DIR / "genero-system-admission-profile-v2.json").read_text())
declared = {}
for path in (PACK_DIR / "genero-system-admission-core-v1.json",
             PACK_DIR / "genero-release-integrity-v1.json",
             PACK_DIR / "genero-release-integrity-v2.json"):
    definition = json.loads(path.read_text())
    key = definition["name"] if definition["version"] == 1 else f"{definition['name']}-v{definition['version']}"
    declared[key] = (digest(path), definition)
history = json.loads((OUT / "history.json").read_text())
events = []
for source in history["events"]:
    event = dict(source)
    if event["kind"] == "bind":
        path = (OUT / event.pop("pack_file")).resolve()
        event.update(pack_hash=digest(path), pack_name=json.loads(path.read_text())["name"])
    events.append(event)


def active_pack_set(log, position):
    active = {}
    for bind in sorted((e for e in log if e["kind"] == "bind" and e["position"] < position),
                       key=lambda e: e["position"]):
        if bind["pack_hash"] not in {h for h, _ in declared.values()}:
            raise ValueError("unknown-pack-hash")
        current = active.get(bind["pack_name"])
        candidate = next(d for h, d in declared.values() if h == bind["pack_hash"])
        if current and current[0] == bind["pack_hash"]:
            continue  # exact rebind is idempotent
        if current:
            if candidate["version"] <= current[1]["version"]:
                raise ValueError("same-name-pack-version-must-increase")
            expected = {"name": current[1]["name"], "version": current[1]["version"]}
            if candidate.get("supersedes") != expected:
                raise ValueError("same-name-pack-replacement-requires-explicit-supersedes")
        elif candidate.get("supersedes"):
            raise ValueError("superseded-pack-is-not-active")
        active[bind["pack_name"]] = (bind["pack_hash"], candidate, bind["position"])
    return active


def predicate_passes(predicate, entry, prefix):
    coord = predicate["coordinate"]
    if predicate["id"] == "prior-invitation":
        linked = next((e for e in prefix if e["position"] == entry["invite_position"]), None)
        return bool(linked and linked["coordinate"] == coord == 24 and
                    all(linked.get(k) == entry.get(k) for k in predicate["same_fields"]))
    if predicate["id"] == "prior-action-grant":
        grant = next((e for e in prefix if e["position"] == entry["grant_position"]), None)
        return bool(grant and grant["coordinate"] == coord == 12 and
                    grant.get("holder") == entry.get("operator") and
                    grant.get("scope") == entry.get("collaboration") and
                    grant.get("action") == predicate["action"])
    if predicate["id"] == "prior-release-identity":
        return any(e.get("coordinate") == coord == 2 and
                   all(e.get(k) == entry.get(k) for k in predicate["same_fields"])
                   for e in prefix)
    if predicate["id"] == "prior-exact-release-approval":
        return any(e.get("coordinate") == coord == 10 and
                   e.get("owner") == predicate["owner"] and
                   all(e.get(k) == entry.get(k) for k in predicate["same_fields"])
                   for e in prefix)
    raise ValueError(f"unsupported-predicate:{predicate['id']}")


def duplicate_rule_ids(pack):
    ids = [rule["id"] for rule in pack["rules"]]
    return len(ids) != len(set(ids))


def evaluate(entry, log, active_profile=profile):
    if entry.get("coordinate") != 8:
        return {"verdict": "not-target"}
    active = active_pack_set(log, entry["position"])
    for required in active_profile["required_packs"]:
        actual = active.get(required["name"])
        if not actual or actual[0] != required["sha256"] or actual[1]["version"] != required["version"]:
            return {"verdict": "refuse", "reason": "required-pack-not-bound", "missing_pack": required["name"]}
    prefix = [e for e in log if e["position"] < entry["position"]]
    per_pack = []
    seen_rule_ids = set()
    for name in sorted(active):
        pack_hash, pack, bind_position = active[name]
        if pack["system"] != active_profile["system"]:
            return {"verdict": "refuse", "reason": "pack-system-mismatch"}
        if duplicate_rule_ids(pack):
            return {"verdict": "refuse", "reason": "duplicate-rule-id", "pack": name}
        for rule in pack["rules"]:
            local_key = (name, rule["id"])
            if local_key in seen_rule_ids:
                return {"verdict": "refuse", "reason": "duplicate-rule-id", "pack": name}
            seen_rule_ids.add(local_key)
            if rule["applies_to"]["coordinate"] != entry["coordinate"]:
                continue
            failed = [p["id"] for p in rule["predicates"] if not predicate_passes(p, entry, prefix)]
            per_pack.append({"pack": name, "hash": pack_hash, "bind_position": bind_position,
                "rule": rule["id"], "verdict": "refuse" if failed else "accept", "failed": failed})
    failures = [item for item in per_pack if item["verdict"] == "refuse"]
    return {"verdict": "refuse" if failures else "accept",
        "reason": "one-or-more-pack-rules-refused" if failures else "all-active-pack-rules-passed",
        "per_pack": per_pack,
        "projection_delta": "no-change" if failures else "member-added"}


base = next(e for e in events if e.get("coordinate") == 8)
accepted = evaluate(base, events)
assert accepted["verdict"] == "accept" and len(accepted["per_pack"]) == 2
assert [item["pack"] for item in accepted["per_pack"]] == [
    "release-integrity", "system-admission-core"]

approval_changed = copy.deepcopy(events)
next(e for e in approval_changed if e["position"] == 6)["owner"] = "unrecognized-owner"
approval_refusal = evaluate(base, approval_changed)
assert approval_refusal["verdict"] == "refuse"
assert {item["pack"]: item["verdict"] for item in approval_refusal["per_pack"]} == {
    "system-admission-core": "accept", "release-integrity": "refuse"}

missing_pack = [e for e in events if not (e["kind"] == "bind" and e["pack_name"] == "release-integrity")]
missing_refusal = evaluate(base, missing_pack)
assert missing_refusal == {"verdict": "refuse", "reason": "required-pack-not-bound",
    "missing_pack": "release-integrity"}

reordered = copy.deepcopy(events)
binds = [e for e in reordered if e["kind"] == "bind"]
binds[0]["position"], binds[1]["position"] = binds[1]["position"], binds[0]["position"]
reordered_result = evaluate(base, reordered)
assert reordered_result["verdict"] == accepted["verdict"]
assert {item["pack"] for item in reordered_result["per_pack"]} == {
    "system-admission-core", "release-integrity"}

# A changed file under an already-used name cannot masquerade as the same
# immutable version. Give the synthetic fork its own exact-content hash.
fork = copy.deepcopy(declared["system-admission-core"][1])
fork["rules"][0]["id"] = "system.admission.fork"
fork_bytes = json.dumps(fork, sort_keys=True, separators=(",", ":")).encode()
fork_hash = "sha256:" + hashlib.sha256(fork_bytes).hexdigest()
declared["synthetic-fork"] = (fork_hash, fork)
fork_log = copy.deepcopy(events)
fork_base = copy.deepcopy(base)
for event in fork_log:
    if event["position"] >= 2:
        event["position"] += 1
        if event.get("coordinate") == 8:
            event["invite_position"] += 1
            event["grant_position"] += 1
fork_base["position"] += 1
fork_log.append({"kind": "bind", "position": 2, "pack_name": "system-admission-core",
    "pack_hash": fork_hash})
try:
    active_pack_set(fork_log, fork_base["position"])
    raise AssertionError("same-name version fork was accepted")
except ValueError as error:
    assert str(error) == "same-name-pack-version-must-increase"

duplicate_pack = copy.deepcopy(declared["system-admission-core"][1])
duplicate_pack["rules"].append(copy.deepcopy(duplicate_pack["rules"][0]))
assert duplicate_rule_ids(duplicate_pack)

later_admission = next(e for e in events if e.get("coordinate") == 8 and e["position"] == 12)
upgrade_result = evaluate(later_admission, events, profile_v2)
assert upgrade_result["verdict"] == "accept"
integrity_result = next(item for item in upgrade_result["per_pack"]
    if item["pack"] == "release-integrity")
assert integrity_result["hash"] == profile_v2["required_packs"][1]["sha256"]
assert integrity_result["bind_position"] == 8
changed_upgrade_approval = copy.deepcopy(events)
next(e for e in changed_upgrade_approval if e["position"] == 10)["manifest_sha256"] = "sha256:manifest-wrong"
upgrade_refusal = evaluate(later_admission, changed_upgrade_approval, profile_v2)
assert upgrade_refusal["verdict"] == "refuse"
assert next(item for item in upgrade_refusal["per_pack"]
    if item["pack"] == "release-integrity")["failed"] == ["prior-exact-release-approval"]
assert evaluate(base, events, profile)["verdict"] == "accept"  # historical profile result unchanged

multiple_failures = copy.deepcopy(events)
next(e for e in multiple_failures if e["position"] == 4)["action"] = 9
next(e for e in multiple_failures if e["position"] == 6)["owner"] = "unrecognized-owner"
multiple_refusal = evaluate(base, multiple_failures, profile)
assert multiple_refusal["verdict"] == "refuse"
assert [(item["pack"], item["failed"]) for item in multiple_refusal["per_pack"]] == [
    ("release-integrity", ["prior-exact-release-approval"]),
    ("system-admission-core", ["prior-action-grant"])]
assert evaluate(base, list(reversed(multiple_failures)), profile) == multiple_refusal

result = {
    "experiment": "genero-pack-set-composition-001",
    "status": "candidate semantics; synthetic profile and records; not Stream Pack enforcement",
    "fixed_natures": {str(c): [POSITIONS[c][k] for k in NATURE_FIELDS]
        for c in (2, 8, 10, 12, 24)},
    "accept_all_active_packs": accepted,
    "approval_operand_mutation": approval_refusal,
    "missing_required_pack": missing_refusal,
    "bind_order_invariant": True,
    "same_name_version_fork": "refuse:same-name-pack-version-must-increase",
    "duplicate_rule_id": "refuse:duplicate-rule-id",
    "valid_version_upgrade": upgrade_result,
    "upgrade_approval_manifest_mutation": upgrade_refusal,
    "deterministic_multi_pack_refusal": multiple_refusal,
    "limits": ["profile's required Pack closure is a lab input, not a positioned Stream record",
        "record authorship and grant authenticity are not established",
        "no current Stream runtime evaluates the Pack set or predicates"]
}
OUT.mkdir(exist_ok=True)
(OUT / "results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"experiment": result["experiment"],
    "both_packs_apply": len(accepted["per_pack"]) == 2,
    "accepts_only_when_both_pass": approval_refusal["verdict"] == "refuse",
    "missing_required_pack_refuses": missing_refusal["verdict"] == "refuse",
    "bind_order_invariant": result["bind_order_invariant"],
    "same_name_version_fork_refuses": result["same_name_version_fork"].startswith("refuse:"),
    "duplicate_rule_id_refuses": result["duplicate_rule_id"].startswith("refuse:"),
    "valid_version_upgrade": upgrade_result["verdict"] == "accept",
    "upgrade_manifest_mutation_refuses": upgrade_refusal["verdict"] == "refuse",
    "multi_pack_failure_order_stable": evaluate(base, list(reversed(multiple_failures)), profile) == multiple_refusal}, indent=2))
