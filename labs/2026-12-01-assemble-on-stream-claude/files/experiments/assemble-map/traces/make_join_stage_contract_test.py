#!/usr/bin/env python3
"""Probe MAKE Join's real stage validator using invented disposable artifacts."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

MAKE_ROOT = Path(os.environ["MAKE_SOURCE_ROOT"]).resolve()
sys.path.insert(0, str(MAKE_ROOT))
from services.join import integration  # noqa: E402

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "make-join-stage-contract-001.json"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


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
    proposal = {"schema": 1, "dispatch": "dispatch:test-1",
        "digest": "digest:test-1", "request": str(request_path),
        "request_sha256": sha(request_path), "workspace": str(workspace),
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

source_commit = subprocess.check_output(
    ["git", "-C", str(MAKE_ROOT), "rev-parse", "HEAD"], text=True).strip()
result = {"experiment": "make-join-stage-contract-001",
    "make_source_commit": source_commit,
    "service": "services.join.integration.stage",
    "valid_case": valid_result,
    "refusals": refusals,
    "finding": (
        "MAKE Join stage consumes an exact accepted proposal authorization, "
        "verifies digest/request/proposal hashes, lineage, workspace source "
        "hashes and proposed output hashes, writes a separate bay, and replays "
        "the same authorization idempotently. Its native authorization is a "
        "separate service contract; this test does not connect it to a Stream "
        "c12/c80 record."
    ),
    "limits": [
        "All actors, IDs, bytes, CSV rows, and directories are synthetic and disposable.",
        "No real research data, Store, reviewer session, production bay, or publication was used.",
        "No Stream Reader or Genero Pack ran; c12/c80 correlation remains an adapter contract.",
    ]}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": result["experiment"],
    "make_source_commit": source_commit, "valid_case": valid_result,
    "refusals": refusals, "limits": result["limits"]}, indent=2))
