#!/usr/bin/env python3
"""Probe candidate c66/c10 nature for a source-grounded Digest workflow.

This is an operand-level domain model, not a Reader, Pack, or MAKE test. It
requires explicit subject ownership and reviewer authentication to test what
the candidate bits would demand, then compares those demands with MAKE's
account-bound Returns Console path and lower-level `pipeline.review` API.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSITIONS = {int(row["coordinate"]): row for row in
             csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))}
OUT = ROOT / "digest-review-position-001"
OUT.mkdir(exist_ok=True)


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def nature(c):
    row = POSITIONS[c]
    return (row["frame_world"], row["sign_substance"], row["fact_possible"],
            row["self_other"], row["relation"], row["direction"])


def digest_report(*, recorder, actor, subject_owner, digest_id, digest_hash, run_id,
                  dispatch_hash, returned_hash, schema):
    # Stream defines O from actor = for, else rec, compared with owner(s).
    # A service-authored self fact has the service as both actor and owner;
    # the recorder can be represented separately from that actor.
    if actor != subject_owner:
        raise ValueError("c66 requires actor to own the reported subject")
    return {"id": digest_id, "coordinate": 66, "recorder": recorder,
            "actor": actor,
            "subject_owner": subject_owner, "digest_hash": digest_hash,
            "run_id": run_id, "dispatch_hash": dispatch_hash,
            "returned_hash": returned_hash, "schema": schema}


def review_claim(*, review_id, recorder, actor, reviewer_authenticated, subject_owner,
                 digest, reviewed_hash, decision, reason_code=""):
    if not reviewer_authenticated:
        raise ValueError("reviewer identity is not authenticated")
    if actor == subject_owner:
        raise ValueError("c10 requires an other-owned subject")
    if reviewed_hash != digest["digest_hash"]:
        raise ValueError("reviewed Digest hash does not match the subject")
    if decision not in {"accept", "rework", "reject"}:
        raise ValueError("unsupported Digest decision")
    if decision in {"rework", "reject"} and not reason_code:
        raise ValueError("rework and reject require a reason")
    return {"id": review_id, "coordinate": 10, "recorder": recorder,
            "actor": actor,
            "reviewer_authenticated": reviewer_authenticated,
            "subject_owner": subject_owner, "subject": digest["id"],
            "reviewed_hash": reviewed_hash, "decision": decision,
            "reason_code": reason_code}


def claim(row):
    return {"id": row["id"], "coordinate": row["coordinate"],
            "candidate_name": POSITIONS[row["coordinate"]]["proposed_name"],
            "nature": nature(row["coordinate"]), "subject": row.get("subject", row["id"]),
            "operands": {k: v for k, v in row.items() if k not in {"id", "coordinate"}}}


require(len(POSITIONS) == 128, "fresh candidate table must contain 128 positions")
require(nature(66) == ("world", "sign", "fact", "self", "is", "into"),
        "c66 must retain its full bit-defined header nature")
require(nature(10) == ("frame", "sign", "fact", "other", "is", "into"),
        "c10 must retain its full bit-defined header nature")

digest = digest_report(recorder="service:make", actor="service:make",
                       subject_owner="service:make",
                       digest_id="digest:attempt-1", digest_hash="sha256:digest-1",
                       run_id="mach-run:1", dispatch_hash="sha256:dispatch-1",
                       returned_hash="sha256:return-1", schema="typed-return/v1")

# The review attests the Digest's exact bytes. The decision is an operand;
# c10 remains the claim position for every valid disposition. It does not
# itself cause the follow-on proposal or an external write.
reviews = [review_claim(review_id=f"review:{decision}", recorder="service:make",
                        actor="unix:test-host:4242:reviewer",
                        reviewer_authenticated=True, subject_owner="service:make",
                        digest=digest, reviewed_hash=digest["digest_hash"],
                        decision=decision,
                        reason_code="coverage_gap" if decision == "rework" else
                                    "unsupported_evidence" if decision == "reject" else "")
           for decision in ("accept", "rework", "reject")]

refusals = []
for label, args, expected in [
    ("unauthenticated reviewer", {"reviewer_authenticated": False}, "not authenticated"),
    ("self-review violates O=other", {"actor": "service:make"}, "other-owned"),
    ("changed reviewed bytes", {"reviewed_hash": "sha256:changed"}, "does not match"),
    ("reject without reason", {"decision": "reject", "reason_code": ""}, "require a reason"),
]:
    kwargs = dict(review_id="review:mutant", recorder="service:make",
                  actor="person:operator",
                  reviewer_authenticated=True, subject_owner="service:make",
                  digest=digest, reviewed_hash=digest["digest_hash"],
                  decision="accept", reason_code="")
    kwargs.update(args)
    try:
        review_claim(**kwargs)
    except ValueError as exc:
        require(expected in str(exc), f"{label}: unexpected refusal: {exc}")
        refusals.append({"case": label, "result": "refused", "reason": str(exc)})
    else:
        raise AssertionError(f"{label}: invalid review was accepted")

try:
    digest_report(recorder="service:other", actor="service:other",
                  subject_owner="service:make",
                  digest_id="digest:wrong-writer", digest_hash="sha256:x",
                  run_id="mach-run:1", dispatch_hash="sha256:dispatch-1",
                  returned_hash="sha256:return-1", schema="typed-return/v1")
except ValueError as exc:
    require("actor to own" in str(exc), "wrong c66 actor refused for ownership")
    refusals.append({"case": "c66 actor is not subject owner", "result": "refused",
                     "reason": str(exc)})
else:
    raise AssertionError("c66 candidate accepted an actor distinct from subject owner")

rows = [claim(digest), *(claim(row) for row in reviews)]
(OUT / "records.jsonl").write_text("".join(json.dumps(row, sort_keys=True) + "\n"
                                              for row in rows), encoding="utf-8")
result = {
    "status": "candidate operand contract passed",
    "scope": "synthetic; not Reader, Pack, MAKE execution, or owner-approved mapping",
    "position_nature": {"66": nature(66), "10": nature(10)},
    "review_decisions": [row["decision"] for row in reviews],
    "refusal_count": len(refusals), "refusals": refusals,
    "interpretation": [
        "c66 fits only when the entry actor (for, else rec) owns the reported Digest/intake fact; immutable receipt semantics still need an earning-rule decision.",
        "c10 fits only when the reviewer actor (for, else rec) is authenticated and distinct from the subject owner; the synthetic actor uses MAKE's documented unix:host:uid:login identity shape.",
        "MAKE's Returns Console obtains the reviewer from review_requests.auth.session and binds it into preview/apply; pipeline.review itself only checks that its reviewer string is nonempty. The documented principal is a local unix:host:uid:login account; shared OS accounts share its trust boundary.",
        "This focused nature probe does not apply Stream 706/709 admission guards; the composed Digest→Join fixture models the recorder's c12 log-write and record-for grants.",
        "accept/rework/reject remain decision operands; none alone grants Join writes or factual truth.",
        "The test checks that candidate names do not override their bit-defined nature."
    ]
}
(OUT / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(f"PASS: c66/c10 nature, explicit ownership, three decision operands, {len(refusals)} refusals")
