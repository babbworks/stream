#!/usr/bin/env python3
"""Probe c2→c10 + c12 review binding in v0.1b, followed by c72→c3.

The plan record stores its digest at c2; the reviewer attests that same
property at c10; c10 and c12 share one atomic Stream batch id. A Pack/service
guard checks the batch id and digest against MAKE's ordered plan.
"""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "reader" / "python"))
from stream01b import header  # noqa: E402
from stream01b.logfile import LogFile  # noqa: E402


ROOT_ACTOR = "principal:reviewer"
ADAPTER = "service:genero-adapter"
PLAN_SERVICE = "service:plan-builder"
STORE = "service:store"
JOIN_SERVICE = "service:join"
PLAN_HASH = "sha256:" + hashlib.sha256(b"ordered synthetic S1 plan").hexdigest()
PLAN_ID = "thing:promotion-plan-" + PLAN_HASH.removeprefix("sha256:")
PLAN_BATCH = "review-" + PLAN_HASH.removeprefix("sha256:")
BAD_HASH = "sha256:" + hashlib.sha256(b"different plan").hexdigest()


def append(log, label, fields):
    result = log.append([fields])[-1]
    row = {"label": label, "accepted": result.accepted, "code": result.code,
           "reason": result.reason, "position": result.pos, "c": result.c}
    if result.accepted:
        decoded = header.decode(log.lines()[-1].split(" ", 1)[0])
        row["nature"] = {"F": "world" if decoded.F else "frame",
                         "S": "substance" if decoded.S else "sign",
                         "M": "possible" if decoded.M else "fact",
                         "O": "other" if decoded.O else "self",
                         "R": decoded.R, "D": decoded.D}
    return row


def append_batch(log, labeled_fields):
    results = log.append([fields for _, fields in labeled_fields])
    lines = log.lines()[-len(results):]
    rows = []
    for (label, _), result, line in zip(labeled_fields, results, lines):
        row = {"label": label, "accepted": result.accepted, "code": result.code,
               "reason": result.reason, "position": result.pos, "c": result.c}
        if result.accepted:
            decoded = header.decode(line.split(" ", 1)[0])
            row["nature"] = {"F": "world" if decoded.F else "frame",
                             "S": "substance" if decoded.S else "sign",
                             "M": "possible" if decoded.M else "fact",
                             "O": "other" if decoded.O else "self",
                             "R": decoded.R, "D": decoded.D}
        rows.append(row)
    return rows


def grant(log, holder, over, actions, actor=ROOT_ACTOR, recorder=ROOT_ACTOR):
    return append(log, "recorder-or-service-grant", {
        "R": "may", "D": 0, "M": 0, "phase": "instant", "rec": recorder,
        "for": actor, "s": holder, "o": over, "k": actions})


def seed_log(path):
    log = LogFile(path)
    log.init(ROOT_ACTOR, log_name="boundary:genero-review-test")
    grant(log, ADAPTER, "boundary:genero-review-test", ["record"])
    grant(log, ADAPTER, ROOT_ACTOR, ["record"])
    grant(log, PLAN_SERVICE, "boundary:genero-review-test", ["record"])
    grant(log, STORE, "boundary:genero-review-test", ["record"])
    grant(log, JOIN_SERVICE, "boundary:genero-review-test", ["record"])
    rows = []
    rows.append(append(log, "join-authors-proposal", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": JOIN_SERVICE,
        "s": "join:JN-0401", "o": "thing:proposal-hash", "k": "kind:sha256",
        "m": hashlib.sha256(b"proposal").hexdigest()}))
    rows.append(append(log, "plan-service-records-exact-digest", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": PLAN_SERVICE,
        "s": PLAN_ID, "o": "thing:plan-sha256", "k": "kind:sha256", "m": PLAN_HASH}))
    return log, rows


def review_batch(log, attested_hash=PLAN_HASH, c12_batch=PLAN_BATCH, atomic=True,
                 c12_actor=ROOT_ACTOR):
    reviewer_attestation = {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": ADAPTER,
        "for": ROOT_ACTOR, "s": PLAN_ID, "o": "thing:plan-sha256",
        "k": "kind:sha256", "m": attested_hash, "cites": 8,
        "batch": PLAN_BATCH,
    }
    store_grant = {
        "R": "may", "D": 0, "M": 0, "phase": "instant", "rec": ADAPTER,
        "for": c12_actor, "s": STORE, "o": "boundary:store-production",
        "k": [3, 72], "uses": 1, "batch": c12_batch,
    }
    if atomic:
        results = log.append([reviewer_attestation, store_grant])
        labels = ["review-attestation-c10", "store-authority-c12"]
        rows = [{"label": labels[i], "accepted": r.accepted,
                 "code": r.code, "reason": r.reason, "position": r.pos, "c": r.c}
                for i, r in enumerate(results)]
    else:
        rows = [append(log, "review-attestation-c10", reviewer_attestation),
                append(log, "store-authority-c12", store_grant)]
    return rows, reviewer_attestation, store_grant


def pack_guard(plan_hash, expected_batch, attestation, grant_row, plan_record):
    reasons = []
    if plan_record.get("m") != plan_hash:
        reasons.append("plan record digest differs from current plan")
    if attestation.get("cites") != plan_record.get("position"):
        reasons.append("c10 does not cite the c2 plan record")
    if attestation.get("m") != plan_hash:
        reasons.append("reviewed c10 measure differs from current plan")
    if attestation.get("m") != plan_record.get("m"):
        reasons.append("c10 and c2 measure differ")
    if attestation.get("batch") != expected_batch or grant_row.get("batch") != expected_batch:
        reasons.append("c10 and c12 do not share the plan's review batch id")
    if grant_row.get("for") != attestation.get("for"):
        reasons.append("reviewer and grant actor differ")
    if grant_row.get("s") != STORE or 72 not in grant_row.get("k", []):
        reasons.append("c12 holder/action scope differs from the Store promotion contract")
    return reasons


def scenario(attested_hash=PLAN_HASH, c12_batch=PLAN_BATCH, atomic=True,
             c12_actor=ROOT_ACTOR):
    with tempfile.TemporaryDirectory() as tmp:
        log, rows = seed_log(Path(tmp) / "review.log")
        plan_record = {"position": 8, "m": PLAN_HASH}
        review_rows, attestation, grant_row = review_batch(
            log, attested_hash=attested_hash, c12_batch=c12_batch, atomic=atomic,
            c12_actor=c12_actor)
        rows.extend(review_rows)
        reader, _ = log.reader()
        pack_refusal = pack_guard(PLAN_HASH, PLAN_BATCH, attestation,
                                  grant_row, plan_record)
        return {"reader_accepts_review_pair": all(r["accepted"] for r in review_rows),
                "pack_guard_refusal": pack_refusal,
                "review_rows": review_rows,
                "plan_record": plan_record,
                "reader_positions": sorted(reader.items.keys()),
                "c10_c12_same_native_batch": attestation["batch"] == grant_row["batch"]}


def full_effect_trace():
    with tempfile.TemporaryDirectory() as tmp:
        log, rows = seed_log(Path(tmp) / "effects.log")
        plan_record = {"position": 8, "m": PLAN_HASH}
        review_rows, attestation, grant_row = review_batch(log)
        rows.extend(review_rows)
        assert all(r["accepted"] for r in review_rows), review_rows
        assert not pack_guard(PLAN_HASH, PLAN_BATCH, attestation, grant_row, plan_record)
        # Store is the stable actor. The reviewer-root's second c12 gives the
        # adapter authority to record for Store without changing that actor.
        store_rec = grant(log, ADAPTER, STORE, ["record"])
        rows.append(store_rec)
        prior = append(log, "store-prior-standing-c2", {
            "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": ADAPTER,
            "for": STORE, "s": "thing:store-standing", "o": "thing:current-promotion",
            "k": "kind:sha256", "m": "sha256:" + "0" * 64})
        rows.append(prior)
        c12_position = review_rows[1]["position"]
        effect_batch = "promotion-effects-JN-0401"
        membership = {
            "R": "in", "D": 0, "M": 0, "phase": "instant", "rec": ADAPTER,
            "for": STORE, "s": "join:JN-0401", "o": "boundary:store-production",
            "k": "kind:join", "src": STORE, "ev": {"under": [c12_position]},
            "batch": effect_batch}
        prior_pos = prior["position"]
        supersede = {
            "R": "is", "D": 1, "M": 0, "phase": "instant", "rec": ADAPTER,
            "for": STORE, "s": "thing:store-standing", "o": "thing:current-promotion",
            "k": "kind:sha256", "m": "sha256:" + "0" * 64, "cites": prior_pos,
            "batch": effect_batch}
        new_hash = "sha256:" + "1" * 64
        current_standing = {
            "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": ADAPTER,
            "for": STORE, "s": "thing:store-standing", "o": "thing:current-promotion",
            "k": "kind:sha256", "m": new_hash, "batch": effect_batch}
        rows.extend(append_batch(log, [("store-reports-join-c72", membership),
                                       ("store-withdraws-prior-standing-c3", supersede),
                                       ("store-establishes-new-standing-c2", current_standing)]))
        replay = append(log, "second-use-of-exhausted-c12-refused", {
            "R": "in", "D": 0, "M": 0, "phase": "instant", "rec": ADAPTER,
            "for": STORE, "s": "join:JN-0401", "o": "boundary:store-production",
            "k": "kind:join", "src": STORE, "ev": {"under": [c12_position]}})
        rows.append(replay)
        reader, _ = log.reader()
        stored_hash = reader.reg["auth"].get(("thing:store-standing", "thing:current-promotion"))
        assert stored_hash == new_hash, (stored_hash, new_hash)
        return rows, stored_hash


valid = scenario()
assert valid["reader_accepts_review_pair"] and not valid["pack_guard_refusal"]
wrong_measure = scenario(attested_hash=BAD_HASH)
assert wrong_measure["reader_accepts_review_pair"] and wrong_measure["pack_guard_refusal"]
split_pair = scenario(c12_batch="review-different-plan", atomic=False)
assert split_pair["reader_accepts_review_pair"] and split_pair["pack_guard_refusal"]
invalid_actor = scenario(c12_actor="principal:unregistered-reviewer")
assert not invalid_actor["reader_accepts_review_pair"]
assert all(row["code"] == 403 for row in invalid_actor["review_rows"])
effects, final_standing = full_effect_trace()
assert all(row["accepted"] for row in effects
           if row["label"] != "second-use-of-exhausted-c12-refused"), effects
replay_refusal = next(r for r in effects
                      if r["label"] == "second-use-of-exhausted-c12-refused")
assert not replay_refusal["accepted"] and replay_refusal["code"] == 705
effect_positions = {r["label"]: r["c"] for r in effects if r["label"] in
                    ("review-attestation-c10", "store-authority-c12",
                     "store-reports-join-c72", "store-withdraws-prior-standing-c3",
                     "store-establishes-new-standing-c2")}
assert effect_positions == {"review-attestation-c10": 10, "store-authority-c12": 12,
                            "store-reports-join-c72": 72, "store-withdraws-prior-standing-c3": 3,
                            "store-establishes-new-standing-c2": 2}

result = {
    "experiment": "review-plan-binding-001",
    "valid": valid,
    "Reader_does_not_bind_c10_measure_to_c2_measure": wrong_measure,
    "Reader_does_not_require_c10_and_c12_same_batch_id": split_pair,
    "invalid_c12_actor_refuses_entire_atomic_pair": invalid_actor,
    "full_effect_trace": effects,
    "exhausted_c12_replay_refused": {"code": replay_refusal["code"],
                                     "reason": replay_refusal["reason"]},
    "final_current_promotion_hash": final_standing,
    "checked_natures": {str(c): {"F": "world" if c & 64 else "frame",
                                  "S": "substance" if c & 32 else "sign",
                                  "M": "possible" if c & 16 else "fact",
                                  "O": "other" if c & 8 else "self",
                                  "R": ("in", "is", "may", "to")[(c >> 1) & 3],
                                  "D": "out of" if c & 1 else "into"} for c in (2, 10, 12, 72, 3)},
    "finding": "c2→c10 can represent plan fact plus reviewer other-side attestation; c10+c12 can be one atomic batch. A Pack/service guard must compare the c2/c10 hash and enforce the shared plan batch id. Stable service:store remains the actor on c72.",
    "limits": ["plan digest and log are synthetic", "Pack guard is modeled, not implemented as a Stream Pack",
               "the exact MAKE plan serialization and enrolled identity were not executed"],
}
out = Path(__file__).resolve().parent / "review-plan-binding-001"
out.mkdir(parents=True, exist_ok=True)
(out / "results.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"valid_reader_pair": valid["reader_accepts_review_pair"],
                  "mismatched_hash_reader_accepts": wrong_measure["reader_accepts_review_pair"],
                  "mismatched_batch_reader_accepts": split_pair["reader_accepts_review_pair"],
                  "invalid_c12_actor_refuses_pair": not invalid_actor["reader_accepts_review_pair"],
                  "pack_guard_rejects_both": bool(wrong_measure["pack_guard_refusal"])
                  and bool(split_pair["pack_guard_refusal"]),
                  "effect_positions": effect_positions}, indent=2))
