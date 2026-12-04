#!/usr/bin/env python3
"""Probe batch-scoped authority and per-Join recovery for Store promotion.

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
    2: {"F": "frame", "S": "sign", "M": "fact", "O": "self", "R": "is", "D": "into"},
    12: {"F": "frame", "S": "sign", "M": "fact", "O": "other", "R": "may", "D": "into"},
    72: {"F": "world", "S": "sign", "M": "fact", "O": "other", "R": "in", "D": "into"},
    3: {"F": "frame", "S": "sign", "M": "fact", "O": "self", "R": "is", "D": "out of"},
}
for coordinate, facets in EXPECTED.items():
    assert nature(coordinate) == facets, "candidate coordinate %d changed its bit nature" % coordinate


def positioned(c, name, subject, subject_owner, actor, roles, evidence,
               source=None, phase="instant"):
    row = {"c": c, "candidate": name, "nature": nature(c), "subject": subject,
           "subject_owner": subject_owner, "subject_class": "record",
           "recorder": "service:genero-stream-adapter",
           "roles": roles, "evidence": evidence, "phase": phase,
           "phase_status": "proposed"}
    if actor != row["recorder"]:
        row["for"] = actor
    if source is not None:
        row["src"] = source
    return row


def actor_of(row):
    return row.get("for", row["recorder"])


def plan_hash(start_state, joins):
    """Hash a synthetic manifest with MAKE's ordered-plan hash dependencies."""
    core = [{"join": item["join"], "proposal_sha256": item["proposal_hash"],
             "base_state": item["baseline_hash"], "idmap": None, "entities": None,
             "events": None, "delta": {}, "skipped": None}
            for item in joins]
    return digest({"core": core, "start": start_state, "resolutions": {},
                   "unreviewed": False})


def grant(joins, start_state, approved_plan_hash):
    ordered = [{"join": item["join"], "proposal_sha256": item["proposal_hash"],
                "base_state": item["baseline_hash"]} for item in joins]
    return positioned(12, "GRANT", "service:store", "service:store",
                      "principal:enrolled-local-reviewer",
                      {"s": "service:store", "o": "store:production",
                       "k": [2, 3, 72]},
                      {"ordered_joins": ordered, "start_state": start_state,
                       "plan_sha256": approved_plan_hash,
                       "action": "promote"})


def apply_one(state, item, approved_plan_hash, grant_row, approved_joins,
              current_plan_hash=None):
    if item["join"] in state["history"]:
        raise ValueError("Join already promoted; replan the uncommitted remainder")
    if current_plan_hash is not None and current_plan_hash != approved_plan_hash:
        raise ValueError("plan changed since verified review; preview and review again")
    grant_evidence = grant_row["evidence"]
    if (grant_row["c"] != 12 or actor_of(grant_row) != "principal:enrolled-local-reviewer"
            or grant_row["subject"] != "service:store"
            or grant_evidence.get("action") != "promote"
            or grant_evidence.get("ordered_joins") != [
                {"join": planned["join"],
                 "proposal_sha256": planned["proposal_hash"],
                 "base_state": planned["baseline_hash"]}
                for planned in approved_joins]
            or plan_hash(grant_evidence.get("start_state"), approved_joins)
                != approved_plan_hash
            or grant_evidence.get("plan_sha256") != approved_plan_hash):
        raise ValueError("c12 grant does not match the exact ordered promotion plan")
    approved_item = next(row for row in grant_evidence["ordered_joins"]
                         if row["join"] == item["join"])
    if (approved_item["proposal_sha256"] != item["proposal_hash"]
            or approved_item["base_state"] != item["baseline_hash"]):
        raise ValueError("c12 grant does not match this Join's proposal and predecessor state")
    if item["authorized_plan_hash"] != approved_plan_hash:
        raise ValueError("plan differs from reviewer-scoped c12")
    if state["authority"] not in ("rehearsal", "live"):
        raise ValueError("Store authority does not permit promotion")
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
        positioned(72, "JOIN", "join:" + join_id, "service:join",
                   "service:store", {"s": "join:" + join_id,
                                     "o": "store:production", "k": "kind:join"},
                   {"join": join_id, "promotion_id": history["promotion_id"],
                    "destination_store": "store:production",
                    "proposal_sha256": history["proposal_hash"],
                    "database_sha256": history["result_hash"]},
                   source="service:store"),
        positioned(3, "SUPERSEDE", "standing:store", "service:store", "service:store",
                   {"s": "standing:store", "o": "property:current-promotion",
                    "k": "kind:sha256", "m": history["baseline_hash"]},
                   {"join": join_id, "promotion_id": history["promotion_id"],
                    "old_standing_sha256": history["baseline_hash"],
                    "new_standing_sha256": history["result_hash"]}),
        positioned(2, "PROMOTION_STANDING", "standing:store", "service:store", "service:store",
                   {"s": "standing:store", "o": "property:current-promotion",
                    "k": "kind:sha256", "m": history["result_hash"]},
                   {"join": join_id, "promotion_id": history["promotion_id"],
                    "new_standing_sha256": history["result_hash"]}),
    ]


def reconcile(state, log, join_id):
    if join_id not in state["history"]:
        return "no-effect"
    expected = report_rows(join_id, state["history"][join_id])
    present = [row for row in log if row["evidence"].get("join") == join_id
               and row["c"] in (72, 3, 2)]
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


def no_effect_state(baseline, initial_records):
    return {"current_hash": baseline, "history": {}, "log": copy.deepcopy(initial_records),
            "authority": "rehearsal"}


join_a = {"join": "JN-0401", "proposal_hash": digest("proposal-A"),
          "baseline_hash": digest("store-v0"), "result_hash": digest("store-v1"),
          "promotion_id": 301}
join_b = {"join": "JN-0402", "proposal_hash": digest("proposal-B"),
          "baseline_hash": join_a["result_hash"], "result_hash": digest("store-v2"),
          "promotion_id": 302}
batch_hash = plan_hash(join_a["baseline_hash"], [join_a, join_b])
join_a["authorized_plan_hash"] = batch_hash
join_b["authorized_plan_hash"] = batch_hash
batch_grant = grant([join_a, join_b], join_a["baseline_hash"], batch_hash)
assert batch_hash != plan_hash(join_a["baseline_hash"], [join_b, join_a])
assert [item["join"] for item in batch_grant["evidence"]["ordered_joins"]] == [
    join_a["join"], join_b["join"]]
trace = [copy.deepcopy(batch_grant)]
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


# If the Store changes before apply recomputes the plan, the hash presented
# for the enrolled reviewer's approval no longer matches.
stale_plan_state = no_effect_state(digest("concurrent-store-v9"), [batch_grant])
case("changed Store produces a different plan hash before apply",
     lambda: apply_one(stale_plan_state, join_a, batch_hash, batch_grant,
                       [join_a, join_b],
                       current_plan_hash=digest("plan-on-concurrent-store-v9")), "refused")
assert stale_plan_state["current_hash"] == digest("concurrent-store-v9") and not stale_plan_state["history"]

# The Store can also drift after the plan hash was recomputed but before the
# Join's BEGIN IMMEDIATE state check.
stale = no_effect_state(digest("concurrent-store-v9"), [batch_grant])
case("Store drifts after plan rebuild before transaction",
     lambda: apply_one(stale, join_a, batch_hash, batch_grant, [join_a, join_b]), "refused")
assert stale["current_hash"] == digest("concurrent-store-v9") and not stale["history"]
assert [row["c"] for row in stale["log"]] == [12]

# MAKE accepts the enrolled OS account as verified; a different typed label is
# recorded as unverified and cannot pass the promotion gate.
typed_name_grant = copy.deepcopy(batch_grant)
typed_name_grant["for"] = "typed-name:someone-else"
unverified = no_effect_state(join_a["baseline_hash"], [typed_name_grant])
case("typed reviewer name without enrolled identity cannot authorize promotion",
     lambda: apply_one(unverified, join_a, batch_hash, typed_name_grant,
                       [join_a, join_b]), "refused")
assert unverified["current_hash"] == join_a["baseline_hash"] and not unverified["history"]

# A valid verified review cannot override a Store whose recorded authority is
# still seeded-copy; this guard is a separate service condition, not c12 scope.
seeded_copy = no_effect_state(join_a["baseline_hash"], [batch_grant])
seeded_copy["authority"] = "seeded-copy"
case("verified c12 cannot override seeded-copy Store authority",
     lambda: apply_one(seeded_copy, join_a, batch_hash, batch_grant,
                       [join_a, join_b]), "refused")
assert seeded_copy["current_hash"] == join_a["baseline_hash"] and not seeded_copy["history"]

# A two-Join approved sequence commits one transaction at a time. Stop after A
# commits but before any Stream report; Store history is the recovery authority.
store = no_effect_state(join_a["baseline_hash"], [batch_grant])
applied_a = apply_one(store, join_a, batch_hash, batch_grant, [join_a, join_b])
assert store["current_hash"] == join_a["result_hash"]
assert store["history"][join_a["join"]]["status"] == "applied"
assert [row["c"] for row in store["log"]] == [12]
case("reconcile committed A after lost Stream report",
     lambda: reconcile(store, store["log"], join_a["join"]), "reconciled")
trace.extend(row for row in store["log"] if row not in trace)
assert store["history"][join_a["join"]]["export_state"] == "pending"
rows_after_report = copy.deepcopy(store["log"])
case("complete CSV/Git export without changing promotion records",
     lambda: sync_exports(store, join_a["join"]), "synced")
assert store["log"] == rows_after_report
case("reconcile A again without duplicate c72/c3/c2",
     lambda: reconcile(store, store["log"], join_a["join"]), "replayed")
assert store["history"][join_a["join"]]["export_state"] == "done"
assert len([row for row in store["log"] if row["evidence"].get("join") == join_a["join"]
            and row["c"] in (72, 3, 2)]) == 3

# If the external export completed before Stream reconciliation, the same
# immutable c72/c3/c2 identities are produced; export state is not part of c72.
already_synced = no_effect_state(join_a["result_hash"], [batch_grant])
already_synced["history"][join_a["join"]] = copy.deepcopy(applied_a)
already_synced["history"][join_a["join"]]["export_state"] = "done"
late_log = [copy.deepcopy(batch_grant)]
case("reconcile after external export has already completed",
     lambda: reconcile(already_synced, late_log, join_a["join"]), "reconciled")
late_pair = [row for row in late_log if row["evidence"].get("join") == join_a["join"]]
assert late_pair == [row for row in store["log"] if row["evidence"].get("join") == join_a["join"]]

# Current Store code rejects replay of a batch containing an already-applied
# Join. Its remaining-work plan is a new plan over the post-A baseline.
case("replay full batch containing applied A",
     lambda: apply_one(store, join_a, batch_hash, batch_grant, [join_a, join_b]), "refused")
remainder_hash = plan_hash(join_b["baseline_hash"], [join_b])
case("reuse original full-batch grant for the changed remainder plan",
     lambda: apply_one(store, {**join_b, "authorized_plan_hash": remainder_hash},
                       remainder_hash, batch_grant, [join_b]),
     "refused")

# The remainder needs a fresh plan and fresh c12. It is narrow because the new
# plan binds the post-A Store state and only the ordered uncommitted Join B.
remainder_grant = grant([join_b], join_b["baseline_hash"], remainder_hash)
remainder = {**join_b, "authorized_plan_hash": remainder_hash}
case("resume B with a new exact remainder plan and c12",
     lambda: apply_one(store, remainder, remainder_hash, remainder_grant,
                       [join_b])["status"], "applied")
trace.append(remainder_grant)
rows_b = report_rows(join_b["join"], store["history"][join_b["join"]])
trace.extend(rows_b)
assert [row["c"] for row in rows_b] == [72, 3, 2]

# A prefix with only c72 must be compared to Store history and repaired with
# c3 and the new c2 standing, not interpreted as a complete transition.
prefix_log = [copy.deepcopy(batch_grant)] + report_rows(join_a["join"], applied_a)[:1]
prefix_store = no_effect_state(join_a["result_hash"], [batch_grant])
prefix_store["history"][join_a["join"]] = copy.deepcopy(applied_a)
prefix_store["history"][join_a["join"]]["export_state"] = "pending"
case("repair existing c72 prefix with missing c3 and new c2",
     lambda: reconcile(prefix_store, prefix_log, join_a["join"]), "repaired-prefix")
assert [row["c"] for row in prefix_log if row["evidence"].get("join") == join_a["join"]
        and row["c"] in (72, 3, 2)] == [72, 3, 2]

all_rows = [row for row in trace if row["c"] in EXPECTED]
assert all(row["nature"] == EXPECTED[row["c"]] for row in all_rows)
assert all(set(row["roles"]) == ({"s", "o", "k", "m"} if row["nature"]["R"] == "is"
                                  else {"s", "o", "k"})
           for row in all_rows)
assert all(row["roles"]["s"] == row["subject"] for row in all_rows)
assert all(row["roles"]["k"] == [2, 3, 72] and row["roles"]["o"] == "store:production"
           for row in all_rows if row["c"] == 12)
assert all(row["roles"]["o"] == "store:production" and row["src"] == "service:store"
           for row in all_rows if row["c"] == 72)
assert all(row["roles"]["m"] == row["evidence"]["old_standing_sha256"]
           for row in all_rows if row["c"] == 3)
assert all(row["roles"]["m"] == row["evidence"]["new_standing_sha256"]
           for row in all_rows if row["c"] == 2)
assert all(("src" in row) == (row["nature"]["F"] == "world") for row in all_rows)
assert all((row["nature"]["S"] == "sign") for row in all_rows)
assert all(row["subject_class"] == "record" for row in all_rows)
assert all((row["nature"]["O"] == "other") ==
           (row["subject_owner"] != actor_of(row)) for row in all_rows)
assert all(row["recorder"] == "service:genero-stream-adapter" and
           row.get("for") == actor_of(row) and row["recorder"] != actor_of(row)
           for row in all_rows)
assert all(row["phase"] == "instant" and row["phase_status"] == "proposed" for row in all_rows)
assert ("c72 must precede c3 per committed Join" not in [case["case"] for case in cases])
for join_id in (join_a["join"], join_b["join"]):
    pair = [row["c"] for row in trace if row["evidence"].get("join") == join_id and row["c"] in (72, 3, 2)]
    assert pair == [72, 3, 2], "each committed Join reports membership, withdrawal, and new standing"

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "records.jsonl").write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in trace),
                                  encoding="utf-8")
report = {
    "experiment": "join-promotion-batch-001",
    "status": "synthetic source-grounded transaction and record-composition probe",
    "source_revision": "MAKE f670eb4",
    "checks": cases,
"c12_grants": 2,
    "applied_joins": [join_a["join"], join_b["join"]],
    "recovery": "Store history repairs per-Join c72/c3/c2 reports; a c72-only prefix is completed with c3 withdrawal then c2 standing",
    "export_sync": "CSV/Git convergence is a separate idempotent service status; it does not mutate or duplicate c72/c3/c2",
    "remainder_authority": "one c12 binds the approved ordered full batch; after A commits, the changed B-only remainder plan rejects that grant and requires a fresh c12 bound to the post-A Store state",
    "positions": {str(c): {"candidate": n, "nature": nature(c)} for c, n in
                  [(12, "GRANT"), (72, "JOIN"), (3, "SUPERSEDE"), (2, "PROMOTION_STANDING")]},
    "full_bit_nature_preserved": all(row["nature"] == EXPECTED[row["c"]] for row in all_rows),
    "owner_actor_nature_valid": all((row["nature"]["O"] == "other") ==
                                     (row["subject_owner"] != actor_of(row))
                                     for row in all_rows),
    "role_presence_matches_relation": all(set(row["roles"]) ==
        ({"s", "o", "k", "m"} if row["nature"]["R"] == "is"
         else {"s", "o", "k"})
        for row in all_rows),
    "native_role_slots_match_candidate_contract": all(row["roles"]["s"] == row["subject"]
        for row in all_rows),
    "world_requires_src_and_frame_omits_it": all(("src" in row) ==
        (row["nature"]["F"] == "world") for row in all_rows),
    "recorder_separate_from_actor": all(row["recorder"] != actor_of(row) and
                                         row.get("for") == actor_of(row)
                                         for row in all_rows),
    "recorder_model": "service:genero-stream-adapter records for each explicit actor; delegation grant and rec authentication are not modelled",
    "phase": "instant, proposed separately from the six coordinate bits",
    "limitations": [
        "no MAKE Store, Stream, Pack, or Join service executed",
        "c12 as the Stream permission for MAKE's verified plan review is a Genero candidate, not existing MAKE behavior or an owner decision",
        "the fixture checks the seeded-copy authority refusal without executing MAKE's account enrollment or Store authority migration",
        "synthetic state hashes and auto-assigned promotion IDs",
        "c72 reports committed Join membership; c3 withdraws the old current-promotion value and c2 establishes the new one; none performs the Store transition",
        "recorder identity and authority to record for reviewer/Store actors need a separate Stream grant contract",
        "the exact Stream position for the later export-sync status remains open",
    ],
}
(OUT / "results.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": report["experiment"], "cases": len(cases),
                  "positions": "12, 72, 3, 2", "full_bit_nature_preserved": report["full_bit_nature_preserved"]},
                 indent=2))
