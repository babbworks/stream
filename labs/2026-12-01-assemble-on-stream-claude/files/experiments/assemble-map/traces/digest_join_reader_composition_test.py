#!/usr/bin/env python3
"""Reference-Reader probe from returned Digest through J1 staging and S1.

MAKE gates are source-grounded but modeled here; Stream acceptance, authority,
continuations, and exact coordinate natures run through the v0.1b Reader.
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

ROOT_ACTOR = "principal:work-system-owner"
WRITER = "service:make-writer"
PLAN_SERVICE = "service:promotion-plan-builder"
JOIN = "service:join"
STORE = "service:store"
REVIEWER = "unix:test-host:4242:reviewer"
WORKER = "agent:researcher"
LOG_ID = "boundary:genero-digest-join"
INTAKE = "boundary:make-intake"
STAGING = "boundary:join-isolated-bay"
PRODUCTION = "boundary:store-production"
OUT = Path(__file__).resolve().parent / "digest-join-reader-001"


def sha(value):
    raw = value if isinstance(value, bytes) else json.dumps(
        value, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def nature(c):
    return {"F": "world" if c & 64 else "frame",
            "S": "substance" if c & 32 else "sign",
            "M": "possible" if c & 16 else "fact",
            "O": "other" if c & 8 else "self",
            "R": ("in", "is", "may", "to")[(c >> 1) & 3],
            "D": "out of" if c & 1 else "into"}


def append(log, label, body):
    result = log.append([body])[-1]
    row = {"label": label, "accepted": result.accepted, "code": result.code,
           "reason": result.reason, "position": result.pos, "c": result.c}
    if result.accepted:
        row["nature"] = nature(result.c)
    return row


def append_batch(log, entries):
    results = log.append([body for _, body in entries])
    lines = log.lines()[-len(results):]
    return [{"label": label, "accepted": result.accepted, "code": result.code,
             "reason": result.reason, "position": result.pos, "c": result.c,
             **({"nature": nature(result.c)} if result.accepted else {})}
            for (label, _), result in zip(entries, results)]


def root_grant(log, holder, over, actions, uses=None, batch_id=None):
    body = {"R": "may", "D": 0, "M": 0, "phase": "instant",
            "rec": ROOT_ACTOR, "for": ROOT_ACTOR, "s": holder,
            "o": over, "k": actions}
    if uses is not None:
        body["uses"] = uses
    if batch_id:
        body["batch"] = batch_id
    return append(log, "root-grants-" + str(actions), body)


def decode_rows(log):
    rows = []
    for line in log.lines():
        if line.startswith("STREAM/"):
            continue
        head, text = line.split(" ", 1)
        h = header.decode(head)
        rows.append((h, json.loads(text)))
    return rows


def plan_identity(log, plan_id, plan_hash):
    return append(log, "store-plan-c2", {"R": "is", "D": 0, "M": 0,
        "phase": "instant", "rec": PLAN_SERVICE, "for": PLAN_SERVICE,
        "s": plan_id, "o": "property:plan-sha256", "k": "kind:sha256",
        "m": plan_hash})


def report_standing(log, c12_pos, join_id, old_hash, old_pos, new_hash):
    batch_id = "s1-effects:" + join_id
    return append_batch(log, [
        ("store-reports-production-membership-c72", {
            "R": "in", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
            "for": STORE, "s": join_id, "o": PRODUCTION, "k": "kind:join",
            "src": STORE, "ev": {"under": [c12_pos]}, "batch": batch_id}),
        ("store-withdraws-old-current-hash-c3", {
            "R": "is", "D": 1, "M": 0, "phase": "instant", "rec": WRITER,
            "for": STORE, "s": "thing:store-standing",
            "o": "property:current-promotion", "k": "kind:sha256",
            "m": old_hash, "cites": old_pos, "batch": batch_id}),
        ("store-asserts-new-current-hash-c2", {
            "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
            "for": STORE, "s": "thing:store-standing",
            "o": "property:current-promotion", "k": "kind:sha256",
            "m": new_hash, "batch": batch_id}),
    ])


with tempfile.TemporaryDirectory() as tmp:
    log = LogFile(Path(tmp) / "digest-join.log")
    log.init(ROOT_ACTOR, log_name=LOG_ID)

    # Establish each actor as a principal by making it the holder (s) of a
    # root grant before it first appears as another party's target.
    setup = [
        root_grant(log, WRITER, LOG_ID, ["record"]),
        root_grant(log, PLAN_SERVICE, LOG_ID, ["record"]),
        root_grant(log, JOIN, LOG_ID, ["record"]),
        root_grant(log, STORE, LOG_ID, ["record"]),
        root_grant(log, REVIEWER, LOG_ID, ["record"]),
        root_grant(log, WRITER, ROOT_ACTOR, ["record"]),
        root_grant(log, WRITER, REVIEWER, ["record"]),
        root_grant(log, WRITER, JOIN, ["record"]),
        root_grant(log, WRITER, STORE, ["record"]),
    ]

    # D1 receipt: c64 captures returned bytes from the Dispatch-selected
    # worker. It records the asserted source; MAKE's receive does not
    # authenticate the worker process itself.
    dispatch_id = "dispatch:attempt-1"
    digest_id = "thing:digest-attempt-1"
    result = {"dispatch": dispatch_id, "status": "complete",
              "files": [{"path": "mapping.csv", "sha256": sha("mapping bytes")}],
              "limitations": ["synthetic returned work"]}
    result_hash = sha(result)
    manifest = {"schema": 1, "dispatch": dispatch_id,
                "dispatch_sha256": sha("frozen dispatch"),
                "result_sha256": result_hash, "status": "complete",
                "files": result["files"], "limitations": result["limitations"]}
    manifest_hash = sha(manifest)
    capture = append(log, "dispatch-return-arrives-c64", {
        "R": "in", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": "thing:arrival-attempt-1", "o": INTAKE,
        "k": "kind:return", "src": WORKER})
    digest_fact = append(log, "digest-manifest-hash-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash})
    c66_records_c64 = append(log, "c66-records-c64-relation-mismatch", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash, "src": WORKER,
        "ev": {"records": [capture["position"]]}})
    assert not c66_records_c64["accepted"] and c66_records_c64["code"] == 610
    digest_journal = append(log, "digest-world-journal-c66", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": WRITER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash, "src": WORKER})
    assert all(x["accepted"] for x in (capture, digest_fact, digest_journal)), (
        capture, digest_fact, digest_journal)

    # A reviewer gets a bounded c10 right over this Digest. The manifest hash
    # claim cites c2: c10 and c2 differ only in O. c66 is retained as a
    # world-side journal observation; the Reader allows no direct c66-to-c64
    # link because the relation bits differ.
    digest_review_auth = root_grant(log, REVIEWER, digest_id, [10], uses=1)
    digest_review_bad = append(log, "c10-cannot-continue-world-c66", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": REVIEWER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash, "cites": digest_journal["position"],
        "ev": {"under": [digest_review_auth["position"]]}})
    assert not digest_review_bad["accepted"] and digest_review_bad["code"] == 601
    digest_review = append(log, "reviewer-attests-digest-hash-c10", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": REVIEWER, "s": digest_id, "o": "property:manifest-sha256",
        "k": "kind:sha256", "m": manifest_hash, "cites": digest_fact["position"],
        "ev": {"under": [digest_review_auth["position"]]}})
    assert digest_review["accepted"], digest_review

    # MAKE's native gate remains an external service condition: verify_digest
    # recomputes receipt bindings; review requires accepted status and a
    # reviewed_sha256 equal to the current immutable digest record hash.
    native_digest = {"status": "accepted", "manifest_sha256": manifest_hash,
                     "review": {"decision": "accept", "reviewer": REVIEWER,
                                "reviewed_sha256": manifest_hash}}
    assert (native_digest["status"] == "accepted" and
            native_digest["review"]["reviewed_sha256"] == manifest_hash)
    request = {"schema": 1, "digest": digest_id, "dispatch": dispatch_id,
               "digest_sha256": manifest_hash, "result_sha256": result_hash,
               "mode": "propose-only",
               "record_approval": "Existing record review decisions remain required."}
    request_hash = sha(request)

    # J1: Join creates a proposal from that request. The two c2 properties
    # keep the exact proposal and Store baseline as facts; c10 reviews each.
    join_id = "thing:join-proposal-1"
    proposal_hash = sha({"request_sha256": request_hash, "writes": ["row-a", "row-b"]})
    baseline_hash = sha("store-seed-v0")
    request_fact = append(log, "join-proposal-binds-propose-only-request-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": JOIN,
        "for": JOIN, "s": join_id, "o": "property:request-sha256",
        "k": "kind:sha256", "m": request_hash})
    proposal_fact = append(log, "join-proposal-hash-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": JOIN,
        "for": JOIN, "s": join_id, "o": "property:proposal-sha256",
        "k": "kind:sha256", "m": proposal_hash})
    baseline_fact = append(log, "join-proposal-baseline-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": JOIN,
        "for": JOIN, "s": join_id, "o": "property:baseline-sha256",
        "k": "kind:sha256", "m": baseline_hash})
    assert all(x["accepted"] for x in (request_fact, proposal_fact, baseline_fact))
    join_review_auth = root_grant(log, REVIEWER, join_id, [10], uses=2)
    j1_batch = "j1-review:" + proposal_hash
    proposal_claim = {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": REVIEWER, "s": join_id,
        "o": "property:proposal-sha256", "k": "kind:sha256", "m": proposal_hash,
        "cites": proposal_fact["position"],
        "ev": {"under": [join_review_auth["position"]]}, "batch": j1_batch}
    baseline_claim = {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": REVIEWER, "s": join_id,
        "o": "property:baseline-sha256", "k": "kind:sha256", "m": baseline_hash,
        "cites": baseline_fact["position"],
        "ev": {"under": [join_review_auth["position"]]}, "batch": j1_batch}
    stage_grant_body = {"R": "may", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": ROOT_ACTOR, "s": JOIN, "o": STAGING,
        "k": [80], "uses": 1, "batch": j1_batch}
    j1_rows = append_batch(log, [("reviewer-attests-proposal-c10", proposal_claim),
                                 ("reviewer-attests-baseline-c10", baseline_claim),
                                 ("root-grants-isolated-stage-c12", stage_grant_body)])
    assert all(x["accepted"] for x in j1_rows), j1_rows
    stage_c12 = j1_rows[2]["position"]
    stage_effect = append(log, "join-service-records-possible-stage-c80", {
        "R": "in", "D": 0, "M": 1, "phase": "instant", "rec": WRITER,
        "for": JOIN, "s": join_id, "o": STAGING, "k": "kind:join",
        "src": JOIN, "ev": {"under": [stage_c12]}})
    assert stage_effect["accepted"], stage_effect
    assert not log.reader()[0].members["auth"].get(join_id, {}).get(STAGING)

    # S1 is independent of the J1 stage receipt. The demo includes J1 staging,
    # then makes a new exact Store plan and obtains a separate c10/c12 review.
    # Keep the immutable proposal identity as the c72 subject: it was born
    # under the Join service and therefore correctly yields O=other for Store.
    store_join_id = join_id
    s1_plan = {"join": store_join_id, "proposal_sha256": proposal_hash,
               "baseline_sha256": baseline_hash, "start_state": baseline_hash}
    s1_plan_hash = sha(s1_plan)
    s1_plan_id = "thing:s1-plan-" + s1_plan_hash.removeprefix("sha256:")
    standing_hash = sha("store-state-current")
    standing0 = append(log, "store-current-standing-c2", {
        "R": "is", "D": 0, "M": 0, "phase": "instant", "rec": WRITER,
        "for": STORE, "s": "thing:store-standing",
        "o": "property:current-promotion", "k": "kind:sha256", "m": standing_hash})
    s1_plan_record = plan_identity(log, s1_plan_id, s1_plan_hash)
    assert standing0["accepted"] and s1_plan_record["accepted"]
    s1_review_auth = root_grant(log, REVIEWER, s1_plan_id, [10], uses=1)
    s1_batch_id = "s1-review:" + s1_plan_hash
    s1_claim = {"R": "is", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": REVIEWER, "s": s1_plan_id,
        "o": "property:plan-sha256", "k": "kind:sha256", "m": s1_plan_hash,
        "cites": s1_plan_record["position"],
        "ev": {"under": [s1_review_auth["position"]]}, "batch": s1_batch_id}
    s1_grant = {"R": "may", "D": 0, "M": 0, "phase": "instant",
        "rec": WRITER, "for": ROOT_ACTOR, "s": STORE, "o": PRODUCTION,
        "k": [72], "uses": 1, "batch": s1_batch_id}
    s1_review_rows = append_batch(log, [("reviewer-attests-s1-plan-c10", s1_claim),
                                        ("root-grants-store-promotion-c12", s1_grant)])
    assert all(x["accepted"] for x in s1_review_rows), s1_review_rows
    s1_c12 = s1_review_rows[1]["position"]
    new_standing = sha("store-state-after-promotion")
    s1_effects = report_standing(log, s1_c12, store_join_id, standing_hash,
                                 standing0["position"], new_standing)
    assert all(x["accepted"] for x in s1_effects), s1_effects
    final_register = log.reader()[0].reg["auth"].get(
        ("thing:store-standing", "property:current-promotion"))
    assert final_register == new_standing

    expected = {
        2: ("frame", "sign", "fact", "self", "is", "into"),
        3: ("frame", "sign", "fact", "self", "is", "out of"),
        10: ("frame", "sign", "fact", "other", "is", "into"),
        12: ("frame", "sign", "fact", "other", "may", "into"),
        13: ("frame", "sign", "fact", "other", "may", "out of"),
        64: ("world", "sign", "fact", "self", "in", "into"),
        66: ("world", "sign", "fact", "self", "is", "into"),
        72: ("world", "sign", "fact", "other", "in", "into"),
        80: ("world", "sign", "possible", "self", "in", "into"),
    }
    checked_rows = [capture, digest_fact, digest_journal, digest_review,
        *[r for r in (request_fact, proposal_fact, baseline_fact) if r["accepted"]],
        *j1_rows, stage_effect, standing0, s1_plan_record, *s1_review_rows, *s1_effects]
    for row in checked_rows:
        if row.get("c") in expected:
            assert tuple(row["nature"][key] for key in ("F", "S", "M", "O", "R", "D")) == expected[row["c"]], row

    result = {
        "experiment": "digest-join-reader-001",
        "status": "synthetic MAKE contracts; reference Reader executes Stream entries",
        "make_source_contracts": {
            "digest_receive": "verify frozen Dispatch/result, write immutable manifest, one arrival per Dispatch attempt",
            "digest_review": "accept/rework/reject is separate; acceptance pins reviewed_sha256 and is immutable",
            "join_request": "accepted Digest permits propose-only request; record-level approval remains required",
            "join_proposal": "proposal must match accepted Digest, request hash, and Dispatch; Join review is separate",
            "j1_release": "requires accepted Digest and exact accepted Join proposal; destination is staged-bay-only",
            "s1": "Store promotion uses its own plan/review/grant; current MAKE path does not require a c80 staging receipt",
        },
        "native_digest": native_digest,
        "request": request,
        "j1": {"proposal_sha256": proposal_hash, "baseline_sha256": baseline_hash,
               "stage_result": "possible c80; no production membership or Store write"},
        "s1": {"plan_sha256": s1_plan_hash, "final_current_promotion_hash": final_register,
              "effects": s1_effects},
        "c10_cannot_cite_c66": digest_review_bad,
        "c66_cannot_records_link_c64": c66_records_c64,
        "c10_cites_c2_manifest_fact": digest_review,
        "checked_natures": {str(c): list(n) for c, n in expected.items()},
        "findings": [
            "c10 review of Digest bytes cites the frame-side c2 manifest fact; c10 cannot continue c66 because c66 changes F, outside v0.1b continuation bits",
            "c66 cannot cite c64 by continuation or ev.records because their relation axes differ; Pack/service must bind the manifest to the c64 arrival using hashes",
            "the c66 source label alone does not authenticate a worker",
            "Digest acceptance is a MAKE service gate and yields only a propose-only request; record decisions and exact J1 proposal review remain separate",
            "J1 c12 permits only c80 isolated staging; its possible c80 does not alter actual production membership",
            "S1 has a distinct exact-plan c2/c10/c12 grant and c72/c3/c2 effect batch; c80 is not a prerequisite in current MAKE",
            "plan equality, accepted-state checks, and bindings among batch labels and hashes remain Pack/service rules, not generic Reader guarantees",
        ],
        "limitations": ["synthetic dispatch, digest and proposal files, hashes, and Store state",
                        "no MAKE command, Join service, Pack, or live adapter executed",
                        "review decision=accept is checked against modeled MAKE state; the c10 native fact carries the reviewed hash"],
        "reader_log": log.lines(),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(result, indent=2) + "\n")
    (OUT / "records.jsonl").write_text("".join(line + "\n" for line in log.lines()))
    print(json.dumps({"experiment": result["experiment"],
                      "reader_positions": [64, 2, 66, 10, 12, 80, 72, 3],
                      "c10_c66_refused": digest_review_bad["code"] == 601,
                      "j1_staging_only": not log.reader()[0].members["auth"].get(join_id, {}).get(STAGING),
                      "s1_final_hash_matches": final_register == new_standing,
                      "exact_natures_checked": len(expected)}, indent=2))
