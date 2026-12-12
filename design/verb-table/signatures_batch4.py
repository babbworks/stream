#!/usr/bin/env python3
"""Verb semantic signatures, stem batch 4 (c 96-127), final cube.

Batch definition: stems PRESENCE (in), PROGRESS (is), ACCESS
(may), MOVEMENT (to) at F=1 reported, S=1 resource class: every
relation x M x O x D, the complete reported resource-class cube.
With batches 1-3 this completes 128/128 defined-proposed
signatures, if the evidence supports it per row.

F derived: F=1 iff src extra present (v0.1c 13.2, d-040); absent
src refused 701. S derived: S=1 iff class(kind(s)) = resource
(13.2); examples pre-birth a resource subject owned by owner
(O=0) or alice (O=1), except `to`, whose from-book is funded as
a resource-kind book. Examples name alice as src, owner as
recorder. Reported facts write the obs partition, but reported
grants and reserves leak into authoritative state (FND-051);
batch 4 re-probes that leak in the resource cube and the
resource one-place guard (702, d-056) in the obs partition.
Position 117 is unlabeled in both naming attempts; judgement
recorded per row, no name invented.
Standing: draft working table, not affirmed Verb Table v1.
Writes signatures-batch4.csv; build_verb_table.py applies it.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from signatures_batch1 import Log, fact, REL, stream  # noqa: E402
from signatures_batch2 import setup  # noqa: E402

OUT = Path(__file__).parent / "signatures-batch4.csv"

SRC = " + src extra required: source principal ref (701 absent)"

SIG = {
    "in": ("required: reported resource member ref "
           "(kind class resource)", "required: place/boundary ref",
           "optional: member kind ref", "optional: location ref",
           "v0.1c 13.2 F/S derivation, 13.8 membership effect in "
           "obs partition, d-056 one-place 702; kernel: src "
           "absent 701, absent o instant crashes KeyError "
           "(FND-047 shape), reported second place probed in "
           "extra_probes" + SRC),
    "is": ("required: reported resource bearer ref "
           "(kind class resource)", "required: property ref",
           "optional: value kind ref", None,
           "v0.1c 13.2 F/S derivation, 13.8 set/withdraw in obs "
           "register; kernel: src absent 701, record-class "
           "subject refused 500, o/k absent accepted degenerate"
           + SRC),
    "may": ("required: reported resource holder ref "
            "(kind class resource)", "required: scope ref",
            "required: action list",
            "optional: limit steps (+unit extra)",
            "v0.1c 13.2 F/S derivation, 13.7 authority, 13.8 "
            "grant effect; kernel: src absent 701, reported "
            "grant appended live to global grants list no "
            "partition field (FND-051, re-probed resource cube), "
            "born holder derives O=1 (FND-048 shape)" + SRC),
    "to": ("required: reported resource from-book ref "
           "(kind class resource)", "required: to book ref",
           "required: unit ref", "required: quantity steps >=1",
           "v0.1c 13.2 F/S derivation, 8 units/steps, 13.8 "
           "posting/reserve in obs partition; kernel: src "
           "absent 701, posting absent o/k/m refused 704, obs "
           "books no balance guard, reported pending reserve "
           "global blocks enacted posting 703 (FND-051, "
           "re-probed resource cube)" + SRC),
}


def reuse(L, carry, pos):
    return {r: ({"reg": L.reg(f"{pos}.0.{r}")}
                if isinstance(v, dict) and v.get("new") else v)
            for r, v in carry.items()}


def probe(c):
    F, S, M, O, R, D = (c >> 6 & 1, c >> 5 & 1, c >> 4 & 1,
                        c >> 3 & 1, c >> 1 & 3, c & 1)
    assert F == 1 and S == 1 and 96 <= c < 128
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
    if rel == "in" and not M and not D:
        phase += "; resource one-place 702 scope in obs probed"
    return example, phase, results


def kern(L):
    return stream.replay_kernel(L.data, L.policy)[1]


def extra_probes():
    """F/S-specific shapes asserted, printed, logged as findings."""
    out = {}
    src = lambda L: {"src": {"reg": L.alice}}  # noqa: E731
    for c in (96, 98, 100, 102):
        rel = REL[c >> 1 & 3]
        L = Log(); carry, roles, _ = setup(L, rel, 0)
        out[f"src-absent-c{c}"] = L.add(
            fact(c, roles, carry, {"reg": L.owner}))[1]
    # Record-class subject in reported resource cube.
    L = Log()
    out["record-subject-c96"] = L.add(fact(96, "so",
        {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 1}},
        {"reg": L.owner}, extras=src(L)))[1]
    # Absent o instant crash shape, reported resource.
    L = Log(); carry, roles, _ = setup(L, "in", 0)
    try:
        out["absent-o-c96-instant"] = L.add(fact(96, "s",
            {"s": carry["s"]}, {"reg": L.owner}, extras=src(L)))[1]
    except KeyError as e:
        out["absent-o-c96-instant"] = f"CRASH KeyError {e}"
    # Resource one-place in obs partition: second boundary.
    for phase in ("instant", "begin", "sample"):
        L = Log(); carry, roles, _ = setup(L, "in", 0)
        p, o = L.add(fact(96, roles, carry, {"reg": L.owner},
                          extras=src(L)))
        assert o == "accepted", o
        out[f"reported-second-place-{phase}"] = L.add(fact(96, "so",
            {"s": carry["s"], "o": {"new": True, "kind": 1}},
            {"reg": L.owner}, phase=phase, extras=src(L)))[1]
        out[f"reported-same-boundary-{phase}"] = L.add(fact(96, "so",
            {"s": carry["s"], "o": {"reg": L.reg(f"{p}.0.o")}},
            {"reg": L.owner}, phase=phase, extras=src(L)))[1]
    L = Log(); carry, roles, _ = setup(L, "in", 0)
    L.add(fact(96, roles, carry, {"reg": L.owner}, extras=src(L)))
    out["reported-second-place-pending-c112"] = L.add(fact(112, "so",
        {"s": carry["s"], "o": {"new": True, "kind": 1}},
        {"reg": L.owner}, extras=src(L)))[1]
    # Enacted place then reported second place, and reverse.
    L = Log(); carry, roles, _ = setup(L, "in", 0)
    L.add(fact(32, roles, carry, {"reg": L.owner}))
    out["enacted-place-reported-second-c96"] = L.add(fact(96, "so",
        {"s": carry["s"], "o": {"new": True, "kind": 1}},
        {"reg": L.owner}, extras=src(L)))[1]
    L = Log(); carry, roles, _ = setup(L, "in", 0)
    L.add(fact(96, roles, carry, {"reg": L.owner}, extras=src(L)))
    out["reported-place-enacted-second-c32"] = L.add(fact(32, "so",
        {"s": carry["s"], "o": {"new": True, "kind": 1}},
        {"reg": L.owner}))[1]
    # Reported grant live in global grants, resource holder.
    L = Log(); carry, roles, _ = setup(L, "may", 1)
    _, o = L.add(fact(108, roles, carry, {"reg": L.owner},
                      extras=src(L)))
    grants = kern(L).grants
    out["reported-may-c108-grant"] = (o, len(grants),
                                      grants[0]["live"]
                                      if grants else None)
    # Reported pending reserve blocks enacted resource posting.
    L = Log(); carry, roles, _ = setup(L, "to", 0)
    carry = dict(carry); carry["m"] = {"steps": 995}
    out["reported-pending-reserve995-c118"] = L.add(
        fact(118, roles, carry, {"reg": L.owner},
             extras=src(L)))[1]
    carry["m"] = {"steps": 10}
    out["enacted-to10-c38-after-reported-reserve"] = L.add(
        fact(38, roles, carry, {"reg": L.owner}))[1]
    # Unfunded reported resource posting: obs only.
    L = Log()
    _, o = L.add(fact(102, "sokm",
        {"s": {"new": True, "kind": 7}, "o": {"new": True, "kind": 7},
         "k": {"new": True, "kind": 6}, "m": {"steps": 500}},
        {"reg": L.owner},
        extras={"src": {"reg": L.alice}, "step": 2}))
    k = kern(L)
    out["obs-to-c102-unfunded"] = o
    out["obs-to-c102-balances"] = (sorted(k.books["obs"].values()),
                                   dict(k.books["auth"]))
    # Cross-frame undo, resource cube.
    for base, undo, ex in ((34, 99, True), (98, 35, False)):
        L = Log(); carry, roles, _ = setup(L, "is", 0)
        pt, _ = L.add(fact(base, roles, carry, {"reg": L.owner},
                           extras=src(L) if base == 98 else None))
        out[f"cross-frame-undo-c{undo}"] = L.add(fact(undo, roles,
            reuse(L, carry, pt), {"reg": L.owner},
            extras=src(L) if ex else None,
            links=L.cites(pt)))[1]
    print("extra probes", out)
    return out


def main():
    draft = {int(r["c"]): r for r in csv.DictReader(
        open(Path(__file__).parent / "verb-table-draft.csv"))}
    rows = []
    for c in range(96, 128):
        rel = REL[c >> 1 & 3]
        D = c & 1
        s, o, k, m, ev = SIG[rel]
        if rel == "is":
            m = ("optional: value ignored on withdraw" if D
                 else "required: typed value")
        example, phase, results = probe(c)
        d = draft[c]
        if c == 117:
            judgement = ("both attempts unlabeled; ACCESS stem "
                         "pending reported own-access reversal, "
                         "M=1 D=1 unreachable shape; no name "
                         "invented, owner names it or carries it "
                         "explicitly open at affirmation")
        elif d["agreement"] == "disagree":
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
