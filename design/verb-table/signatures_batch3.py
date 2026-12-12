#!/usr/bin/env python3
"""Verb semantic signatures, stem batch 3 (c 64-95).

Batch definition: stems ENROLMENT (in), NOTATION (is), SHARING
(may), MESSAGE (to) at F=1 reported, S=0 record class: every
relation x M x O x D, the complete reported record-class cube.

F is derived, not chosen: F=1 iff src extra present (v0.1c 13.2,
d-040); absent src refused 701, src on an enacted position refused
500. Reported facts write the observed (obs) partition; enacted
facts write authoritative (auth) state; guards read auth
(v0.1c 13.8). Observation partition has no balance guard, bounded
by reported-not-owned labelling and separation from owned
balances (owner agreement 2026-12-12, FND-001). Examples name
alice as src, owner as recorder, so source and recorder differ.
Standing: draft working table, not affirmed Verb Table v1.
Writes signatures-batch3.csv; build_verb_table.py applies it.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from signatures_batch1 import Log, fact, setup, REL, stream  # noqa: E402

OUT = Path(__file__).parent / "signatures-batch3.csv"

SRC = " + src extra required: source principal ref (701 absent)"

SIG = {
    "in": ("required: reported member ref", "required: boundary ref",
           "optional: member kind ref", "optional: location ref",
           "v0.1c 13.2 F derivation src, 13.8 membership effect in "
           "obs partition; kernel: src absent 701, absent o "
           "instant crashes KeyError (FND-047 shape), begin/sample "
           "accepted; reported membership does not enter auth "
           "members" + SRC),
    "is": ("required: reported bearer ref", "required: property ref",
           "optional: value kind ref", None,
           "v0.1c 13.2 F derivation src, 13.8 set/withdraw in obs "
           "register; kernel: src absent 701, o/k absent accepted "
           "degenerate, O=1 reported is authority-exempt in "
           "kernel guard (F=1 branch)" + SRC),
    "may": ("required: reported holder principal ref",
            "required: scope ref", "required: action list",
            "optional: limit steps (+unit extra)",
            "v0.1c 13.2 F derivation src, 13.7 authority, 13.8 "
            "grant effect; kernel: src absent 701, reported grant "
            "is appended live to the global grants list with no "
            "partition field (FND-051), o/k absent accepted "
            "degenerate" + SRC),
    "to": ("required: reported from book ref",
           "required: to book ref", "required: unit ref",
           "required: quantity steps >=1",
           "v0.1c 13.2 F derivation src, 8 units/steps, 13.8 "
           "posting/reserve in obs partition; kernel: src absent "
           "701, posting absent o/k/m refused 704, obs books have "
           "no balance guard (unfunded reported posting accepted, "
           "obs negative, auth unchanged), pending reported "
           "reserve is global and blocks enacted posting 703 "
           "(FND-051)" + SRC),
}


def reuse(L, carry, pos):
    return {r: ({"reg": L.reg(f"{pos}.0.{r}")}
                if isinstance(v, dict) and v.get("new") else v)
            for r, v in carry.items()}


def probe(c):
    F, S, M, O, R, D = (c >> 6 & 1, c >> 5 & 1, c >> 4 & 1,
                        c >> 3 & 1, c >> 1 & 3, c & 1)
    assert F == 1 and S == 0 and 64 <= c < 96
    rel = REL[R]
    base_c = c & ~1 & ~16
    src = lambda L: {"src": {"reg": L.alice}}  # noqa: E731
    L = Log(); carry, roles, _ = setup(L, rel, O)
    results = {}
    if D == 0:
        pos, out = L.add(fact(c, roles, carry, {"reg": L.owner},
                              extras=src(L)))
        results["instant"] = out
        example = (f"c{c} instant roles={roles} src=alice -> {out} "
                   f"(pos {pos})")
        L2 = Log(); carry2, roles2, _ = setup(L2, rel, O)
        pb, ob = L2.add(fact(c, roles2, carry2, {"reg": L2.owner},
                             phase="begin", extras=src(L2)))
        pe, oe = L2.add(fact(c, roles2, reuse(L2, carry2, pb),
                             {"reg": L2.owner}, phase="end",
                             extras=src(L2), links=L2.cites(pb)))
        results["begin"], results["end"] = ob, oe
        L3 = Log(); carry3, roles3, _ = setup(L3, rel, O)
        results["sample"] = L3.add(fact(c, roles3, carry3,
            {"reg": L3.owner}, phase="sample", extras=src(L3)))[1]
    else:
        pt, ot = L.add(fact(base_c, roles, carry, {"reg": L.owner},
                            extras=src(L)))
        assert ot == "accepted", (c, ot)
        pos, out = L.add(fact(c, roles, reuse(L, carry, pt),
                              {"reg": L.owner}, extras=src(L),
                              links=L.cites(pt)))
        results["instant"] = out
        example = (f"c{base_c} instant src=alice -> accepted "
                   f"(pos {pt}); c{c} instant cites {pt} -> {out} "
                   f"(pos {pos})")
        L2 = Log(); carry2, roles2, _ = setup(L2, rel, O)
        pt2, ot2 = L2.add(fact(base_c, roles2, carry2,
                               {"reg": L2.owner}, extras=src(L2)))
        assert ot2 == "accepted", (c, ot2)
        cb = reuse(L2, carry2, pt2)
        pb, ob = L2.add(fact(c, roles2, cb, {"reg": L2.owner},
                             phase="begin", extras=src(L2),
                             links=L2.cites(pt2)))
        pe, oe = L2.add(fact(c, roles2, cb, {"reg": L2.owner},
                             phase="end", extras=src(L2),
                             links=L2.cites(pb)))
        results["begin"], results["end"] = ob, oe
        L3 = Log(); carry3, roles3, _ = setup(L3, rel, O)
        pt3, _ = L3.add(fact(base_c, roles3, carry3,
                             {"reg": L3.owner}, extras=src(L3)))
        results["sample"] = L3.add(fact(c, roles3,
            reuse(L3, carry3, pt3), {"reg": L3.owner},
            phase="sample", extras=src(L3),
            links=L3.cites(pt3)))[1]
    phase = (f"instant {results['instant']}; begin {results['begin']}; "
             f"end {results['end']}; sample {results['sample']}")
    if M and not D:
        phase += ("; M=1 instant/begin opens pending reported item "
                  "(begin kind pending, end citing it refused 603); "
                  "sample reading, no effect; pending to reserve "
                  "is global (FND-051)")
    elif M and D:
        phase += ("; M=1 D=1 unreachable in kernel probes: no cites "
                  "600, cites pending 602, cites committed 601 "
                  "settlement O-flip rule; example is refused verdict")
    elif D:
        phase += ("; D=1 requires cites to live reported "
                  "establishment, cross-frame undo refused 601; "
                  "begin in-progress no effect, end cites begin "
                  "applies undo in obs partition, sample reading "
                  "marks cited item undone")
    else:
        phase += ("; begin in-progress no effect, end cites begin "
                  "same c applies in obs partition, sample reading "
                  "no posting/effect")
    return example, phase, results


def kern(L):
    return stream.replay_kernel(L.data, L.policy)[1]


def extra_probes():
    """F-specific shapes asserted, printed, logged as findings."""
    out = {}
    for c in (64, 66, 68, 70):
        rel = REL[c >> 1 & 3]
        L = Log(); carry, roles, _ = setup(L, rel, 0)
        out[f"src-absent-c{c}"] = L.add(
            fact(c, roles, carry, {"reg": L.owner}))[1]
    L = Log(); carry, roles, _ = setup(L, "is", 0)
    out["src-on-enacted-c2"] = L.add(fact(2, roles, carry,
        {"reg": L.owner}, extras={"src": {"reg": L.alice}}))[1]
    L = Log(); carry, roles, _ = setup(L, "is", 0)
    out["src-eq-rec-c66"] = L.add(fact(66, roles, carry,
        {"reg": L.owner}, extras={"src": {"reg": L.owner}}))[1]
    L = Log(); carry, roles, _ = setup(L, "is", 0)
    out["src-new-principal-c66"] = L.add(fact(66, roles, carry,
        {"reg": L.owner},
        extras={"src": {"new": True, "kind": 0}}))[1]
    # Obs partition separation: unfunded reported posting.
    L = Log()
    _, o = L.add(fact(70, "sokm",
        {"s": {"new": True, "kind": 4}, "o": {"new": True, "kind": 4},
         "k": {"new": True, "kind": 6}, "m": {"steps": 500}},
        {"reg": L.owner},
        extras={"src": {"reg": L.alice}, "step": 2}))
    k = kern(L)
    out["obs-to-unfunded"] = o
    out["obs-to-balances"] = (sorted(k.books["obs"].values()),
                              dict(k.books["auth"]))
    assert o == "accepted" and not k.books["auth"]
    assert sorted(k.books["obs"].values()) == [-500, 500]
    # Reported is/in write obs only.
    L = Log(); carry, roles, _ = setup(L, "is", 0)
    L.add(fact(66, roles, carry, {"reg": L.owner},
               extras={"src": {"reg": L.alice}}))
    out["reported-is-partitions"] = (len(kern(L).reg["obs"]),
                                     len(kern(L).reg["auth"]))
    # Reported grant is live in the global grants list.
    L = Log(); carry, roles, _ = setup(L, "may", 1)
    _, o = L.add(fact(76, roles, carry, {"reg": L.owner},
                      extras={"src": {"reg": L.alice}}))
    grants = kern(L).grants
    out["reported-may-grant"] = (o, len(grants),
                                 grants[0]["live"] if grants else None)
    assert o == "accepted" and grants and grants[0]["live"]
    # Reported pending reserve blocks enacted posting.
    L = Log(); carry, roles, _ = setup(L, "to", 0)
    carry = dict(carry); carry["m"] = {"steps": 995}
    out["reported-pending-reserve995"] = L.add(fact(86, roles, carry,
        {"reg": L.owner}, extras={"src": {"reg": L.alice}}))[1]
    carry["m"] = {"steps": 10}
    out["enacted-to10-after-reported-reserve"] = L.add(
        fact(6, roles, carry, {"reg": L.owner}))[1]
    assert out["enacted-to10-after-reported-reserve"] == "refused 703"
    # Cross-frame undo refused both ways.
    for base, undo, ex in ((2, 67, True), (66, 3, False)):
        L = Log(); carry, roles, _ = setup(L, "is", 0)
        pt, _ = L.add(fact(base, roles, carry, {"reg": L.owner},
                           extras={"src": {"reg": L.alice}}
                           if base == 66 else None))
        out[f"cross-frame-undo-c{undo}"] = L.add(fact(undo, roles,
            reuse(L, carry, pt), {"reg": L.owner},
            extras={"src": {"reg": L.alice}} if ex else None,
            links=L.cites(pt)))[1]
    # Records link: enacted copy of reported posting posts in auth.
    L = Log(); carry, roles, _ = setup(L, "to", 0)
    pt, _ = L.add(fact(70, roles, carry, {"reg": L.owner},
                       extras={"src": {"reg": L.alice}}))
    links = [{"kind": "records", "path": f"{pt}.0",
              "back": L.cur() + 1 - pt}]
    out["records-enacted-c6"] = L.add(
        fact(6, roles, carry, {"reg": L.owner}, links=links))[1]
    print("extra probes", out)
    return out


def main():
    draft = {int(r["c"]): r for r in csv.DictReader(
        open(Path(__file__).parent / "verb-table-draft.csv"))}
    rows = []
    for c in range(64, 96):
        rel = REL[c >> 1 & 3]
        D = c & 1
        s, o, k, m, ev = SIG[rel]
        if rel == "is":
            m = ("optional: value ignored on withdraw" if D
                 else "required: typed value")
        example, phase, results = probe(c)
        d = draft[c]
        if d["agreement"] == "disagree":
            judgement = (f"retain attempt2 {d['attempt2_name']} as "
                         f"draft base over attempt1 "
                         f"{d['attempt1_name']}; contested, owner "
                         f"judgement at affirmation")
        elif d["agreement"] == "agree":
            judgement = f"attempts agree {d['attempt2_name']}; retain"
        else:
            judgement = (f"attempt1 open; attempt2 "
                         f"{d['attempt2_name']} draft base; owner "
                         f"judgement at affirmation")
        rows.append({
            "c": c, "stem": d["stem"], "relation": rel,
            "signature_s": s, "signature_o": o, "signature_k": k,
            "signature_m": m, "signature_evidence": ev,
            "phase_behaviour": phase, "example": example,
            "name_judgement": judgement,
            "signature_status": "defined-proposed",
        })
        print(c, d["stem"], d["proposed_v1_name"], results)
    extra_probes()
    fields = list(rows[0])
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader(); w.writerows(rows)
    print("rows", len(rows), "written", OUT.name)


if __name__ == "__main__":
    main()
