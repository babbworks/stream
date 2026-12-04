#!/usr/bin/env python3
"""Probe a candidate Genero guard over the c2/c10/c12/c24/c8 composition.

The v0.1b Reader supplies typed records, authority and c24->c8 continuity.
The candidate Genero guard requires the invitation, exact release approval,
and agreement between the release identity and its manifest digest.
"""
import csv
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LAB_ROOT = ROOT.parents[2]
OUT = ROOT / "system-admission-guard-contract-001"
POSITIONS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}
sys.path.insert(0, str(LAB_ROOT / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

OWNER = "principal:collaboration-owner"
PUBLISHER = "principal:system-publisher"
OPERATOR = "principal:system-operator"
COLLAB = "boundary:collaboration:pilot"
LOG_ID = "log:genero-admission-guard"
RELEASE_A = "system:genero:sha256-" + "a" * 64
RELEASE_B = "system:genero:sha256-" + "b" * 64


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def append(log, body):
    result = log.append([body])[-1]
    return {"accepted": result.accepted, "code": result.code,
            "reason": result.reason, "position": result.pos,
            "coordinate": result.c}


def grant(log, holder, target, actions):
    result = append(log, {"R": "may", "D": 0, "M": 0,
        "phase": "instant", "rec": OWNER, "for": OWNER,
        "s": holder, "o": target, "k": actions})
    require(result["accepted"] and result["coordinate"] == 12, result)
    return result


def digest_of(release):
    return release.rsplit("-", 1)[1]


def candidate_guard(reader, admission_pos, release, collaboration, owner):
    """Return accepted/reason for a proposed Genero admission contract."""
    admission = reader.items.get(admission_pos)
    if not admission or admission.c != 8:
        return False, "not-c8-admission"
    if admission.slots.get("s") != release or admission.slots.get("o") != collaboration:
        return False, "admission-operands-mismatch"
    cited = admission.body.get("cites")
    invite = reader.items.get(cited) if cited else None
    if not invite or invite.c != 24 or invite.state != "settled":
        return False, "required-invitation-missing-or-unsettled"
    if invite.slots.get("s") != release or invite.slots.get("o") != collaboration:
        return False, "invitation-operands-mismatch"
    under = (admission.body.get("ev") or {}).get("under", [])
    grant_pos = under[0] if len(under) == 1 else None
    grant_item = reader.items.get(grant_pos) if grant_pos else None
    if not grant_item or grant_item.c != 12 or grant_item.actor != owner:
        return False, "owner-grant-missing"
    if (grant_item.slots.get("s") != admission.actor or
            grant_item.slots.get("o") != collaboration or
            8 not in (grant_item.body.get("k") or [])):
        return False, "grant-holder-scope-or-action-mismatch"
    approvals = [item for position, item in reader.items.items()
        if position < admission_pos
        if item.c == 10 and item.actor == owner
        and item.slots.get("s") == release
        and item.slots.get("o") == "property:approved-for-collaboration"
        and item.body.get("m") == collaboration]
    if not approvals:
        return False, "exact-release-approval-missing"
    declarations = [item for position, item in reader.items.items()
        if position < admission_pos
        if item.c == 2 and item.slots.get("s") == release
        and item.slots.get("o") == "property:manifest-sha256"
        and item.body.get("m") == digest_of(release)]
    if not declarations:
        return False, "manifest-digest-does-not-match-release-identity"
    return True, "accepted"


def scenario(path, release, approval_for, invitation, manifest_digest=None,
             late_approval=False):
    log = LogFile(path)
    log.init(OWNER, log_name=LOG_ID)
    collaboration = append(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": OWNER, "for": OWNER,
        "s": COLLAB, "o": "property:authority", "k": "kind:collaboration"})
    publisher_write = grant(log, PUBLISHER, LOG_ID, ["record"])
    releases = {release}
    if approval_for:
        releases.add(approval_for)
    declarations = {}
    for declared_release in sorted(releases):
        declared_digest = (manifest_digest if declared_release == release and
                           manifest_digest is not None else digest_of(declared_release))
        declarations[declared_release] = append(log, {"R": "is", "D": 0, "M": 0,
            "phase": "instant", "rec": PUBLISHER, "for": PUBLISHER,
            "s": declared_release, "o": "property:manifest-sha256",
            "k": "kind:system-release", "m": declared_digest})
    approval = None
    if approval_for:
        approval = append(log, {"R": "is", "D": 0, "M": 0,
            "phase": "instant", "rec": OWNER, "for": OWNER,
            "s": approval_for, "o": "property:approved-for-collaboration",
            "m": COLLAB})
    operator_write = grant(log, OPERATOR, LOG_ID, ["record"])
    action_grant = grant(log, OPERATOR, COLLAB, [8])
    invite = None
    if invitation:
        invite = append(log, {"R": "in", "D": 0, "M": 1,
            "phase": "instant", "rec": OPERATOR, "for": OPERATOR,
            "s": release, "o": COLLAB, "k": "kind:system-release",
            "ev": {"under": [action_grant["position"]]}})
    admission_body = {"R": "in", "D": 0, "M": 0,
        "phase": "instant", "rec": OPERATOR, "for": OPERATOR,
        "s": release, "o": COLLAB, "k": "kind:system-release",
        "ev": {"under": [action_grant["position"]]}}
    if invite:
        admission_body["cites"] = invite["position"]
    admission = append(log, admission_body)
    late_rows = {}
    if late_approval:
        late_rows["approval"] = append(log, {"R": "is", "D": 0, "M": 0,
            "phase": "instant", "rec": OWNER, "for": OWNER,
            "s": release, "o": "property:approved-for-collaboration",
            "m": COLLAB})
    reader, _ = log.reader()
    guarded, reason = candidate_guard(reader, admission["position"],
        release, COLLAB, OWNER) if admission["accepted"] else (False, "reader-refused")
    reopened_reader, _ = LogFile(path).reader()
    replay_guard = candidate_guard(reopened_reader, admission["position"],
        release, COLLAB, OWNER) if admission["accepted"] else (False, "reader-refused")
    require((guarded, reason) == replay_guard,
            {"append_view": (guarded, reason), "reopened_replay": replay_guard})
    return {
        "reader": {"admission": admission,
            "invite": invite,
            "approval": approval,
            "declarations": declarations,
            "publisher_log_write": publisher_write,
            "operator_log_write": operator_write,
            "action_grant": action_grant,
            "late_rows_after_admission": late_rows},
        "genero_guard": {"accepted": guarded, "reason": reason},
        "reopened_replay_guard": {"accepted": replay_guard[0],
                                   "reason": replay_guard[1]}}


require(len(POSITIONS) == 128, "candidate table must contain 128 positions")
for c, expected in {
        2: ("frame", "sign", "fact", "self", "is", "into"),
        8: ("frame", "sign", "fact", "other", "in", "into"),
        10: ("frame", "sign", "fact", "other", "is", "into"),
        12: ("frame", "sign", "fact", "other", "may", "into"),
        24: ("frame", "sign", "possible", "other", "in", "into")}.items():
    actual = tuple(POSITIONS[c][key] for key in (
        "frame_world", "sign_substance", "fact_possible", "self_other",
        "relation", "direction"))
    require(actual == expected, {"coordinate": c, "actual": actual,
                                  "expected": expected})
require(24 ^ 8 == 16, "invitation to admission must only change M")

with tempfile.TemporaryDirectory(prefix="genero-admission-guard-") as temp:
    cases = {
        "approved_release_with_matching_invitation": scenario(
            Path(temp) / "valid.log", RELEASE_A, RELEASE_A, True),
        "approved_release_without_invitation": scenario(
            Path(temp) / "no-invite.log", RELEASE_A, RELEASE_A, False),
        "unapproved_release_with_invitation": scenario(
            Path(temp) / "unapproved.log", RELEASE_B, RELEASE_A, True),
        "release_identity_manifest_digest_mismatch": scenario(
            Path(temp) / "bad-digest.log", RELEASE_A, RELEASE_A, True,
            manifest_digest="c" * 64),
        "approval_after_admission_does_not_retroactively_authorize": scenario(
            Path(temp) / "late-approval.log", RELEASE_A, None, True,
            late_approval=True)}
    require(cases["approved_release_with_matching_invitation"]["reader"]["admission"]["accepted"],
            cases["approved_release_with_matching_invitation"])
    require(cases["approved_release_with_matching_invitation"]["genero_guard"]["accepted"],
            cases["approved_release_with_matching_invitation"])
    for name in ("approved_release_without_invitation",
                 "unapproved_release_with_invitation",
                 "release_identity_manifest_digest_mismatch"):
        case = cases[name]
        require(case["reader"]["admission"]["accepted"], {name: case})
        require(not case["genero_guard"]["accepted"], {name: case})
    for name in ("approval_after_admission_does_not_retroactively_authorize",):
        case = cases[name]
        require(case["reader"]["admission"]["accepted"], {name: case})
        require(all(row["accepted"] for row in
                    case["reader"]["late_rows_after_admission"].values()), {name: case})
        require(not case["genero_guard"]["accepted"] and
                case["genero_guard"]["reason"] in (
                    "exact-release-approval-missing",
                    "manifest-digest-does-not-match-release-identity"),
                {name: case})
    OUT.mkdir(exist_ok=True)
    result = {
        "experiment": "system-admission-guard-contract-001",
        "status": "candidate Genero Pack/preflight contract; not current Stream Pack enforcement",
        "coordinate_natures": {str(c): {
            "candidate_name": POSITIONS[c]["proposed_name"],
            "nature": [POSITIONS[c][key] for key in (
                "frame_world", "sign_substance", "fact_possible", "self_other",
                "relation", "direction")]}
            for c in (2, 8, 10, 12, 24)},
        "invite_to_admit_xor": 24 ^ 8,
        "cases": cases,
        "guard_contract": [
            "c8 must cite a settled c24 for the same exact release and collaboration",
            "the c8 under grant must be the collaboration owner's c12 for action 8, held by the c8 actor",
            "a collaboration-owner c10 must approve that exact release for that collaboration",
            "the c2 release identity's manifest digest value must match its content-addressed identity"],
        "limits": [
            "synthetic actors, hashes, and identifiers",
            "candidate guard is test code and not a deployed Pack runtime",
            "guard reads only records in the admission's prior log prefix",
            "Stream Reader accepts the three invalid-under-Genero cases structurally",
            "no System dependency resolution, code loading, or activation occurred"]}
    (OUT / "results.json").write_text(json.dumps(result, indent=2) + "\n",
                                      encoding="utf-8")
    print(json.dumps(result, indent=2))
