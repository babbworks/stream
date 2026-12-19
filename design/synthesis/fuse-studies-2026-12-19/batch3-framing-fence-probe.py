#!/usr/bin/env python3
"""Batch 3 fuse probe (lab model, not kernel/spec): C016 genesis wording
audit (text checks over the spec copy), C024 estimate fence leak paths,
C029 global-question pricing in miniature."""
import json, pathlib, re, time

import sys
_cands=[pathlib.Path(__file__).with_name("gen-spec-2-main.md"), pathlib.Path(__file__).resolve().parents[3]/"spec/versions/gen-spec-2.md"]
spec = next(c for c in _cands if c.exists()).read_text()

# ---- C016: wording audit. Honest markers must be present; spontaneity
# language must be absent or explicitly negated.
honest = {
    "stipulations_named": "Five minimized stipulations" in spec,
    "nothing_presented_as_derived_where_stipulated": "Nothing here is presented as derived where it is stipulated" in spec,
    "root_trust_taken_as_given": "taken as given, authenticated" in spec,
    "kernel_derives_nothing_before_genesis": "nothing before it; a second GENESIS refuses" in spec,
    "kind_trees_authored_not_derived": "Kind trees are authored vocabulary" in spec and "they are not derived" in spec,
    "purpose_not_in_the_mark": "Purpose is not in the mark" in " ".join(spec.split()),
    "genesis_no_default_fields": "No field on this list is\nsupplied by default" in spec or "supplied by default; omission refuses" in spec.replace("\n", " "),
    "axis_minimality_unproved_stated": "axis minimality is unproved" in spec,
}
risky_terms = ["spontaneous", "emerges", "emergent", "self-organis", "self-organiz", "for free"]
risky_hits = {t: [m.start() for m in re.finditer(t, spec, re.I)] for t in risky_terms}
risky_hits = {t: len(v) for t, v in risky_hits.items() if v}
# 'bottom' must belong to permission order (grant uses=0), never to GENESIS
bottom_lines = [l.strip()[:120] for l in spec.splitlines() if "bottom" in l.lower()]
genesis_bottom = [l for l in bottom_lines if "genesis" in l.lower() and "grant" not in l.lower()]
c016 = {"honest_markers": honest, "all_honest_markers_present": all(honest.values()),
        "spontaneity_language_hits": risky_hits,
        "bottom_lines_total": len(bottom_lines),
        "bottom_attached_to_genesis_without_grant": genesis_bottom,
        "residual_risks": [
            "'self-authorising' GENESIS (§0.1) could be misread as spontaneous authority; text immediately bounds it: taken as given, authenticated outside kernel",
            "'generative unfolding' / 'draw a distinction' name no drawer; §0.2 grades mark STIPULATED, which is the honest answer",
            "'born-empty bottom' is permission-order language (§5.2); audit confirms bottom never attaches to GENESIS itself",
        ]}

# ---- C024: estimate fence. Strata + sample purity are law (§6); estimate
# labelling (source/method/horizon) is not in spec text.
def cross(material, via):
    if material == "projected" and via == "promote":
        return "refuse: projected never promotes/crosses (§6.2)"
    if material == "projected" and via == "fresh_enacted_act":
        return "accept path: fresh act checked in full, citation is provenance not authority (§6.2)"
    if material == "reported" and via == "promote":
        return "accept path only: enacted act, authority, same relation/class, adjust+reason, once (§6.2)"
    if material == "estimate" and via == "enacted_measure":
        return "GAP: estimate entered as measure m is indistinguishable from measured value; no source/method/horizon label required by spec"
    if material == "estimate" and via == "reader_sum_with_enacted":
        return "GAP at view layer: §12 requires stratum/approximant labelling, but no rule forbids summing estimate into enacted total if labelled"
    if material == "sample" and via == "effect":
        return "refuse: sample posts/settles nothing, consumes no grant use (§2.2/§6.3)"
    return "unmodelled"

c024 = {
    "estimate_word_in_spec": len(re.findall(r"\bestimate\b", spec, re.I)),
    "probability_word_in_spec": len(re.findall(r"\bprobability\b", spec, re.I)),
    "approximants_labelled": "Approximants are labelled" in spec,
    "reader_labelling_required": "Required labelling: stratum, approximant" in spec,
    "leak_paths": {f"{m}->{v}": cross(m, v) for m, v in [
        ("projected", "promote"), ("projected", "fresh_enacted_act"),
        ("reported", "promote"), ("estimate", "enacted_measure"),
        ("estimate", "reader_sum_with_enacted"), ("sample", "effect")]},
    "cadence_time_test_STMT092": "estimate/sample cadence must never move authority clock (§9 anchors only); no vector yet",
}

# ---- C029: name global questions precisely; price two in miniature.
# GQ-A candidate-set size for signifier addressing (§13.1 missing input):
# local act is O(1) to judge; resolving a 2-byte signifier costs scanning
# the candidate set, whose size is a whole-board property.
def candidate_scan(n_candidates):
    t0 = time.perf_counter(); s = sum(range(n_candidates)); return (time.perf_counter() - t0) * 1e6, s
scan = {n: round(candidate_scan(n)[0], 1) for n in (10, 100, 1000, 10000)}
# GQ-B canonical reorder (§10.1a): appending is no longer O(1); history
# digest is over canonical order of independent acts -> global sort.
# GQ-C closure disposition completeness (§4.4): omitting a zero-balance
# book refuses; completeness is a whole-board property, invisible locally.
c029 = {
    "named_global_questions": {
        "GQ-A_candidate_set": "How large is the signifier candidate set, per board/family/depth/kind, in a stated corpus? (§13.1: missing input to any two-byte claim)",
        "GQ-B_canonical_reorder_cost": "What does canonical ordering of independent acts cost as log length grows, given appending is no longer O(1) (§10.1a)?",
        "GQ-C_closure_completeness": "Enumerating every (boundary,kind) book at closure (§4.4): completeness check is whole-board, priced at closure not per act",
    },
    "candidate_scan_microseconds_toy": scan,
    "hardness_claim": "No easy-to-state, hard-to-decide, locally-invisible question exhibited; STMT-390 stands. Park hardness remainder, keep priced-global-costs discipline (§13/§13.1 already law).",
    "state_explosion_STMT219": "exhaustive exploration only for small fixed kernel, not log state; permanent, priced by bounds",
}

result = {"C016_genesis_honesty": c016, "C024_estimate_fence": c024, "C029_global_questions": c029}
print(json.dumps(result, indent=2))
assert c016["all_honest_markers_present"] and not c016["spontaneity_language_hits"]
assert c024["estimate_word_in_spec"] == 2  # §14 fuse list + ESTIMATE verb c82 only; no estimate discipline clause
assert any("GAP" in v for v in c024["leak_paths"].values())
print("ALL BATCH3 PROBE ASSERTIONS PASS")
