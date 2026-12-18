"""Item 3a: port the 52 vectors to the gen-spec prototype.

Standard library only (plus the lab's v0.1c-side harness, used ONLY to read the decoded entries and the vector's own expected verdicts).
Run from the repo root: python3 -I experiments/gen-spec-kernel/vectors_port.py [--write]

For each vector of the five v0.1c vector files: the DECODED ENTRIES (as the wire bridge produces them: data, not logic), the vector's own expected verdicts
mapped to those entries, and the prototype's verdicts and end-state digests from a STANDALONE run (no v0.1c in the loop). Each entry's difference from the
vector's expectation is classified with the same classifier as the corpora (declared, proposed, undeclared, not modelled, downstream). The output
`gen-vectors-ported.jsonl` is self-contained: `run_vectors.py` replays it on the prototype alone and checks every frozen verdict and digest.

A vector's expected verdicts are v0.1c's: they were written to pass v0.1c, so a divergence is a question about the SUCCESSOR, not a failure of the vector.
"""
import collections
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402     the v0.1c-side harness (entry source and classifier)
import gen_kernel as gk  # noqa: E402

k01c = lc.k01c
b = lc.b
ROOT = HERE.parents[1]
FILES = [(s, s.stem) for s in b.SOURCES] + [(ROOT / "kernel/v0.1c/vectors" / n, n) for n in (
    "kernel-v0.1c-anchors.jsonl", "kernel-v0.1c-step2.jsonl", "kernel-v0.1c-step3.jsonl", "kernel-v0.1c-coverage.jsonl", "kernel-v0.1c-moves.jsonl")]


def capture(vec):
    """Decoded entries of one vector (first sight of each position), v0.1c's own verdict for each, and its batches (mode, positions)."""
    entries, v01c, batches = {}, {}, []
    orig = k01c.Kernel.submit
    orig_batch = k01c.Kernel._batch

    def batch_spy(k, mode, es):
        batches.append((mode, [e["pos"] for e in es]))
        return orig_batch(k, mode, es)
    k01c.Kernel._batch = batch_spy

    def spy(k, entry):
        v = orig(k, entry)
        if entry["pos"] not in entries:
            entries[entry["pos"]] = copy.deepcopy(entry)
        v01c.setdefault(entry["pos"], (v.accepted, v.code))
        return v
    k01c.Kernel.submit = spy
    try:
        data, wr, verdicts, k = b.native(vec)
    finally:
        k01c.Kernel.submit = orig
        k01c.Kernel._batch = orig_batch
    back = {v1c: v1p for v1p, v1c in wr.posmap.items()}
    return [entries[p] for p in sorted(entries)], v01c, back, verdicts, batches


def classify(entry_pos, gv, expected):
    """The bucket of one entry: the prototype's verdict against the vector's own expectation (v0.1c's)."""
    if gv.downstream_of is not None:
        return "downstream of an earlier divergence (not independently classified)", gv.reason
    if not gv.modelled:
        return "not modelled", gv.reason
    legal = ("legal", None, "", gv.rule) if gv.accepted else ("illegal", gv.clause, gv.reason, gv.rule)
    row = {"legal": legal, "accepted": bool(expected["accept"]), "code": expected.get("code"), "reason": ""}
    return lc.bucket_for(row)


def port_one(vec, src_name):
    entries, v01c, back, writer_verdicts, batches = capture(vec)
    batch_of = {pos: (mode, poss) for mode, poss in batches for pos in poss}
    exp_by_v1 = {e["pos"]: e for e in vec["expect"]}
    kernel = gk.GenKernel()
    rows, diverged = [], None
    by_pos = {e["pos"]: e for e in entries}
    done = set()
    verdict_of = {}
    for e in entries:
        pos = e["pos"]
        if pos in done:
            continue
        if pos in batch_of:
            mode, poss = batch_of[pos]
            for p_, v_ in zip(poss, kernel.submit_batch([by_pos[p] for p in poss], mode)):
                verdict_of[p_] = v_
                done.add(p_)
        else:
            verdict_of[pos] = kernel.submit(e)
            done.add(pos)
    for e in entries:
        pos = e["pos"]
        gv = verdict_of[pos]
        gv.downstream_of = diverged if (diverged is not None and gv.modelled and diverged < pos) else None
        expected = exp_by_v1.get(back.get(pos), {"accept": v01c.get(pos, (None, None))[0], "code": v01c.get(pos, (None, None))[1]})
        bucket, why = classify(pos, gv, expected)
        if gv.modelled and diverged is None and gv.accepted is not None and bool(gv.accepted) != bool(expected["accept"]):
            diverged = pos
        rows.append({"pos": pos, "outcome": ("not modelled" if not gv.modelled else "accepted" if gv.accepted else "refused"),
                     "clause": gv.clause, "rule": gv.rule, "family": gv.family, "bucket": bucket,
                     "v0.1c expected": ("accepted" if expected["accept"] else f"refused {expected.get('code')}") if expected["accept"] is not None else None})
    d = kernel.digests()
    return {"id": f"ported/{vec['id']}", "source": src_name, "title": vec["title"], "covers": vec.get("covers", []),
            "entries": entries, "batches": [[mode, poss] for mode, poss in batches], "expect": rows, "end": d, "tainted_at": kernel.tainted}


def port_all():
    out = []
    for path, name in FILES:
        for line in path.read_text(encoding="utf-8").splitlines():
            vec = json.loads(line)
            out.append(port_one(vec, name))
    return out


def summarise(ported):
    buckets = collections.Counter(r["bucket"] for p in ported for r in p["expect"])
    per_vector = collections.Counter()
    for p in ported:
        rows = p["expect"]
        if all(r["bucket"] == "same" for r in rows):
            per_vector["every entry agrees"] += 1
        elif any(r["outcome"] == "not modelled" for r in rows):
            per_vector["at least one entry not modelled"] += 1
        else:
            per_vector["every entry modelled, at least one differs"] += 1
    return {"vectors": len(ported), "entries": sum(len(p["expect"]) for p in ported), "buckets": dict(buckets), "per vector": dict(per_vector)}


if __name__ == "__main__":
    ported = port_all()
    s = summarise(ported)
    if "--write" in sys.argv:
        (HERE / "gen-vectors-ported.jsonl").write_text("".join(json.dumps(p, sort_keys=True) + "\n" for p in ported), encoding="utf-8")
    print(json.dumps(s, indent=1))
