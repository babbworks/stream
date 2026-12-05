#!/usr/bin/env python3
"""Reference-Reader probe: exact plan review through partial multi-Join recovery.

MAKE's effects are synthetic, but authority, entry acceptance, use consumption,
revocation, and Register projection run through the v0.1b Python Reader.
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
STORE_BOUNDARY = "boundary:store-production"
OUT = Path(__file__).resolve().parent / "plan-bound-promotion-recovery-001"


def sha(value):
    return "sha256:" + hashlib.sha256(value.encode()).hexdigest()


def append(log, fields):
    result = log.append([fields])[-1]
    row = {"accepted": result.accepted, "code": result.code,
           "reason": result.reason, "position": result.pos, "c": result.c}
    if result.accepted:
        h = header.decode(log.lines()[-1].split(" ", 1)[0])
        row["nature"] = {"F": "world" if h.F else "frame",
                         "S": "substance" if h.S else "sign",
                         "M": "possible" if h.M else "fact",
                         "O": "other" if h.O else "self",
                         "R": ("in", "is", "may", "to")[h.R],
                         "D": "out of" if h.D else "into"}
    return row


def batch(log, entries):
    results = log.append([body for _, body in entries])
    lines = log.lines()[-len(results):]
    output = []
    for (label, _), result, line in zip(entries, results, lines):
        row = {"label": label, "accepted": result.accepted, "code": result.code,
               "reason": result.reason, "position": result.pos, "c": result.c}
        if result.accepted:
            h = header.decode(line.split(" ", 1)[0])
            row["nature"] = {"F": "world" if h.F else "frame",
                             "S": "substance" if h.S else "sign",
                             "M": "possible" if h.M else "fact",
                             "O": "other" if h.O else "self",
                             "R": ("in", "is", "may", "to")[h.R],
                             "D": "out of" if h.D else "into"}
        output.append(row)
    return output


def grant(log, holder, over, actions, actor=ROOT_ACTOR, recorder=ROOT_ACTOR,
          uses=None, cites=None):
    body = {"R": "may", "D": 0, "M": 0, "phase": "instant", "rec": recorder,
            "for": actor, "s": holder, "o": over, "k": actions}
    if uses is not None:
        body["uses"] = uses
    if cites is not None:
        body["cites"] = cites
    return append(log, body)


def seed(path):
    log = LogFile(path)
    log.init(ROOT_ACTOR, log_name="boundary:genero-plan-recovery")
    grants = [
        grant(log, ADAPTER, "boundary:genero-plan-recovery", ["record"]),
        grant(log, ADAPTER, ROOT_ACTOR, ["record"]),
        grant(log, PLAN_SERVICE, "boundary:genero-plan-recovery", ["record"]),
        # First introduce Store as the holder of a grant: GRANT's subject is
        # resolved as a principal. Mentioning it first as a target would birth
        # it as a root-owned object and flip the expected O bit on c12/c13.
        grant(log, STORE, "boundary:genero-plan-recovery", ["record"]),
        grant(log, ADAPTER, STORE, ["record"]),
        grant(log, JOIN_SERVICE, "boundary:genero-plan-recovery", ["record"]),
    ]
    # The Join service authors each immutable Join record; that ownership makes
    # Store's later c72 a genuine O=other/world entry under v0.1b.
    joins = []
    for join_id in ("JN-0401", "JN-0402"):
        joins.append(append(log, {"R": "is", "D": 0, "M": 0,
            "phase": "instant", "rec": JOIN_SERVICE, "s": "join:" + join_id,
            "o": "thing:proposal-hash", "k": "kind:sha256", "m": sha("proposal:" + join_id)}))
    return log, {"grants": grants, "joins": joins}


def plan_record(log, plan_hash, label):
    plan_id = "thing:promotion-plan-" + plan_hash.removeprefix("sha256:")
    row = append(log, {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": PLAN_SERVICE, "s": plan_id, "o": "thing:plan-sha256",
        "k": "kind:sha256", "m": plan_hash})
    return plan_id, row


def review(log, plan_hash, plan_id, c2_position, uses, batch_id):
    entries = [
        ("reviewer-attests-plan-c10", {"R": "is", "D": 0, "M": 0,
            "phase": "instant", "rec": ADAPTER, "for": ROOT_ACTOR,
            "s": plan_id, "o": "thing:plan-sha256", "k": "kind:sha256",
            "m": plan_hash, "cites": c2_position, "batch": batch_id}),
        ("reviewer-grants-store-c12", {"R": "may", "D": 0, "M": 0,
            "phase": "instant", "rec": ADAPTER, "for": ROOT_ACTOR,
            "s": STORE, "o": STORE_BOUNDARY, "k": [72], "uses": uses,
            "batch": batch_id}),
    ]
    return batch(log, entries)


def report_join(log, join_id, c12_position, old_hash, old_position, new_hash):
    batch_id = "effect:" + join_id
    membership = {"R": "in", "D": 0, "M": 0, "phase": "instant",
        "rec": ADAPTER, "for": STORE, "s": "join:" + join_id,
        "o": STORE_BOUNDARY, "k": "kind:join", "src": STORE,
        "ev": {"under": [c12_position]}, "batch": batch_id}
    prior = log.reader()[0].reg["auth"].get(("thing:store-standing", "thing:current-promotion"))
    supersede = {"R": "is", "D": 1, "M": 0, "phase": "instant",
        "rec": ADAPTER, "for": STORE, "s": "thing:store-standing",
        "o": "thing:current-promotion", "k": "kind:sha256", "m": old_hash,
        "cites": old_position, "batch": batch_id}
    standing = {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": ADAPTER, "for": STORE, "s": "thing:store-standing",
        "o": "thing:current-promotion", "k": "kind:sha256", "m": new_hash,
        "batch": batch_id}
    assert prior == old_hash, (prior, old_hash)
    return batch(log, [("committed-join-c72", membership),
                       ("withdraw-old-standing-c3", supersede),
                       ("establish-new-standing-c2", standing)])


def check_natures(rows):
    expected = {
        2: {"F": "frame", "S": "sign", "M": "fact", "O": "self", "R": "is", "D": "into"},
        3: {"F": "frame", "S": "sign", "M": "fact", "O": "self", "R": "is", "D": "out of"},
        10: {"F": "frame", "S": "sign", "M": "fact", "O": "other", "R": "is", "D": "into"},
        12: {"F": "frame", "S": "sign", "M": "fact", "O": "other", "R": "may", "D": "into"},
        13: {"F": "frame", "S": "sign", "M": "fact", "O": "other", "R": "may", "D": "out of"},
        72: {"F": "world", "S": "sign", "M": "fact", "O": "other", "R": "in", "D": "into"},
    }
    for row in rows:
        if row.get("accepted") and row.get("c") in expected:
            assert row["nature"] == expected[row["c"]], row
    return {str(c): nature for c, nature in expected.items()}


def c72_for(log, join_id):
    rows = []
    for line in log.lines():
        if line.startswith("STREAM/"):
            continue
        head, body_text = line.split(" ", 1)
        h = header.decode(head)
        body = json.loads(body_text)
        if h.c == 72 and body.get("s") == "join:" + join_id:
            rows.append(body)
    return rows


with tempfile.TemporaryDirectory() as tmp:
    log, seed_rows = seed(Path(tmp) / "integrated.log")
    initial_hash = sha("store-state-0")
    hash_after_a = sha("store-state-1")
    hash_after_b = sha("store-state-2")
    # Seed standing is a Store-authored frame fact, so later c3 withdraws the
    # exact prior assertion and c2 makes the replacement current.
    standing0 = append(log, {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": ADAPTER, "for": STORE, "s": "thing:store-standing",
        "o": "thing:current-promotion", "k": "kind:sha256", "m": initial_hash})
    assert standing0["accepted"], standing0
    plan_hash = sha("ordered plan A then B from state 0")
    plan_id, plan_c2 = plan_record(log, plan_hash, "initial")
    initial_batch_id = "review:" + plan_hash
    initial_review = review(log, plan_hash, plan_id, plan_c2["position"], 2,
                            initial_batch_id)
    assert all(x["accepted"] for x in initial_review), initial_review
    initial_c12 = initial_review[1]["position"]

    # Store commits Join A. A process stop leaves durable Store history but no
    # Stream report; recovery must reconstruct the complete report sequence.
    store_history_a = {"join": "JN-0401", "baseline_hash": initial_hash,
                       "result_hash": hash_after_a, "promotion_id": 401}
    assert c72_for(log, "JN-0401") == []
    a_report = report_join(log, "JN-0401", initial_c12, initial_hash,
                           standing0["position"], hash_after_a)
    assert all(x["accepted"] for x in a_report), a_report
    assert len(c72_for(log, "JN-0401")) == 1
    after_a_register = log.reader()[0].reg["auth"].get(
        ("thing:store-standing", "thing:current-promotion"))
    assert after_a_register == hash_after_a
    remaining = next(g["uses"] for g in log.reader()[0].grants if g["pos"] == initial_c12)
    assert remaining == 1

    # Isolated counterfactual: the generic Reader still accepts Join B under
    # the remaining use of the old full-plan grant. A Pack/service check must
    # enforce exact plan membership; the c12 use count is only a quantity.
    stale_attempt = append(log, {"R": "in", "D": 0, "M": 0, "phase": "instant",
        "rec": ADAPTER, "for": STORE, "s": "join:JN-0402",
        "o": STORE_BOUNDARY, "k": "kind:join", "src": STORE,
        "ev": {"under": [initial_c12]}})
    assert stale_attempt["accepted"], stale_attempt
    # Counterfactual spent the remaining use; recreate the successful path in
    # a clean log to prove the guard's revoke-and-replan recovery sequence.
    log, seed_rows = seed(Path(tmp) / "canonical.log")
    standing0 = append(log, {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": ADAPTER, "for": STORE, "s": "thing:store-standing",
        "o": "thing:current-promotion", "k": "kind:sha256", "m": initial_hash})
    assert standing0["accepted"], standing0
    plan_id, plan_c2 = plan_record(log, plan_hash, "initial")
    initial_review = review(log, plan_hash, plan_id, plan_c2["position"], 2,
                            initial_batch_id)
    initial_c12 = initial_review[1]["position"]
    a_report = report_join(log, "JN-0401", initial_c12, initial_hash,
                           standing0["position"], hash_after_a)
    assert all(x["accepted"] for x in initial_review + a_report)
    store_history_a = {"join": "JN-0401", "baseline_hash": initial_hash,
                       "result_hash": hash_after_a, "promotion_id": 401}

    # Revoke the unspent old-plan use before creating authority for the new
    # post-A remainder plan. Revoke is c13: same GRANT relation, out-of.
    c13 = append(log, {"R": "may", "D": 1, "M": 0, "phase": "instant",
        "rec": ADAPTER, "for": ROOT_ACTOR, "s": STORE, "o": STORE_BOUNDARY,
        "k": [72], "cites": initial_c12})
    assert c13["accepted"] and c13["c"] == 13, c13
    revoked_try = append(log, {"R": "in", "D": 0, "M": 0, "phase": "instant",
        "rec": ADAPTER, "for": STORE, "s": "join:JN-0402",
        "o": STORE_BOUNDARY, "k": "kind:join", "src": STORE,
        "ev": {"under": [initial_c12]}})
    assert not revoked_try["accepted"], revoked_try

    remainder_hash = sha("remainder plan B from state 1")
    assert remainder_hash != plan_hash
    remainder_id, remainder_c2 = plan_record(log, remainder_hash, "remainder")
    remainder_batch_id = "review:" + remainder_hash
    remainder_review = review(log, remainder_hash, remainder_id,
        remainder_c2["position"], 1, remainder_batch_id)
    assert all(x["accepted"] for x in remainder_review), remainder_review
    remainder_c12 = remainder_review[1]["position"]
    b_report = report_join(log, "JN-0402", remainder_c12, hash_after_a,
                           a_report[2]["position"], hash_after_b)
    assert all(x["accepted"] for x in b_report), b_report
    final_register = log.reader()[0].reg["auth"].get(
        ("thing:store-standing", "thing:current-promotion"))
    assert final_register == hash_after_b

    final_reader, _ = log.reader()
    assert final_reader.grants[[g["pos"] for g in final_reader.grants].index(initial_c12)]["live"] is False
    assert final_reader.grants[[g["pos"] for g in final_reader.grants].index(remainder_c12)]["uses"] == 0
    valid_rows = [standing0, plan_c2, remainder_c2] + initial_review + a_report + [
        c13, revoked_try] + remainder_review + b_report
    natures = check_natures(valid_rows)
    trace = log.lines()
    result = {
        "experiment": "plan-bound-promotion-recovery-001",
        "status": "synthetic MAKE sequence; reference Reader executes Stream acceptance and authority",
        "initial_plan_review": initial_review,
        "join_a_effect_report": a_report,
        "reconciled_store_history": store_history_a,
        "remaining_initial_grant_uses_after_a": remaining,
        "reader_accepts_stale_join_b_without_pack_guard": stale_attempt,
        "old_plan_grant_revocation": c13,
        "post_revoke_old_grant_attempt": revoked_try,
        "remainder_plan_review": remainder_review,
        "join_b_effect_report": b_report,
        "final_current_promotion_hash": final_register,
        "checked_natures": natures,
        "findings": [
            "c12 uses=N bounds the number of authorized c72 uses, not their Join identity or order",
            "after partial commit, the original grant remains live with uses remaining unless explicitly revoked",
            "c13 revocation closes the stale plan grant before fresh c2/c10/c12 review of the remainder",
            "each committed Join's state projection requires c72 membership, c3 old-value withdrawal, then c2 replacement assertion",
            "the exact current plan and Store history remain Pack/service checks beyond generic Reader authority",
        ],
        "limitations": ["synthetic plan hashes, Store commits, and MAKE promotion IDs",
                        "no MAKE command, Genero Pack, or live adapter executed",
                        "record-for grants in this harness model the adapter boundary, not a deployed contract"],
        "reader_log": trace,
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(result, indent=2) + "\n")
    (OUT / "records.jsonl").write_text("".join(line + "\n" for line in trace))
    print(json.dumps({"experiment": result["experiment"],
                      "initial_batch_c12_uses": 2,
                      "remainder_batch_c12_uses": 1,
                      "old_plan_grant_revoked": c13["accepted"],
                      "revoked_attempt_refused": not revoked_try["accepted"],
                      "final_hash_matches": final_register == hash_after_b,
                      "positions": [2, 3, 10, 12, 13, 72]}, indent=2))
