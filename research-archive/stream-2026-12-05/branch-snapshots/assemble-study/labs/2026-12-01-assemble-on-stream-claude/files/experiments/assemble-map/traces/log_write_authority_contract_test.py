#!/usr/bin/env python3
"""Check separate c12 log-write, record-for, and business authority gates.

Uses the Python v0.1b reference Reader and synthetic identities only. It does
not exercise the Rust v0a append path or a deployed Genero adapter.
"""
import csv
import hashlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LAB_ROOT = ROOT.parents[2]
POSITIONS = {int(row["coordinate"]): row for row in csv.DictReader(
    (ROOT / "positions-128.csv").open(encoding="utf-8"))}
sys.path.insert(0, str(LAB_ROOT / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

OWNER = "principal:synthetic-owner"
WRITER_706_ONLY = "service:writer-706-only"
WRITER_709_ONLY = "service:writer-709-only"
WRITER = "service:genero-writer"
STORE_SERVICE = "service:make-store"
LOG_ID = "log:genero-collaboration"
STORE_ID = "store:synthetic"
PLAN_HASH = hashlib.sha256(b"synthetic-plan").hexdigest()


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


def grant(log, holder, scope, actions):
    result = append(log, {"R": "may", "D": 0, "M": 0,
        "phase": "instant", "rec": OWNER, "for": OWNER,
        "s": holder, "o": scope, "k": actions})
    assert result["accepted"] and result["coordinate"] == 12, result
    return result


def c80(plan_hash, under, recorder=WRITER):
    body = {"R": "in", "D": 0, "M": 1, "phase": "instant",
        "rec": recorder, "for": STORE_SERVICE, "s": STORE_ID,
        "o": "boundary:promotion-plan:" + plan_hash,
        "k": "kind:store-promotion", "m": plan_hash,
        "src": STORE_SERVICE}
    if under is not None:
        body["ev"] = {"under": [under]}
    return body


assert len(POSITIONS) == 128
assert nature(12) == ("frame", "sign", "fact", "other", "may", "into")
assert nature(80) == ("world", "sign", "possible", "self", "in", "into")

with tempfile.TemporaryDirectory(prefix="genero-authority-") as temp:
    log = LogFile(Path(temp) / "authority.log")
    log.init(OWNER, log_name=LOG_ID)

    # The native Store service owns this subject, so the possible promotion's
    # O=self nature is earned by the tested Register relationship.
    owner_log_right = grant(log, STORE_SERVICE, LOG_ID, ["record"])
    owner_fact = append(log, {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": STORE_SERVICE, "for": STORE_SERVICE,
        "s": STORE_ID, "o": "property:authority", "k": "kind:store",
        "m": "synthetic"})
    assert owner_fact["accepted"] and owner_fact["coordinate"] == 2, owner_fact

    # Same c12 nature, three different typed contracts: service setup writer,
    # future adapter record-for right, and native promotion action grant.
    business_grant = grant(log, STORE_SERVICE, STORE_ID, [80])
    assert owner_log_right["coordinate"] == business_grant["coordinate"] == 12

    writer_706_only = grant(log, WRITER_706_ONLY, STORE_SERVICE, ["record"])
    missing_709 = append(log, c80(PLAN_HASH, business_grant["position"],
                                  WRITER_706_ONLY))
    assert not missing_709["accepted"] and missing_709["code"] == 709, missing_709

    writer_709_only = grant(log, WRITER_709_ONLY, LOG_ID, ["record"])
    missing_706 = append(log, c80(PLAN_HASH, business_grant["position"],
                                  WRITER_709_ONLY))
    assert not missing_706["accepted"] and missing_706["code"] == 706, missing_706

    writer_log_right = grant(log, WRITER, LOG_ID, ["record"])
    record_for = grant(log, WRITER, STORE_SERVICE, ["record"])
    accepted = append(log, c80(PLAN_HASH, business_grant["position"]))
    assert accepted["accepted"] and accepted["coordinate"] == 80, accepted

    # A log-writer grant is not the Store action grant: it is held by the
    # recorder, while `under` must authorize the actor/service's business act.
    second_plan = hashlib.sha256(b"second-synthetic-plan").hexdigest()
    no_business_authority = append(log, c80(second_plan, writer_log_right["position"]))
    assert not no_business_authority["accepted"], no_business_authority

    print(json.dumps({
        "experiment": "log-write-authority-contract-001",
        "reader": "Python stream01b reference Reader",
        "synthetic_only": True,
        "positions": {"c12": {"nature": nature(12),
            "uses": ["709 log-write", "706 record-for", "business action 80"]},
            "c80": {"nature": nature(80), "plan_hash": PLAN_HASH}},
        "c12_grants": {"store_service_log_setup": owner_log_right,
            "writer_706_only": writer_706_only,
            "writer_709_only": writer_709_only,
            "promotion_action_80": business_grant,
            "writer_log_709": writer_log_right,
            "writer_record_for_store_service_706": record_for},
        "cases": {"business_grant_without_709": missing_709,
            "709_without_706": missing_706,
            "709_plus_706_plus_action_80": accepted,
            "writer_709_used_as_business_authority": no_business_authority},
        "conclusion": (
            "The same c12 header nature can carry distinct grants because holder, "
            "target, and action are operands. The reference Reader enforces log "
            "write (709), record-for (706), and the operation grant independently; "
            "none substitutes for another."),
        "limits": ["does not test production identity authentication",
            "does not test the Rust v0a append implementation",
            "does not perform a MAKE Store effect"]
    }, indent=2))
