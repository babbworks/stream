#!/usr/bin/env python3
"""Probe MAKE Join's real stage validator using invented disposable artifacts."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
import csv

MAKE_ROOT = Path(os.environ["MAKE_SOURCE_ROOT"]).resolve()
sys.path.insert(0, str(MAKE_ROOT))
from services.join import integration  # noqa: E402

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "make-join-stage-contract-001.json"
POSITION_ROWS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}
STREAM_ROOT = ROOT.parents[2]
sys.path.insert(0, str(STREAM_ROOT / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

ROOT_ACTOR = "principal:owner"
WRITER = "service:make-writer"
JOIN = "service:join"
REVIEWER = "principal:test-reviewer"
LOG_NAME = "boundary:genero-join-stage"
STAGE_BOUNDARY = "boundary:stage-proposal-1-baseline-1"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def nature(c):
    row = POSITION_ROWS[c]
    return "/".join(row[key] for key in ("frame_world", "sign_substance",
        "fact_possible", "self_other", "relation", "direction"))


def write_json(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, sort_keys=True,
                                     indent=2) + "\n", encoding="utf-8")


def fixture(base, *, destination="staged-bay-only", bad_review_hash=False,
            bad_write_hash=False, bad_lineage=False):
    base.mkdir(parents=True)
    artifacts = base / "artifacts"
    artifacts.mkdir()
    packet = artifacts / "invented-packet.json"
    packet.write_text('{"fixture":"invented only","id":"packet:test-1"}\n',
                      encoding="utf-8")
    packet_hash = sha(packet)
    result_path = artifacts / "result.json"
    result = {"dispatch": "dispatch:test-1", "status": "succeeded",
              "files": [{"role": "packet", "path": packet.name,
                         "sha256": packet_hash}]}
    write_json(result_path, result)
    result_hash = sha(result_path)

    digest_path = artifacts / "digest.json"
    digest = {"digest": "digest:test-1", "dispatch": "dispatch:test-1",
              "result_sha256": result_hash}
    write_json(digest_path, digest)
    digest_hash = sha(digest_path)

    request_path = artifacts / "request.json"
    request = {"schema": 1, "mode": "propose-only", "digest": "digest:test-1",
        "dispatch": "dispatch:test-1", "digest_sha256": digest_hash,
        "digest_manifest": str(digest_path), "result": str(result_path),
        "result_sha256": result_hash,
        "digest_review": {"decision": "accept", "reviewer": "principal:test-reviewer",
                          "reviewed_sha256": digest_hash}}
    write_json(request_path, request)

    workspace = base / "workspace"
    (workspace / "intel").mkdir(parents=True)
    (workspace / "packet-stage.json").write_text(
        '{"schema":1,"state":"ready","inputs":[]}\n', encoding="utf-8")
    entity_path = workspace / "intel" / "entities.csv"
    columns = ["entity_id", "name"]
    seed_rows = [{"entity_id": "E-SYN-1", "name": "Synthetic Seed"}]
    entity_path.write_bytes(integration.csv_bytes(columns, seed_rows))
    after_rows = seed_rows + [{"entity_id": "E-SYN-2", "name": "Invented Proposal"}]
    before_hash = sha(entity_path)
    after_hash = hashlib.sha256(integration.csv_bytes(columns, after_rows)).hexdigest()
    if bad_write_hash:
        after_hash = "0" * 64
    writes = [{"path": "intel/entities.csv", "before_sha256": before_hash,
        "after_sha256": after_hash, "columns": columns, "rows": after_rows}]

    proposal_path = artifacts / "changes.json"
    baseline_hash = "sha256:baseline-synthetic-v1"
    proposal = {"schema": 1, "dispatch": "dispatch:test-1",
        "digest": "digest:test-1", "request": str(request_path),
        "request_sha256": sha(request_path), "workspace": str(workspace),
        "baseline_sha256": baseline_hash,
        "source_hashes": integration.workspace_hashes(workspace),
        "counts": {"synthetic_rows": 1}, "writes": writes}
    write_json(proposal_path, proposal)
    proposal_hash = sha(proposal_path)
    review_hash = "f" * 64 if bad_review_hash else proposal_hash
    auth_path = artifacts / "authorization.json"
    auth = {"schema": 1, "destination": destination,
        "join": "join:test-1", "dispatch": "dispatch:test-1",
        "digest": "digest:test-1", "proposal": str(proposal_path),
        "proposal_sha256": proposal_hash,
        "review": {"decision": "accept", "reviewer": "principal:test-reviewer",
                   "reviewed_sha256": review_hash}}
    if bad_lineage:
        auth["dispatch"] = "dispatch:other"
    write_json(auth_path, auth)
    return {"artifacts": artifacts, "workspace": workspace,
            "proposal": proposal_path, "authorization": auth_path,
            "out": base / "bay"}


def expect_refusal(name, mutate=None, **options):
    with tempfile.TemporaryDirectory(prefix="make-join-stage-") as temp:
        paths = fixture(Path(temp) / name, **options)
        if mutate:
            mutate(paths)
        try:
            integration.stage(paths["authorization"], paths["out"], apply=True)
        except ValueError as error:
            if paths["out"].exists():
                raise AssertionError(f"{name}: refusal left a visible bay") from error
            return {"case": name, "refused": True, "error": str(error),
                    "bay_created": False}
        raise AssertionError(f"{name}: invalid stage authorization was accepted")


def tamper_proposal(paths):
    with paths["proposal"].open("a", encoding="utf-8") as handle:
        handle.write(" ")


def stream_record(log, body):
    result = log.append([body])[-1]
    return {"accepted": result.accepted, "code": result.code,
        "reason": result.reason, "position": result.pos, "c": result.c,
        "body": body}


def stream_grant(log, holder, over, actions, uses=None):
    body = {"R": "may", "D": 0, "M": 0, "phase": "instant",
        "rec": ROOT_ACTOR, "for": ROOT_ACTOR, "s": holder,
        "o": over, "k": actions}
    if uses is not None:
        body["uses"] = uses
    return stream_record(log, body)


def stream_j1_case(proposal_hash, baseline_hash, *, stage_actions=(80,),
        grant_boundary=STAGE_BOUNDARY, stage_subject="join:test-1",
        stage_target=STAGE_BOUNDARY, reviewer=REVIEWER,
        proposal_claim_hash=None, baseline_claim_hash=None):
    temp = tempfile.TemporaryDirectory(prefix="genero-j1-stream-")
    log = LogFile(Path(temp.name) / "genero-j1.log")
    log.init(ROOT_ACTOR, log_name=LOG_NAME)
    for holder, over in ((WRITER, LOG_NAME), (JOIN, LOG_NAME),
            (reviewer, LOG_NAME), (WRITER, ROOT_ACTOR),
            (WRITER, reviewer), (WRITER, JOIN)):
        granted = stream_grant(log, holder, over, ["record"])
        assert granted["accepted"], granted

    # Establish both candidate Join identities as owned by the Join service.
    facts = {}
    for join_id in ("join:test-1", "join:test-2"):
        fact = stream_record(log, {"R": "is", "D": 0, "M": 0,
            "phase": "instant", "rec": JOIN, "for": JOIN,
            "s": join_id, "o": "property:proposal-sha256",
            "k": "kind:sha256", "m": proposal_hash})
        baseline = stream_record(log, {"R": "is", "D": 0, "M": 0,
            "phase": "instant", "rec": JOIN, "for": JOIN,
            "s": join_id, "o": "property:baseline-sha256",
            "k": "kind:sha256", "m": baseline_hash})
        assert fact["accepted"] and baseline["accepted"], (fact, baseline)
        facts[join_id] = {"proposal": fact, "baseline": baseline}

    review_grant = stream_grant(log, reviewer, "join:test-1", [10], uses=2)
    assert review_grant["accepted"], review_grant
    batch = "j1-review:" + proposal_hash
    claim = stream_record(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": WRITER, "for": reviewer,
        "s": "join:test-1", "o": "property:proposal-sha256",
        "k": "kind:sha256", "m": proposal_claim_hash or proposal_hash,
        "cites": facts["join:test-1"]["proposal"]["position"],
        "ev": {"under": [review_grant["position"]]}, "batch": batch})
    baseline_claim = stream_record(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": WRITER, "for": reviewer,
        "s": "join:test-1", "o": "property:baseline-sha256",
        "k": "kind:sha256", "m": baseline_claim_hash or baseline_hash,
        "cites": facts["join:test-1"]["baseline"]["position"],
        "ev": {"under": [review_grant["position"]]}, "batch": batch})
    stage_grant = stream_record(log, {"R": "may", "D": 0, "M": 0,
        "phase": "instant", "rec": WRITER, "for": ROOT_ACTOR,
        "s": JOIN, "o": grant_boundary, "k": list(stage_actions),
        "uses": 1, "batch": batch})
    stage = stream_record(log, {"R": "in", "D": 0, "M": 1,
        "phase": "instant", "rec": WRITER, "for": JOIN,
        "s": stage_subject, "o": stage_target, "k": "kind:join",
        "src": JOIN, "ev": {"under": [stage_grant["position"]]}})
    reader, _ = log.reader()
    records = {"claim": claim, "baseline_claim": baseline_claim,
        "stage_grant": stage_grant, "stage": stage,
        "proposal_fact": facts["join:test-1"]["proposal"],
        "baseline_fact": facts["join:test-1"]["baseline"],
        "reader": reader, "log": log}
    return temp, records


def candidate_pack_guard(paths, records):
    auth = json.loads(paths["authorization"].read_text(encoding="utf-8"))
    proposal = json.loads(paths["proposal"].read_text(encoding="utf-8"))
    records_to_check = ("claim", "baseline_claim", "stage_grant", "stage",
                        "proposal_fact", "baseline_fact")
    for name in records_to_check:
        if not records[name]["accepted"]:
            raise ValueError(f"Stream Reader refused {name}: {records[name]['code']}")
    expected_coordinates = {"proposal_fact": 2, "baseline_fact": 2,
        "claim": 10, "baseline_claim": 10, "stage_grant": 12, "stage": 80}
    expected_nature = {2: "frame/sign/fact/self/is/into",
        10: "frame/sign/fact/other/is/into",
        12: "frame/sign/fact/other/may/into",
        80: "world/sign/possible/self/in/into"}
    natures = {}
    for name, expected in expected_coordinates.items():
        if records[name]["c"] != expected:
            raise ValueError(f"{name} has c{records[name]['c']}; expected c{expected}")
        natures[name] = nature(records[name]["c"])
        if natures[name] != expected_nature[expected]:
            raise ValueError(f"c{expected} nature differs from the required six-bit header")
    claim = records["claim"]["body"]
    baseline_claim = records["baseline_claim"]["body"]
    grant = records["stage_grant"]["body"]
    stage = records["stage"]["body"]
    if claim["for"] != auth["review"]["reviewer"] or baseline_claim["for"] != auth["review"]["reviewer"]:
        raise ValueError("Stream reviewer differs from native Join reviewer")
    if (claim["m"] != auth["proposal_sha256"] or
            records["proposal_fact"]["body"]["m"] != auth["proposal_sha256"] or
            claim["cites"] != records["proposal_fact"]["position"]):
        raise ValueError("proposal review is not bound to exact authorized proposal hash")
    expected_baseline = proposal["baseline_sha256"]
    if (baseline_claim["m"] != expected_baseline or
            records["baseline_fact"]["body"]["m"] != expected_baseline or
            baseline_claim["cites"] != records["baseline_fact"]["position"]):
        raise ValueError("baseline review is not bound to the exact expected baseline")
    if (grant["s"] != JOIN or grant["o"] != STAGE_BOUNDARY or
            80 not in grant["k"] or records["stage_grant"]["c"] != 12):
        raise ValueError("c12 does not grant action 80 to Join at the exact stage boundary")
    if (records["stage"]["c"] != 80 or stage["s"] != auth["join"] or
            stage["o"] != STAGE_BOUNDARY or
            records["stage_grant"]["position"] not in stage["ev"].get("under", [])):
        raise ValueError("c80 does not stage the exact reviewed Join under its exact grant")
    if len({claim.get("batch"), baseline_claim.get("batch"), grant.get("batch")}) != 1:
        raise ValueError("J1 claims and stage grant are not one reviewed batch")
    actor = records["reader"].items[records["stage"]["position"]].actor
    symbol = records["reader"].sym[stage["s"]]
    if symbol.owner != actor:
        raise ValueError("c80 self nature is not earned by the Reader's subject owner")
    if records["reader"].items[records["stage"]["position"]].kind != "pending":
        raise ValueError("c80 must remain a pending possible entry")
    if (auth.get("destination") != "staged-bay-only" or
            auth.get("review", {}).get("decision") != "accept" or
            auth["review"].get("reviewed_sha256") != auth["proposal_sha256"] or
            sha(auth["proposal"]) != auth["proposal_sha256"]):
        raise ValueError("MAKE native authorization does not accept exact staged proposal")
    if any(auth.get(key) != proposal.get(key) for key in ("dispatch", "digest")):
        raise ValueError("MAKE native authorization lineage differs from proposal")
    return {"accepted": True, "review_coordinate": 10, "grant_coordinate": 12,
        "stage_coordinate": 80, "proposal_hash": auth["proposal_sha256"],
        "baseline_hash": expected_baseline, "reviewer": auth["review"]["reviewer"],
        "target": STAGE_BOUNDARY, "header_natures": natures,
        "interpretation": "candidate lab Pack guard; not production software"}


def append_observed_stage_receipt(log, stage_record, join_id, receipt_hash):
    """Candidate post-effect report: factual c64 settles possible c80."""
    capture_grant = stream_grant(log, JOIN, STAGE_BOUNDARY, [64], uses=1)
    assert capture_grant["accepted"] and capture_grant["c"] == 12, capture_grant
    capture = stream_record(log, {"R": "in", "D": 0, "M": 0,
        "phase": "instant", "rec": WRITER, "for": JOIN,
        "s": join_id, "o": STAGE_BOUNDARY, "k": "kind:join",
        "m": receipt_hash, "src": JOIN,
        "cites": stage_record["position"],
        "ev": {"realises": [stage_record["position"]],
               "under": [capture_grant["position"]]}})
    reader, _ = log.reader()
    stage_item = reader.items[stage_record["position"]]
    capture_item = reader.items[capture["position"]] if capture["accepted"] else None
    if not capture["accepted"]:
        raise AssertionError(f"post-stage c64 receipt record refused: {capture}")
    if (stage_item.state != "settled" or capture["c"] != 64 or
            nature(capture["c"]) != "world/sign/fact/self/in/into"):
        raise AssertionError(f"c64 must settle c80 with only M changing: {stage_item.state}, {capture}")
    if stage_record["c"] ^ capture["c"] != 16:
        raise AssertionError("c80 -> c64 must change only M")
    if (capture["body"].get("m") != receipt_hash or
            capture["body"].get("cites") != stage_record["position"] or
            stage_record["position"] not in capture["body"]["ev"].get("realises", [])):
        raise AssertionError("c64 must bind the exact service receipt and realise c80")
    observed = reader.members["obs"].get(join_id, {}).get(STAGE_BOUNDARY)
    authoritative = reader.members["auth"].get(join_id, {}).get(STAGE_BOUNDARY)
    if observed != capture["position"] or authoritative is not None:
        raise AssertionError(f"expected observed-only isolated membership: {observed}, {authoritative}")
    return {"capture_coordinate": capture["c"], "capture_nature": nature(capture["c"]),
        "capture_position": capture["position"], "capture_grant_coordinate": capture_grant["c"],
        "receipt_sha256": receipt_hash, "realises_c80": stage_record["position"],
        "c80_state_after": stage_item.state, "observed_membership_position": observed,
        "authoritative_membership": authoritative, "capture_item_kind": capture_item.kind,
        "m_is_only_changed_header_axis": True}


with tempfile.TemporaryDirectory(prefix="make-join-stage-valid-") as temp:
    valid = fixture(Path(temp) / "valid")
    first = integration.stage(valid["authorization"], valid["out"], apply=True)
    assert first["replay"] is False, first
    receipt_path = valid["out"] / "join-receipt.json"
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    assert receipt["state"] == "staged; owner merge/publication still required"
    assert receipt["dispatch"] == "dispatch:test-1"
    assert receipt["digest"] == "digest:test-1"
    replay = integration.stage(valid["authorization"], valid["out"], apply=True)
    assert replay["replay"] is True, replay
    valid_result = {"staged": True, "replay_returns_same_bay": True,
        "receipt_state": receipt["state"],
        "output_hashes_cover_entities_csv": "intel/entities.csv" in receipt["output_hashes"],
        "synthetic_only": True}
    assert valid_result["output_hashes_cover_entities_csv"]

refusals = [
    expect_refusal("wrong-destination", destination="production-store"),
    expect_refusal("wrong-review-hash", bad_review_hash=True),
    expect_refusal("tampered-proposal", mutate=tamper_proposal),
    expect_refusal("wrong-dispatch-lineage", bad_lineage=True),
    expect_refusal("bad-proposed-output-hash", bad_write_hash=True),
]

bridge_cases = []
with tempfile.TemporaryDirectory(prefix="genero-make-bridge-") as temp:
    mutations = [
        ("valid", {}),
        ("wrong-action", {"stage_actions": (10,)}),
        ("wrong-grant-boundary", {"grant_boundary": "boundary:other-stage"}),
        ("wrong-join-subject", {"stage_subject": "join:test-2"}),
        ("wrong-reviewer", {"reviewer": "principal:other-reviewer"}),
        ("wrong-proposal-review-hash", {"proposal_claim_hash": "sha256:wrong-proposal"}),
        ("wrong-baseline-review-hash", {"baseline_claim_hash": "sha256:wrong-baseline"}),
    ]
    for name, mutation in mutations:
        bridge_paths = fixture(Path(temp) / f"bridge-{name}")
        bridge_auth = json.loads(bridge_paths["authorization"].read_text(encoding="utf-8"))
        bridge_proposal = json.loads(bridge_paths["proposal"].read_text(encoding="utf-8"))
        proposal_hash = bridge_auth["proposal_sha256"]
        baseline_hash = bridge_proposal["baseline_sha256"]
        stream_temp, records = stream_j1_case(proposal_hash, baseline_hash, **mutation)
        try:
            candidate = candidate_pack_guard(bridge_paths, records)
            if name != "valid":
                raise AssertionError(f"candidate Pack guard accepted {name}")
            staged = integration.stage(bridge_paths["authorization"],
                                       bridge_paths["out"], apply=True)
            receipt_path = bridge_paths["out"] / "join-receipt.json"
            receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
            receipt_hash = sha(receipt_path)
            replay = integration.stage(bridge_paths["authorization"],
                                       bridge_paths["out"], apply=True)
            assert replay["replay"] is True, replay
            assert sha(receipt_path) == receipt_hash
            captured = append_observed_stage_receipt(records["log"],
                records["stage"], bridge_auth["join"], receipt_hash)
            bridge_cases.append({"case": name, "reader_accepted_all": True,
                "coordinates": {key: records[key]["c"] for key in
                    ("claim", "baseline_claim", "stage_grant", "stage")},
                "header_natures": candidate["header_natures"],
                "candidate_pack": "accepted",
                "service_stage": "applied" if not staged["replay"] else "replayed",
                "service_replay_stable": replay["replay"] and sha(receipt_path) == receipt_hash,
                "receipt_sha256": receipt_hash,
                "post_stage_capture": captured,
                "c80_state_before_capture": records["reader"].items[records["stage"]["position"]].kind,
                "receipt_lineage_matches_stream_join": receipt["join"] == bridge_auth["join"]})
        except ValueError as error:
            reader_rejected = str(error).startswith("Stream Reader refused")
            if name == "valid":
                raise
            bridge_cases.append({"case": name,
                "reader_accepted_all": all(records[key]["accepted"] for key in
                    ("claim", "baseline_claim", "stage_grant", "stage")),
                "candidate_pack": "not reached" if reader_rejected else "refused",
                "enforcement_layer": "Stream Reader" if reader_rejected else "candidate Genero Pack",
                "reason": str(error), "service_stage_called": False,
                "bay_created": bridge_paths["out"].exists()})
        finally:
            stream_temp.cleanup()

assert bridge_cases[0]["candidate_pack"] == "accepted", bridge_cases[0]
assert bridge_cases[0]["service_stage"] == "applied", bridge_cases[0]
assert all(case["candidate_pack"] != "accepted" for case in bridge_cases[1:]), bridge_cases

source_commit = subprocess.check_output(
    ["git", "-C", str(MAKE_ROOT), "rev-parse", "HEAD"], text=True).strip()
result = {"experiment": "make-join-stage-contract-001",
    "make_source_commit": source_commit,
    "service": "services.join.integration.stage",
    "valid_case": valid_result,
    "refusals": refusals,
    "stream_to_make_candidate_bridge": bridge_cases,
    "finding": (
        "MAKE Join stage consumes an exact accepted proposal authorization, "
        "verifies digest/request/proposal hashes, lineage, workspace source "
        "hashes and proposed output hashes, writes a separate bay, and replays "
        "the same authorization idempotently. A lab-only candidate Pack guard "
        "connects exact Stream c10/c12/c80 records to MAKE's native proposal "
        "authorization and calls the real stage service only on a matching "
        "synthetic case."
    ),
    "limits": [
        "All actors, IDs, bytes, CSV rows, and directories are synthetic and disposable.",
        "No real research data, Store, reviewer session, production bay, or publication was used.",
        "Stream v0.1b Reader and MAKE stage service ran; the candidate Pack guard is test-only and is not production software.",
        "No Stream-to-MAKE adapter exists in the inspected source; this test supplies a candidate contract but does not integrate deployed systems.",
    ]}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": result["experiment"],
    "make_source_commit": source_commit, "valid_case": valid_result,
    "refusals": refusals, "stream_to_make_candidate_bridge": bridge_cases,
    "limits": result["limits"]}, indent=2))
