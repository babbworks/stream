#!/usr/bin/env python3
"""Check evidence grades for a returned artifact without overclaiming execution.

Synthetic contract probe. It does not run MAKE, Mach, Stream, or a provider.
"""
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "traces" / "attribution-grades-001" / "results.json"


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def grade(e):
    """Return the strongest cumulative grade supported by one evidence envelope."""
    if not e.get("artifact_hash_valid"):
        return "G-"
    current = "G0-byte-verified"
    if not (e.get("dispatch_id") and e.get("dispatch_hash_valid")
            and e.get("manifest_bound_to_dispatch")):
        return current
    current = "G1-dispatch-bound"
    if not (e.get("run_id") and e.get("run_matches_dispatch_route")
            and e.get("run_link_persisted_with_return")):
        return current
    current = "G2-run-bound"
    if not (e.get("invocation_id") and e.get("process_start_observed")
            and e.get("terminal_event_observed") and e.get("same_run_invocation")
            and e.get("actual_tool_matches") and e.get("recorder_trusted")
            and e.get("return_manifest_bound_to_invocation")):
        return current
    current = "G3-process-attributed"
    if e.get("provider_request_id") and e.get("provider_response_id"):
        current = "G4-provider-correlated"
    return current


def nature(c):
    return ("world" if c & 64 else "frame",
            "substance" if c & 32 else "sign",
            "possible" if c & 16 else "fact",
            "other" if c & 8 else "self",
            ("in", "is", "may", "to")[(c >> 1) & 3],
            "out of" if c & 1 else "into")


base = {
    "artifact_hash_valid": True,
    "dispatch_id": "DP-0412",
    "dispatch_hash_valid": True,
    "manifest_bound_to_dispatch": True,
    "run_id": "mach-run-0412",
    "run_matches_dispatch_route": True,
    "run_link_persisted_with_return": True,
    "invocation_id": "activity-77",
    "process_start_observed": True,
    "terminal_event_observed": True,
    "same_run_invocation": True,
    "actual_tool_matches": True,
    "recorder_trusted": True,
    "return_manifest_bound_to_invocation": True,
    "provider_request_id": "provider-req-0412",
    "provider_response_id": "provider-resp-0412",
}

cases = [
    ("tampered artifact", {**base, "artifact_hash_valid": False}, "G-"),
    ("current MAKE shape: Dispatch-bound Digest, no persisted Run link", {
        **base, "run_link_persisted_with_return": False}, "G1-dispatch-bound"),
    ("Run-linked return, only pre-Popen timestamp", {
        **base, "process_start_observed": False}, "G2-run-bound"),
    ("Run-linked return, process launch failed", {
        **base, "process_start_observed": False, "terminal_event_observed": False},
        "G2-run-bound"),
    ("process events use different invocation IDs", {
        **base, "same_run_invocation": False}, "G2-run-bound"),
    ("best-effort recorder unavailable", {
        **base, "recorder_trusted": False}, "G2-run-bound"),
    ("process attributed, nonzero exit", {
        **base, "provider_request_id": None, "provider_response_id": None,
        "process_outcome": "failed"}, "G3-process-attributed"),
    ("provider request and response correlated", base, "G4-provider-correlated"),
]

results = []
for name, evidence, expected in cases:
    actual = grade(evidence)
    require(actual == expected, f"{name}: expected {expected}, got {actual}")
    results.append({"case": name, "grade": actual, "expected": expected,
                    "process_outcome": evidence.get("process_outcome")})

# Review and business outcomes are deliberately non-upgrading dimensions.
reviewed = {**base, "provider_request_id": None, "provider_response_id": None,
            "digest_reviewed": True, "business_accepted": True}
require(grade(reviewed) == "G3-process-attributed",
        "Digest review/business acceptance must not upgrade provenance")
require(grade({"artifact_hash_valid": True, "digest_reviewed": True,
               "business_accepted": True}) == "G0-byte-verified",
        "review or business acceptance must not manufacture execution evidence")

# Names never change a position's encoded nature; phase is not part of c.
require(len({nature(c) for c in range(128)}) == 128,
        "the 128 coordinates must retain distinct fixed bit natures")
require(nature(98) == ("world", "substance", "fact", "self", "is", "into"),
        "candidate c98 nature changed")
require(nature(99) == ("world", "substance", "fact", "self", "is", "out of"),
        "candidate c99 nature changed")
require(98 ^ 99 == 1, "candidate START/FINISH must differ only in D")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps({
    "experiment": "attribution-grades-001",
    "status": "synthetic evidence-grade contract probe; not live integration",
    "grades": {
        "G0-byte-verified": "artifact bytes match their declared hash",
        "G1-dispatch-bound": "G0 plus frozen Dispatch identity/hash and return-manifest binding",
        "G2-run-bound": "G1 plus actual native Run identity and persisted exact route correlation",
        "G3-process-attributed": "G2 plus unique observed invocation, start and terminal events, tool, trusted recorder, and manifest-to-invocation link",
        "G4-provider-correlated": "G3 plus provider request and response identifiers",
    },
    "cases": results,
    "coordinate_invariant": {"all_128_unique_natures": True,
                              "c98": list(nature(98)), "c99": list(nature(99)),
                              "c98_xor_c99": 98 ^ 99},
    "independent_dimensions": ["Digest review", "business acceptance", "process outcome"],
    "checks": {"review_does_not_upgrade_grade": True,
               "business_acceptance_does_not_upgrade_grade": True,
               "failed_process_can_be_attributed_without_success": True},
    "limitations": [
        "synthetic fixtures only; no current MAKE Digest reaches G2 through persisted linkage",
        "Mach source at c8f1e90 lacks a durable per-invocation process identity and successful-spawn event",
        "G4 is optional provider-side correlation, not a requirement for G3",
        "grades do not prove content truth, lawful authority, or business success",
    ],
}, indent=2) + "\n", encoding="utf-8")
print(json.dumps({"experiment": "attribution-grades-001", "cases": len(cases),
                  "review_independent": True, "business_outcome_independent": True}))
