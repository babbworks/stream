#!/usr/bin/env python3
"""Rehearse a Genero writer boundary against Stream's v0.1b reference Reader.

Identity tokens and actors are synthetic. This tests the adapter contract,
not production authentication or a deployed Genero service.
"""
import csv
import hashlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LAB_ROOT = ROOT.parents[2]
PACK_DIR = ROOT.parent / "packs"
OUT = ROOT / "genero-trusted-writer-rehearsal-001"
POSITIONS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}
sys.path.insert(0, str(LAB_ROOT / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

ROOT_ACTOR = "principal:collaboration-owner"
PUBLISHER = "principal:system-publisher"
OPERATOR = "principal:system-operator"
WRITER = "service:genero-writer"
LOG_ID = "log:genero-pilot"
COLLAB = "boundary:collaboration:pilot"
SYSTEM = "system:genero:release:v7"
MANIFEST = "sha256:" + hashlib.sha256(b"synthetic-genero-release-v7").hexdigest()


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def nature(coordinate):
    row = POSITIONS[coordinate]
    return tuple(row[key] for key in (
        "frame_world", "sign_substance", "fact_possible", "self_other",
        "relation", "direction"))


def append(log, body):
    result = log.append([body])[-1]
    return {"accepted": result.accepted, "code": result.code,
            "reason": result.reason, "position": result.pos,
            "coordinate": result.c}


class FixtureAuthenticator:
    """Synthetic credential verifier. Never use this token map as production auth."""
    identities = {"test-publisher-token": PUBLISHER,
        "test-owner-token": ROOT_ACTOR, "test-operator-token": OPERATOR}

    def authenticate(self, token):
        if token not in self.identities:
            raise PermissionError("credential-not-recognized")
        return self.identities[token]


class AdmissionPolicy:
    """Evaluate the pinned Pack-set predicates over accepted Reader history."""
    def __init__(self):
        self.profile = json.loads((PACK_DIR / "genero-system-admission-profile-v2.json").read_text())
        self.packs = {}
        for path in (PACK_DIR / "genero-system-admission-core-v1.json",
                     PACK_DIR / "genero-release-integrity-v2.json"):
            raw = path.read_bytes()
            pack_hash = "sha256:" + hashlib.sha256(raw).hexdigest()
            pack = json.loads(raw)
            self.packs[pack["name"]] = (pack_hash, pack)
        for required in self.profile["required_packs"]:
            loaded = self.packs.get(required["name"])
            if not loaded or loaded[0] != required["sha256"] or loaded[1]["version"] != required["version"]:
                raise ValueError("profile-pack-hash-or-version-mismatch")

    @staticmethod
    def _items(reader):
        return [item for item in reader.items.values() if item.kind != "genesis"]

    @staticmethod
    def _business_grant(reader, actor, collaboration):
        return next((grant for grant in reader.grants
            if grant["live"] and grant["holder"] == actor
            and grant["over"] == collaboration and 8 in grant["actions"]), None)

    def invitation(self, reader, actor, release, manifest, collaboration):
        identities = [item for item in self._items(reader) if item.c == 2
            and item.body.get("s") == release
            and item.body.get("o") == "property:manifest-sha256"
            and item.body.get("m") == manifest]
        grant = self._business_grant(reader, actor, collaboration)
        if not identities:
            return {"accepted": False, "reason": "prior-matching-release-identity-required"}
        if not grant:
            return {"accepted": False, "reason": "prior-scoped-admission-grant-required"}
        return {"accepted": True, "identity_position": identities[-1].pos,
            "grant_position": grant["pos"]}

    def admission(self, reader, actor, release, manifest, collaboration, invitation_position=None):
        items = self._items(reader)
        identity = next((item for item in items if item.c == 2
            and item.body.get("s") == release
            and item.body.get("o") == "property:manifest-sha256"
            and item.body.get("m") == manifest), None)
        if identity is None:
            return {"accepted": False, "reason": "prior-matching-release-identity-required"}
        approval = next((item for item in items if item.c == 10 and item.actor == ROOT_ACTOR
            and item.body.get("s") == release and item.body.get("o") == collaboration
            and item.body.get("m") == manifest), None)
        if approval is None:
            return {"accepted": False, "reason": "prior-exact-release-approval-required"}
        invitation = next((item for item in items if item.c == 24
            and (invitation_position is None or item.pos == invitation_position)
            and item.actor == actor and item.body.get("s") == release
            and item.body.get("o") == collaboration and item.body.get("m") == manifest), None)
        if invitation is None:
            return {"accepted": False, "reason": "prior-matching-invitation-required"}
        grant = self._business_grant(reader, actor, collaboration)
        if grant is None:
            return {"accepted": False, "reason": "prior-scoped-admission-grant-required"}
        return {"accepted": True, "evidence_positions": {
            "release_identity": identity.pos, "approval": approval.pos,
            "invitation": invitation.pos, "business_grant": grant["pos"]}}


class TrustedWriterAdapter:
    """Derive rec/for and enforce the Genero preflight before appending."""
    def __init__(self, log, authenticator, policy):
        self.log = log
        self.authenticator = authenticator
        self.policy = policy

    def submit(self, token, operation, request):
        if "rec" in request or "for" in request:
            return {"accepted": False, "reason": "identity-fields-are-derived-by-adapter"}
        try:
            actor = self.authenticator.authenticate(token)
        except PermissionError as error:
            return {"accepted": False, "reason": str(error)}
        release = request.get("release", SYSTEM)
        manifest = request.get("manifest_sha256", MANIFEST)
        collaboration = request.get("collaboration", COLLAB)
        # F/S/O are the Stream v0.1b reader's stored header fields.  The
        # adapter derives O from the declared relation of subject to actor;
        # it must not be inferred from a proposed verb label.
        other_side = operation in ("approve-release", "invite-system", "admit-system")
        body = {"phase": "instant", "rec": WRITER, "for": actor,
            "stored": {"F": 0, "S": 0, "O": int(other_side)}}
        evidence = None
        if operation == "declare-release":
            body.update({"R": "is", "D": 0, "M": 0,
                "s": release, "o": "property:manifest-sha256",
                "k": "kind:system-release", "m": manifest})
        elif operation == "approve-release":
            body.update({"R": "is", "D": 0, "M": 0,
                "s": release, "o": collaboration,
                "k": "kind:system-release", "m": manifest})
        elif operation == "invite-system":
            checked = self.policy.invitation(self.log.reader()[0], actor,
                release, manifest, collaboration)
            if not checked["accepted"]:
                return {"accepted": False, "reason": checked["reason"]}
            body.update({"R": "in", "D": 0, "M": 1,
                "s": release, "o": collaboration,
                "k": "kind:system-release", "m": manifest,
                "ev": {"under": [checked["grant_position"]]}})
        elif operation == "admit-system":
            reader, _ = self.log.reader()
            invite = next((item for item in reader.items.values() if item.c == 24
                and item.actor == actor and item.body.get("s") == release
                and item.body.get("o") == collaboration and item.body.get("m") == manifest), None)
            checked = self.policy.admission(reader, actor, release, manifest,
                collaboration, invite.pos if invite else None)
            if not checked["accepted"]:
                return {"accepted": False, "reason": checked["reason"]}
            evidence = checked["evidence_positions"]
            body.update({"R": "in", "D": 0, "M": 0,
                "s": release, "o": collaboration,
                "k": "kind:system-release", "m": manifest,
                "cites": evidence["invitation"],
                "ev": {"under": [evidence["business_grant"]]}})
        else:
            return {"accepted": False, "reason": "operation-not-declared"}
        result = append(self.log, body)
        result["actor"] = actor
        if evidence is not None:
            result["policy_evidence"] = evidence
        return result


def grant(log, holder, target, actions):
    fields = {"R": "may", "D": 0, "M": 0, "phase": "instant",
        "rec": ROOT_ACTOR, "for": ROOT_ACTOR,
        "s": holder, "o": target, "k": actions,
        "stored": {"F": 0, "S": 0, "O": 1}}
    result = append(log, fields)
    require(result["accepted"] and result["coordinate"] == 12,
        {"result": result, "fields": fields, "last_line": log.lines()[-1]})
    return result


def setup(temp, *, log_right=True, operator_record_for=True,
          business_grant=True, approval=True, log_name=LOG_ID):
    log = LogFile(Path(temp) / (log_name.split(":", 1)[-1] + ".log"))
    log.init(ROOT_ACTOR, log_name=log_name)
    collaboration_fact = append(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": ROOT_ACTOR, "for": ROOT_ACTOR,
        "s": COLLAB, "o": "property:authority", "k": "kind:collaboration",
        "m": "owner-controlled", "stored": {"F": 0, "S": 0, "O": 0}})
    require(collaboration_fact["accepted"] and collaboration_fact["coordinate"] == 2,
            collaboration_fact)
    if log_right:
        log_grant = grant(log, WRITER, log_name, ["record"])
    else:
        log_grant = None
    grant(log, WRITER, PUBLISHER, ["record"])
    grant(log, WRITER, ROOT_ACTOR, ["record"])
    # First establish the principal as self-owned in subject position. If it
    # is first born as a permission's target (o), the root owns it and the
    # later business permission would correctly derive O=0, not c12's O=1.
    business = grant(log, OPERATOR, COLLAB, [8]) if business_grant else None
    if operator_record_for:
        grant(log, WRITER, OPERATOR, ["record"])
    adapter = TrustedWriterAdapter(log, FixtureAuthenticator(), AdmissionPolicy())
    identity = adapter.submit("test-publisher-token", "declare-release", {})
    require(identity["accepted"] and identity["coordinate"] == 2, identity)
    approved = None
    if approval:
        approved = adapter.submit("test-owner-token", "approve-release", {})
        require(approved["accepted"] and approved["coordinate"] == 10, approved)
    return log, adapter, {"business_grant": business, "log_grant": log_grant,
        "identity": identity, "approval": approved}


require(len(POSITIONS) == 128, "current table must have all 128 positions")
EXPECTED = {
    2: ("frame", "sign", "fact", "self", "is", "into"),
    8: ("frame", "sign", "fact", "other", "in", "into"),
    10: ("frame", "sign", "fact", "other", "is", "into"),
    12: ("frame", "sign", "fact", "other", "may", "into"),
    24: ("frame", "sign", "possible", "other", "in", "into"),
}
for coordinate, expected in EXPECTED.items():
    require(nature(coordinate) == expected, f"c{coordinate} header nature changed")
require(24 ^ 8 == 16 and 2 ^ 10 == 8, "composition XOR checks changed")

policy = AdmissionPolicy()
results = {}
with tempfile.TemporaryDirectory(prefix="genero-writer-boundary-") as temp:
    # Successful c2 -> c10 -> c24 -> c8 through the trusted adapter.
    log, adapter, setup_result = setup(temp)
    invited = adapter.submit("test-operator-token", "invite-system", {})
    require(invited["accepted"] and invited["coordinate"] == 24, invited)
    before = log.reader()[0]
    candidate_check = policy.admission(before, OPERATOR, SYSTEM, MANIFEST, COLLAB,
        invited["position"])
    admitted = adapter.submit("test-operator-token", "admit-system", {})
    require(admitted["accepted"] and admitted["coordinate"] == 8, admitted)
    reopened, _ = log.reader()
    replay_check = policy.admission(reopened, OPERATOR, SYSTEM, MANIFEST, COLLAB,
        invited["position"])
    member_position = reopened.members["auth"].get(SYSTEM, {}).get(COLLAB)
    require(candidate_check["accepted"] and replay_check == candidate_check,
            (candidate_check, replay_check))
    require(member_position == admitted["position"], (member_position, admitted))
    results["valid_adapter_path"] = {"c2": setup_result["identity"],
        "c10": setup_result["approval"], "c12_business": setup_result["business_grant"],
        "c24": invited, "c8": admitted, "reopened_policy": replay_check,
        "member_position": member_position, "append_replay_equal": True}

    # The Writer boundary refuses caller-controlled recorder and actor fields.
    for field, value in (("rec", "principal:spoofed-recorder"),
                         ("for", "principal:spoofed-actor")):
        refused = adapter.submit("test-operator-token", "invite-system", {field: value})
        require(not refused["accepted"] and
                refused["reason"] == "identity-fields-are-derived-by-adapter", refused)
        results[f"caller_{field}_override"] = refused
    unauthenticated = adapter.submit("unknown-token", "invite-system", {})
    require(not unauthenticated["accepted"] and
        unauthenticated["reason"] == "credential-not-recognized", unauthenticated)
    results["unknown_credential"] = unauthenticated

    # The trusted adapter requires c24; the generic v0.1b Reader does not.
    bypass_log, bypass_adapter, bypass_setup = setup(temp, log_name="log:genero-bypass")
    grant_pos = bypass_setup["business_grant"]["position"]
    raw_direct = append(bypass_log, {"R": "in", "D": 0, "M": 0,
        "phase": "instant", "rec": WRITER, "for": OPERATOR,
        "s": SYSTEM, "o": COLLAB, "k": "kind:system-release", "m": MANIFEST,
        "ev": {"under": [grant_pos]}})
    require(raw_direct["accepted"] and raw_direct["coordinate"] == 8, raw_direct)
    guarded_direct = bypass_adapter.submit("test-operator-token", "admit-system", {})
    require(not guarded_direct["accepted"] and
        guarded_direct["reason"] == "prior-matching-invitation-required", guarded_direct)
    results["unguarded_reader_bypass"] = {"direct_reader_accepts_c8_without_c24": raw_direct,
        "adapter_refuses_same_path_without_c24": guarded_direct}

    # Reader-visible authority failures remain distinct from Pack preflight.
    no_log, no_log_adapter, _ = setup(temp, log_name="log:genero-no-709")
    log_reader, _ = no_log.reader()
    grant_to_revoke = next(g for g in log_reader.grants
        if g["holder"] == WRITER and g["over"] == "log:genero-no-709" and "record" in g["actions"])
    revoked = append(no_log, {"R": "may", "D": 1, "M": 0, "phase": "instant",
        "rec": ROOT_ACTOR, "for": ROOT_ACTOR, "s": WRITER,
        "o": "log:genero-no-709", "k": ["record"], "cites": grant_to_revoke["pos"],
        "stored": {"F": 0, "S": 0, "O": 1}})
    require(revoked["accepted"] and revoked["coordinate"] == 13, revoked)
    missing_709 = no_log_adapter.submit("test-operator-token", "invite-system", {})
    require(not missing_709["accepted"] and missing_709["code"] == 709, missing_709)
    results["reader_missing_709"] = missing_709

    no_for, no_for_adapter, _ = setup(temp, operator_record_for=False,
        log_name="log:genero-no-706")
    missing_706 = no_for_adapter.submit("test-operator-token", "invite-system", {})
    require(not missing_706["accepted"] and missing_706["code"] == 706, missing_706)
    results["reader_missing_706"] = missing_706

    no_business, no_business_adapter, _ = setup(temp, business_grant=False,
        log_name="log:genero-no-business")
    missing_business = no_business_adapter.submit("test-operator-token", "invite-system", {})
    require(not missing_business["accepted"] and
        missing_business["reason"] == "prior-scoped-admission-grant-required", missing_business)
    results["adapter_missing_business_grant"] = missing_business

    no_approval, no_approval_adapter, _ = setup(temp, approval=False,
        log_name="log:genero-no-approval")
    no_approval_invite = no_approval_adapter.submit("test-operator-token", "invite-system", {})
    require(no_approval_invite["accepted"], no_approval_invite)
    missing_approval = no_approval_adapter.submit("test-operator-token", "admit-system", {})
    require(not missing_approval["accepted"] and
        missing_approval["reason"] == "prior-exact-release-approval-required", missing_approval)
    results["adapter_missing_exact_approval"] = {"invite": no_approval_invite,
        "admission": missing_approval}

    wrong_digest = adapter.submit("test-operator-token", "admit-system",
        {"manifest_sha256": "sha256:" + "0" * 64})
    require(not wrong_digest["accepted"] and
        wrong_digest["reason"] == "prior-matching-release-identity-required", wrong_digest)
    results["adapter_wrong_manifest_digest"] = wrong_digest

result = {
    "experiment": "genero-trusted-writer-rehearsal-001",
    "status": "synthetic adapter contract rehearsal against Stream Python v0.1b; not production auth",
    "profile_packs": [{"name": name, "version": value[1]["version"], "sha256": value[0]}
        for name, value in sorted(policy.packs.items())],
    "positions": {str(c): {"nature": nature(c), "candidate": POSITIONS[c]["proposed_name"]}
        for c in (2, 8, 10, 12, 24)},
    "results": results,
    "separate_authority_contract": {
        "709": "recorder may append to this log",
        "706": "recorder may write for this authenticated actor",
        "business": "actor holds action-8 grant over this collaboration",
        "pack_guard": "c2/c10/c24 prefix evidence required before c8"},
    "limits": ["FixtureAuthenticator uses a synthetic token map; no real credential is authenticated",
        "Python v0.1b is the tested reference Reader, not the Rust v0a path",
        "Pack profile is trusted adapter configuration, not a Stream BIND or positioned record",
        "No external service effect, installation, or production activation occurs",
        "A direct unguarded LogFile.append bypasses the c24 policy; all writers must pass through the adapter"]
}
OUT.mkdir(exist_ok=True)
(OUT / "results.json").write_text(json.dumps(result, indent=2, default=list) + "\n")
print(json.dumps({"experiment": result["experiment"],
    "adapter_path_c2_c10_c24_c8": True,
    "append_reopen_policy_equal": results["valid_adapter_path"]["append_replay_equal"],
    "reader_enforces_709_706": results["reader_missing_709"]["code"] == 709 and
        results["reader_missing_706"]["code"] == 706,
    "business_grant_and_pack_guards_distinct": True,
    "direct_reader_bypasses_c24_guard": results["unguarded_reader_bypass"]["direct_reader_accepts_c8_without_c24"]["accepted"],
    "rec_for_spoofing_refused": all(results[f"caller_{field}_override"]["reason"] ==
        "identity-fields-are-derived-by-adapter" for field in ("rec", "for"))}, indent=2))
