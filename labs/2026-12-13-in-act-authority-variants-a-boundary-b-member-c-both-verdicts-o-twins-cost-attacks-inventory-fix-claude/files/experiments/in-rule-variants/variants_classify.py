"""Item 1: classify the 52 vectors, the phase-pairing probes and the 8 probe corpora under each in-act rule.

Standard library only. Run: python3 -I experiments/in-rule-variants/variants_classify.py [--json]

A = authority over the boundary only (what v0.1c does), B = over the member only, C = over both
(the owner's tentative lean, OPEN). Legal() is the only thing that varies; the kernel under test is
unchanged v0.1c, so every bucket is "this variant versus v0.1c". Variant A must reproduce v0.1c on
every in act: any divergence for A is a bug in Legal(), not a finding. Open entries are divergences
whose deciding rule is the undecided in-act rule; they are never counted as declared or as agreement.
"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402
import classify_corpora as cc  # noqa: E402

VARIANTS = ("A", "B", "C")
ORDER = ["same", "same verdict, other clause", "declared break", "declared relaxation",
         "open (decision pending)", "undeclared divergence", "not modelled"]


def measure():
    out = {}
    detail = {}
    checks = {}
    for var in VARIANTS:
        lc.IN_VARIANT = var
        lc.CHECKS.clear()
        _, vec = lc.run()
        c_vec = dict(lc.CHECKS)
        lc.CHECKS.clear()
        probes = cp.run()
        c_probe = dict(lc.CHECKS)
        lc.CHECKS.clear()
        rows, errors = cc.run()
        c_corp = dict(lc.CHECKS)
        checks[var] = {"vectors": c_vec, "phase probes": c_probe, "corpora": c_corp}
        out[var] = {
            "vectors": collections.Counter(r["bucket"] for r in vec),
            "phase probes": collections.Counter(r["bucket"] for r in probes),
            "corpora": collections.Counter(r["bucket"] for r in rows),
            "observer_errors": len(errors),
        }
        detail[var] = {"vectors": [r for r in vec if r["bucket"] == "open (decision pending)" or r["bucket"] == "undeclared divergence"],
                       "probes": [r for r in probes if r["bucket"] in ("open (decision pending)", "undeclared divergence")],
                       "corpora": [r for r in rows if r["bucket"] in ("open (decision pending)", "undeclared divergence")]}
    lc.IN_VARIANT = "C"
    out["in_act_checks"] = checks
    return out, detail


if __name__ == "__main__":
    out, detail = measure()
    if "--json" in sys.argv:
        print(json.dumps({"counts": out, "detail": detail}, indent=1, sort_keys=True, default=str))
    else:
        for set_ in ("vectors", "phase probes", "corpora"):
            print(f"\n{set_}")
            print(f"  {'bucket':32}" + "".join(f"{v:>8}" for v in VARIANTS))
            for b in ORDER:
                print(f"  {b:32}" + "".join(f"{out[v][set_].get(b, 0):>8}" for v in VARIANTS))
            print(f"  {'total':32}" + "".join(f"{sum(out[v][set_].values()):>8}" for v in VARIANTS))
        print("\nobserver errors:", {v: out[v]["observer_errors"] for v in VARIANTS})
        print("\nin-act authority evaluations reached (every submitted entry that is a committed in act with s and o):")
        for set_ in ("vectors", "phase probes", "corpora"):
            print(f"  {set_:13}", {v: out["in_act_checks"][v][set_] for v in VARIANTS})
