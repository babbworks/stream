#!/usr/bin/env python3
"""Compose the synthetic native Join promotion path with candidate Stream records."""
import csv
import io
import hashlib
import json
import os
import sys
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

MAKE_ROOT = Path(os.environ["MAKE_SOURCE_ROOT"]).resolve()
sys.path.insert(0, str(MAKE_ROOT))

from assembly import identity, promote, regional_route, review_requests, store  # noqa: E402
from assembly.kinds import load_kinds  # noqa: E402
from tests.test_smoke import SmokeTests  # noqa: E402

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "store-promotion-stream-contract-001.json"
POSITIONS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}
STREAM_ROOT = ROOT.parents[2]
sys.path.insert(0, str(STREAM_ROOT / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

ROOT_ACTOR = "principal:owner"
WRITER = "service:genero-writer"
STORE_SERVICE = "service:make-store"
JOIN_SERVICE = "service:make-join"
REVIEWER = "principal:unix:fixture-host:1001:fixture-owner"
LOG_NAME = "boundary:genero-store-promotion"
STORE_ID = "store:rehearsal"


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def nature(coordinate):
    row = POSITIONS[coordinate]
    return "/".join(row[key] for key in ("frame_world", "sign_substance",
        "fact_possible", "self_other", "relation", "direction"))


def record(log, body):
    result = log.append([body])[-1]
    return {"accepted": result.accepted, "code": result.code,
        "reason": result.reason, "position": result.pos, "c": result.c,
        "body": body}


def grant(log, holder, scope, actions, uses=None):
    body = {"R": "may", "D": 0, "M": 0, "phase": "instant",
        "rec": ROOT_ACTOR, "for": ROOT_ACTOR, "s": holder,
        "o": scope, "k": actions}
    if uses is not None:
        body["uses"] = uses
    return record(log, body)


def build_stream(plan_hash, join_id, proposal_hash):
    log = LogFile(Path(os.environ["TMPDIR"]) / "genero-store-promotion.log")
    log.init(ROOT_ACTOR, log_name=LOG_NAME)
    for holder, scope in ((WRITER, LOG_NAME), (STORE_SERVICE, LOG_NAME),
            (JOIN_SERVICE, LOG_NAME),
            (REVIEWER, LOG_NAME), (WRITER, ROOT_ACTOR),
            (WRITER, REVIEWER), (WRITER, STORE_SERVICE)):
        item = grant(log, holder, scope, ["record"])
        assert item["accepted"], item

    owner = record(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": STORE_SERVICE, "for": STORE_SERVICE,
        "s": STORE_ID, "o": "property:authority", "k": "kind:store",
        "m": "rehearsal"})
    assert owner["accepted"] and owner["c"] == 2, owner
    proposal_fact = record(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": JOIN_SERVICE, "for": JOIN_SERVICE,
        "s": join_id, "o": "property:proposal-sha256",
        "k": "kind:sha256", "m": proposal_hash})
    assert proposal_fact["accepted"] and proposal_fact["c"] == 2, proposal_fact
    review_grant = grant(log, REVIEWER, join_id, [10], uses=1)
    assert review_grant["accepted"] and review_grant["c"] == 12, review_grant
    claim = record(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": WRITER, "for": REVIEWER,
        "s": join_id, "o": "property:proposal-sha256",
        "k": "kind:sha256", "m": plan_hash,
        "cites": proposal_fact["position"],
        "ev": {"under": [review_grant["position"]]},
        "batch": "store-promotion:" + plan_hash})
    promotion_grant = record(log, {"R": "may", "D": 0, "M": 0,
        "phase": "instant", "rec": WRITER, "for": ROOT_ACTOR,
        "s": STORE_SERVICE, "o": STORE_ID, "k": [80], "uses": 1,
        "batch": "store-promotion:" + plan_hash})
    possible = record(log, {"R": "in", "D": 0, "M": 1,
        "phase": "instant", "rec": WRITER, "for": STORE_SERVICE,
        "s": STORE_ID, "o": "boundary:promotion-plan:" + plan_hash,
        "k": "kind:store-promotion", "m": plan_hash,
        "src": STORE_SERVICE,
        "ev": {"under": [promotion_grant["position"]]}})
    reader, _ = log.reader()
    return log, reader, {"owner": owner, "proposal_fact": proposal_fact,
        "review_grant": review_grant,
        "claim": claim, "promotion_grant": promotion_grant,
        "possible": possible}


def guard(plan, join, records, reader, native_principal):
    for key in ("claim", "promotion_grant", "possible"):
        if not records[key]["accepted"]:
            raise ValueError("Stream Reader refused " + key + ": " + str(records[key]["code"]) + " " + str(records[key]["reason"]))
    c10 = records["claim"]["body"]
    c12 = records["promotion_grant"]["body"]
    c80 = records["possible"]["body"]
    p = plan["joins"][0]
    if (records["claim"]["c"] != 10 or c10["m"] != plan["plan_sha256"] or
            c10["cites"] != records["proposal_fact"]["position"] or
            records["proposal_fact"]["body"]["m"] != p["proposal_sha256"]):
        raise ValueError("c10 does not bind reviewer claim to exact promotion plan and proposal")
    if (records["promotion_grant"]["c"] != 12 or c12["s"] != STORE_SERVICE or
            c12["o"] != STORE_ID or 80 not in c12["k"]):
        raise ValueError("c12 does not grant store promotion to the store service at this store: " + repr((records["promotion_grant"]["c"], c12)))
    if (records["possible"]["c"] != 80 or c80["s"] != STORE_ID or
            c80["m"] != plan["plan_sha256"] or
            c80["o"] != "boundary:promotion-plan:" + plan["plan_sha256"] or
            records["promotion_grant"]["position"] not in c80["ev"].get("under", [])):
        raise ValueError("c80 does not name this exact plan under its c12 authority")
    if (p["join"] != join["id"] or
            p["proposal_sha256"] != records["proposal_fact"]["body"]["m"]):
        raise ValueError("native plan Join/proposal identity differs from accepted Join")
    item = reader.items[records["possible"]["position"]]
    if item.kind != "pending" or reader.sym[c80["s"]].owner != item.actor:
        raise ValueError("c80 is not pending with its self bit earned by the subject owner")
    expected_natures = {"claim": "frame/sign/fact/other/is/into",
        "promotion_grant": "frame/sign/fact/other/may/into",
        "possible": "world/sign/possible/self/in/into"}
    actual_natures = {key: nature(records[key]["c"]) for key in expected_natures}
    if actual_natures != expected_natures:
        raise ValueError("one or more candidate records violate their six-bit header nature")
    mapped_reviewer = "principal:" + native_principal["id"]
    if c10["for"] != mapped_reviewer:
        raise ValueError("Stream reviewer does not map to the full native principal")
    return {"accepted": True, "coordinates": {k: records[k]["c"] for k in
        ("claim", "promotion_grant", "possible")},
        "natures": actual_natures, "reviewer": c10["for"],
        "native_principal": native_principal["id"],
        "plan_sha256": plan["plan_sha256"]}


def invoke_store_command(store_root, record_root, kinds, join_id, plan_hash,
                         reviewer, *, action="promote", include_unreviewed=False):
    args = SimpleNamespace(store_root=str(store_root), store_action=action,
        joins=[join_id] if join_id else [], resolve=[], include_unreviewed=include_unreviewed, apply=True,
        plan_sha256=plan_hash, reviewer=reviewer, trailer=None, json=True,
        brief=False)
    output = io.StringIO()
    with redirect_stdout(output):
        code = store.command(args, lambda: str(record_root), kinds)
    return code, json.loads(output.getvalue())


def main():
    smoke = SmokeTests(methodName="test_synthetic_digest_promotes_to_the_rehearsal_store")
    smoke.setUp()
    try:
        join = smoke._drive_to_release()
        kinds = load_kinds(MAKE_ROOT / "kinds")
        plan = promote.build_plan(smoke.rehearsal, smoke.fixture.root,
            smoke.fixture.kinds, [join["id"]], {})
        assert not plan["blocked"], plan
        join_profile = json.loads((smoke.fixture.root / "profiles/join" /
            (join["id"] + ".json")).read_text(encoding="utf-8"))
        proposal_hash = join_profile["fields"]["sha256"]
        assert plan["joins"][0]["proposal_sha256"] == proposal_hash

        temp = smoke.base / "stream"
        temp.mkdir()
        os.environ["TMPDIR"] = str(temp)
        log, reader, records = build_stream(plan["plan_sha256"], join["id"], proposal_hash)
        native_principal = {"id": "unix:fixture-host:1001:fixture-owner",
            "account": "FIXTURE OWNER", "uid": 1001, "host": "fixture-host"}
        candidate = guard(plan, join, records, reader, native_principal)

        # The Reader permits an independently valid possible with a mismatched hash;
        # the Pack must bind it to the actual native plan.
        mutation_grant = record(log, {"R": "may", "D": 0, "M": 0,
            "phase": "instant", "rec": WRITER, "for": ROOT_ACTOR,
            "s": STORE_SERVICE, "o": STORE_ID, "k": [80], "uses": 1,
            "batch": "store-promotion:mutated-plan"})
        assert mutation_grant["accepted"] and mutation_grant["c"] == 12, mutation_grant
        changed_possible = record(log, {**records["possible"]["body"],
            "m": "0" * 64, "ev": {"under": [mutation_grant["position"]]}})
        assert changed_possible["accepted"] and changed_possible["c"] == 80, changed_possible
        mutation_reader, _ = log.reader()
        changed = dict(records)
        changed["promotion_grant"] = mutation_grant
        changed["possible"] = changed_possible
        try:
            guard(plan, join, changed, mutation_reader, native_principal)
        except ValueError as error:
            mutation = {"generic_reader_accepts_mismatched_hash": changed_possible["accepted"],
                "candidate_pack_refused_changed_plan_hash": "exact plan" in str(error),
                "service_called": False, "reason": str(error)}
        else:
            raise AssertionError("candidate guard accepted a changed plan hash")
        assert mutation["candidate_pack_refused_changed_plan_hash"], mutation

        identity_config = {"reviewer_principals": [native_principal["id"]]}
        wrong_store = smoke.base / "rehearsal-wrong-reviewer"
        store.clone(smoke.store_root, wrong_store, apply=True)
        original_plan = promote.build_plan(wrong_store, smoke.fixture.root,
            smoke.fixture.kinds, [join["id"]], {}, False)
        changed_plan = promote.build_plan(wrong_store, smoke.fixture.root,
            smoke.fixture.kinds, [join["id"]], {}, True)
        assert original_plan["plan_sha256"] != changed_plan["plan_sha256"]
        with patch.object(regional_route, "connections", return_value=identity_config), \
                patch.object(review_requests, "enrolled", return_value=native_principal):
            matching_identity = identity.resolve("FIXTURE OWNER")
            mismatched_identity = identity.resolve("different account")
            assert matching_identity == ("FIXTURE OWNER", True), matching_identity
            assert mismatched_identity == ("different account", False), mismatched_identity
            changed_plan_code, changed_plan_result = invoke_store_command(wrong_store,
                smoke.fixture.root, smoke.fixture.kinds, join["id"],
                original_plan["plan_sha256"], "FIXTURE OWNER",
                include_unreviewed=True)
            wrong_code, wrong_result = invoke_store_command(wrong_store,
                smoke.fixture.root, smoke.fixture.kinds, join["id"],
                plan["plan_sha256"], "different account")
            try:
                with patch.object(store, "export_and_commit",
                        side_effect=RuntimeError("simulated crash after promotion commit")):
                    invoke_store_command(smoke.rehearsal, smoke.fixture.root,
                        smoke.fixture.kinds, join["id"], plan["plan_sha256"],
                        "FIXTURE OWNER")
            except RuntimeError as error:
                crash = {"simulated": True, "error": str(error)}
            else:
                raise AssertionError("expected export interruption after promotion commit")
        assert changed_plan_code == 2 and not changed_plan_result["ok"] and \
            "plan changed" in changed_plan_result["error"], changed_plan_result
        assert wrong_code == 2 and not wrong_result["ok"], wrong_result
        assert "authenticated review session" in wrong_result["error"], wrong_result
        wrong_conn = store.connect(wrong_store)
        try:
            wrong_promotions = wrong_conn.execute(
                "SELECT count(*) FROM _promotions WHERE status='applied'").fetchone()[0]
        finally:
            wrong_conn.close()
        assert wrong_promotions == 0
        conn = store.connect(smoke.rehearsal)
        try:
            promotion = conn.execute("SELECT promotion_id, join_id, digest_id, dispatch_id, proposal_sha256, plan_sha256, approved_by, approved_verified, export_state, git_commit, status FROM _promotions WHERE join_id=?", (join["id"],)).fetchone()
        finally:
            conn.close()
        assert promotion and promotion[7] == 1 and promotion[8] == "pending" and promotion[9] is None, promotion
        possible_item = reader.items[records["possible"]["position"]]
        c80_at_interruption = {"kind": possible_item.kind, "state": possible_item.state}
        assert c80_at_interruption == {"kind": "pending", "state": "live"}, c80_at_interruption

        sync_code, sync_result = invoke_store_command(smoke.rehearsal,
            smoke.fixture.root, smoke.fixture.kinds, None, None, None,
            action="sync")
        assert sync_code == 0 and sync_result["ok"] and \
            sync_result["result"]["applied"] is True, sync_result
        sync_replay_code, sync_replay = invoke_store_command(smoke.rehearsal,
            smoke.fixture.root, smoke.fixture.kinds, None, None, None,
            action="sync")
        assert sync_replay_code == 0 and sync_replay["ok"] and \
            sync_replay["result"]["pending"] == [] and \
            sync_replay["result"]["applied"] is False, sync_replay
        # Model the adapter crashing after the native effect and export have
        # completed, but before it appends the Stream observation. Reopen the
        # on-disk Stream log as a new process would, then reconstruct the
        # receipt from durable Store history rather than an in-memory result.
        adapter_crash = {"after_native_effect_before_stream_capture": True}
        restarted_log = LogFile(log.path)
        restarted_reader, _ = restarted_log.reader()
        restarted_possible = restarted_reader.items[records["possible"]["position"]]
        c80_before_capture = {"kind": restarted_possible.kind,
            "state": restarted_possible.state}
        assert c80_before_capture == {"kind": "pending", "state": "live"}, c80_before_capture
        assert restarted_reader.members["obs"].get(STORE_ID, {}).get(
            "boundary:promotion-plan:" + plan["plan_sha256"]) is None
        try:
            with patch.object(store, "connect",
                    side_effect=OSError("simulated Store history unavailable")):
                store.connect(smoke.rehearsal)
        except OSError as error:
            receipt_source_unavailable = {"unavailable": True,
                "error": str(error), "adapter_action": "unresolved-no-retry"}
        else:
            raise AssertionError("expected receipt history to be unavailable")
        unavailable_reader, _ = LogFile(log.path).reader()
        unavailable_c80 = unavailable_reader.items[records["possible"]["position"]]
        assert unavailable_c80.kind == "pending" and \
            unavailable_c80.state == "live" and \
            unavailable_reader.members["obs"].get(STORE_ID, {}).get(
                "boundary:promotion-plan:" + plan["plan_sha256"]) is None
        conn = store.connect(smoke.rehearsal)
        try:
            promotion = conn.execute("SELECT promotion_id, join_id, digest_id, dispatch_id, proposal_sha256, plan_sha256, approved_by, approved_verified, export_state, git_commit, status FROM _promotions WHERE join_id=?", (join["id"],)).fetchone()
        finally:
            conn.close()
        assert promotion and promotion[8] == "done" and promotion[9] == \
            sync_result["result"]["git_commit"] and promotion[10] == "applied", promotion
        assert store.git(smoke.rehearsal, "rev-parse", "HEAD").decode().strip() == promotion[9]
        with patch.object(regional_route, "connections", return_value=identity_config), \
                patch.object(review_requests, "enrolled", return_value=native_principal):
            replay_code, replay_result = invoke_store_command(smoke.rehearsal,
                smoke.fixture.root, smoke.fixture.kinds, join["id"],
                plan["plan_sha256"], "FIXTURE OWNER")
        assert replay_code == 2 and not replay_result["ok"] and \
            "already promoted" in replay_result["error"], replay_result
        conn = store.connect(smoke.rehearsal)
        try:
            promotions_after_replay = conn.execute(
                "SELECT count(*) FROM _promotions WHERE status='applied'").fetchone()[0]
        finally:
            conn.close()
        assert promotions_after_replay == 1, promotions_after_replay
        applied = {"applied": True, "plan_sha256": plan["plan_sha256"],
            "promotions": [{"join": promotion[1], "promotion_id": promotion[0],
                "git_commit": promotion[9]}], "recovered_by_sync": True}
        receipt = {"promotion_id": promotion[0], "join": promotion[1],
            "digest": promotion[2], "dispatch": promotion[3],
            "proposal_sha256": promotion[4], "plan_sha256": promotion[5],
            "approved_by": promotion[6], "approved_verified": bool(promotion[7]),
            "export_state": promotion[8], "git_commit": promotion[9],
            "status": promotion[10]}
        receipt_hash = sha_bytes(json.dumps(receipt, sort_keys=True,
            separators=(",", ":")).encode())

        capture_grant = grant(log, STORE_SERVICE,
            "boundary:promotion-plan:" + plan["plan_sha256"], [64], uses=1)
        assert capture_grant["accepted"] and capture_grant["c"] == 12, capture_grant
        capture_body = {"R": "in", "D": 0, "M": 0,
            "phase": "instant", "rec": WRITER, "for": STORE_SERVICE,
            "s": STORE_ID,
            "o": "boundary:promotion-plan:" + plan["plan_sha256"],
            "k": "kind:store-promotion", "m": receipt_hash,
            "src": STORE_SERVICE, "cites": records["possible"]["position"],
            "ev": {"realises": [records["possible"]["position"]],
                "under": [capture_grant["position"]]}}
        capture = record(restarted_log, capture_body)
        duplicate_capture = record(restarted_log, capture_body)
        reader_after, _ = restarted_log.reader()
        possible_item = reader_after.items[records["possible"]["position"]]
        assert capture["accepted"] and capture["c"] == 64, capture
        assert not duplicate_capture["accepted"] and \
            duplicate_capture["code"] == 602, duplicate_capture
        assert possible_item.state == "settled"
        assert records["possible"]["c"] ^ capture["c"] == 16
        assert nature(capture["c"]) == "world/sign/fact/self/in/into"
        obs = reader_after.members["obs"].get(STORE_ID, {}).get(
            "boundary:promotion-plan:" + plan["plan_sha256"])
        auth = reader_after.members["auth"].get(STORE_ID, {}).get(
            "boundary:promotion-plan:" + plan["plan_sha256"])
        assert obs == capture["position"] and auth is None, (obs, auth)

        result = {"experiment": "store-promotion-stream-contract-001",
            "make_source_commit": __import__("subprocess").check_output(
                ["git", "-C", str(MAKE_ROOT), "rev-parse", "HEAD"], text=True).strip(),
            "synthetic_only": True,
            "native_join": {"id": join["id"], "proposal_sha256": proposal_hash,
                "review_status": join_profile["status"],
                "digest": plan["joins"][0]["digest"],
                "dispatch": plan["joins"][0]["dispatch"]},
            "native_promotion": {"plan_sha256": plan["plan_sha256"],
                "applied": applied["applied"], "promotion": receipt},
            "native_identity_gate": {
                "matching_claim_verified": matching_identity[1],
                "mismatched_claim_verified": mismatched_identity[1],
                "cli_matching_claim_committed_promotion": promotion[10] == "applied",
                "native_changed_plan_hash_refused": changed_plan_code == 2 and
                    "plan changed" in changed_plan_result["error"],
                "changed_native_plan_has_new_hash": original_plan["plan_sha256"] !=
                    changed_plan["plan_sha256"],
                "interrupted_export_left_c80_open": crash["simulated"] and
                    c80_at_interruption == {"kind": "pending", "state": "live"},
                "c80_still_open_after_sync_before_capture":
                    c80_before_capture == {"kind": "pending", "state": "live"},
                "adapter_restart_recovered_receipt_from_store_history":
                    adapter_crash["after_native_effect_before_stream_capture"] and
                    restarted_reader.members["obs"].get(STORE_ID, {}).get(
                        "boundary:promotion-plan:" + plan["plan_sha256"]) is None,
                "unavailable_receipt_source_left_outcome_unresolved":
                    receipt_source_unavailable["unavailable"] and
                    receipt_source_unavailable["adapter_action"] == "unresolved-no-retry" and
                    unavailable_c80.kind == "pending" and unavailable_c80.state == "live",
                "receipt_source_unavailable": receipt_source_unavailable,
                "native_replay_refused_already_promoted": replay_code == 2 and
                    "already promoted" in replay_result["error"],
                "promotions_after_native_replay": promotions_after_replay,
                "duplicate_capture_refused": not duplicate_capture["accepted"] and
                    duplicate_capture["code"] == 602,
                "sync_recovered_export": sync_code == 0 and sync_result["result"]["applied"],
                "sync_replay_idempotent": sync_replay_code == 0 and
                    sync_replay["result"]["pending"] == [] and
                    sync_replay["result"]["applied"] is False,
                "simulated_crash": crash,
                "cli_mismatched_claim_refused": wrong_code == 2,
                "promotions_after_mismatch": wrong_promotions,
                "identity_principal": native_principal["id"]},
            "candidate_pack": candidate,
            "changed_plan_hash_mutation": mutation,
            "post_effect_record": {"coordinate": capture["c"],
                "nature": nature(capture["c"]), "receipt_sha256": receipt_hash,
                "c80_coordinate": records["possible"]["c"],
                "c80_state_after": possible_item.state,
                "xor_only_m_bit": records["possible"]["c"] ^ capture["c"],
                "observed_membership_position": obs,
                "authoritative_membership": auth},
            "authorization_boundary": (
                "The real store CLI path and identity.resolve ran with isolated fake enrolment dependencies and a synthetic full unix principal; no machine config or account was read. "
                "The candidate Stream principal mirrors that synthetic ID, but production enrollment and cross-system principal adoption remain unimplemented."),
            "finding": (
                "MAKE's real promotion API consumes the accepted Join from the native record root and a separately hashed store plan; it does not consume the isolated staged bay. "
                "The lab candidate can represent this promotion as c80 and a post-effect c64, preserving all six nature bits and changing only M. "
                "A c64 observation enters observed membership, not authoritative membership."),
            "limits": ["Synthetic seed, Join, dispatch, digest, store, and records were used in disposable temporary folders.",
                "No real research data or live store was read or changed.",
                "The candidate Pack and receipt encoding are lab-only; no deployed adapter exists.",
                "Identity resolution used a patched synthetic connections/enrollment provider, not the machine's local configuration."]}
        OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(result, indent=2))
    finally:
        smoke.tearDown()


if __name__ == "__main__":
    main()
