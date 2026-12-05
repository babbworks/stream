#!/usr/bin/env python3
"""Isolate M=fact/possible with identical membership operands in v0.1b Reader."""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

OUT = Path(__file__).resolve().parent / "fact-possible-projection-001.json"
ROOT_ACTOR = "principal:owner"
WRITER = "service:make-writer"
JOIN = "service:join"
LOG_NAME = "boundary:join-bay-contrast"
STAGING = "boundary:join-isolated-bay"
JOIN_ID = "thing:join-proposal-1"


def add(log, body):
    result = log.append([body])[-1]
    return {"accepted": result.accepted, "code": result.code,
            "reason": result.reason, "position": result.pos, "c": result.c}


def grant(log, holder, over, actions, uses=None):
    body = {"R": "may", "D": 0, "M": 0, "phase": "instant",
            "rec": ROOT_ACTOR, "for": ROOT_ACTOR, "s": holder,
            "o": over, "k": actions}
    if uses is not None:
        body["uses"] = uses
    return add(log, body)


def case(label, possible):
    with tempfile.TemporaryDirectory() as tmp:
        log = LogFile(Path(tmp) / (label + ".log"))
        log.init(ROOT_ACTOR, log_name=LOG_NAME)
        assert grant(log, WRITER, LOG_NAME, ["record"])["accepted"]
        assert grant(log, JOIN, LOG_NAME, ["record"])["accepted"]
        assert grant(log, WRITER, JOIN, ["record"])["accepted"]
        proposal = add(log, {"R": "is", "D": 0, "M": 0, "phase": "instant",
            "rec": WRITER, "for": JOIN, "s": JOIN_ID,
            "o": "property:proposal-sha256", "k": "kind:sha256",
            "m": "sha256:proposal-1"})
        assert proposal["accepted"], proposal
        auth = grant(log, JOIN, STAGING, [64, 80], uses=2)
        assert auth["accepted"]

        stage = add(log, {
            "R": "in", "D": 0, "M": int(possible), "phase": "instant",
            "rec": WRITER, "for": JOIN, "s": JOIN_ID, "o": STAGING,
            "k": "kind:join", "src": JOIN,
            "ev": {"under": [auth["position"]]},
        })
        projection = log.reader()[0]
        locations = [part for part, members in projection.members.items()
                     if STAGING in members.get(JOIN_ID, {})]
        return {"possible": possible, "entry": stage,
                "membership_present": bool(locations), "membership_locations": locations,
                "entry_kind": log.reader()[0].items.get(stage["position"]).kind
                    if stage["accepted"] else None}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


fact = case("fact", possible=False)
possible = case("possible", possible=True)
require(fact["entry"]["accepted"] and fact["entry"]["c"] == 64,
        f"fact c64 should be accepted: {fact}")
require(possible["entry"]["accepted"] and possible["entry"]["c"] == 80,
        f"possible c80 should be accepted: {possible}")
require(fact["entry"]["c"] ^ possible["entry"]["c"] == 16,
        "c64/c80 must differ only on M")
require(fact["membership_present"] and not possible["membership_present"],
        "fact membership should apply; possible membership should remain pending")
require(possible["entry_kind"] == "pending",
        f"possible c80 must remain pending: {possible}")

result = {
    "experiment": "fact-possible-projection-001",
    "reader": "Stream v0.1b Python reference Reader",
    "controlled_contrast": {
        "fact_c64": {"coordinate": fact["entry"]["c"],
                     "membership_present": fact["membership_present"],
                     "membership_locations": fact["membership_locations"],
                     "item_kind": fact["entry_kind"]},
        "possible_c80": {"coordinate": possible["entry"]["c"],
                         "membership_present": possible["membership_present"],
                         "membership_locations": possible["membership_locations"],
                         "item_kind": possible["entry_kind"]},
        "changed_axis": "M only",
        "same_operands_authority_and_other_facets": True,
    },
    "finding": "M changes whether the in-relation is actual membership or a pending possibility; the latter does not update the membership projection.",
    "limits": [
        "Synthetic Join identities and boundary; no MAKE or Join service executed.",
        "Candidate labels and earning prose remain proposed; this verifies v0.1b Reader behavior on the controlled forms.",
    ],
}
OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result["controlled_contrast"], indent=2))
