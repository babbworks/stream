#!/usr/bin/env python3
"""Verb semantic signatures, stem batch 1 (c 0-31).

Batch definition: first four stems ENCLOSURE (in), CLAIM (is),
PERMISSION (may), POSTING (to) at F=0 enacted, S=0 record class.
That is every relation, both M values, both O values, both D values:
the complete enacted record-class cube, 32 positions.

Evidence only: spec v0.1c sections 2.6, 7, 13.2-13.8; v0.1b 4.2
slot table carried into v0.1c; native kernel behaviour probed here
by replaying constructed logs. Where kernel accepts an absent role
that relation semantics require, signature says required and the
evidence column records kernel-optional; that gap is a finding,
not silently normalised. No role is forbidden by any evidence:
all four roles encode for every relation.

Standing: draft working table, not affirmed Verb Table v1.
Writes signatures-batch1.csv; build_verb_table.py applies it.
"""
import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "signatures-batch1.csv"
sys.path.insert(0, str(ROOT / "kernel/v0.1c/cli"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/wire"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/kernel"))
import stream  # noqa: E402


def fact(c, roles, carry, rec, phase="instant", extras=None, links=None):
    e = {"rec": rec}
    e.update(extras or {})
    f = {"c": c, "phase": phase, "est": False, "roles": roles,
         "carry": carry, "extras": e}
    if links:
        f["links"] = links
    return f


class Log:
    """Append-by-full-replay harness, two roots owner + alice."""

    def __init__(self):
        args = argparse.Namespace(
            log="verb-batch1", root="owner,alice", clock="ntp",
            time_unit="1s", tz="UTC", time=None, policy_document=None)
        p = stream.prepare_genesis(args)
        self.data, self.policy = p["data"], p["policy"]
        self.owner = self.reg("1.0.rec")
        self.alice = self.reg("1.1.s")
        self.log = self.reg("1.0.s")

    def reg(self, path):
        return stream.w.read_log(self.data)[2].index(path)

    def cur(self):
        return stream.w.read_log(self.data)[1][-1]["pos"]

    def add(self, f):
        items, _, _ = stream.w.read_log(self.data)
        upd = self.data + stream.w.encode(
            [{"control": "segment", "prev": items[-1]["chain"]},
             {"entry": [f]}, {"control": "seal"}])
        status, kernel = stream.replay_kernel(upd, self.policy)
        assert status["status"] == "complete", status
        pos = stream.w.read_log(upd)[1][-1]["pos"]
        v = kernel.verdicts[pos]
        self.data = upd
        return pos, ("accepted" if v.accepted else f"refused {v.code}")

    def cites(self, target):
        return [{"kind": "cites", "path": f"{target}.0",
                 "back": self.cur() + 1 - target}]


# Signature per relation: (s, o, k, m, evidence)
SIG = {
    "in": ("required: member ref", "required: boundary ref",
           "optional: member kind ref", "optional: location ref",
           "v0.1b 4.2 slots; v0.1c 7 roles/membership, 13.8 membership "
           "effect; kernel: s absent 501, o/k/m absent accepted "
           "(o absent = membership in no boundary), m present makes "
           "located item class"),
    "is": ("required: bearer ref", "required: property ref",
           "optional: value kind ref", None,
           "v0.1b 4.2 slots; v0.1c 13.8 set/withdraw; kernel: s absent "
           "501, o/k absent accepted (register key (s,None)), D1 "
           "withdraw ignores m"),
    "may": ("required: holder principal ref", "required: scope ref",
            "required: action list", "optional: limit steps (+unit extra)",
            "v0.1b 4.2 slots; v0.1c 6.0 grant unit, 13.7 authority, "
            "13.8 grant effect; kernel: s absent 501, o/k absent "
            "accepted (grant over None, no actions), m absent = no "
            "limit, m without unit/action refused 412"),
    "to": ("required: from book ref", "required: to book ref",
           "required: unit ref", "required: quantity steps >=1",
           "v0.1b 4.2 slots; v0.1c 8 units/steps, 13.8 posting/reserve; "
           "kernel: posting instant/end M0 absent o/k/m refused 704, "
           "q<=0 refused 710, begin/sample/pending absent o/k/m "
           "accepted with no posting"),
}
REL = ["in", "is", "may", "to"]


def setup(L, rel, O):
    """Return carry dict for a D0 fact of rel with given O, actor owner.

    O=1 subject is alice (principal, owns herself) or alice's book.
    Also funds books for to. Returns (carry, roles, extras).
    """
    if rel == "in":
        s = {"reg": L.alice} if O else {"new": True, "kind": 5}
        return {"s": s, "o": {"new": True, "kind": 1}}, "so", None
    if rel == "is":
        s = {"reg": L.alice} if O else {"new": True, "kind": 5}
        return {"s": s, "o": {"new": True, "kind": 5},
                "m": {"str": "v"}}, "som", None
    if rel == "may":
        s = {"reg": L.alice} if O else {"reg": L.owner}
        return {"s": s, "o": {"new": True, "kind": 1},
                "k": ["record"]}, "sok", None
    # to: fund a book first (c6 outside -> book), owner depends on O
    rec = L.alice if O else L.owner
    pos, out = L.add(fact(6, "sokm",
        {"s": {"new": True, "kind": 11}, "o": {"new": True, "kind": 4},
         "k": {"new": True, "kind": 6}, "m": {"steps": 1000}},
        {"reg": rec}, extras={"step": 2}))
    assert out == "accepted", out
    book, unit = L.reg(f"{pos}.0.o"), L.reg(f"{pos}.0.k")
    return ({"s": {"reg": book}, "o": {"new": True, "kind": 4},
             "k": {"reg": unit}, "m": {"steps": 10}}, "sokm", None)


def probe(c):
    """Replay example + phase behaviour for position c. Returns dict."""
    F, S, M, O, R, D = c >> 6 & 1, c >> 5 & 1, c >> 4 & 1, c >> 3 & 1, c >> 1 & 3, c & 1
    assert F == 0 and S == 0 and c < 32
    rel = REL[R]
    L = Log()
    carry, roles, extras = setup(L, rel, O)
    base_c = c & ~1 & ~16  # D0 M0 twin: establishment target for D1
    results = {}
    if D == 0:
        # instant example (pending item when M=1)
        pos, out = L.add(fact(c, roles, carry, {"reg": L.owner},
                              extras=extras))
        results["instant"] = out
        example = f"c{c} instant roles={roles} -> {out} (pos {pos})"
        # begin/end pair on fresh log
        L2 = Log(); carry2, roles2, ex2 = setup(L2, rel, O)
        pb, ob = L2.add(fact(c, roles2, carry2, {"reg": L2.owner},
                             phase="begin", extras=ex2))
        # end must name same s/o/k: reuse regs where born in begin
        carry_e = {}
        for r in roles2:
            v = carry2[r]
            carry_e[r] = {"reg": L2.reg(f"{pb}.0.{r}")} if isinstance(v, dict) and v.get("new") else v
        pe, oe = L2.add(fact(c, roles2, carry_e, {"reg": L2.owner},
                             phase="end", extras=ex2, links=L2.cites(pb)))
        results["begin"], results["end"] = ob, oe
        # lone sample
        L3 = Log(); carry3, roles3, ex3 = setup(L3, rel, O)
        _, os_ = L3.add(fact(c, roles3, carry3, {"reg": L3.owner},
                             phase="sample", extras=ex3))
        results["sample"] = os_
    else:
        # establishment target, then D1 instant undo citing it
        pt, ot = L.add(fact(base_c, roles, carry, {"reg": L.owner},
                            extras=extras))
        assert ot == "accepted", (c, ot)
        carry_u = {}
        for r in roles:
            v = carry[r]
            carry_u[r] = {"reg": L.reg(f"{pt}.0.{r}")} if isinstance(v, dict) and v.get("new") else v
        pos, out = L.add(fact(c, roles, carry_u, {"reg": L.owner},
                              extras=extras, links=L.cites(pt)))
        results["instant"] = out
        example = (f"c{base_c} instant -> accepted (pos {pt}); "
                   f"c{c} instant cites {pt} -> {out} (pos {pos})")
        # begin/end D1: begin citing a fresh establishment, end cites begin
        L2 = Log(); carry2, roles2, ex2 = setup(L2, rel, O)
        pt2, ot2 = L2.add(fact(base_c, roles2, carry2, {"reg": L2.owner},
                               extras=ex2))
        carry_b = {}
        for r in roles2:
            v = carry2[r]
            carry_b[r] = {"reg": L2.reg(f"{pt2}.0.{r}")} if isinstance(v, dict) and v.get("new") else v
        pb, ob = L2.add(fact(c, roles2, carry_b, {"reg": L2.owner},
                             phase="begin", extras=ex2, links=L2.cites(pt2)))
        pe, oe = L2.add(fact(c, roles2, carry_b, {"reg": L2.owner},
                             phase="end", extras=ex2, links=L2.cites(pb)))
        results["begin"], results["end"] = ob, oe
        # sample D1 citing establishment
        L3 = Log(); carry3, roles3, ex3 = setup(L3, rel, O)
        pt3, _ = L3.add(fact(base_c, roles3, carry3, {"reg": L3.owner},
                             extras=ex3))
        carry_s = {}
        for r in roles3:
            v = carry3[r]
            carry_s[r] = {"reg": L3.reg(f"{pt3}.0.{r}")} if isinstance(v, dict) and v.get("new") else v
        _, os_ = L3.add(fact(c, roles3, carry_s, {"reg": L3.owner},
                             phase="sample", extras=ex3, links=L3.cites(pt3)))
        results["sample"] = os_
    phase = (f"instant {results['instant']}; begin {results['begin']}; "
             f"end {results['end']}; sample {results['sample']}")
    if M and not D:
        phase += ("; M=1 instant/begin opens pending item (begin kind is "
                  "pending, not in-progress, so end citing it refused 603); "
                  "sample reading, no effect")
    elif M and D:
        phase += ("; M=1 D=1 unreachable in kernel probes: no cites 600, "
                  "cites pending 602, cites committed 601 settlement "
                  "O-flip rule; example is refused verdict")
    elif D:
        phase += ("; D=1 requires cites to live establishment; begin "
                  "in-progress no effect, end cites begin applies undo, "
                  "sample reading marks cited item undone in kernel")
    else:
        phase += ("; begin in-progress no effect, end cites begin same c "
                  "applies, sample reading no posting/effect")
    return example, phase, results


def main():
    draft = {int(r["c"]): r for r in csv.DictReader(
        open(Path(__file__).parent / "verb-table-draft.csv"))}
    rows = []
    for c in range(32):
        rel = REL[c >> 1 & 3]
        D = c & 1
        s, o, k, m, ev = SIG[rel]
        if rel == "is":
            m = ("optional: value ignored on withdraw" if D
                 else "required: typed value")
        example, phase, results = probe(c)
        d = draft[c]
        if d["agreement"] == "disagree":
            judgement = (f"retain attempt2 {d['attempt2_name']} as draft "
                         f"base over attempt1 {d['attempt1_name']}; "
                         f"contested, owner judgement at affirmation")
        elif d["agreement"] == "agree":
            judgement = f"attempts agree {d['attempt2_name']}; retain"
        else:
            judgement = (f"attempt1 open; attempt2 {d['attempt2_name']} "
                         f"draft base; owner judgement at affirmation")
        rows.append({
            "c": c, "stem": d["stem"], "relation": rel,
            "signature_s": s, "signature_o": o, "signature_k": k,
            "signature_m": m, "signature_evidence": ev,
            "phase_behaviour": phase, "example": example,
            "name_judgement": judgement,
            "signature_status": "defined-proposed",
        })
        print(c, d["stem"], d["proposed_v1_name"], results)
    fields = list(rows[0])
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    print("rows", len(rows), "written", OUT.name)


if __name__ == "__main__":
    main()
