#!/usr/bin/env python3
"""Test the c96 substance / c64 sign distinction on the Run-to-return seam."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSITIONS = {int(row["coordinate"]): row for row in
             csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))}
OUT = ROOT / "sign-substance-earning-001.json"


def nature(c):
    row = POSITIONS[c]
    return {"F": row["frame_world"], "S": row["sign_substance"],
            "M": row["fact_possible"], "O": row["self_other"],
            "R": row["relation"], "D": row["direction"]}


def positioned(label, c, subject, dispatch, artifact_hash=None):
    return {"label": label, "coordinate": c, "candidate": POSITIONS[c]["proposed_name"],
            "nature": nature(c), "subject": subject, "dispatch": dispatch,
            **({"artifact_hash": artifact_hash} if artifact_hash else {})}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# The table's S-bit contrast must preserve F/M/O/R/D exactly.
act_c, capture_c = 96, 64
act_nature, capture_nature = nature(act_c), nature(capture_c)
require(act_nature["S"] == "substance" and capture_nature["S"] == "sign",
        "c96 must describe substance and c64 a sign")
require({k: v for k, v in act_nature.items() if k != "S"} ==
        {k: v for k, v in capture_nature.items() if k != "S"},
        "c64/c96 must differ only on S")

dispatch = "dispatch:regional-1"
run = "run:regional-1:attempt-1"
artifact = "artifact:regional-1"
artifact_hash = "sha256:verified-return"

# A real provider call can fail after it begins. That is still a candidate ACT
# observation, but it does not create a verified returned-artifact receipt.
failed_call = {
    "provider_invoked": True,
    "provider_exit": 1,
    "return_hash_verified": False,
    "records": [positioned("provider work attempted", act_c, run, dispatch)],
    "receipt": None,
}
require(len(failed_call["records"]) == 1 and failed_call["receipt"] is None,
        "execution and receipt must be independently representable")

# MAKE can verify a frozen Dispatch and returned bytes without checking which
# provider child process produced them. In that case receipt is factual, while
# the c96 execution claim remains unknown rather than false.
unattributed_arrival = {
    "provider_invoked": None,
    "provider_exit": None,
    "return_hash_verified": True,
    "records": [],
    "receipt": positioned("verified returned artifact", capture_c,
                          artifact, dispatch, artifact_hash),
}
require(unattributed_arrival["receipt"]["coordinate"] == 64 and
        unattributed_arrival["provider_invoked"] is None,
        "a verified arrival must not imply an attributed provider invocation")

# When both facts are present, the service correlation contract binds distinct
# subjects by Dispatch and returned hash. Position equality is not that link.
successful = {
    "provider_invoked": True,
    "provider_exit": 0,
    "return_hash_verified": True,
    "records": [positioned("provider work", act_c, run, dispatch)],
    "receipt": positioned("verified returned artifact", capture_c,
                           artifact, dispatch, artifact_hash),
    "service_binding": {"run": run, "dispatch": dispatch,
                        "artifact": artifact, "artifact_hash": artifact_hash},
}
require(successful["records"][0]["coordinate"] == 96 and
        successful["receipt"]["coordinate"] == 64 and
        successful["records"][0]["subject"] != successful["receipt"]["subject"],
        "work and its receipt must remain distinct positioned subjects")

result = {
    "experiment": "sign-substance-earning-001",
    "source_basis": [
        "published 128 candidate table: c96 ACT and c64 CAPTURE",
        "MAKE f670eb4: regional-routing.md, regional_route.py, pipeline.py",
        "Mach current c8f1e90: lib/mach_exec.py exec_ai and continue_prompt_run",
        "run-digest-attribution-001.md: receive does not reconcile provider activity to artifact",
    ],
    "contrast": {"c96": {"candidate": POSITIONS[96]["proposed_name"],
                          "nature": act_nature},
                 "c64": {"candidate": POSITIONS[64]["proposed_name"],
                          "nature": capture_nature},
                 "changed_axis": "S only"},
    "cases": {"failed_invocation": failed_call,
              "verified_but_unattributed_arrival": unattributed_arrival,
              "successful_correlated_return": successful},
    "limits": [
        "This is a synthetic candidate contract, not an implemented 128-position Reader or live integration.",
        "The O=self owner mapping for c96 remains open; no production c96 mapping is adopted.",
        "Service identity, hash equality, and the work-to-artifact edge must be checked outside these coordinates.",
    ],
}
OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": result["experiment"],
                  "single_bit": "S",
                  "failed_invocation_has_ACT_without_CAPTURE": True,
                  "unattributed_arrival_has_CAPTURE_without_claimed_ACT": True,
                  "successful_work_and_receipt_subjects_are_distinct": True}, indent=2))
