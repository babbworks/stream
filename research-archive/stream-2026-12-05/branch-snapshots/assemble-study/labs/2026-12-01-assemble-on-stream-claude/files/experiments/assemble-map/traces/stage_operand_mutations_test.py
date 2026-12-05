#!/usr/bin/env python3
"""Vary one c80-stage operand at a time against the v0.1b reference Reader."""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b.logfile import LogFile  # noqa: E402

OUT = Path(__file__).resolve().parent / "stage-operand-mutations-001.json"
ROOT_ACTOR = "principal:owner"
WRITER = "service:make-writer"
JOIN = "service:join"
LOG_NAME = "boundary:join-bay-mutations"
STAGE = "boundary:stage-proposal-1-baseline-1"
OTHER_STAGE = "boundary:stage-proposal-1-baseline-2"
PROPOSAL = "thing:proposal-1"
OTHER_PROPOSAL = "thing:proposal-2"


def add(log, body):
    result = log.append([body])[-1]
    return {"accepted": result.accepted, "code": result.code,
            "reason": result.reason, "position": result.pos, "c": result.c}


def run_case(name, *, actions=(64, 80), target=STAGE, proposal=PROPOSAL,
             coordinate=80):
    with tempfile.TemporaryDirectory(prefix="stage-mutation-") as temp:
        log = LogFile(Path(temp) / f"{name}.log")
        log.init(ROOT_ACTOR, log_name=LOG_NAME)
        for actor, boundary in ((WRITER, LOG_NAME), (JOIN, LOG_NAME),
                                (WRITER, JOIN)):
            grant = add(log, {"R": "may", "D": 0, "M": 0, "phase": "instant",
                "rec": ROOT_ACTOR, "for": ROOT_ACTOR, "s": actor,
                "o": boundary, "k": ["record"]})
            assert grant["accepted"], grant

        # The exact proposal and baseline identities exist as source facts.
        # Changing `proposal` below does not change the c80 header.
        for subject, digest in ((PROPOSAL, "sha256:proposal-1"),
                                (OTHER_PROPOSAL, "sha256:proposal-2")):
            fact = add(log, {"R": "is", "D": 0, "M": 0, "phase": "instant",
                "rec": WRITER, "for": JOIN, "s": subject,
                "o": "property:proposal-sha256", "k": "kind:sha256", "m": digest})
            assert fact["accepted"], fact

        authority = add(log, {"R": "may", "D": 0, "M": 0, "phase": "instant",
            "rec": ROOT_ACTOR, "for": ROOT_ACTOR, "s": JOIN,
            "o": STAGE, "k": list(actions)})
        assert authority["accepted"], authority
        body = {"R": "in", "D": 0, "M": int(coordinate == 80),
            "phase": "instant", "rec": WRITER, "for": JOIN,
            "s": proposal, "o": target, "k": "kind:join", "src": JOIN,
            "ev": {"under": [authority["position"]]}}
        item = add(log, body)
        reader = log.reader()[0]
        locations = [part for part, members in reader.members.items()
                     if target in members.get(proposal, {})]
        return {
            "name": name, "grant": {"coordinate": authority["c"],
                "actions": list(actions), "boundary": STAGE},
            "record": item, "record_kind": reader.items[item["position"]].kind
                if item["accepted"] else None,
            "subject": proposal, "target_boundary": target,
            "membership_locations": locations,
            "membership_present": bool(locations),
        }


cases = [
    run_case("valid-c80"),
    run_case("wrong-grant-action", actions=(10,)),
    run_case("wrong-proposal", proposal=OTHER_PROPOSAL),
    run_case("wrong-baseline-boundary", target=OTHER_STAGE),
    run_case("fact-c64-substitution", coordinate=64),
]

# Assert each controlled mutation changes only the named operand or M bit.
for case in cases:
    if case["name"] != "fact-c64-substitution":
        assert case["record"]["c"] == 80, case
        assert case["record_kind"] == "pending", case
        assert not case["membership_present"], case
    else:
        assert case["record"]["c"] == 64, case
        assert case["membership_present"], case

result = {
    "experiment": "stage-operand-mutations-001",
    "reader": "local Stream v0.1b Python reference Reader",
    "cases": cases,
    "finding": (
        "The Reader accepts c80 with an action-mismatched live grant, a different "
        "proposal subject, and a different baseline boundary; each stays pending. "
        "Changing only M to c64 is accepted as factual membership and updates the "
        "observation projection."
    ),
    "limits": [
        "Synthetic identities and boundaries; no MAKE Join command or Pack ran.",
        "This records Reader acceptance and projection, not permission to stage.",
        "All non-M mutations retain c80 world/sign/possible/self/in/into; the c64 case changes only M to fact.",
    ],
}
OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": result["experiment"],
    "cases": [{"name": case["name"], "c": case["record"]["c"],
        "accepted": case["record"]["accepted"],
        "kind": case["record_kind"],
        "membership_present": case["membership_present"]} for case in cases],
    "limits": result["limits"]}, indent=2))
