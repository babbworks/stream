"""Replay the prototype's vector files on the PROTOTYPE ALONE and check every frozen verdict and digest.

Standard library only. Run from the repo root: python3 -I experiments/gen-spec-kernel/run_vectors.py [file ...]

Reads gen-vectors-ported.jsonl and gen-vectors-new.jsonl (self-contained: decoded entries, frozen expected outcomes and end-state digests). Replays each vector on
gen_kernel.GenKernel with no v0.1c in the loop, and FAILS if the v0.1c kernel module was imported. A vector passes when every entry's outcome, clause and family and the
four digests (history, effect, verdicts, conformance) equal the frozen ones.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_kernel as gk  # noqa: E402

FILES = ["gen-vectors-ported.jsonl", "gen-vectors-new.jsonl"]


def outcome(v):
    return "not modelled" if not v.modelled else ("accepted" if v.accepted else "refused")


def replay(vec):
    k = gk.GenKernel()
    by_pos = {e["pos"]: e for e in vec["entries"]}
    batch_of = {p: (m, ps) for m, ps in vec.get("batches", []) for p in ps}
    done, verdicts = set(), {}
    for e in vec["entries"]:
        pos = e["pos"]
        if pos in done:
            continue
        if pos in batch_of:
            mode, poss = batch_of[pos]
            for p, v in zip(poss, k.submit_batch([by_pos[q] for q in poss], mode)):
                verdicts[p] = v
                done.add(p)
        else:
            verdicts[pos] = k.submit(e)
            done.add(pos)
    return k, verdicts


def check(vec):
    k, verdicts = replay(vec)
    problems = []
    for row in vec["expect"]:
        v = verdicts[row["pos"]]
        want = row.get("outcome") or ("not modelled" if row["prototype"] == "not modelled" else ("accepted" if row["prototype"] == "ok" else "refused"))
        if outcome(v) != want or (v.clause != row["clause"] if "clause" in row else False) or (v.family != row["family"] if "family" in row else False):
            problems.append(f"entry {row['pos']}: replay {outcome(v)} clause {v.clause} family {v.family}; frozen {want}")
    d = k.digests()
    for name, val in vec["end"].items():
        if d[name] != val:
            problems.append(f"digest {name} differs")
    return problems


def main(files):
    results = []
    for f in files:
        for line in (HERE / f).read_text(encoding="utf-8").splitlines():
            vec = json.loads(line)
            results.append((vec["id"], check(vec)))
    independent = not any(m in sys.modules for m in ("kernel01c", "v01b_bridge", "stream_wire"))
    return results, independent


if __name__ == "__main__":
    results, independent = main(sys.argv[1:] or FILES)
    bad = [(i, p) for i, p in results if p]
    print(f"{len(results)} vectors replayed on the prototype alone; {len(results) - len(bad)} pass; v0.1c kernel imported: {not independent}")
    for i, p in bad:
        print(" FAIL", i, p[:3])
    sys.exit(1 if bad or not independent else 0)
