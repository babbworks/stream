"""Classify the phase-pairing probe corpus with Legal(): same / declared break / undeclared divergence.

Standard library only. Run: python3 -I experiments/laws-first-generator/classify_probes.py [--json]

The 52 vectors were written to pass v0.1c, so they rarely contain the shapes gen-spec rejects. The
phase-pairing probes (design/phase-pairing, 3,392 rows) were built to find exactly those shapes, so
they are the corpus on which declared breaks can show. This reruns the probe harness unchanged
except that (1) its outputs are not written, and (2) the candidate entry of each probe is observed
just before the kernel judges it, with the kernel's own pre-state, and passed to Legal().

Only the candidate entry is classified (the last entry submitted inside the probe's candidate step).
Setup entries are not probes. Compound probes and shapes outside the modelled clauses are reported
as not modelled. The pre-state is v0.1c's, so the verdict is exact for the candidate.
"""
import collections
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402

k01c = lc.k01c
spec = importlib.util.spec_from_file_location("pp", ROOT / "design/phase-pairing/scripts/phase_pairing_probes.py")
pp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pp)

STATE = {"in_candidate": False, "last": None}
OBS = []


def observe_submit_factory(orig):
    def submit(self, entry):
        if STATE["in_candidate"]:
            try:
                lg = lc.legal(self, entry["pos"], entry)
            except Exception as exc:
                lg = lc.res("unmodelled", None, f"observer error {type(exc).__name__}: {exc}")
            v = orig(self, entry)
            STATE["last"] = {"pos": entry["pos"], "legal": lg, "accepted": v.accepted, "code": v.code, "reason": v.reason,
                             "trace": lc.PHASE_TRACE["last"],      # (chain state, event) Legal() decided on, for the phase lab
                             "c": entry["facts"][0]["c"] if len(entry.get("facts", [])) >= 1 else None, "facts": len(entry.get("facts", []))}
            return v
        return orig(self, entry)
    return submit


def wrap_record(orig_record):
    def record(family, F, S, rel, target_c, target_phase, candidate_c, candidate_phase, link, setup_desc, L,
               target_pos, candidate_fn, followup_fn=None, note=""):
        def wrapped():
            STATE["in_candidate"], STATE["last"] = True, None
            try:
                return candidate_fn()
            finally:
                STATE["in_candidate"] = False
        before = len(pp.ROWS)
        orig_record(family, F, S, rel, target_c, target_phase, candidate_c, candidate_phase, link, setup_desc, L,
                    target_pos, wrapped, followup_fn, note)
        last = STATE["last"]
        row = {"family": family, "frame": "reported" if F else "enacted", "class": "resource" if S else "record",
               "relation": rel, "candidate_phase": candidate_phase, "link": link, "setup": setup_desc,
               "target_c": target_c, "target_phase": target_phase, "candidate_c": candidate_c}
        if last is None:
            row.update({"legal": lc.res("unmodelled", None, "candidate not observed (wire refused or crash)"),
                        "accepted": None, "code": None, "reason": pp.ROWS[-1]["verdict"] if len(pp.ROWS) > before else ""})
        else:
            row.update(last)
        OBS.append(row)
    return record


def classify_row(r):
    if r["accepted"] is None:
        return "not modelled", r["legal"][2]
    one = lc.classify([{"legal": r["legal"], "accepted": r["accepted"], "code": r["code"], "reason": r["reason"], "pos": 0}])[0]
    return one["bucket"], one["why"]


def run():
    del OBS[:]                      # a repeat call must not double count
    del pp.ROWS[:]
    orig_submit = k01c.Kernel.submit
    k01c.Kernel.submit = observe_submit_factory(orig_submit)
    orig_record = pp.record
    pp.record = wrap_record(orig_record)
    try:
        for fn in (pp.lone_probes, pp.begin_candidate_probes, pp.establishment_candidate_probes, pp.pending_settle_probes,
                   pp.pending_reverse_probes, pp.retire_probes, pp.cross_frame_probes, pp.mismatch_probes,
                   pp.after_done_probes, pp.pending_same_candidate_probes, pp.terminal_candidate_probes,
                   pp.other_side_and_settlement_actor_probes, pp.compound_probes, pp.compound_target_fact_probes,
                   pp.move_probes):
            fn()
    finally:
        k01c.Kernel.submit = orig_submit
        pp.record = orig_record
    out = []
    for r in OBS:
        bucket, why = classify_row(r)
        bucket_detail = r["legal"][3] if bucket in ("declared break", "declared relaxation", "open (decision pending)", "undeclared divergence") else None
        out.append({**{k: r[k] for k in ("family", "frame", "class", "relation", "candidate_phase", "link", "setup")},
                    "v0.1c": "accepted" if r["accepted"] else ("refused %s" % r["code"] if r["accepted"] is False else "n/a"),
                    "legal": r["legal"][0], "clause": r["legal"][1], "bucket": bucket, "why": why, "trace": r.get("trace"), "c": r.get("c"), "facts": r.get("facts"),
                    "target_c": r["target_c"], "target_phase": r["target_phase"], "candidate_c": r["candidate_c"],
                    "declared_as": bucket_detail})
    return out


if __name__ == "__main__":
    rows = run()
    if "--json" in sys.argv:
        print(json.dumps(rows, indent=1, sort_keys=True, default=str))
    else:
        print(len(rows), "probe candidates")
        for bkt, n in collections.Counter(r["bucket"] for r in rows).most_common():
            print(f"{n:5}  {bkt}")
        print("\n-- by family and bucket --")
        fam = collections.Counter((r["family"], r["bucket"]) for r in rows)
        for (f, bkt), n in sorted(fam.items()):
            print(f"{n:5}  {f:28} {bkt}")
        print("\n-- divergences by rule --")
        for (bk, d), n in sorted(collections.Counter((r["bucket"], str(r["declared_as"])) for r in rows if r["declared_as"]).items(), key=lambda kv: str(kv[0])):
            print(f"{n:5}  {bk}: rule {d}")
