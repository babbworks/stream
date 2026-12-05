#!/usr/bin/env python3
"""Probe the F-axis/evidence-link composition c2/c66 -> c10 in v0.1b Reader."""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b import header  # noqa: E402
from stream01b.logfile import LogFile  # noqa: E402

OUT = Path(__file__).resolve().parent / "frame-world-records-link-001.json"
OWNER = "principal:owner"
WRITER = "service:make-writer"
REVIEWER = "actor:reviewer"
WORKER = "agent:researcher"
LOG_NAME = "boundary:frame-world-link"
DIGEST = "thing:digest-1"
INTAKE = "boundary:make-intake"


def sha(text):
    return "sha256:" + hashlib.sha256(text.encode()).hexdigest()


def append(log, body):
    result = log.append([body])[-1]
    return {"accepted": result.accepted, "code": result.code,
            "reason": result.reason, "position": result.pos, "c": result.c}


def root_grant(log, holder, over, actions, uses=None):
    body = {"R": "may", "D": 0, "M": 0, "phase": "instant",
            "rec": OWNER, "for": OWNER, "s": holder, "o": over, "k": actions}
    if uses is not None:
        body["uses"] = uses
    return append(log, body)


def case(label, reviewed_hash):
    with tempfile.TemporaryDirectory() as tmp:
        log = LogFile(Path(tmp) / (label + ".log"))
        log.init(OWNER, log_name=LOG_NAME)
        for holder, over, actions in (
            (WRITER, LOG_NAME, ["record"]),
            (REVIEWER, LOG_NAME, ["record"]),
            (WRITER, REVIEWER, ["record"]),
        ):
            assert root_grant(log, holder, over, actions)["accepted"]

        manifest_hash = sha("canonical manifest")
        arrival = append(log, {"R": "in", "D": 0, "M": 0, "phase": "instant",
            "rec": WRITER, "for": WRITER, "s": "thing:arrival-1", "o": INTAKE,
            "k": "kind:return", "src": WORKER})
        identity = append(log, {"R": "is", "D": 0, "M": 0, "phase": "instant",
            "rec": WRITER, "for": WRITER, "s": DIGEST,
            "o": "property:manifest-sha256", "k": "kind:sha256", "m": manifest_hash})
        journal = append(log, {"R": "is", "D": 0, "M": 0, "phase": "instant",
            "rec": WRITER, "for": WRITER, "s": DIGEST,
            "o": "property:manifest-sha256", "k": "kind:sha256", "m": manifest_hash,
            "src": WORKER})
        assert all(row["accepted"] for row in (arrival, identity, journal))
        auth = root_grant(log, REVIEWER, DIGEST, [10], uses=3)
        assert auth["accepted"]

        common = {"R": "is", "D": 0, "M": 0, "phase": "instant",
                  "rec": WRITER, "for": REVIEWER, "s": DIGEST,
                  "o": "property:manifest-sha256", "k": "kind:sha256",
                  "m": reviewed_hash, "cites": identity["position"]}
        wrong_continuation = append(log, {**common, "cites": journal["position"],
            "ev": {"under": [auth["position"]]}})
        valid_cross_frame_link = append(log, {**common,
            "ev": {"records": [journal["position"]], "under": [auth["position"]]}})
        wrong_relation_link = append(log, {**common,
            "ev": {"records": [arrival["position"]], "under": [auth["position"]]}})
        return {"reviewed_hash_matches_journal": reviewed_hash == manifest_hash,
                "continuation_to_world_c66": wrong_continuation,
                "records_link_to_world_c66": valid_cross_frame_link,
                "records_link_to_world_c64_wrong_relation": wrong_relation_link,
                "positions": {"c2": identity["c"], "c66": journal["c"],
                              "c10": valid_cross_frame_link["c"], "c64": arrival["c"]}}


matching = case("matching", sha("canonical manifest"))
mismatched = case("mismatched", sha("different manifest"))
assert matching["positions"] == {"c2": 2, "c66": 66, "c10": 10, "c64": 64}
assert matching["continuation_to_world_c66"]["code"] == 601
assert matching["records_link_to_world_c66"]["accepted"]
assert matching["records_link_to_world_c64_wrong_relation"]["code"] == 610
assert mismatched["records_link_to_world_c66"]["accepted"]

result = {
    "experiment": "frame-world-records-link-001",
    "reader": "Stream v0.1b Python reference Reader",
    "cases": {"matching": matching, "mismatched": mismatched},
    "findings": [
        "c2 and c66 have identical S/M/O/R/D and differ only on F.",
        "A later c10 may continue frame-side c2 while carrying ev.records to world-side c66 of the same S and R.",
        "The same c10 continuation to c66 via cites is refused because continuation bits do not permit that F change.",
        "A records target with R=in (c64) is refused from the c10 R=is row.",
        "The Reader accepts the structurally valid records link even when c10's hash differs from c66; exact hash equality is a Pack/service guard.",
    ],
    "limits": [
        "Synthetic identities and hashes; no live MAKE Digest or Pack executes.",
        "Reader acceptance checks link shape, not whether the application chose the right artifact and manifest identity.",
        "The candidate labels and earning prose remain unadopted; this only tests the current v0.1b Reader and the fixed coordinates.",
    ],
}
OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": result["experiment"],
                  "matching_records_link_accepted": matching["records_link_to_world_c66"]["accepted"],
                  "mismatched_hash_records_link_accepted": mismatched["records_link_to_world_c66"]["accepted"],
                  "wrong_relation_code": matching["records_link_to_world_c64_wrong_relation"]["code"]}, indent=2))
