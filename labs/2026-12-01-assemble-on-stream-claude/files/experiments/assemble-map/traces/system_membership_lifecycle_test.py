#!/usr/bin/env python3
"""Probe a candidate System-release invitation/admission against v0.1b.

The candidate relationship is c24 INVITE -> c8 ADMIT (only M changes). The
Reader validates the record lifecycle; it does not load the System or Packs.
"""
import csv
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LAB_ROOT = ROOT.parents[2]
OUT = ROOT / "system-membership-lifecycle-001"
POSITIONS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}
sys.path.insert(0, str(LAB_ROOT / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

ROOT_ACTOR = "principal:collaboration-owner"
PUBLISHER = "principal:system-publisher"
OPERATOR = "principal:system-operator"
LOG_ID = "log:genero-pilot"
COLLAB = "boundary:collaboration:pilot"
SYSTEM = "system:genero:sha256-" + "a" * 64
OTHER_SYSTEM = "system:genero:sha256-" + "b" * 64


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def nature(position):
    row = POSITIONS[position]
    return tuple(row[key] for key in (
        "frame_world", "sign_substance", "fact_possible", "self_other",
        "relation", "direction"))


def append(log, body):
    result = log.append([body])[-1]
    return {"accepted": result.accepted, "code": result.code,
            "reason": result.reason, "position": result.pos,
            "coordinate": result.c}


def grant(log, holder, target, actions):
    result = append(log, {"R": "may", "D": 0, "M": 0,
        "phase": "instant", "rec": ROOT_ACTOR, "for": ROOT_ACTOR,
        "s": holder, "o": target, "k": actions})
    require(result["accepted"] and result["coordinate"] == 12, result)
    return result


require(len(POSITIONS) == 128, "candidate table must contain 128 positions")
require(nature(24) == ("frame", "sign", "possible", "other", "in", "into"),
        "c24 must be frame/sign/possible/other/in/into")
require(nature(8) == ("frame", "sign", "fact", "other", "in", "into"),
        "c8 must be frame/sign/fact/other/in/into")
require(24 ^ 8 == 16, "INVITE to ADMIT must change M only")

with tempfile.TemporaryDirectory(prefix="genero-system-membership-") as temp:
    log = LogFile(Path(temp) / "system.log")
    log.init(ROOT_ACTOR, log_name=LOG_ID)

    collaboration_fact = append(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": ROOT_ACTOR, "for": ROOT_ACTOR,
        "s": COLLAB, "o": "property:authority", "k": "kind:collaboration",
        "m": "owner-controlled"})
    publisher_log_right = grant(log, PUBLISHER, LOG_ID, ["record"])
    system_fact = append(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": PUBLISHER, "for": PUBLISHER,
        "s": SYSTEM, "o": "property:manifest-sha256", "k": "kind:system-release",
        "m": "a" * 64})
    require(collaboration_fact["accepted"] and collaboration_fact["coordinate"] == 2,
            collaboration_fact)
    require(system_fact["accepted"] and system_fact["coordinate"] == 2,
            system_fact)

    log_right = grant(log, OPERATOR, LOG_ID, ["record"])
    admission_grant = grant(log, OPERATOR, COLLAB, [8])
    invite_body = {"R": "in", "D": 0, "M": 1, "phase": "instant",
        "rec": OPERATOR, "for": OPERATOR, "s": SYSTEM, "o": COLLAB,
        "k": "kind:system-release",
        "ev": {"under": [admission_grant["position"]]}}
    invitation = append(log, invite_body)
    require(invitation["accepted"] and invitation["coordinate"] == 24,
            invitation)

    after_invite, _ = log.reader()
    pending = after_invite.items[invitation["position"]]
    require(pending.kind == "pending" and pending.state == "live", pending)
    require(after_invite.members["auth"].get(SYSTEM, {}).get(COLLAB) is None,
            "invitation must not make the System an admitted member")

    admission_body = {**invite_body, "M": 0,
        "cites": invitation["position"]}
    admission = append(log, admission_body)
    require(admission["accepted"] and admission["coordinate"] == 8,
            admission)

    after_admission, _ = log.reader()
    settled = after_admission.items[invitation["position"]]
    member_position = after_admission.members["auth"].get(SYSTEM, {}).get(COLLAB)
    require(settled.state == "settled", settled)
    require(member_position == admission["position"], member_position)
    require(invitation["coordinate"] ^ admission["coordinate"] == 16,
            "settlement changed a bit beyond M")

    # The generic Reader does not require every c8 admission to cite a c24
    # invitation, and the broad c12 grant is not scoped to one manifest hash.
    # This is valid generic membership; a Genero policy that needs invitation
    # or exact-version selection must add a Pack guard.
    other_system_fact = append(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": PUBLISHER, "for": PUBLISHER,
        "s": OTHER_SYSTEM, "o": "property:manifest-sha256",
        "k": "kind:system-release", "m": "b" * 64})
    require(other_system_fact["accepted"] and other_system_fact["coordinate"] == 2,
            other_system_fact)
    direct_body = {**invite_body, "M": 0, "s": OTHER_SYSTEM}
    direct_admission = append(log, direct_body)
    require(direct_admission["accepted"] and direct_admission["coordinate"] == 8,
            direct_admission)
    after_direct, _ = log.reader()
    other_member_position = after_direct.members["auth"].get(
        OTHER_SYSTEM, {}).get(COLLAB)
    require(other_member_position == direct_admission["position"],
            other_member_position)

    # Current v0.1b Stream Packs can invalidate a coordinate/phase, but cannot
    # encode a conditional rule such as "c8 only if c24 cites this release".
    # Verify that the coarse invalidation blocks c8 even after a valid invite.
    policy_log = LogFile(Path(temp) / "system-policy.log")
    policy_log.init(ROOT_ACTOR, log_name="log:genero-policy-probe")
    policy_collab = append(policy_log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": ROOT_ACTOR, "for": ROOT_ACTOR,
        "s": COLLAB, "o": "property:authority", "k": "kind:collaboration"})
    grant(policy_log, PUBLISHER, "log:genero-policy-probe", ["record"])
    policy_system_fact = append(policy_log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": PUBLISHER, "for": PUBLISHER,
        "s": SYSTEM, "o": "property:manifest-sha256",
        "k": "kind:system-release", "m": "a" * 64})
    require(policy_collab["accepted"] and policy_system_fact["accepted"],
            (policy_collab, policy_system_fact))
    grant(policy_log, OPERATOR, "log:genero-policy-probe", ["record"])
    policy_admission_grant = grant(policy_log, OPERATOR, COLLAB, [8])
    policy_invite = append(policy_log, {**invite_body,
        "ev": {"under": [policy_admission_grant["position"]]}})
    require(policy_invite["accepted"] and policy_invite["coordinate"] == 24,
            policy_invite)
    policy_pack_hash = policy_log.bind(
        {"pack": "genero-no-admit-instant", "invalid": [[8, "instant"]]},
        ROOT_ACTOR)
    policy_admission = append(policy_log, {**invite_body,
        "M": 0, "cites": policy_invite["position"],
        "ev": {"under": [policy_admission_grant["position"]]}})
    require(not policy_admission["accepted"] and
            policy_admission["code"] == 700 and
            "position 8 in phase instant" in policy_admission["reason"],
            policy_admission)

    OUT.mkdir(exist_ok=True)
    result = {
        "experiment": "system-membership-lifecycle-001",
        "reader": "Python stream01b reference Reader",
        "status": "candidate record form; not a Genero activation or loader test",
        "system": SYSTEM,
        "also_admitted_system": OTHER_SYSTEM,
        "collaboration": COLLAB,
        "positions": {
            "invite": {"coordinate": invitation["coordinate"],
                "candidate": POSITIONS[24]["proposed_name"],
                "nature": nature(24), "result": invitation},
            "admit": {"coordinate": admission["coordinate"],
                "candidate": POSITIONS[8]["proposed_name"],
                "nature": nature(8), "result": admission},
            "xor": invitation["coordinate"] ^ admission["coordinate"],
            "changed_axis": "M only"},
        "grant": {"publisher_log_write_709": publisher_log_right,
            "operator_log_write_709": log_right,
            "business_admit_8": admission_grant},
        "lifecycle": {"before_admission": "pending; not in auth membership",
            "after_admission": "settled; in auth membership",
            "admitted_at": member_position,
            "direct_admission_without_invite": direct_admission,
            "direct_admitted_at": other_member_position,
            "generic_reader_requires_invite": False,
            "generic_grant_binds_one_manifest_hash": False},
        "stream_pack_policy_probe": {
            "pack_hash": policy_pack_hash,
            "invalid_rule": [8, "instant"],
            "invite_accepted": policy_invite,
            "admission_after_invite": policy_admission,
            "result": "coordinate-phase invalidation refuses c8 even when c24 exists",
            "conditional_invite_or_exact-release_guard_supported": False},
        "reader_boundary": (
            "The Reader validates pending-to-fact membership and authority. "
            "System dependency resolution, Pack loading, code installation, "
            "and runtime activation were not performed."),
        "limits": ["synthetic actors and identifiers only",
            "no authenticated writer or production adapter",
            "no System manifest dependency closure or loader executed"]}
    (OUT / "results.json").write_text(json.dumps(result, indent=2) + "\n",
                                      encoding="utf-8")
    (OUT / "records.jsonl").write_text("".join(
        json.dumps({"coordinate": row["coordinate"], "nature": row["nature"],
                    "position": row["result"]["position"]},
                   sort_keys=True) + "\n"
        for row in result["positions"].values() if isinstance(row, dict)),
        encoding="utf-8")
    print(json.dumps(result, indent=2))
