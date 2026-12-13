"""Item 1: classify the 52 vectors (and the other kernel vector files), the phase-pairing probes and the probe corpora
under each F rule.

Standard library only. Run: python3 -I experiments/fbit-variants/fbit_classify.py [--json]

a = F stored and checked (v0.1c: the bit is stored and compared with the derivation, 500, d-051)
b = F derived from the stratum, the stored bit ignored (accepted whatever it says)
c = F dropped: there is no bit; the stratum (src presence, or the board's stratum) is all there is
Legal() is the only thing that varies; the kernel under test is unchanged v0.1c, so every bucket is "this variant
versus v0.1c". Variant a must reproduce the earlier lab's counts exactly. Open entries are divergences whose deciding
rule is the undecided F disposition (KEX-Q005); they are never counted as declared or as agreement.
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

VARIANTS = ("a", "b", "c")
ORDER = ["same", "same verdict, other clause", "declared break", "declared relaxation",
         "open (decision pending)", "undeclared divergence", "not modelled"]
OPEN_BUCKETS = ("open (decision pending)", "undeclared divergence")


def measure():
    out, detail, checks = {}, {}, {}
    for var in VARIANTS:
        lc.F_VARIANT = var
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
        detail[var] = {"vectors": [r for r in vec if r["bucket"] in OPEN_BUCKETS],
                       "probes": [r for r in probes if r["bucket"] in OPEN_BUCKETS],
                       "corpora": [r for r in rows if r["bucket"] in OPEN_BUCKETS]}
    lc.F_VARIANT = "a"
    out["f_checks"] = checks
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
        print("\nF checks reached:")
        for set_ in ("vectors", "phase probes", "corpora"):
            print(f"  {set_:13}", {v: out["f_checks"][v][set_] for v in VARIANTS})
        for v in VARIANTS:
            for set_ in ("vectors", "probes", "corpora"):
                for r in detail[v][set_]:
                    print(f"  [{v}/{set_}] {r['bucket']}: pos {r.get('pos')} {r.get('vector') or r.get('label') or ''} {r['why']}")
