"""Item 3 (card 7), starter: transformations that should preserve verdicts, tested; failures kept as counterexamples.

Standard library only. Run: python3 -I experiments/fbit-variants/invariance_audit.py [--json]

Rows:
  reorder disconnected   Three independent tracks (a funded payment, a membership, a grant then its revocation) are
                         interleaved in every order that keeps each track's own order (30 interleavings). Every
                         interleaving runs on the unchanged v0.1c kernel. Verdicts per step and an identity-free
                         end-state fingerprint must equal those of the sequential order. Controls break a track's own
                         order (a dependent entry first): those MUST change a verdict, or the test has no power.
  rename                 Not re-tested here: the kernel names nothing (identity mode, d-086 to d-091 vectors, kernel
                         test_kernel_native.py). Stated, with the file that carries it, not counted as passed here.
  board path prefix      Not modelled: v0.1c has one board; Legal() only has a board_stratum stand-in (fbit_attacks.py).
Limits: end states are compared by a fingerprint (sorted balances, reserved, counts), not by an isomorphism of the
Register, because interleaving changes which index a birth receives. A fingerprint match is evidence, not proof.
"""
import argparse
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "design/verb-table"))
import legal_core as lc  # noqa: E402,F401  (puts kernel/v0.1c paths on sys.path)
from signatures_batch1 import Log as TwoRootLog, fact, stream  # noqa: E402


class Log(TwoRootLog):
    def __init__(self):
        args = argparse.Namespace(log="inv", root="owner", clock="ntp", time_unit="1s", tz="UTC", time=None, policy_document=None)
        p = stream.prepare_genesis(args)
        self.data, self.policy = p["data"], p["policy"]
        self.owner = self.reg("1.0.rec")
        self.log = self.reg("1.0.s")
        self.alice = None

    def kern(self):
        return stream.replay_kernel(self.data, self.policy)[1]


# Each step: (track, name, function(log, memory) -> outcome). memory carries what a track learned (its own registers).
def a1_fund(L, m):
    pos, out = L.add(fact(6, "sokm", {"s": {"new": True, "kind": 11}, "o": {"new": True, "kind": 4},
                                      "k": {"new": True, "kind": 6}, "m": {"steps": 1000}}, {"reg": L.owner}, extras={"step": 2}))
    if out == "accepted":
        m["book"], m["unit"] = L.reg(f"{pos}.0.o"), L.reg(f"{pos}.0.k")
    return out


def a2_pay(L, m):
    if "book" not in m:
        return "no funded book yet"
    pos, out = L.add(fact(6, "sokm", {"s": {"reg": m["book"]}, "o": {"new": True, "kind": 4}, "k": {"reg": m["unit"]}, "m": {"steps": 10}},
                          {"reg": L.owner}))
    return out


def b1_member(L, m):
    return L.add(fact(0, "so", {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}}, {"reg": L.owner}))[1]


def c1_grant(L, m):
    pos, out = L.add(fact(4, "sok", {"s": {"reg": L.owner}, "o": {"new": True, "kind": 1}, "k": ["grant"]}, {"reg": L.owner}))
    if out == "accepted":
        m["grant"] = pos
    return out


def c2_revoke(L, m):
    if "grant" not in m:
        return "no grant yet"
    pos = m["grant"]
    carry = {"s": {"reg": L.owner}, "o": {"reg": L.reg(f"{pos}.0.o")}, "k": ["grant"]}
    return L.add(fact(5, "sok", carry, {"reg": L.owner}, links=L.cites(pos)))[1]


def _pay_shared(L, m, amount):
    """Pay from the book the A track funded: the kernel (conservation, 703), not this harness, judges the second payment."""
    pos, out = L.add(fact(6, "sokm", {"s": {"reg": m["book"]}, "o": {"new": True, "kind": 4}, "k": {"reg": m["unit"]}, "m": {"steps": amount}},
                          {"reg": L.owner}))
    return out


def p1_pay600(L, m):
    return _pay_shared(L, SHARED, 600)


def q1_pay600(L, m):
    return _pay_shared(L, SHARED, 600)


SHARED = {}
STEPS = {"A1": a1_fund, "A2": a2_pay, "B1": b1_member, "C1": c1_grant, "C2": c2_revoke, "P1": p1_pay600, "Q1": q1_pay600}
TRACKS = {"A": ["A1", "A2"], "B": ["B1"], "C": ["C1", "C2"]}


def run(order):
    L = Log()
    mem = {t: {} for t in TRACKS}
    SHARED.clear()
    verdicts = {}
    for s in order:
        verdicts[s] = STEPS[s](L, mem[s[0]])
        if s == "A1":
            SHARED.update(mem["A"])
    k = L.kern()
    fp = {
        "balances": sorted(v for v in k.books["auth"].values() if v),
        "reserved": sorted(v for v in k.reserved.values() if v),
        "members": sum(len(d) for d in k.members["auth"].values()),
        "grants": len(k.grants),
        "grants live": sum(1 for g in k.grants if g["live"]),
        "entries": len(k.items),
    }
    return verdicts, fp


def interleavings():
    tags = [t for t, steps in TRACKS.items() for _ in steps]
    seen = set()
    for perm in itertools.permutations(tags):
        if perm in seen:
            continue
        seen.add(perm)
        nxt = {t: 0 for t in TRACKS}
        order = []
        for t in perm:
            order.append(TRACKS[t][nxt[t]])
            nxt[t] += 1
        yield tuple(order)


def audit():
    base_v, base_fp = run(("A1", "A2", "B1", "C1", "C2"))
    rows, fails = [], []
    for order in interleavings():
        v, fp = run(order)
        same = (v == base_v and fp == base_fp)
        rows.append({"order": " ".join(order), "same": same})
        if not same:
            fails.append({"order": " ".join(order), "verdicts": v, "fingerprint": fp})
    controls = []
    # connected pair: P and Q both spend 600 of the one book A funds with 1000; the kernel refuses whichever comes second (703)
    for label, order in (("P then Q", ("A1", "P1", "Q1")), ("Q then P", ("A1", "Q1", "P1"))):
        SHARED.clear()
        L = Log()
        mem = {"A": {}}
        v = {}
        for st in order:
            v[st] = STEPS[st](L, mem["A"]) if st == "A1" else STEPS[st](L, mem["A"])
            if st == "A1":
                SHARED.update(mem["A"])
        controls.append({"control": f"two payments of 600 from one book funded with 1000, {label}", "order": " ".join(order),
                         "verdicts": v, "changed": None})
    pq, qp = controls[0]["verdicts"], controls[1]["verdicts"]
    for c in controls:
        c["changed"] = pq != qp          # per-step verdict map differs between the two orders: connected entries do not commute
    return {"baseline verdicts": base_v, "baseline fingerprint": base_fp, "interleavings run": len(rows),
            "interleavings equal to baseline": sum(r["same"] for r in rows), "failures": fails, "controls": controls}


if __name__ == "__main__":
    res = audit()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1, default=str))
    else:
        print("baseline verdicts:", res["baseline verdicts"])
        print("baseline fingerprint:", res["baseline fingerprint"])
        print(f"interleavings: {res['interleavings equal to baseline']} of {res['interleavings run']} equal to baseline")
        for f in res["failures"]:
            print("  FAIL", f)
        for c in res["controls"]:
            print(f"  control {c['control']}: verdict or state changed = {c['changed']}  {c['verdicts']}")
