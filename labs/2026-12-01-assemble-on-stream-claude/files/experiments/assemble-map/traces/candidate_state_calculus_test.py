#!/usr/bin/env python3
"""Exercise candidate CREATE/SUPERSEDE compositions as a pure domain fold.

The c3 split and one-value-per-property rule are proposals being exercised,
not adopted Stream kernel rules. This harness does not call the Stream Reader.
"""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "candidate-state-ops-001"
OUT.mkdir(exist_ok=True)


def digest(value):
    raw = (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def fresh_state():
    old = {"id": "claim:question:q1:v1", "subject": "question:q1",
           "property": "body", "value": "Draft A"}
    old["hash"] = digest(old)
    return {"claims": {old["id"]: old},
            "standing": {("question:q1", "body"): old["id"]},
            "entries": [], "receipts": {}}


def event(position, operation, subject, target, payload, batch_id, phase=None):
    return {"coordinate": position, "operation": operation, "subject": subject,
            "target": target, "payload": payload, "batch_id": batch_id,
            "phase": phase}


def amend(state, old_id, replacement, batch_id, *, fail_after_create=False):
    """Candidate AMEND = c2 new identity + c3 supersede, accepted as one group."""
    key = (replacement["subject"], replacement["property"])
    old = state["claims"].get(old_id)
    if old is None:
        return state, [], "refuse:missing-target"
    if old["subject"] != replacement["subject"] or old["property"] != replacement["property"]:
        return state, [], "refuse:target-signature-mismatch"
    if state["standing"].get(key) != old_id:
        return state, [], "refuse:stale-or-noncurrent-target"
    if old["value"] == replacement["value"]:
        return state, [], "refuse:no-substantive-change"
    if replacement["id"] in state["claims"]:
        return state, [], "refuse:replacement-identity-exists"

    new_claim = dict(replacement)
    new_claim["hash"] = digest(new_claim)
    records = [
        event(2, "CREATE", new_claim["id"], key,
              {"claim": new_claim, "basis": old["hash"]}, batch_id),
        event(3, "SUPERSEDE", old_id, key,
              {"old_hash": old["hash"], "new_id": new_claim["id"],
               "new_hash": new_claim["hash"]}, batch_id),
    ]
    if fail_after_create:
        # Candidate service/Pack group guard: no intermediate standing escapes.
        return state, [], "refuse:injected-intermediate-failure"

    next_state = copy.deepcopy(state)
    next_state["claims"][new_claim["id"]] = new_claim
    next_state["claims"][old_id]["superseded_by"] = new_claim["id"]
    next_state["standing"][key] = new_claim["id"]
    next_state["entries"].extend(records)
    return next_state, records, "accept"


def create_new_property(state, claim, batch_id):
    key = (claim["subject"], claim["property"])
    if claim["id"] in state["claims"]:
        return state, [], "refuse:identity-exists"
    if key in state["standing"]:
        return state, [], "refuse:property-already-has-standing"
    new_claim = dict(claim)
    new_claim["hash"] = digest(new_claim)
    record = event(2, "CREATE", new_claim["id"], key,
                   {"claim": new_claim}, batch_id)
    next_state = copy.deepcopy(state)
    next_state["claims"][new_claim["id"]] = new_claim
    next_state["standing"][key] = new_claim["id"]
    next_state["entries"].append(record)
    return next_state, [record], "accept"


def withdraw(state, old_id, batch_id):
    """Exercise WITHDRAW as a distinct, still-open reading of c3."""
    old = state["claims"].get(old_id)
    if old is None:
        return state, [], "refuse:missing-target"
    key = (old["subject"], old["property"])
    if state["standing"].get(key) != old_id:
        return state, [], "refuse:stale-or-noncurrent-target"
    record = event(3, "WITHDRAW", old_id, key,
                   {"old_hash": old["hash"], "successor": None}, batch_id)
    next_state = copy.deepcopy(state)
    del next_state["standing"][key]
    next_state["claims"][old_id]["withdrawn"] = True
    next_state["entries"].append(record)
    return next_state, [record], "candidate-accept"


def replay(initial, records):
    """Rebuild the active projection by folding the accepted candidate trace."""
    state = copy.deepcopy(initial)
    groups = {}
    for record in records:
        groups.setdefault(record["batch_id"], []).append(record)
    for batch in groups.values():
        creates = [r for r in batch if r["operation"] == "CREATE"]
        supersedes = [r for r in batch if r["operation"] == "SUPERSEDE"]
        withdrawals = [r for r in batch if r["operation"] == "WITHDRAW"]
        if len(creates) == 1 and len(supersedes) == 1 and not withdrawals:
            create_record, supersede_record = creates[0], supersedes[0]
            claim = create_record["payload"]["claim"]
            old_id = supersede_record["subject"]
            key = tuple(supersede_record["target"])
            if claim["id"] in state["claims"] or state["standing"].get(key) != old_id:
                raise ValueError("invalid replayed amendment batch")
            state["claims"][claim["id"]] = claim
            state["claims"][old_id]["superseded_by"] = claim["id"]
            state["standing"][key] = claim["id"]
        elif len(creates) == 1 and not supersedes and not withdrawals:
            record = creates[0]
            claim = record["payload"]["claim"]
            key = tuple(record["target"])
            if claim["id"] in state["claims"] or key in state["standing"]:
                raise ValueError("invalid replayed creation batch")
            state["claims"][claim["id"]] = claim
            state["standing"][key] = claim["id"]
        elif len(withdrawals) == 1 and not creates and not supersedes:
            record = withdrawals[0]
            old_id = record["subject"]
            key = tuple(record["target"])
            if state["standing"].get(key) != old_id:
                raise ValueError("invalid replayed withdrawal")
            del state["standing"][key]
            state["claims"][old_id]["withdrawn"] = True
        else:
            raise ValueError("unsupported or incomplete candidate batch")
        state["entries"].extend(batch)
    return state


initial = fresh_state()
old_id = "claim:question:q1:v1"
replacement = {"id": "claim:question:q1:v2", "subject": "question:q1",
               "property": "body", "value": "Draft B"}
amended, amendment_records, amendment_status = amend(
    initial, old_id, replacement, "amend:q1:v1-v2")
key = ("question:q1", "body")
assert amendment_status == "accept"
assert [r["coordinate"] for r in amendment_records] == [2, 3]
assert amendment_records[0]["phase"] is None and amendment_records[1]["phase"] is None
assert amended["standing"][key] == replacement["id"]
assert amended["claims"][old_id]["superseded_by"] == replacement["id"]
assert old_id in amended["claims"] and replacement["id"] in amended["claims"]
assert replay(initial, amendment_records) == amended

# c2 creates a new property identity but cannot independently replace a current
# value: that would leave two current claims. The accepted c2+c3 group resolves
# both records in one service contract.
new_property_state, create_records, create_status = create_new_property(
    initial, {"id": "claim:question:q1:owner", "subject": "question:q1",
              "property": "owner", "value": "actor:writer"}, "create:owner")
assert create_status == "accept" and create_records[0]["coordinate"] == 2
duplicate_standing_state, _, duplicate_standing_status = create_new_property(
    initial, replacement, "create:competing-body")
assert duplicate_standing_status == "refuse:property-already-has-standing"
assert duplicate_standing_state == initial

# Failure after preparing CREATE but before SUPERSEDE must append neither record
# under the proposed atomic composition contract.
failed_state, failed_records, failed_status = amend(
    initial, old_id, replacement, "amend:failed", fail_after_create=True)
assert failed_status == "refuse:injected-intermediate-failure"
assert failed_state == initial and failed_records == []

# Exact target and typed property guards.
stale_state, stale_records, stale_status = amend(
    initial, "claim:question:q1:missing", replacement, "amend:missing")
wrong_property_state, wrong_property_records, wrong_property_status = amend(
    initial, old_id, {"id": "claim:question:q2:v1", "subject": "question:q2",
                      "property": "body", "value": "Other"}, "amend:wrong-subject")
duplicate_identity_state, duplicate_identity_records, duplicate_identity_status = amend(
    initial, old_id, dict(initial["claims"][old_id], value="Draft B"), "amend:duplicate")
assert stale_status == "refuse:missing-target" and stale_state == initial and not stale_records
assert wrong_property_status == "refuse:target-signature-mismatch"
assert wrong_property_state == initial and not wrong_property_records
assert duplicate_identity_status == "refuse:replacement-identity-exists"
assert duplicate_identity_state == initial and not duplicate_identity_records

# No-successor is a separate, unresolved WITHDRAW candidate at c3. It retains
# the old claim in history while removing its current-standing pointer.
withdrawn, withdrawal_records, withdrawal_status = withdraw(
    initial, old_id, "withdraw:q1:v1")
assert withdrawal_status == "candidate-accept"
assert withdrawal_records[0]["coordinate"] == 3
assert old_id in withdrawn["claims"] and key not in withdrawn["standing"]
assert replay(initial, withdrawal_records) == withdrawn

results = {
    "experiment": "candidate-state-ops-001",
    "status": "candidate domain contract; no current Stream or Assemble service executed",
    "position_pair": {"CREATE": 2, "SUPERSEDE": 3,
                       "single_changed_coordinate": "D: into → out of"},
    "checks": {
        "amend_is_c2_create_plus_c3_supersede": amendment_status == "accept",
        "old_record_retained_and_successor_current": True,
        "one_property_standing_after_amend": amended["standing"][key] == replacement["id"],
        "create_for_a_new_property_succeeds": create_status == "accept",
        "create_competing_current_property_refused": duplicate_standing_status.startswith("refuse"),
        "injected_between_operations_leaves_no_partial_group": failed_state == initial and not failed_records,
        "missing_old_claim_refused": stale_status.startswith("refuse"),
        "subject_property_mismatch_refused": wrong_property_status.startswith("refuse"),
        "duplicate_replacement_identity_refused": duplicate_identity_status.startswith("refuse"),
        "withdraw_without_successor_retains_history": old_id in withdrawn["claims"] and key not in withdrawn["standing"],
        "amend_projection_replays_identically": replay(initial, amendment_records) == amended,
        "withdrawal_projection_replays_identically": replay(initial, withdrawal_records) == withdrawn,
    },
    "open_contracts": [
        "c3 SUPERSEDE versus WITHDRAW naming for no-successor case",
        "atomicity boundary for c2+c3 batch; harness does not prove kernel storage atomicity",
        "phase assignment remains separate and unspecified",
        "idempotent retry and changed-payload conflict remain separate X1 contract work",
    ],
}
records = amendment_records + create_records + withdrawal_records
(OUT / "records.jsonl").write_text(
    "".join(json.dumps(row, sort_keys=True) + "\n" for row in records), encoding="utf-8")
(OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, indent=2))
