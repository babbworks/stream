#!/usr/bin/env python3
"""Probe whether MAKE S1 promotion consumes J1's staged-bay receipt.

Source basis: MAKE assembly.promote.build_plan/plan_join/apply_plan and
docs/store.md at the local source snapshot. This is an executable synthetic
model of documented plan inputs, not a call into MAKE or a real Store.
"""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "promotion-stage-independence-001"
OUT.mkdir(exist_ok=True)
POSITIONS = {int(r["coordinate"]): r for r in
             csv.DictReader((ROOT / "positions-128.csv").open(encoding="utf-8"))}


def digest(obj):
    raw = json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()
    return hashlib.sha256(raw).hexdigest()


def nature(c):
    p = POSITIONS[c]
    return tuple(p[k] for k in ("frame_world", "sign_substance", "fact_possible",
                                 "self_other", "relation", "direction"))


def entry(c, actor, subject, target, evidence):
    return {"coordinate": c, "candidate_name": POSITIONS[c]["proposed_name"],
            "nature": nature(c), "phase": "instant", "phase_status": "proposed",
            "actor": actor, "subject": subject, "target": target, "evidence": evidence}


assert len(POSITIONS) == 128
assert nature(12) == ("frame", "sign", "fact", "other", "may", "into")
assert nature(72) == ("world", "sign", "fact", "other", "in", "into")
assert nature(3) == ("frame", "sign", "fact", "self", "is", "out of")

# Faithful subset of promote.build_plan's hashed inputs. `stage_receipt` is
# deliberately absent because the implementation accepts Joins directly.
store_state = {"entities": {"rows": 100, "sha256": "store-A"},
               "entity_events": {"rows": 200, "sha256": "events-A"}}
join = {"id": "JN-EXAMPLE", "proposal_sha256": "proposal-A",
        "base_state": store_state,
        "idmap": [{"draft": "E0001", "id": "E-DP0001-0001"}],
        "entities": [{"draft": "E0001", "decision": "new"}],
        "events": [{"draft": "EVT-1", "decision": "new"}],
        "delta": {"entities": ["delta-entity"], "entity_events": ["delta-event"]}}


def plan_sha(start, joins, resolutions=None, include_unreviewed=False):
    core = [{k: item.get(k) for k in
             ("join", "proposal_sha256", "base_state", "idmap", "entities", "events", "delta")}
            for item in joins]
    return digest({"core": core, "start": start,
                   "resolutions": resolutions or {},
                   "unreviewed": include_unreviewed})


stage_receipt_absent = None
stage_receipt_present = {"authorization_sha256": "auth-A", "output_hashes": {"events.csv": "out-A"}}
unStaged_plan = plan_sha(store_state, [join])
staged_plan = plan_sha(store_state, [join])  # no stage_receipt parameter in source plan
assert stage_receipt_absent is None and stage_receipt_present is not None
assert unStaged_plan == staged_plan

changed_join = {**join, "proposal_sha256": "proposal-B"}
changed_proposal_plan = plan_sha(store_state, [changed_join])
assert changed_proposal_plan != unStaged_plan

changed_store = {"entities": {"rows": 101, "sha256": "store-B"},
                 "entity_events": {"rows": 200, "sha256": "events-A"}}
stale_baseline_plan = plan_sha(changed_store, [join])
assert stale_baseline_plan != unStaged_plan

second_join = {**join, "id": "JN-SECOND", "proposal_sha256": "proposal-2",
               "base_state": {"entities": {"rows": 101, "sha256": "store-after-first"},
                              "entity_events": {"rows": 201, "sha256": "events-after-first"}}}
ordered_batch = plan_sha(store_state, [join, second_join])
reordered_batch = plan_sha(store_state, [second_join, join])
assert ordered_batch != reordered_batch

records = [
    entry(12, "principal:owner", "service:make-promote", "promotion-plan",
          {"plan_sha256": unStaged_plan, "start_state": store_state,
           "ordered_joins": [{"join": join["id"], "proposal_sha256": join["proposal_sha256"]}],
           "scope_basis": "candidate; plan does not consume a stage receipt"}),
    entry(72, "service:make-promote", "join:" + join["id"], "Store",
          {"proposal_sha256": join["proposal_sha256"], "plan_sha256": unStaged_plan,
           "base_state": store_state, "promotion_id": "generated-after-commit"}),
    entry(3, "service:make-promote", "Store-membership-before:" + join["id"],
          "Store-membership-after:" + join["id"],
          {"plan_sha256": unStaged_plan, "promotion_id": "generated-after-commit"}),
]
assert [r["nature"] for r in records] == [nature(12), nature(72), nature(3)]
assert all(r["phase"] == "instant" for r in records)

results = {
    "experiment": "promotion-stage-independence-001",
    "status": "synthetic plan-input boundary probe passed",
    "source_basis": ["MAKE assembly.promote.plan_join", "assembly.promote.build_plan",
                     "assembly.promote.apply_plan", "MAKE docs/store.md"],
    "checks": {
        "stage_receipt_is_not_a_promotion_plan_input": unStaged_plan == staged_plan,
        "promotion_plan_binds_join_proposal_hash": changed_proposal_plan != unStaged_plan,
        "promotion_plan_binds_store_baseline": stale_baseline_plan != unStaged_plan,
        "batch_order_changes_the_plan": ordered_batch != reordered_batch,
        "candidate_c12_scope_is_exact_plan_not_stage_receipt": records[0]["evidence"]["plan_sha256"] == unStaged_plan and stage_receipt_absent is None,
        "c12_c72_c3_full_natures_and_separate_phase": [r["nature"] for r in records] == [nature(12), nature(72), nature(3)] and all(r["phase"] == "instant" for r in records),
    },
    "observed_model": {"unStaged_plan_sha256": unStaged_plan,
                       "with_stage_receipt_plan_sha256": staged_plan,
                       "changed_proposal_plan_sha256": changed_proposal_plan,
                       "changed_store_plan_sha256": stale_baseline_plan,
                       "ordered_batch_plan_sha256": ordered_batch,
                       "reordered_batch_plan_sha256": reordered_batch},
    "interpretation": "MAKE's S1 promotion can plan directly from an accepted Join without consuming c80 bay evidence. Genero should bind the S1 c12 to the exact promotion plan, starting Store state, ordered Join set and proposal hashes; c80 remains a separate staging/review effect unless a future service contract makes it mandatory.",
    "limits": "The harness mirrors a subset of source plan hashing; it does not execute build_plan/apply_plan, check the real Store, or assert that an owner must choose this Genero design.",
}
assert all(results["checks"].values()), results
(OUT / "records.jsonl").write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in records), encoding="utf-8")
(OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, indent=2))
