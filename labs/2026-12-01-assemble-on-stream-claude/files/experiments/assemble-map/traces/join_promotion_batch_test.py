#!/usr/bin/env python3
"""Probe stale baselines and per-Join recovery for an approved promotion batch.

Source-grounded to MAKE's per-Join transaction loop and base-state rechecks;
all stores, IDs, approvals, and failures here are synthetic.
"""
import copy
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "traces" / "join-promotion-batch-001"
REL = {"in": 0, "is": 1, "may": 2, "to": 3}


def digest(value):
    raw = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def nature(c):
    return {"F": "world" if c & 64 else "frame",
            "S": "substance" if c & 32 else "sign",
            "M": "possible" if c & 16 else "fact",
            "O": "other" if c & 8 else "self",
            "R": next(k for k, v in REL.items() if ((c >> 1) & 3) == v),
            "D": "out of" if c & 1 else "into"}


EXPECTED = {
    12: {"F": "frame", "S": "sign", "M": "fact", "O": "other", "R": "may", "D": "into"},
    72: {"F": "world", "S": "sign", "M": "fact", "O": "other", "R": "in", "D": "into"},
    3: {"F": "frame", "S": "sign", "M": "fact", "O": "self", "R": "is", "D": "out of"},
}
for coordinate, facets in EXPECTED.items():
    assert nature(coordinate) == facets, "candidate coordinate %d changed its bit nature" % coordinate


def positioned(c, name, subject, owner, actor, evidence, phase="instant"):
    return {"c": c, "candidate": name, "nature": nature(c), "subject": subject,
            "subject_owner": owner, "actor": actor, "evidence": evidence,
            "phase": phase, "phase_status": "proposed"}


def grant(join_id, proposal_hash, baseline_hash, plan_hash=None):
    return positioned(12, "GRANT", "service:store-promoter", "service:store-promoter",
                      "principal:store-owner",
                      {"join": join_id, "proposal_sha256": proposal_hash,
                       "baseline_sha256": baseline_hash, "plan_sha256": plan_hash,
                       "action": "promote"})


def apply_one(state, item, approved_plan_hash, grant_row, current_plan_hash=None):
    if item["join"] in state["history"]:
        raise ValueError("Join already promoted; replan the uncommitted remainder")
    if current_plan_hash is not None and current_plan_hash != approved_plan_hash:
        raise ValueError("plan changed since owner approval; preview and authorize again")
    grant_evidence = grant_row["evidence"]
    if (grant_row["c"] != 12 or grant_row["actor"] != "principal:store-owner"
            or grant_row["subject"] != "service:store-promoter"
            or grant_evidence.get("action") != "promote"
            or grant_evidence.get("join") != item["join"]
            or grant_evidence.get("proposal_sha256") != item["proposal_hash"]
            or grant_evidence.get("baseline_sha256") != item["baseline_hash"]
            or grant_evidence.get("plan_sha256") != approved_plan_hash):
        raise ValueError("c12 grant does not match exact Join, proposal, baseline and plan")
    if item["authorized_plan_hash"] != approved_plan_hash:
        raise ValueError("plan differs from owner-approved c12 scope")
    if state["current_hash"] != item["baseline_hash"]:
        raise ValueError("Store changed since approved baseline; re-preview and re-authorize")
    before = state["current_hash"]
    state["current_hash"] = item["result_hash"]
    state["history"][item["join"]] = {
        "promotion_id": item["promotion_id"], "proposal_hash": item["proposal_hash"],
        "baseline_hash": before, "result_hash": item["result_hash"],
        "status": "applied", "export_state": "pending"}
    return state["history"][item["join"]]


def report_rows(join_id, history):
    return [
        positioned(72, "JOIN", "membership:" + history["result_hash"], "service:join",
                   "service:store", {"join": join_id, "promotion_id": history["promotion_id"],
                    "proposal_sha256": history["proposal_hash"],
                    "database_sha256": history["result_hash"]}),
        positioned(3, "SUPERSEDE", "standing:store", "service:store", "service:store",
                   {"join": join_id, "promotion_id": history["promotion_id"],
                    "old_standing_sha256": history["baseline_hash"],
                    "new_standing_sha256": history["result_hash"]}),
    ]


def reconcile(state, log, join_id):
    if join_id not in state["history"]:
        return "no-effect"
    expected = report_rows(join_id, state["history"][join_id])
    present = [row for row in log if row["evidence"].get("join") == join_id
               and row["c"] in (72, 3)]
    for current in present:
        if current not in expected:
            return "conflict"
    missing = [row for row in expected if row not in present]
    log.extend(missing)
    return "repaired-prefix" if present and missing else ("reconciled" if missing else "replayed")


def sync_exports(state, join_id):
    history = state["history"].get(join_id)
    if not history:
        return "no-effect"
    if history["export_state"] == "pending":
        history["export_state"] = "done"
        return "synced"
    return "already-synced"


def no_effect_state(baseline, initial_grants):
    return {"current_hash": baseline, "history": {}, "log": copy.deepcopy(initial_grants)}


owner = "principal:store-owner"
promoter = "service:store-promoter"
join_a = {"join": "JN-0401", "proposal_hash": digest("proposal-A"),
          "baseline_hash": digest("store-v0"), "result_hash": digest("store-v1"),
          "promotion_id": 301}
join_b = {"join": "JN-0402", "proposal_hash": digest("proposal-B"),
          "baseline_hash": join_a["result_hash"], "result_hash": digest("store-v2"),
          "promotion_id": 302}
batch_hash = digest({"baseline": join_a["baseline_hash"], "joins": [join_a, join_b]})
join_a["authorized_plan_hash"] = batch_hash
join_b["authorized_plan_hash"] = batch_hash
grants = [grant(join_a["join"], join_a["proposal_hash"], join_a["baseline_hash"], batch_hash),
          grant(join_b["join"], join_b["proposal_hash"], join_b["baseline_hash"], batch_hash)]
trace = copy.deepcopy(grants)
cases = []


def case(name, call, expected):
    try:
        actual = call()
        ok = actual == expected
        detail = str(actual)
    except ValueError as error:
        ok = expected == "refused"
        detail = str(error)
    assert ok, "%s: expected %r, got %s" % (name, expected, detail)
    cases.append({"case": name, "expected": expected, "actual": detail})


# If the Store has changed before apply recomputes the plan, the hash presented
# for the owner's approval no longer matches.
stale_plan_state = no_effect_state(digest("concurrent-store-v9"), grants)
case("changed Store produces a different plan hash before apply",
     lambda: apply_one(stale_plan_state, join_a, batch_hash, grants[0],
                       current_plan_hash=digest("plan-on-concurrent-store-v9")), "refused")
assert stale_plan_state["current_hash"] == digest("concurrent-store-v9") and not stale_plan_state["history"]

# The Store can also drift after the plan hash was recomputed but before the
# Join's BEGIN IMMEDIATE state check.
stale = no_effect_state(digest("concurrent-store-v9"), grants)
case("Store drifts after plan rebuild before transaction",
     lambda: apply_one(stale, join_a, batch_hash, grants[0]), "refused")
assert stale["current_hash"] == digest("concurrent-store-v9") and not stale["history"]
assert [row["c"] for row in stale["log"]] == [12, 12]

# A two-Join approved sequence commits one transaction at a time. Stop after A
# commits but before any Stream report; Store history is the recovery authority.
store = no_effect_state(join_a["baseline_hash"], grants)
applied_a = apply_one(store, join_a, batch_hash, grants[0])
assert store["current_hash"] == join_a["result_hash"]
assert store["history"][join_a["join"]]["status"] == "applied"
assert [row["c"] for row in store["log"]] == [12, 12]
case("reconcile committed A after lost Stream report",
     lambda: reconcile(store, store["log"], join_a["join"]), "reconciled")
trace.extend(row for row in store["log"] if row not in trace)
assert store["history"][join_a["join"]]["export_state"] == "pending"
rows_after_report = copy.deepcopy(store["log"])
case("complete CSV/Git export without changing JOIN/SUPERSEDE records",
     lambda: sync_exports(store, join_a["join"]), "synced")
assert store["log"] == rows_after_report
case("reconcile A again without duplicate c72/c3",
     lambda: reconcile(store, store["log"], join_a["join"]), "replayed")
assert store["history"][join_a["join"]]["export_state"] == "done"
assert len([row for row in store["log"] if row["evidence"].get("join") == join_a["join"]
            and row["c"] in (72, 3)]) == 2

# If the external export completed before Stream reconciliation, the same
# immutable c72/c3 identities are produced; export state is not part of c72.
already_synced = no_effect_state(join_a["result_hash"], grants)
already_synced["history"][join_a["join"]] = copy.deepcopy(applied_a)
already_synced["history"][join_a["join"]]["export_state"] = "done"
late_log = copy.deepcopy(grants)
case("reconcile after external export has already completed",
     lambda: reconcile(already_synced, late_log, join_a["join"]), "reconciled")
late_pair = [row for row in late_log if row["evidence"].get("join") == join_a["join"]]
assert late_pair == [row for row in store["log"] if row["evidence"].get("join") == join_a["join"]]

# Current Store code rejects replay of a batch containing an already-applied
# Join. Its remaining-work plan is a new plan over the post-A baseline.
case("replay full batch containing applied A",
     lambda: apply_one(store, join_a, batch_hash, grants[0]), "refused")
remainder_hash = digest({"baseline": join_b["baseline_hash"], "joins": [join_b]})
case("reuse the old batch-scoped grant for a changed remainder plan",
     lambda: apply_one(store, {**join_b, "authorized_plan_hash": remainder_hash},
                       remainder_hash, grants[1]),
     "refused")

# A per-Join c12 already scoped to JN-0402 and the expected post-A baseline can
# permit the remainder without broadening the old batch permission.
remainder_grant = grant(join_b["join"], join_b["proposal_hash"],
                        join_b["baseline_hash"], remainder_hash)
remainder = {**join_b, "authorized_plan_hash": remainder_hash}
case("resume B with a new exact remainder plan and per-Join c12",
     lambda: apply_one(store, remainder, remainder_hash, remainder_grant)["status"], "applied")
trace.append(remainder_grant)
rows_b = report_rows(join_b["join"], store["history"][join_b["join"]])
trace.extend(rows_b)
assert [row["c"] for row in rows_b] == [72, 3]

# A prefix with only c72 must be compared to Store history and repaired with
# c3, not interpreted as a complete promoted standing.
prefix_log = copy.deepcopy(grants) + report_rows(join_a["join"], applied_a)[:1]
prefix_store = no_effect_state(join_a["result_hash"], grants)
prefix_store["history"][join_a["join"]] = copy.deepcopy(applied_a)
prefix_store["history"][join_a["join"]]["export_state"] = "pending"
case("repair existing c72 prefix with only the missing c3",
     lambda: reconcile(prefix_store, prefix_log, join_a["join"]), "repaired-prefix")
assert [row["c"] for row in prefix_log if row["evidence"].get("join") == join_a["join"]
        and row["c"] in (72, 3)] == [72, 3]

all_rows = [row for row in trace if row["c"] in EXPECTED]
assert all(row["nature"] == EXPECTED[row["c"]] for row in all_rows)
assert all(row["phase"] == "instant" and row["phase_status"] == "proposed" for row in all_rows)
assert ("c72 must precede c3 per committed Join" not in [case["case"] for case in cases])
for join_id in (join_a["join"], join_b["join"]):
    pair = [row["c"] for row in trace if row["evidence"].get("join") == join_id and row["c"] in (72, 3)]
    assert pair == [72, 3], "each committed Join must report JOIN then SUPERSEDE"

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "records.jsonl").write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in trace),
                                  encoding="utf-8")
report = {
    "experiment": "join-promotion-batch-001",
    "status": "synthetic source-grounded transaction and record-composition probe",
    "source_revision": "MAKE f670eb4",
    "checks": cases,
    "c12_grants": 3,
    "applied_joins": [join_a["join"], join_b["join"]],
    "recovery": "Store history repairs per-Join c72/c3 reports; a c72-only prefix is completed with c3",
    "export_sync": "CSV/Git convergence is a separate idempotent service status; it does not mutate or duplicate c72/c3",
    "remainder_authority": "old batch hash is refused for the changed B-only plan; B's separately scoped c12 can authorize the exact proposal and predicted post-A baseline",
    "positions": {str(c): {"candidate": n, "nature": nature(c)} for c, n in
                  [(12, "GRANT"), (72, "JOIN"), (3, "SUPERSEDE")]},
    "full_bit_nature_preserved": all(row["nature"] == EXPECTED[row["c"]] for row in all_rows),
    "phase": "instant, proposed separately from the six coordinate bits",
    "limitations": [
        "no MAKE Store, Stream, Pack, or Join service executed",
        "the new c12 per-Join permission shape is a design option, not existing MAKE behavior or an owner decision",
        "synthetic state hashes and auto-assigned promotion IDs",
        "c72/c3 reports describe a committed Store transition; they do not perform it",
        "the exact Stream position for the later export-sync status remains open",
    ],
}
(OUT / "results.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": report["experiment"], "cases": len(cases),
                  "positions": "12, 72, 3", "full_bit_nature_preserved": report["full_bit_nature_preserved"]},
                 indent=2))
