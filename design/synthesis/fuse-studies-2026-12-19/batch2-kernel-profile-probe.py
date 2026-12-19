#!/usr/bin/env python3
"""Batch 2 fuse study probe (lab model, not kernel, not spec).

C010 parallel causes, C014 authored rewiring, C044 authored thresholds,
C037 standing stages. Each model encodes only what gen-spec-2 already
states (sections cited); where the spec is silent the probe records a GAP
instead of inventing law. C006 census is paper work in the report.
"""
import json

# ---------- C010: three histories legality must distinguish (card 13, §7.2)
def joint_effect(cited, required):
    return "accept once" if set(required) <= set(cited) else "refuse: co-cause set incomplete"

def retry(flagged, identical=True):
    if identical and flagged: return "accepted no-op: records nothing, no grant use, no double-produce (§7.2)"
    if identical: return "refuse 611 (§7.2)"
    return "distinct act: judged on its own merits; identical content repeat needs distinguishing field"

def rivals(claims):
    return {"recorded": claims, "winner": None,
            "effect_posted": False,
            "reader": "shows rivalry, no-supremum (§7.2)"}

c010 = {
    "joint_co_cause_both_cited": joint_effect(["A", "B"], ["A", "B"]),
    "joint_co_cause_one_missing": joint_effect(["A"], ["A", "B"]),
    "identical_retry_flagged": retry(True),
    "identical_retry_unflagged": retry(False),
    "rival_acts": rivals(["X claims effect E", "Y claims effect E"]),
    # STMT-220 parked: either cause suffices (benign race). Spec §7.2 has
    # co-cause set (all required) and rivals (neither wins) but no form for
    # "any one suffices, second arrival is benign". Forcing it into either
    # existing class misdescribes it:
    "benign_race_either_suffices": {
        "as_co_cause_set": "wrong: would refuse until both arrive, but either alone should produce",
        "as_rivals": "wrong: would block both, but neither is illegitimate",
        "as_retry": "wrong: causes are distinct acts, not identical content",
        "verdict": "GAP: no spec form; STMT-220 correctly parked; owner framing owed",
    },
}

# ---------- C014: graph changes only by authored, guard-checked acts
MOVES = {  # shape -> (guard, spec anchor); no invented kernel verbs
    "grant":  ("covering grant + scope", "§5 grant law"),
    "revoke": ("granter or root standing", "§5.2 / 702"),
    "amend":  ("never widens", "§15 amend-never-widens; centre vocab unchangeable by amend"),
    "defer":  ("NO direct act shape found", "horizon/pace are annotation §3.2; profile may promote §11.6"),
    "reach":  ("contact homomorphism-or-refuse + receiver admission", "§11.7 / 708"),
}
def rewire(move, guard_ok, via_act=True):
    if not via_act: return "refuse: off-log graph change has no act shape; fold would not reproduce it"
    if move == "continuous_weight_flow": return "refuse: no act shape; rejected in fuse dialogue"
    if MOVES[move][0].startswith("NO direct"): return f"GAP: {move} maps to annotation/promotion, not a rewiring act"
    return "accept" if guard_ok else f"refuse: guard failed ({MOVES[move][0]})"

c014 = {m: {"guard": g, "anchor": a, "guarded": rewire(m, True), "unguarded": rewire(m, False)}
        for m, (g, a) in MOVES.items()}
c014["continuous_weight_flow"] = rewire("continuous_weight_flow", True)
c014["off_log_change"] = rewire("grant", True, via_act=False)

# ---------- C044: authored threshold, declaration vs promotion (§11.5/11.6)
PILOT_PROFILE = {  # staged pilot declaration form, not a real sector profile
    "profile": "fuse-batch2-threshold-pilot", "version": 1,
    "parameters": [{"name": "max_posting_kg", "type": "quantity", "unit": "kg",
                    "range": [0, 100], "default": None}],  # no legality defaults §11.5
    "promotion": {"field": "max_posting_kg", "bridge": "posting quantity compared to declared bound at profile legality",
                  "declared_loss": "quantities above bound inexpressible in this profile; base kernel unaffected",
                  "cost": "1 local comparison per posting in profile; 0 bytes ordinary acts; declaration bytes once"},
}
def posting(kg, declared_bound, promoted):
    if declared_bound is None: return "refuse: parameter omission, no default enters legality (§11.5)"
    if promoted and kg > declared_bound: return "refuse 707 clause 12: profile parameter bound (§11.6 discriminating vector)"
    if kg > declared_bound: return "accept at base: declaration alone promotes nothing (§11.6); bound is annotation"
    return "accept"

c044 = {
    "pilot_declaration": PILOT_PROFILE,
    "at_bound_promoted_100kg": posting(100, 100, True),
    "over_bound_promoted_101kg": posting(101, 100, True),
    "over_bound_unpromoted_101kg": posting(101, 100, False),
    "bound_omitted": posting(10, None, True),
    "discriminating_pair": "101kg legal without promotion, refused 707/12 with it: §11.6 vector form satisfied in model",
}

# ---------- C037: standing stages, admissibility owner-set not inferred
STAGES = ["recognition", "realisation", "verification"]
def transition(item, to_stage, owner_tap, score):
    if STAGES.index(to_stage) != STAGES.index(item["stage"]) + 1:
        return "refuse: stages are sequential, no skipping"
    if not owner_tap:
        return f"refuse: admissibility is owner-set; score {score} does not admit"
    return f"accept: {item['stage']} -> {to_stage} on owner tap, recorded"

c037 = {
    "high_score_no_tap": transition({"stage": "recognition"}, "realisation", False, 0.99),
    "owner_tap": transition({"stage": "recognition"}, "realisation", True, 0.10),
    "skip_stage": transition({"stage": "recognition"}, "verification", True, 0.99),
    "stage_assignment_14": {
        "recognition": ["C017 usefulness unproven", "C029 global question unnamed", "C030 naming-only evidence", "C040 parked (below recognition, verbal)"],
        "realisation": ["C007", "C011", "C012", "C014", "C016", "C024", "C037", "C044", "C006 candidate census"],
        "verification": ["C010 partly: duplicate classes in conformance; co-cause/benign-race not yet"],
    },
}

result = {"C010_parallel_causes": c010, "C014_authored_rewiring": c014,
          "C044_authored_thresholds": c044, "C037_standing_stages": c037}
print(json.dumps(result, indent=2))
assert "GAP" in c010["benign_race_either_suffices"]["verdict"]
assert c014["defer"]["guarded"].startswith("GAP")
assert "707" in c044["over_bound_promoted_101kg"]
assert "accept at base" in c044["over_bound_unpromoted_101kg"]
assert c037["high_score_no_tap"].startswith("refuse")
print("ALL BATCH2 PROBE ASSERTIONS PASS")
