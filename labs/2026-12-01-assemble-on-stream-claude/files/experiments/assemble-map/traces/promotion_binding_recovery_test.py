#!/usr/bin/env python3
"""Compare stable Store identity and plan-hash identity through S1 recovery.

The Store transaction/reconciliation model is imported from the lab's
source-grounded multi-Join fixture. Both bindings keep c12/c72/c3 coordinates
fixed; this probe compares only how authority identifies the reviewed plan.
"""
import copy
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
batch = runpy.run_path(str(HERE / "join_promotion_batch_test.py"))
digest = batch["digest"]
plan_hash = batch["plan_hash"]
make_grant = batch["grant"]
new_state = batch["no_effect_state"]
report_rows = batch["report_rows"]
reconcile = batch["reconcile"]
sync_exports = batch["sync_exports"]
nature = batch["nature"]
join_a = copy.deepcopy(batch["join_a"])
join_b = copy.deepcopy(batch["join_b"])
initial_hash = join_a["baseline_hash"]
initial_plan = plan_hash(initial_hash, [join_a, join_b])
remainder_plan = plan_hash(join_a["result_hash"], [join_b])

assert initial_plan != remainder_plan
assert nature(12) == {"F": "frame", "S": "sign", "M": "fact", "O": "other",
                      "R": "may", "D": "into"}
assert nature(72) == {"F": "world", "S": "sign", "M": "fact", "O": "other",
                      "R": "in", "D": "into"}
assert nature(3) == {"F": "frame", "S": "sign", "M": "fact", "O": "self",
                     "R": "is", "D": "out of"}


def plan_actor(hash_value):
    return "service:store-promote-" + hash_value.removeprefix("sha256:")


def issue(binding, joins, start, fingerprint):
    row = make_grant(joins, start, fingerprint)
    if binding == "hash-named actor":
        holder = plan_actor(fingerprint)
        row["subject"] = holder
        row["roles"]["s"] = holder
        row["holder"] = holder
    else:
        row["holder"] = "service:store"
    row["binding"] = binding
    return row


def authorize(binding, authorization, fingerprint, join, state, actor):
    # Both paths enforce the same complete service contract. The difference is
    # whether Stream's grant holder itself changes with the approved plan hash.
    if authorization["c"] != 12 or authorization["roles"]["o"] != "store:production" \
            or 72 not in authorization["roles"]["k"]:
        raise ValueError("c12 does not grant Store membership action over production")
    if actor != authorization["holder"]:
        raise ValueError("705: actor does not hold this c12")
    if authorization["evidence"]["plan_sha256"] != fingerprint:
        raise ValueError("service guard: c12 is bound to another plan")
    if binding == "hash-named actor" and authorization["holder"] != plan_actor(fingerprint):
        raise ValueError("705: hash-named principal differs from the approved plan")
    ordered = authorization["evidence"]["ordered_joins"]
    approved = next((row for row in ordered if row["join"] == join["join"]), None)
    if not approved or approved["proposal_sha256"] != join["proposal_hash"] \
            or approved["base_state"] != join["baseline_hash"]:
        raise ValueError("service guard: Join proposal or baseline is outside the approved plan")
    if state["current_hash"] != join["baseline_hash"]:
        raise ValueError("Store baseline changed; review a fresh plan")


def apply(binding, state, item, authorization, fingerprint, actor):
    authorize(binding, authorization, fingerprint, item, state, actor)
    if item["join"] in state["history"]:
        raise ValueError("already promoted; reconcile, then replan the remainder")
    before = state["current_hash"]
    state["current_hash"] = item["result_hash"]
    state["history"][item["join"]] = {
        "promotion_id": item["promotion_id"], "proposal_hash": item["proposal_hash"],
        "baseline_hash": before, "result_hash": item["result_hash"],
        "status": "applied", "export_state": "pending"}


def exercise(binding):
    auth_initial = issue(binding, [join_a, join_b], initial_hash, initial_plan)
    stable_actor = "service:store"
    first_actor = auth_initial["holder"]
    state = new_state(initial_hash, [copy.deepcopy(auth_initial)])

    # A commits; the process stops before its c72/c3 report. Store history is
    # authoritative, so both bindings must reconstruct the same two rows.
    apply(binding, state, join_a, auth_initial, initial_plan, first_actor)
    recovered = reconcile(state, state["log"], join_a["join"])
    expected_effects = report_rows(join_a["join"], state["history"][join_a["join"]])
    assert recovered == "reconciled"
    assert state["log"][-2:] == expected_effects
    before_sync = copy.deepcopy(state["log"])
    assert sync_exports(state, join_a["join"]) == "synced"
    assert state["log"] == before_sync

    # The old authorization cannot authorize a revised remainder plan. A fresh
    # c12 is required in both cases. Hash identity adds an additional native
    # holder change; the stable identity relies on its explicit plan guard.
    stale_actor = (stable_actor if binding == "stable Store actor"
                   else plan_actor(remainder_plan))
    try:
        apply(binding, state, join_b, auth_initial, remainder_plan, stale_actor)
        old_plan_refusal = "unexpectedly-accepted"
    except ValueError as error:
        old_plan_refusal = str(error)
    assert old_plan_refusal != "unexpectedly-accepted"

    auth_remainder = issue(binding, [join_b], join_a["result_hash"], remainder_plan)
    second_actor = auth_remainder["holder"]
    if binding == "stable Store actor":
        assert first_actor == second_actor == stable_actor
    else:
        assert first_actor == plan_actor(initial_plan)
        assert second_actor == plan_actor(remainder_plan)
        assert first_actor != second_actor
    apply(binding, state, join_b, auth_remainder, remainder_plan, second_actor)
    assert state["current_hash"] == join_b["result_hash"]
    assert state["history"][join_b["join"]]["status"] == "applied"

    # The Store report nature and content remain identical across identity
    # strategies; phase is kept separate from the six-bit coordinate.
    final_reports = report_rows(join_b["join"], state["history"][join_b["join"]])
    assert [row["c"] for row in final_reports] == [72, 3]
    assert all(row["nature"] == nature(row["c"]) for row in final_reports)
    return {"binding": binding, "initial_plan_sha256": initial_plan,
            "remainder_plan_sha256": remainder_plan,
            "initial_actor": first_actor, "remainder_actor": second_actor,
            "stale_authorization_refusal": old_plan_refusal,
            "recovery": recovered, "export_sync_changes_stream_rows": False,
            "final_effect_positions": [72, 3], "final_store_hash": state["current_hash"]}


results = [exercise("stable Store actor"), exercise("hash-named actor")]
assert results[0]["final_store_hash"] == results[1]["final_store_hash"]
assert results[0]["final_effect_positions"] == results[1]["final_effect_positions"]
comparison = {
    "experiment": "promotion-binding-recovery-001",
    "source_basis": "MAKE promotion behavior in the imported join_promotion_batch_test.py; synthetic Store state only",
    "results": results,
    "comparison": {
        "same_s1_effects": True,
        "same_partial_commit_and_reconciliation": True,
        "same_fresh_plan_requirement_after_commit": True,
        "stable_actor_cost": "one stable Store principal; exact plan/proposal/baseline guard is external to native c12",
        "hash_actor_cost": "one principal per reviewed plan plus recorder delegation for each principal; exact Join membership still needs a service guard",
        "likely_advantage": "stable service identity keeps c72 attribution simple and avoids capability-principal churn",
        "remaining_question": "whether the external plan guard is logged as an identity-bearing record or remains a Pack/service contract",
    },
    "six_bit_natures_unchanged": {str(c): nature(c) for c in (12, 72, 3)},
    "limitations": [
        "no MAKE Store, SQLite transaction, Git export, reviewer session, or Stream Reader ran in this model",
        "the plan hash follows the previously documented synthetic dependency shape, not MAKE's exact serialized plan digest",
        "the hash-named principal is a candidate Pack/service identity convention, not a Stream kernel feature",
    ],
}
out = HERE / "promotion-binding-recovery-001"
out.mkdir(parents=True, exist_ok=True)
(out / "results.json").write_text(__import__("json").dumps(comparison, indent=2) + "\n")
print(__import__("json").dumps(comparison, indent=2))
