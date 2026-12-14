"""Item 4: industrial reliability of the prototype, MEASURED (no speed claim: nothing here is timed).

Standard library only. Run from the repo root: python3 -I experiments/gen-spec-kernel/reliability.py [--json]

R1 crash and half-apply   a fault is injected before every operation of every accepted entry's effect plan, and before the final swap; the state (history and effect
                          digests, verdicts, taint) must be identical to the state before the entry, and a retry must give the same verdict and the same final digests as a
                          clean run. Counted over the 70 vectors.
R2 replay determinism     the same log replayed twice; with every dict's key order shuffled by a JSON round trip; and in separate processes under different hash seeds
                          (set and dict order must not leak into a digest).
R3 seal prefix            the digests after n entries from a full replay equal the digests of replaying the first n entries alone (prefix integrity); and mutating entry k
                          changes the history digest at every n >= k and at no n < k. Finality is external (d-100): nothing here claims it.
R4 checks per act         counters from the prototype itself: authority check calls, grants examined, effect operations; the maximum and the distribution per relation and phase;
                          and a growth test: grants examined for one admission as the number of unrelated grants rises (the number of CALLS is constant; the grants SCANNED are linear).
"""
import collections
import copy
import json
import os
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_kernel as gk  # noqa: E402
import vectors_new as vn  # noqa: E402

FILES = ["gen-vectors-ported.jsonl", "gen-vectors-new.jsonl"]


def load():
    vecs = []
    for f in FILES:
        for line in (HERE / f).read_text(encoding="utf-8").splitlines():
            vecs.append(json.loads(line))
    return vecs


def build_prefix(vec, n, fail_at=None):
    """A kernel after the first n entries (batches are kept whole: a prefix never splits one)."""
    k = gk.GenKernel()
    batch_of = {p: (m, ps) for m, ps in vec.get("batches", []) for p in ps}
    by_pos = {e["pos"]: e for e in vec["entries"]}
    done = set()
    for e in vec["entries"][:n]:
        if e["pos"] in done:
            continue
        if e["pos"] in batch_of:
            mode, poss = batch_of[e["pos"]]
            k.submit_batch([by_pos[p] for p in poss], mode)
            done.update(poss)
        else:
            k.submit(e)
            done.add(e["pos"])
    return k


def single_entries(vec):
    """Indexes of entries that are NOT inside a batch (a fault inside a batch is a different test)."""
    inb = {p for _m, ps in vec.get("batches", []) for p in ps}
    return [i for i, e in enumerate(vec["entries"]) if e["pos"] not in inb]


# ---- R1 ---------------------------------------------------------------------------------------------------
def r1_crash(vecs):
    pairs = bad = retry_bad = 0
    entries_tested = 0
    worst = []
    for vec in vecs:
        for j in single_entries(vec):
            e = vec["entries"][j]
            clean = build_prefix(vec, j)
            clean_v = clean.submit(e)
            if not (clean_v.modelled and clean_v.accepted):
                continue
            entries_tested += 1
            n_ops = clean._last_ops
            for i in range(0, n_ops + 1):
                k = build_prefix(vec, j)
                before = (gk.gd.digests(k), k.tainted, sorted(k.verdicts))
                k.fail_at = i
                try:
                    k.submit(e)
                    raised = False
                except gk.InjectedFault:
                    raised = True
                after = (gk.gd.digests(k), k.tainted, sorted(k.verdicts))
                pairs += 1
                if not raised or before != after:
                    bad += 1
                    worst.append(f"{vec['id']} entry {e['pos']} fault {i}: raised={raised} state_equal={before == after}")
                k.fail_at = None
                v = k.submit(e)
                if (v.accepted, v.clause, v.family) != (clean_v.accepted, clean_v.clause, clean_v.family) or gk.gd.digests(k) != gk.gd.digests(clean):
                    retry_bad += 1
                    worst.append(f"{vec['id']} entry {e['pos']} fault {i}: retry differs")
    return {"accepted entries tested": entries_tested, "(entry, fault point) pairs, including before the swap": pairs,
            "pairs where a fault left any visible change or did not raise": bad, "pairs where the retry differed from a clean run": retry_bad, "first problems": worst[:5]}


# ---- R2 ---------------------------------------------------------------------------------------------------
def shuffle_keys(obj, rng):
    if isinstance(obj, dict):
        items = list(obj.items())
        rng.shuffle(items)
        return {k: shuffle_keys(v, rng) for k, v in items}
    if isinstance(obj, list):
        return [shuffle_keys(x, rng) for x in obj]
    return obj


def replay_digests(vec):
    k = gk.GenKernel()
    by_pos = {e["pos"]: e for e in vec["entries"]}
    batch_of = {p: (m, ps) for m, ps in vec.get("batches", []) for p in ps}
    done = set()
    for e in vec["entries"]:
        if e["pos"] in done:
            continue
        if e["pos"] in batch_of:
            mode, poss = batch_of[e["pos"]]
            k.submit_batch([by_pos[p] for p in poss], mode)
            done.update(poss)
        else:
            k.submit(e)
            done.add(e["pos"])
    return k.digests()


def combined_hash(vecs):
    import hashlib
    h = hashlib.sha256()
    for v in vecs:
        h.update(json.dumps(replay_digests(v), sort_keys=True).encode())
    return h.hexdigest()


def r2_determinism(vecs):
    twice = sum(1 for v in vecs if replay_digests(v) == replay_digests(v))
    rng = random.Random(20261213)
    shuffled = 0
    for v in vecs:
        w = copy.deepcopy(v)
        w["entries"] = [shuffle_keys(json.loads(json.dumps(e)), rng) for e in v["entries"]]
        if replay_digests(w) == replay_digests(v):
            shuffled += 1
    here = combined_hash(vecs)
    seeds = {}
    code = ("import sys,json; sys.path.insert(0,%r); import reliability as r; print(r.combined_hash(r.load()))" % str(HERE))
    for seed in ("0", "1", "424242"):
        out = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, env={**os.environ, "PYTHONHASHSEED": seed}, cwd=str(HERE)).stdout.strip()
        seeds[seed] = out == here
    return {"vectors": len(vecs), "replayed twice, equal": twice, "key order shuffled, equal": shuffled, "separate processes, equal digest under hash seeds": seeds,
            "combined digest (first 16)": here[:16]}


# ---- R3 ---------------------------------------------------------------------------------------------------
def chain(vec):
    out = []
    for n in range(1, len(vec["entries"]) + 1):
        d = build_prefix(vec, n).digests() if not any(n < max(ps) and n >= min(ps) for _m, ps in vec.get("batches", [])) else None
        out.append(d)
    return out


def r3_prefix(vecs):
    prefixes = viol = 0
    mutated = mviol = 0
    for vec in vecs:
        full = []
        k = gk.GenKernel()
        by_pos = {e["pos"]: e for e in vec["entries"]}
        batch_of = {p: (m, ps) for m, ps in vec.get("batches", []) for p in ps}
        done = set()
        for e in vec["entries"]:
            if e["pos"] not in done:
                if e["pos"] in batch_of:
                    mode, poss = batch_of[e["pos"]]
                    k.submit_batch([by_pos[p] for p in poss], mode)
                    done.update(poss)
                else:
                    k.submit(e)
                    done.add(e["pos"])
            full.append(None if e["pos"] in batch_of else (k.digests()["history"], k.digests()["effect"]))
        for n in range(1, len(vec["entries"]) + 1):
            if full[n - 1] is None:
                continue
            p = build_prefix(vec, n)
            prefixes += 1
            if (p.digests()["history"], p.digests()["effect"]) != full[n - 1]:
                viol += 1
        # mutation: change a transfer amount in entry j; the history digest must differ at every n >= j and agree before
        for j, e in enumerate(vec["entries"]):
            f = e["facts"][0]
            sl = f.get("slots", {})
            if len(e["facts"]) != 1 or e["pos"] in batch_of or not (isinstance(sl.get("m"), dict) and "steps" in sl["m"]):
                continue
            w = copy.deepcopy(vec)
            w["entries"][j]["facts"][0]["slots"]["m"]["steps"] += 1
            before_ok = all(build_prefix(w, n).digests()["history"] == build_prefix(vec, n).digests()["history"] for n in range(1, j + 1))
            clean_v = build_prefix(vec, j + 1)
            if not (clean_v.verdicts[e["pos"]].modelled and clean_v.verdicts[e["pos"]].accepted):
                continue
            mutated += 1
            after_ok = all(build_prefix(w, n).digests()["history"] != build_prefix(vec, n).digests()["history"] for n in range(j + 1, len(vec["entries"]) + 1)
                           if not any(n < max(ps) and n >= min(ps) for _m, ps in vec.get("batches", [])))
            if not (before_ok and after_ok):
                mviol += 1
    return {"prefixes compared (full replay against the prefix alone)": prefixes, "prefix mismatches": viol,
            "entries mutated (an accepted amount changed)": mutated, "mutations where the digest chain did not split exactly at the mutated entry": mviol}


# ---- R4 ---------------------------------------------------------------------------------------------------
def r4_checks(vecs):
    per = collections.defaultdict(lambda: collections.defaultdict(list))
    for vec in vecs:
        k = gk.GenKernel()
        by_pos = {e["pos"]: e for e in vec["entries"]}
        batch_of = {p: (m, ps) for m, ps in vec.get("batches", []) for p in ps}
        done = set()
        for e in vec["entries"]:
            if e["pos"] in done:
                continue
            if e["pos"] in batch_of:
                mode, poss = batch_of[e["pos"]]
                k.submit_batch([by_pos[p] for p in poss], mode)
                done.update(poss)
                continue
            v = k.submit(e)
            if not v.modelled or len(e["facts"]) != 1:
                continue
            f = e["facts"][0]
            key = f"{['in', 'is', 'may', 'to'][f['c'] >> 1 & 3]} {f['phase']}"
            ck = k.checks.get(e["pos"], {})
            for name in ("g_holds_calls", "grants_examined", "ops"):
                per[key][name].append(ck.get(name, 0))
            per[key]["grants in log"].append(len(k.grants))
            done.add(e["pos"])
    table = {}
    for key, d in sorted(per.items()):
        table[key] = {"acts": len(d["ops"]), **{name: {"max": max(vs), "mean": round(sum(vs) / len(vs), 2)} for name, vs in d.items() if name != "grants in log"},
                      "most grants in the log": max(d["grants in log"])}
    overall = {name: max(max(d[name]) for d in per.values()) for name in ("g_holds_calls", "grants_examined", "ops")}
    # growth test: one admission, N unrelated grants in the log
    growth = []
    for n in (0, 1, 10, 50, 200):
        s = vn.Scn(f"G{n}", "growth", [])
        p, q = s.principal("P"), s.principal("Q")
        mq, _ = s.place(q)
        _, bp = s.place(p)
        for _ in range(n):
            pos = len(s.entries) + 1
            t = s.new(pos, "s", vn.THING)
            s.add("ok", "an unrelated grant", vn.cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": t["reg"]}, "k": [vn.cell(0, 0, 0, 0, 0, 1)]}, extras={"uses": 1}) if False else None
        # unrelated grants: root grants P over its own new things
        for _ in range(n):
            pos = len(s.entries) + 1
            t = s.new(pos, "o", vn.THING)
            s.add("ok", "an unrelated grant", vn.cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": t, "k": ["record"]}, extras={"uses": 1})
        act = vn.cell(0, 0, 0, 0, 0, 1)
        s.add("ok", "consent", vn.cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": mq}, "k": [act]}, extras={"uses": 1})
        pos = s.add("ok", "the admission", act, "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p)
        k = gk.GenKernel()
        verdicts = [k.submit(e) for e in s.entries]
        ck = k.checks[pos]
        growth.append({"unrelated grants": n, "grants in the log": len(k.grants), "authority check calls for the admission": ck.get("g_holds_calls"),
                       "grants examined": ck.get("grants_examined"), "accepted": verdicts[-1].accepted})
    return {"by relation and phase": table, "maximum over all acts": overall, "growth with the number of grants": growth}


def run():
    vecs = load()
    return {"R1 crash and half-apply": r1_crash(vecs), "R2 replay determinism": r2_determinism(vecs), "R3 seal prefix": r3_prefix(vecs), "R4 checks per act": r4_checks(vecs)}


if __name__ == "__main__":
    res = run()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1))
    else:
        for k, v in res.items():
            print(f"\n== {k}")
            print(json.dumps(v, indent=1))
