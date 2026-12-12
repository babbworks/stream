#!/usr/bin/env python3
"""Verb semantic signatures, stem batch 2 (c 32-63).

Batch definition: stems OPERATION (in), SETTING (is), CLEARANCE
(may), SUPPLY (to) at F=0 enacted, S=1 resource class: every
relation x M x O x D, the complete enacted resource-class cube.

S is derived, not chosen: S=1 iff class(kind(s)) = resource
(v0.1c 13.2). Among seed kinds only ITEM (kind 7) is resource
class; a new kind born in a located `in` fact (m present) is
resource class. Examples therefore pre-birth a resource subject
owned by owner (O=0) or alice (O=1), except `to`, whose from-book
is funded as a resource-kind book. Evidence: v0.1c 13.2-13.8,
d-056 resource in one place, native kernel probes replayed here.
Standing: draft working table, not affirmed Verb Table v1.
Writes signatures-batch2.csv; build_verb_table.py applies it.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from signatures_batch1 import Log, fact, REL  # noqa: E402

OUT = Path(__file__).parent / "signatures-batch2.csv"

SIG = {
    "in": ("required: resource member ref (kind class resource)",
           "required: place/boundary ref",
           "optional: member kind ref", "optional: location ref",
           "v0.1c 13.2 S derivation, 13.4/13.6 resource in one place "
           "702, d-056; kernel: 702 only establishing instant/end "
           "M0 D0 into a different boundary; same boundary again "
           "accepted; begin/sample/pending second place accepted "
           "with no membership effect; absent o instant crashes "
           "KeyError (FND-047), begin/sample accepted"),
    "is": ("required: resource bearer ref (kind class resource)",
           "required: property ref", "optional: value kind ref", None,
           "v0.1c 13.2 S derivation, 13.8 set/withdraw; c34 also "
           "bookkeeping form when s is log and k kernel property "
           "(2.3.1); kernel: s absent 501, o/k absent accepted, "
           "record-class subject refused 500"),
    "may": ("required: resource holder ref (kind class resource)",
            "required: scope ref", "required: action list",
            "optional: limit steps (+unit extra)",
            "v0.1c 13.2 S derivation, 13.7 authority, 13.8 grant; "
            "kernel: holder born here is principal and owns itself, "
            "so born holder derives O=1 (c36 refused 500, c44 "
            "accepted); O=0 holder must pre-exist owned by actor; "
            "o/k absent accepted degenerate"),
    "to": ("required: resource from-book ref (kind class resource)",
           "required: to book ref", "required: unit ref",
           "required: quantity steps >=1",
           "v0.1c 13.2 S derivation, 8 units/steps, 13.8 posting/"
           "reserve; kernel: record-class book subject refused "
           "500, resource-kind funded book accepted; posting "
           "instant/end M0 absent o/k/m refused 704"),
}


def setup(L, rel, O):
    owner = L.alice if O else L.owner
    if rel == "to":
        pos, out = L.add(fact(6, "sokm",
            {"s": {"new": True, "kind": 11},
             "o": {"new": True, "kind": 7},
             "k": {"new": True, "kind": 6}, "m": {"steps": 1000}},
            {"reg": owner}, extras={"step": 2}))
        assert out == "accepted", out
        return ({"s": {"reg": L.reg(f"{pos}.0.o")},
                 "o": {"new": True, "kind": 4},
                 "k": {"reg": L.reg(f"{pos}.0.k")},
                 "m": {"steps": 10}}, "sokm", None)
    # Pre-birth resource item owned by `owner` via c34 is-fact
    # (actor = owner, so that fact itself derives O=0).
    pos, out = L.add(fact(34, "som",
        {"s": {"new": True, "kind": 7}, "o": {"new": True, "kind": 5},
         "m": {"str": "v"}}, {"reg": owner}))
    assert out == "accepted", out
    s = {"reg": L.reg(f"{pos}.0.s")}
    if rel == "in":
        return {"s": s, "o": {"new": True, "kind": 1}}, "so", None
    if rel == "is":
        return {"s": s, "o": {"new": True, "kind": 5},
                "m": {"str": "v"}}, "som", None
    return {"s": s, "o": {"new": True, "kind": 1},
            "k": ["record"]}, "sok", None


def reuse(L, carry, pos):
    return {r: ({"reg": L.reg(f"{pos}.0.{r}")}
                if isinstance(v, dict) and v.get("new") else v)
            for r, v in carry.items()}


def probe(c):
    F, S, M, O, R, D = (c >> 6 & 1, c >> 5 & 1, c >> 4 & 1,
                        c >> 3 & 1, c >> 1 & 3, c & 1)
    assert F == 0 and S == 1 and 32 <= c < 64
    rel = REL[R]
    base_c = c & ~1 & ~16
    L = Log(); carry, roles, extras = setup(L, rel, O)
    results = {}
    if D == 0:
        pos, out = L.add(fact(c, roles, carry, {"reg": L.owner},
                              extras=extras))
        results["instant"] = out
        example = f"c{c} instant roles={roles} -> {out} (pos {pos})"
        L2 = Log(); carry2, roles2, ex2 = setup(L2, rel, O)
        pb, ob = L2.add(fact(c, roles2, carry2, {"reg": L2.owner},
                             phase="begin", extras=ex2))
        pe, oe = L2.add(fact(c, roles2, reuse(L2, carry2, pb),
                             {"reg": L2.owner}, phase="end",
                             extras=ex2, links=L2.cites(pb)))
        results["begin"], results["end"] = ob, oe
        L3 = Log(); carry3, roles3, ex3 = setup(L3, rel, O)
        results["sample"] = L3.add(fact(c, roles3, carry3,
            {"reg": L3.owner}, phase="sample", extras=ex3))[1]
    else:
        pt, ot = L.add(fact(base_c, roles, carry, {"reg": L.owner},
                            extras=extras))
        assert ot == "accepted", (c, ot)
        pos, out = L.add(fact(c, roles, reuse(L, carry, pt),
                              {"reg": L.owner}, extras=extras,
                              links=L.cites(pt)))
        results["instant"] = out
        example = (f"c{base_c} instant -> accepted (pos {pt}); "
                   f"c{c} instant cites {pt} -> {out} (pos {pos})")
        L2 = Log(); carry2, roles2, ex2 = setup(L2, rel, O)
        pt2, ot2 = L2.add(fact(base_c, roles2, carry2,
                               {"reg": L2.owner}, extras=ex2))
        assert ot2 == "accepted", (c, ot2)
        cb = reuse(L2, carry2, pt2)
        pb, ob = L2.add(fact(c, roles2, cb, {"reg": L2.owner},
                             phase="begin", extras=ex2,
                             links=L2.cites(pt2)))
        pe, oe = L2.add(fact(c, roles2, cb, {"reg": L2.owner},
                             phase="end", extras=ex2,
                             links=L2.cites(pb)))
        results["begin"], results["end"] = ob, oe
        L3 = Log(); carry3, roles3, ex3 = setup(L3, rel, O)
        pt3, _ = L3.add(fact(base_c, roles3, carry3,
                             {"reg": L3.owner}, extras=ex3))
        results["sample"] = L3.add(fact(c, roles3,
            reuse(L3, carry3, pt3), {"reg": L3.owner},
            phase="sample", extras=ex3, links=L3.cites(pt3)))[1]
    phase = (f"instant {results['instant']}; begin {results['begin']}; "
             f"end {results['end']}; sample {results['sample']}")
    if M and not D:
        phase += ("; M=1 instant/begin opens pending item (begin kind "
                  "is pending, not in-progress, so end citing it "
                  "refused 603); sample reading, no effect")
    elif M and D:
        phase += ("; M=1 D=1 unreachable in kernel probes: no cites "
                  "600, cites pending 602, cites committed 601 "
                  "settlement O-flip rule; example is refused verdict")
    elif D:
        phase += ("; D=1 requires cites to live establishment; begin "
                  "in-progress no effect, end cites begin applies "
                  "undo, sample reading marks cited item undone")
    else:
        phase += ("; begin in-progress no effect, end cites begin "
                  "same c applies, sample reading no posting/effect")
    if rel == "in" and not M and not D:
        phase += "; resource one-place 702 guards establishing only"
    return example, phase, results


def extra_probes():
    """S-specific shapes asserted, printed, logged as findings."""
    out = {}
    # Resource in one place: second boundary by phase.
    for phase in ("instant", "begin", "sample"):
        L = Log(); carry, roles, _ = setup(L, "in", 0)
        p, o = L.add(fact(32, roles, carry, {"reg": L.owner}))
        assert o == "accepted"
        out[f"second-place-{phase}"] = L.add(fact(32, "so",
            {"s": carry["s"], "o": {"new": True, "kind": 1}},
            {"reg": L.owner}, phase=phase))[1]
        out[f"same-boundary-{phase}"] = L.add(fact(32, "so",
            {"s": carry["s"], "o": {"reg": L.reg(f"{p}.0.o")}},
            {"reg": L.owner}, phase=phase))[1]
    L = Log(); carry, roles, _ = setup(L, "in", 0)
    L.add(fact(32, roles, carry, {"reg": L.owner}))
    out["second-place-pending-c48"] = L.add(fact(48, "so",
        {"s": carry["s"], "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))[1]
    # Class derivation mismatches.
    L = Log(); out["record-subject-c32"] = L.add(fact(32, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))[1]
    L = Log(); out["may-born-holder-c36"] = L.add(fact(36, "sok",
        {"s": {"new": True, "kind": 7}, "o": {"new": True, "kind": 1},
         "k": ["record"]}, {"reg": L.owner}))[1]
    L = Log(); out["may-born-holder-c44"] = L.add(fact(44, "sok",
        {"s": {"new": True, "kind": 7}, "o": {"new": True, "kind": 1},
         "k": ["record"]}, {"reg": L.owner}))[1]
    # Absent o in instant crashes (also c0, correcting batch 1).
    for c, kind in ((0, 5), (32, 7)):
        L = Log()
        try:
            out[f"absent-o-c{c}-instant"] = L.add(fact(c, "s",
                {"s": {"new": True, "kind": kind}},
                {"reg": L.owner}))[1]
        except KeyError as e:
            out[f"absent-o-c{c}-instant"] = f"CRASH KeyError {e}"
    print("extra probes", out)
    return out


def main():
    draft = {int(r["c"]): r for r in csv.DictReader(
        open(Path(__file__).parent / "verb-table-draft.csv"))}
    rows = []
    for c in range(32, 64):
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
