"""Stage 4: a binary workload in the v0.1c wire format, for transport pricing.

Standard library only. Run: python3 -I experiments/laws-first-generator/workload.py [--preset NAME] [--json]

Research guidance, never normative. The 52 vectors have 71 facts, 2 of them move records, so the
two-byte question cannot be priced on them. This generates logs that look like a small ledger:
funding, instant payments, pending payments later settled by move records. Every log is encoded
with the repository's own codec (kernel/v0.1c/wire/stream_wire.py), replayed through the native
kernel (every entry must be accepted), and measured entry by entry from the encoder.

Same board only. Cross-board citation is not in v0.1c; the wire-cost study states a hypothetical
envelope, and gen-spec-1 board paths are the transport lane's. This file therefore carries a
`board_selector` field in the manifest, always null, so a pricing contract can add its own.

Assumptions (named): one recorder who is the root (no delegation, so no `under` links and no
authority fixtures); one unit and K books funded from one outside book; amounts small against
balances so every posting and reserve is covered; settlement lag drawn uniformly from 1..lag_max
entries among the open pending payments; time deltas are 1..120 units when present.
"""
import argparse
import hashlib
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
for _p in ("kernel/v0.1c/cli", "kernel/v0.1c/wire", "kernel/v0.1c/kernel"):
    sys.path.insert(0, str(ROOT / _p))
import stream  # noqa: E402
import stream_wire as w  # noqa: E402
import kernel01c  # noqa: E402
import seed  # noqa: E402
sys.path.insert(0, str(HERE))
import end_state as es  # noqa: E402

OUTSIDE, BOOK, UNIT = 11, 4, 6                 # seed kinds by Register index (v0.1c section 3.2)
C_PAY, C_PENDING = 6, 22                       # to, enacted record: committed; pending (M=1)

PRESETS = {
    "explicit": dict(n=300, seed=1, books=4, pending=0.5, ctx=0.0, lag_max=12, with_time=True),
    "context": dict(n=300, seed=1, books=4, pending=0.5, ctx=1.0, lag_max=12, with_time=True),
    "mixed": dict(n=300, seed=1, books=4, pending=0.5, ctx=0.5, lag_max=12, with_time=True),
    "no-time": dict(n=300, seed=1, books=4, pending=0.5, ctx=0.5, lag_max=12, with_time=False),
    "long-lag": dict(n=600, seed=1, books=4, pending=0.8, ctx=0.5, lag_max=400, with_time=True, settle_p=0.06),
}


def genesis_items(policy_values):
    """GENESIS as prepare_genesis builds it (kernel/v0.1c/cli/stream.py), one root, no extras."""
    kernel = seed.SEED
    policy = {"policy": "stream/0.1c", "values": dict(policy_values)}
    policy_hash = hashlib.sha256(stream.canonical(policy)).hexdigest()
    labels = {"1.0.s": "log:wl", "1.0.rec": "actor:boss"}
    b = stream.Births()
    log_kind = b.kind_ref("log:wl", "boundary", labels, "1.0.s")
    root_kind = b.kind_ref("actor:boss", "principal", labels, "1.0.rec")
    genesis = {"c": 0, "phase": "instant", "est": False, "roles": "s", "carry": {"s": {"new": True, "kind": log_kind}},
               "extras": {"rec": {"new": True, "kind": root_kind},
                          "genesis": {"clock": "ntp", "log": "log:wl", "policy": policy_hash, "seed": kernel,
                                      "roots": ["actor:boss"], "time-unit": "1s", "tz": "UTC"}}}
    items = [{"control": "preamble", "kernel": kernel}, {"control": "segment", "prev": "00" * 32}, {"entry": [genesis]}]
    reg = w.read_log(w.encode(items + [{"control": "seal"}]))[2]
    return items, policy, policy_hash, len(reg), reg.index("1.0.rec")


def generate(n, seed, books, pending, ctx, lag_max, with_time, settle_p=0.45, bare_moves=False):
    rnd = random.Random(seed)
    items, policy, policy_hash, first_free, root_reg = genesis_items(stream.STARTER)
    rec = {"reg": root_reg}
    forms, next_reg = [], None          # form per entry in order, after genesis

    def add(entry, form):
        items.append({"entry": [entry]})
        forms.append(form)

    # Register: seeds, then GENESIS births (its two kinds, the log, the root); each birth takes the next index
    nxt = first_free
    # one outside book, one unit, and the first book are born by the first funding entry (roles s, o, k)
    add({"c": 6, "phase": "instant", "est": False, "roles": "sokm",
         "carry": {"s": {"new": True, "kind": OUTSIDE}, "o": {"new": True, "kind": BOOK},
                   "k": {"new": True, "kind": UNIT}, "m": {"steps": 10_000_000}},
         "t": 1, "extras": {"rec": rec, "step": 2}}, "setup")
    outside, unit, book_regs = nxt, nxt + 2, [nxt + 1]
    nxt += 3
    for _ in range(books - 1):
        add({"c": 6, "phase": "instant", "est": False, "roles": "sokm",
             "carry": {"s": {"reg": outside}, "o": {"new": True, "kind": BOOK}, "k": {"reg": unit}, "m": {"steps": 10_000_000}},
             "t": 1, "extras": {"rec": rec}}, "setup")
        book_regs.append(nxt)
        nxt += 1
    # contexts: one per ordered (from, to) pair and per kind of payment (committed, pending); numbered in order
    ctx_no, pairs = {}, [(a, b) for a in book_regs for b in book_regs if a != b]
    if ctx > 0:
        for kind, c in (("pay", C_PAY), ("pending", C_PENDING)):
            for a, b in pairs:
                add({"c": c, "phase": "instant", "est": False, "roles": "sokm",
                     "carry": {"s": {"reg": a}, "o": {"reg": b}, "k": {"reg": unit}},
                     "extras": {"rec": rec, "context": {"mask": "m", "cadence": 0}}}, "context")
                ctx_no[(kind, a, b)] = len(ctx_no)
    open_pending = []                    # (pos, amount)
    moves_info = []                      # one record per settlement: position, distance, time delta
    pos = 1 + len(forms)                 # genesis is position 1; next entry is pos + 1
    for _ in range(n):
        pos += 1
        t = {"t": rnd.randint(1, 120)} if with_time else {}
        if open_pending and rnd.random() < settle_p:
            # settle: choose among the open pending payments; lag is the distance back
            cand = [p for p in open_pending if pos - p[0] <= lag_max] or open_pending[:1]
            ppos, _amt = cand[rnd.randrange(len(cand))]
            open_pending.remove((ppos, _amt))
            moves_info.append({"pos": pos, "distance": pos - ppos, "t": t.get("t")})
            mv = {"move": ["sigma"], "cites": pos - ppos, **t}
            if not bare_moves:                      # the kernel refuses an entry with no recorder (403)
                mv["extras"] = {"rec": rec}
            add(mv, "move")
            continue
        a, b = rnd.sample(book_regs, 2)
        amt = rnd.randint(1, 5000)
        is_pending = rnd.random() < pending
        kind = "pending" if is_pending else "pay"
        use_ctx = ctx > 0 and rnd.random() < ctx
        if use_ctx:
            add({"context": ctx_no[(kind, a, b)], "carry": {"m": {"steps": amt}}, **t}, "inherited")
        else:
            add({"c": C_PENDING if is_pending else C_PAY, "phase": "instant", "est": False, "roles": "sokm",
                 "carry": {"s": {"reg": a}, "o": {"reg": b}, "k": {"reg": unit}, "m": {"steps": amt}}, **t,
                 "extras": {"rec": rec}}, "explicit")
        if is_pending:
            open_pending.append((pos, amt))
    items.append({"control": "seal"})
    sizes = []
    orig = w.enc_fact

    def spy(*a, **k):
        out = orig(*a, **k)
        sizes.append(len(out))
        return out
    w.enc_fact = spy
    try:
        data = w.encode(items)
    finally:
        w.enc_fact = orig
    return data, policy, policy_hash, sizes[1:], forms, moves_info          # sizes[0] is genesis


def replay(data, policy, policy_hash):
    k = kernel01c.Kernel(lambda h: policy["values"] if h == policy_hash else None)
    k.run(data)
    return k


def manifest(params):
    data, policy, ph, sizes, forms, moves_info = generate(**params)
    k = replay(data, policy, ph)
    assert len(sizes) == len(forms)
    refused = [p for p, v in k.verdicts.items() if not v.accepted]
    # distances of move records, by position
    dist = []
    for i, f in enumerate(forms):
        if f == "move":
            pass
    parsed, entries, _ = w.read_log(data)
    moves = []
    for e in entries:
        f = e["facts"][0]
        if "move" in f:
            moves.append({"pos": e["pos"], "distance": int(f["cites"].split(".")[0]) and e["pos"] - int(f["cites"].split(".")[0])})
    by_form = {}
    for f, s in zip(forms, sizes):
        d = by_form.setdefault(f, {"entries": 0, "bytes": 0, "min": s, "max": s})
        d["entries"] += 1
        d["bytes"] += s
        d["min"], d["max"] = min(d["min"], s), max(d["max"], s)
    mv = [s for f, s in zip(forms, sizes) if f == "move"]
    _, _, _, bare_sizes, bare_forms, _ = generate(**params, bare_moves=True)
    bare = [s for f, s in zip(bare_forms, bare_sizes) if f == "move"]
    return {
        "params": params, "log_bytes": len(data), "log_sha256": hashlib.sha256(data).hexdigest(),
        "entries": len(sizes), "all_accepted": not refused, "refused": refused,
        "by_form": by_form,
        "move_record_bytes": {"count": len(mv), "histogram": {str(s): mv.count(s) for s in sorted(set(mv))},
                              "note": "kernel-valid: carries the recorder extra"},
        "move_record_bytes_bare_wire_form": {"count": len(bare), "histogram": {str(s): bare.count(s) for s in sorted(set(bare))},
                                             "note": "the W02 form; valid on the wire, refused 403 by the native kernel"},
        "move_distance": {"count": len(moves), "min": min((m["distance"] for m in moves), default=None),
                          "max": max((m["distance"] for m in moves), default=None),
                          "over_127": sum(1 for m in moves if m["distance"] > 127)},
        "state_digest": es.state_digest(k), "conformance_digest": es.conformance_digest(k),
        "moves": [{**m, "kernel_valid_bytes": kv, "bare_wire_bytes": bw} for m, kv, bw in zip(moves_info, mv, bare)],
        "board_selector": None,
    }, data


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--preset", default="mixed", choices=sorted(PRESETS))
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--emit-all", help="directory: write every preset's log (.stream) and manifest (.json)")
    a = ap.parse_args()
    if a.emit_all:
        outdir = Path(a.emit_all)
        outdir.mkdir(parents=True, exist_ok=True)
        for name, params in sorted(PRESETS.items()):
            mm, dd = manifest(params)
            (outdir / f"{name}.stream").write_bytes(dd)
            (outdir / f"{name}.json").write_text(json.dumps(mm, indent=1, sort_keys=True) + "\n")
        print("wrote", len(PRESETS), "workloads to", outdir)
        sys.exit(0)
    m, data = manifest(PRESETS[a.preset])
    if a.out:
        Path(a.out).write_bytes(data)
    if a.json:
        print(json.dumps(m, indent=1, sort_keys=True))
    else:
        print(a.preset, m["entries"], "entries,", m["log_bytes"], "bytes, accepted:", m["all_accepted"])
        for f, d in sorted(m["by_form"].items()):
            print(f"  {f:10} {d['entries']:4} entries {d['bytes']:6} bytes  min {d['min']} max {d['max']}")
        print("  move record bytes (kernel-valid):", m["move_record_bytes"]["histogram"], "| bare wire form:",
              m["move_record_bytes_bare_wire_form"]["histogram"], "| distance max:", m["move_distance"]["max"])
