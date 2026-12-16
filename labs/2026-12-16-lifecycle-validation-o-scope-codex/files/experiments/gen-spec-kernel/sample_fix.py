"""Item 1: Legal() corrected for a sample reading of a terminal item (alpha 8.3 rule 5), and the effect-level sample audit.

Standard library only. Run from the repo root: python3 -I experiments/legal-sample-axes/sample_fix.py [--json]

(a) Bucket counts over the 52 vectors, the 3,192 phase-pairing probes and the probe corpora with the fix OFF (the earlier labs), ON with the
    declared-breaks register as it is, and ON with the PROPOSED register row 8.3-r5b (never adopted: a proposal for the owner).
(b) The 32 candidates the fix turns into undeclared divergences: what they are.
(c) Effect-level audit: for every accepted sample entry, did the EFFECT section of the candidate end state (end_state_v2) change? A sample
    reading changes nothing (alpha 8.3 rules 3 to 5); the log's own record of the reading is history, not effect. Each change is classed:
      declared      Legal() refuses the entry by a declared rule (alpha 8.3 r3, r6): v0.1c accepts what alpha refuses
      not modelled  Legal() has no judgement (move records in the sample phase)
      v0.1c bug candidate  Legal() allows the reading, v0.1c accepts it and changes state: v0.1c contradicts alpha 8.3 r4 ("a sample citation
                    of a begin or pending item is a reading and changes nothing"); the register has no row for it; FND-092 and FND-024
                    are the same shapes seen from the verdict side. The owner decides whether it is declared, fixed or kept.
"""
import collections
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import classify_probes as cp  # noqa: E402
import classify_corpora as cc  # noqa: E402
import end_state_v2 as e2  # noqa: E402

k01c = lc.k01c
SETS = ("vectors", "phase probes", "corpora")


def buckets(fix, propose, strict=False):
    lc.SAMPLE_ON_TERMINAL, lc.PROPOSE_R5B, lc.STRICT_COORDINATES = fix, propose, strict
    try:
        _, vec = lc.run()
        probes = cp.run()
        rows, _ = cc.run()
    finally:
        lc.SAMPLE_ON_TERMINAL, lc.PROPOSE_R5B, lc.STRICT_COORDINATES = True, False, False
    out = {"vectors": collections.Counter(r["bucket"] for r in vec), "phase probes": collections.Counter(r["bucket"] for r in probes),
           "corpora": collections.Counter(r["bucket"] for r in rows)}
    return {k: dict(v) for k, v in out.items()}, probes


def the_32(probes_fix_on):
    rows = [r for r in probes_fix_on if r["bucket"] == "undeclared divergence"]
    return {"count": len(rows),
            "by family, candidate phase, v0.1c": {" | ".join(map(str, k)): n for k, n in collections.Counter((r["family"], r["candidate_phase"], r["v0.1c"]) for r in rows).items()},
            "legal verdict and clause": {" | ".join(map(str, k)): n for k, n in collections.Counter((r["legal"], r["clause"]) for r in rows).items()},
            "traces": dict(collections.Counter(str(r["trace"]) for r in rows))}


def effect_changes(before, after):
    """Keys of the effect section that changed (end_state_v2 lists only non-live items, so a new live reading is no change)."""
    return sorted(key for key in after if after[key] != before[key])


def effect_audit():
    audit = []
    seen = set()
    last = {}
    cur = {"set": None}
    orig_legal, orig_submit = lc.legal, k01c.Kernel.submit

    def spy_legal(k, pos, entry):
        r = orig_legal(k, pos, entry)
        last["t"] = (lc.PHASE_TRACE["last"], r)
        return r

    def inner(k, entry):
        facts = entry.get("facts", [])
        phase = facts[0]["phase"] if len(facts) == 1 else None
        before = e2.split(k)[2] if phase == "sample" else None
        v = orig_submit(k, entry)
        h = hashlib.sha256((getattr(k, "_ahash", "") + repr(entry)).encode()).hexdigest()
        k._ahash = h
        t = last.pop("t", None)
        if h in seen or not v.accepted or phase != "sample":
            return v
        seen.add(h)
        after = e2.split(k)[2]
        changed = effect_changes(before, after)
        f = facts[0]
        legal_ = t[1] if t else None
        audit.append({"set": cur["set"], "changed": changed, "legal": legal_[0] if legal_ else None, "rule": legal_[3] if legal_ else None,
                      "trace": t[0] if t else None, "move": "move" in f, "retire": any(l["kind"] == "retire" for l in f.get("links", [])),
                      "d1": bool(f["c"] & 1), "m": f["c"] >> 4 & 1})
        return v

    lc.legal, k01c.Kernel.submit = spy_legal, inner
    try:
        for name, fn in (("vectors", lc.run), ("phase probes", cp.run), ("corpora", cc.run)):
            cur["set"] = name
            fn()
    finally:
        lc.legal, k01c.Kernel.submit = orig_legal, orig_submit
    return audit


def classify_audit(audit):
    out = collections.Counter()
    detail = collections.Counter()
    for a in audit:
        if not a["changed"]:
            out["effect unchanged"] += 1
        elif a["legal"] == "illegal":
            out["changed; declared (Legal() refuses by alpha 8.3 " + str(a["rule"]) + ")"] += 1
        elif a["legal"] is None or a["legal"] == "unmodelled":
            out["changed; not modelled (move record or shape outside the clauses)"] += 1
        elif a["m"] == 1:
            out["changed; Legal() gap: a pending sample (M=1), which the phase laws refuse (a sample takes no reserve)"] += 1
            detail[("M=1 " + str(a["trace"]), tuple(a["changed"]))] += 1
        else:
            out["changed; v0.1c bug candidate (Legal() allows the reading, v0.1c changes state)"] += 1
            detail[("M=0 " + str(a["trace"]), tuple(a["changed"]))] += 1
    return dict(out), {f"{k[0]} changed {list(k[1])}": n for k, n in detail.items()}


def run():
    off, _ = buckets(False, False)
    on, probes_on = buckets(True, False)
    proposed, _ = buckets(True, True)
    strict, _ = buckets(True, False, True)
    audit = effect_audit()
    cls, detail = classify_audit(audit)
    return {
        "buckets, fix off (earlier labs)": off, "buckets, fix on, register as it is": on,
        "buckets, fix on, with proposed row 8.3-r5b": proposed,
        "buckets, fix on, strict coordinates (the laws as a Legal() check)": strict,
        "the divergences the fix exposes": the_32(probes_on),
        "samples accepted by v0.1c": len(audit),
        "effect-level audit": cls, "v0.1c bug candidates by chain state and what changed": detail,
    }


if __name__ == "__main__":
    out = run()
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1, default=str, sort_keys=True))
    else:
        for k, v in out.items():
            print(f"\n{k}:")
            print(json.dumps(v, indent=1, default=str, sort_keys=True) if not isinstance(v, int) else v)
