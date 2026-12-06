#!/usr/bin/env python3
"""Candidate Genero recorder/reviewer/owner identity contract.

This is a synthetic contract probe, not a Stream kernel or MAKE integration
test. It loads the current 128-position candidate table from the lab copy so
the tested c10/c66 nature is checked against its encoded facets.
"""
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
POSITIONS = {
    int(row["coordinate"]): row
    for row in csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))
}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def candidate_nature(position, relation):
    row = POSITIONS[position]
    return (row["frame_world"], row["sign_substance"], row["fact_possible"],
            row["self_other"], row["relation"], row["direction"])


def record_gate(*, position, rec, authenticated_rec, authenticated_for,
                for_actor, subject, owner, log_id, current_host,
                writer_host, log_grants, actor_grants, source_present=False,
                individual_identity_known=True):
    """Check only the proposed Genero adapter contract's identity boundaries."""
    if current_host != writer_host:
        return "refuse: native writer host gate"
    if rec != authenticated_rec:
        return "refuse: recorder principal is not authenticated service identity"
    if owner is None:
        return "refuse: subject owner is absent from Register"

    actor = for_actor or rec
    if for_actor is not None and for_actor != authenticated_for:
        return "refuse: for actor differs from authenticated reviewer"
    if not any(g["holder"] == rec and g["log"] == log_id and
               g["active"] and not g["revoked"] for g in log_grants):
        return "refuse: missing active 709 log-write grant"
    if for_actor is not None and not any(
            g["holder"] == rec and g["actor"] == for_actor and
            g["active"] and not g["revoked"] for g in actor_grants):
        return "refuse: missing active 706 record-for grant"

    expected_o = "self" if owner == actor else "other"
    nature = candidate_nature(position, "is")
    if nature[3] != expected_o:
        return "refuse: candidate O bit conflicts with Register ownership"
    if nature[0] == "world" and not source_present:
        return "refuse: world-side position requires source evidence"
    if nature[0] == "frame" and source_present:
        return "refuse: frame-side position cannot carry world source"
    if position == 66 and actor != owner:
        return "refuse: c66 JOURNAL requires actor to own its subject"
    if position == 10 and actor == owner:
        return "refuse: c10 ATTEST requires a different subject owner"
    if position not in (10, 66):
        return "refuse: probe covers only c10 and c66"
    return "accept: candidate identity contract"


service = "service:make-writer@deb"
reviewer = "unix:deb:4242:reviewer"
other_reviewer = "unix:deb:5252:other"
log = "log:genero-main"
digest = "digest:run-001"
source = "dispatch:return-manifest-001"
log_right = {"holder": service, "log": log, "active": True, "revoked": False}
record_for_reviewer = {"holder": service, "actor": reviewer,
                       "active": True, "revoked": False}

require(len(POSITIONS) == 128, "candidate table must contain all 128 coordinates")
require(candidate_nature(10, "is") ==
        ("frame", "sign", "fact", "other", "is", "into"),
        "c10 must retain its exact candidate nature")
require(candidate_nature(66, "is") ==
        ("world", "sign", "fact", "self", "is", "into"),
        "c66 must retain its exact candidate nature")

cases = []


def case(name, expected, **kwargs):
    result = record_gate(**kwargs)
    require(result.startswith(expected), f"{name}: expected {expected}, got {result}")
    cases.append({"case": name, "result": result})


base = dict(rec=service, authenticated_rec=service, authenticated_for=reviewer,
            for_actor=None, subject=digest, owner=service, log_id=log,
            current_host="deb", writer_host="deb", log_grants=[log_right],
            actor_grants=[], source_present=True)
case("MAKE-authored Digest report at c66", "accept", position=66, **base)
case("unknown Register owner", "refuse: subject owner", position=66,
     **{**base, "owner": None})
case("c66 actor differs from declared subject owner", "refuse: candidate O", position=66,
     **{**base, "owner": "service:join"})
case("host changed from configured native writer", "refuse: native writer host",
     position=66, **{**base, "current_host": "worker-2"})
case("writer_host value used without authenticated recorder", "refuse: recorder principal",
     position=66, **{**base, "authenticated_rec": "service:other"})
case("missing 709 log right", "refuse: missing active 709", position=66,
     **{**base, "log_grants": []})
case("review c10 with authenticated other actor and 706 grant", "accept",
     position=10, **{**base, "for_actor": reviewer, "owner": service,
                     "source_present": False, "actor_grants": [record_for_reviewer]})
case("for impersonation", "refuse: for actor differs", position=10,
     **{**base, "for_actor": other_reviewer, "owner": service,
        "source_present": False, "actor_grants": [record_for_reviewer]})
case("revoked 706 grant", "refuse: missing active 706", position=10,
     **{**base, "for_actor": reviewer, "owner": service, "source_present": False,
        "actor_grants": [{**record_for_reviewer, "revoked": True}]})
case("revoked 709 grant", "refuse: missing active 709", position=66,
     **{**base, "log_grants": [{**log_right, "revoked": True}]})

# MAKE's principal() is account-bound, not person-bound. Two people sharing
# the same Unix account resolve to one Stream candidate principal by design.
shared_one = "unix:deb:1000:operator"
shared_two = "unix:deb:1000:operator"
require(shared_one == shared_two, "shared Unix account should collapse to one account principal")
cases.append({"case": "two people behind shared Unix account",
              "result": "identity limitation: same principal; individual human attribution unavailable"})

print(json.dumps({
    "experiment": "recorder-identity-contract-001",
    "status": "synthetic candidate adapter contract; not current runtime behavior",
    "positions_checked": {"10": candidate_nature(10, "is"),
                           "66": candidate_nature(66, "is")},
    "case_count": len(cases),
    "cases": cases,
    "separation": ["rec/service writer", "for/authenticated reviewer",
                   "Register subject owner", "709/log write right", "706/record-for right"],
}, indent=2, sort_keys=True))
