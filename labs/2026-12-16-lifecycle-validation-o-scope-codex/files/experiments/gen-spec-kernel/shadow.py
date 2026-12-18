"""The shadow harness: the gen-spec prototype runs beside v0.1c over the SAME decoded entries and keeps its OWN state.

Standard library only (plus the lab's harness modules). This is the only place the prototype and v0.1c meet. v0.1c is evidence: it is never asked to decide
the prototype's verdicts, and the prototype never reads v0.1c's state. For every entry both are run; the prototype's verdict is returned to the existing
classifier (legal_core.bucket_for) as a Legal()-style tuple, so buckets are comparable with the earlier labs, but now computed on the prototype's own
pre-state (so a divergence can carry forward: it is marked DOWNSTREAM once an earlier entry of the same log disagreed).
"""
import collections
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402     (the harness classifier and the v0.1c entry source)
import gen_kernel as gk  # noqa: E402
import gen_digest as gd  # noqa: E402

k01c = lc.k01c


REL_NAMES = ["in", "is", "may", "to"]


class Shadow:
    def __init__(self):
        self.by_kernel = {}            # id(v0.1c kernel) -> record
        self.log = []                  # one row per distinct (log prefix, entry)
        self.seen = set()

    def _record(self, k, entry):
        if id(k) in self.by_kernel:
            return self.by_kernel[id(k)]
        if entry["pos"] == 1 and "genesis" in entry["facts"][0].get("extras", {}):
            r = {"k": k, "gen": gk.GenKernel(), "cache": {}, "diverged_at": None, "cause": None, "hash": ""}
            self.by_kernel[id(k)] = r
            return r
        return None                    # a deep copy made for a compound or batch entry: not tracked

    def gen_verdict(self, k, entry):
        r = self._record(k, entry)
        if r is None:
            return None
        pos = entry["pos"]
        if pos not in r["cache"]:
            r["cache"][pos] = r["gen"].submit(entry)
        return r["cache"][pos]


SH = Shadow()


STATE_KEYS = {"item_state", "books", "reserved", "members", "registry", "clock"}      # effects later checks read; a uses-only difference is not one


def as_legal_tuple(v, downstream_of=None):
    if downstream_of is not None:
        return lc.res("unmodelled", None, f"DOWNSTREAM of a divergence at position {downstream_of[0]}: {downstream_of[1]}")
    if v is None:
        return lc.res("unmodelled", None, "not tracked (a copy made for a compound or batch entry)")
    if not v.modelled:
        return lc.res("unmodelled", None, v.reason)
    if v.accepted:
        return lc.res("legal", None, "accepted by the prototype", v.rule)
    return lc.res("illegal", v.clause, v.reason, v.rule)


def legal_adapter(k, pos, entry):
    r = SH._record(k, entry)
    if r is not None and r["diverged_at"] is not None and r["diverged_at"] < pos:
        return as_legal_tuple(None, (r["diverged_at"], r["cause"]))
    return as_legal_tuple(SH.gen_verdict(k, entry))


def relabel(rows):
    """Rows whose candidate was judged downstream of an earlier divergence get their own bucket (not independently classified)."""
    for r in rows:
        if r["bucket"] == "not modelled" and str(r.get("why", "")).startswith("DOWNSTREAM"):
            r["bucket"] = "downstream of an earlier divergence (not independently classified)"
    return rows


def install():
    orig = k01c.Kernel.submit
    saved_legal = lc.legal

    def spy(k, entry):
        r = SH._record(k, entry)
        if r is not None:
            gv = SH.gen_verdict(k, entry)
        else:
            gv = None
        v = orig(k, entry)
        if r is not None and gv is not None:
            h = hashlib.sha256((r["hash"] + repr(entry)).encode()).hexdigest()
            r["hash"] = h
            effect_changed = None
            if gv.modelled and gv.accepted is not None and v.accepted and gv.accepted:
                eg, ev = gd.split(r["gen"])[1], gd.split(k)[1]
                effect_changed = sorted(key for key in eg if eg[key] != ev[key])
            # divergence is tracked per kernel INSTANCE (every replay of a log), the row is recorded once per distinct log prefix
            was_downstream = r["diverged_at"] is not None
            if gv.modelled and r["diverged_at"] is None and (gv.accepted != v.accepted or (set(effect_changed or []) & STATE_KEYS)):
                r["diverged_at"] = entry["pos"]
                f0 = entry["facts"][0]
                shape = f"{REL_NAMES[f0['c'] >> 1 & 3]} {f0['phase']} M{f0['c'] >> 4 & 1} D{f0['c'] & 1}" if len(entry["facts"]) == 1 else "compound"
                if gv.accepted != v.accepted:
                    r["cause"] = f"{shape}: prototype {'accepts' if gv.accepted else 'refuses (' + str(gv.rule) + ')'}, v0.1c {'accepts' if v.accepted else 'refuses'}"
                else:
                    r["cause"] = f"{shape}: both accept, effect differs in {sorted(set(effect_changed) & STATE_KEYS)}"
            if h not in SH.seen:
                SH.seen.add(h)
                SH.log.append({"pos": entry["pos"], "phase": entry["facts"][0].get("phase") if len(entry["facts"]) == 1 else None,
                               "c": entry["facts"][0]["c"] if len(entry["facts"]) == 1 else None,
                               "v01c_accepted": v.accepted, "v01c_code": v.code, "v01c_reason": v.reason, "gen": gv, "downstream": was_downstream,
                               "effect_changed": effect_changed})
        return v
    k01c.Kernel.submit = spy
    lc.legal = legal_adapter
    return orig, saved_legal


def uninstall(saved):
    k01c.Kernel.submit, lc.legal = saved
    SH.by_kernel.clear()
