"""Earn-its-bit for O over ALL 64 coordinate pairs (F, S, M, R, D with O stripped), non-root actor, v0.1c kernel.

Standard library only. Run from the repo root: python3 -I experiments/generator-phase/earn_o64.py [--json]

The 64 pairs are the positions with O removed: 2 (F) x 2 (S) x 2 (M) x 4 (R) x 2 (D). Earlier labs measured 28 of them:
  slice 1 (in, is at D=0, every F S M): 16 pairs      slice 2 (may, to at D=0, F M, S=0; undo F=0 S=0 M=0): 12 pairs
This lab runs the other 36 and restates the 28, so every pair has a row and a source:
  M=1 with D=1          (8)  undo of a pending item
  S=1 with may or to    (16) a resource subject for a relation whose subject is never a resource
  S=1 undo of in, is    (8)
  F=1 undo S=0 M=0      (4)  reported undo
For each pair the twins are O=0 (the actor owns the subject), O=1 with no grant, and O=1 under a grant naming the cell.
"Earned at the act" means the verdict differs between the O=0 and the O=1 no-grant twins. A pair whose baseline twin is not
accepted has no valid comparison; it is reported as what it is (both refused, with the code), never as agreement.
The kernel is the unchanged v0.1c (variant A, which is v0.1c's own in-act rule); the adopted in-rule C would change `in`
(see FND-114) and is not applied here.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import in_matrix as im  # noqa: E402
import earn_its_bit_kernel as eb  # noqa: E402
import earn_slice2 as s2  # noqa: E402

REL = eb.REL
KIND_ITEM, KIND_THING, KIND_BOUNDARY, KIND_BOOK = eb.KIND_ITEM, eb.KIND_THING, eb.KIND_BOUNDARY, s2.KIND_BOOK
fact, cell = eb.fact, eb.cell


def world_items():
    """The slice-2 world plus an item-class subject owned by P and by Q (a resource, so S=1 is derivable)."""
    w = s2.world()
    for who in ("P", "Q"):
        # born by an `is` so the item is not yet in any boundary (an `in` would place it, and a second place is refused 702)
        pos, out = w.add(fact(cell(0, 1, 0, 1, 0, 0), "som", {"s": {"new": True, "kind": KIND_ITEM}, "o": {"new": True, "kind": KIND_THING},
                                                              "m": {"str": "v"}}, {"reg": w.ids[who]}))
        assert out == "accepted", ("item", who, out)
        w.ids[f"I{who}"] = w.reg(f"{pos}.0.s")
    # fund each item from a root book, so an item can be the source of a `to` (a resource subject with a balance: S derives to 1)
    pos, out = w.add(fact(6, "sokm", {"s": {"new": True, "kind": 11}, "o": {"new": True, "kind": KIND_BOOK}, "k": {"new": True, "kind": 6},
                                      "m": {"steps": 1000}}, {"reg": w.boss}, extras={"step": 2}))
    assert out == "accepted", ("root book", out)
    root_book, w.item_unit = w.reg(f"{pos}.0.o"), w.reg(f"{pos}.0.k")
    for who in ("P", "Q"):
        pos, out = w.add(fact(cell(0, 0, 0, 3, 0, 0), "sokm", {"s": {"reg": root_book}, "o": {"reg": w.ids[f"I{who}"]}, "k": {"reg": w.item_unit},
                                                              "m": {"steps": 100}}, {"reg": w.boss}))
        assert out == "accepted", ("fund item", who, out)
    return w


def target_and_undo(w, rel, F, S, M, O, maker_actor=None):
    """Create the target (D=0) and return (the undo fact D=1, target position, authority target, c). O=0: P made it on its own
    subject. O=1: the root made it on Q's subject, so the undo carries the same O bit (a continuation cannot change O: 601)."""
    maker = maker_actor or ("P" if O == 0 else "boss")
    owner = "P" if O == 0 else "Q"
    R = REL.index(rel)
    c0 = cell(F, S, M, R, 0, O)
    ex = {"src": {"reg": w.boss}} if F else None
    x = w.ids[owner]
    if rel == "in":
        if S:
            s = {"reg": w.ids[f"I{owner}"]} if O else {"new": True, "kind": KIND_ITEM}
            carry, roles = {"s": s, "o": {"new": True, "kind": KIND_BOUNDARY}}, "so"
            if not O:
                carry["m"], roles = {"new": True, "kind": KIND_THING}, "som"
        else:
            s = {"reg": w.ids[f"M{owner}"]} if O else {"new": True, "kind": KIND_THING}
            o = {"reg": w.ids[f"N{owner}"]} if O == 0 else {"new": True, "kind": KIND_BOUNDARY}
            carry, roles = {"s": s, "o": o}, "so"
    elif rel == "is":
        s = ({"reg": w.ids[f"I{owner}"]} if S else {"reg": w.ids[f"M{owner}"]}) if O else {"new": True, "kind": KIND_ITEM if S else KIND_THING}
        carry, roles = {"s": s, "o": {"new": True, "kind": KIND_THING}, "m": {"str": "v"}}, "som"
    elif rel == "may":
        carry, roles = {"s": {"reg": w.ids[f"I{owner}"] if S else x}, "o": {"new": True, "kind": KIND_BOUNDARY}, "k": ["record"]}, "sok"
    else:
        if S:
            carry, roles = {"s": {"reg": w.ids[f"I{owner}"]}, "o": {"new": True, "kind": KIND_BOOK}, "k": {"reg": w.item_unit}, "m": {"steps": 10}}, "sokm"
        else:
            book, unit = w.books[owner]
            carry, roles = {"s": {"reg": book}, "o": {"new": True, "kind": KIND_BOOK}, "k": {"reg": unit}, "m": {"steps": 10}}, "sokm"
    pos, out = w.add(fact(c0, roles, carry, {"reg": w.ids[maker]}, extras=ex))
    if out != "accepted":
        raise RuntimeError(f"target not accepted: {out}")
    regs = {r: ({"reg": w.reg(f"{pos}.0.{r}")} if isinstance(v, dict) and v.get("new") else v) for r, v in carry.items()}
    c = cell(F, S, M, R, 1, O)
    f = fact(c, roles, regs, {"reg": w.ids["P"]}, extras=ex)
    target = regs["o"]["reg"] if rel == "in" else regs["s"]["reg"]
    return f, pos, target, c


def act_d0_any(w, rel, F, S, M, O):
    """A D=0 act at (F, S, M, R) for twin O, with the stored S as asked (S=1 on may or to is not derivable)."""
    R = REL.index(rel)
    c = cell(F, S, M, R, 0, O)
    if S and rel in ("may", "to"):
        owner = "Q" if O else "P"
        item = w.ids[f"I{owner}"]
        extras = {"src": {"reg": w.boss}} if F else None
        if rel == "may":
            f = fact(c, "sok", {"s": {"reg": item}, "o": {"new": True, "kind": KIND_BOUNDARY}, "k": ["record"]}, {"reg": w.ids["P"]}, extras=extras)
        else:
            f = fact(c, "sokm", {"s": {"reg": item}, "o": {"new": True, "kind": KIND_BOOK}, "k": {"reg": w.item_unit}, "m": {"steps": 10}},
                     {"reg": w.ids["P"]}, extras=extras)
        return f, item, c
    f, target, _ = s2.act_d0(w, rel, F, M, O)
    f = dict(f, c=c)
    return f, target, c


def twins_slice1(rel, F, S, M):
    """in and is at D=0: the slice-1 runner. For `in` authority is over the boundary, so the O=1 twins use the actor's own boundary."""
    out = {}
    if rel == "is":
        out["O0_own"] = eb.run_one(rel, F, S, M, 0, "own")["verdict"]
        out["O1_no_grant"] = eb.run_one(rel, F, S, M, 1, "none")["verdict"]
        out["O1_grant"] = eb.run_one(rel, F, S, M, 1, "grant")["verdict"]
    else:
        out["O0_own"] = eb.run_one(rel, F, S, M, 0, "own")["verdict"]
        out["O1_no_grant"] = eb.run_one(rel, F, S, M, 1, "own")["verdict"]
        out["O1_grant"] = eb.run_one(rel, F, S, M, 1, "boundary-root-grant")["verdict"]
    for k in list(out):
        out[k + "_legal"], out[k + "_why"] = None, "slice-1 runner reports the kernel verdict only"
    return out


def twins(rel, F, S, M, D):
    if D == 0 and rel in ("in", "is"):
        return twins_slice1(rel, F, S, M)
    out = {}
    for key, O, mode in (("O0_own", 0, "none"), ("O1_no_grant", 1, "none"), ("O1_grant", 1, "grant")):
        w = world_items()
        if D == 1:
            f, tpos, target, c = target_and_undo(w, rel, F, S, M, O)
            if mode == "grant" and target is not None:
                s2.grant_for(w, target, c)
            links = w.cites(tpos)
        else:
            f, target, c = act_d0_any(w, rel, F, S, M, O)
            if mode == "grant":
                s2.grant_for(w, target, c)
            links = None
        out[key], out[key + "_legal"], out[key + "_why"] = s2.verdict(w, f, links)
    return out


def classify(r):
    if r["O0_own"] != "accepted":
        if r["O0_own"] == r["O1_no_grant"]:
            return f"no valid comparison: both twins refused ({r['O0_own']}); the position is not a legal act here"
        return "baseline refused but twins differ"
    if r["O1_no_grant"] != r["O0_own"]:
        return "earned at the act (twins differ without a grant)"
    return "no consequence at the act (twins agree)"


def source_of(rel, F, S, M, D):
    if rel in ("in", "is") and D == 0:
        return "slice 1"
    if rel in ("may", "to") and D == 0 and S == 0:
        return "slice 2"
    if D == 1 and F == 0 and S == 0 and M == 0:
        return "slice 2"
    return "this lab"


def measure():
    rows = []
    for rel in REL:
        for F in (0, 1):
            for S in (0, 1):
                for M in (0, 1):
                    for D in (0, 1):
                        row = {"relation": rel, "F": F, "S": S, "M": M, "D": D, "c_O0": cell(F, S, M, REL.index(rel), D, 0),
                               "c_O1": cell(F, S, M, REL.index(rel), D, 1), "source": source_of(rel, F, S, M, D)}
                        try:
                            row.update(twins(rel, F, S, M, D))
                            row["classification"] = classify(row)
                        except Exception as exc:                                # a scaffold that cannot be built is reported, not hidden
                            if "target not accepted: refused 500" in str(exc):
                                row["classification"] = ("no valid comparison: the D=0 target at this position is refused 500 (S does not derive), "
                                                         "so no undo of it can exist")
                            else:
                                row["classification"] = f"no scaffold: {type(exc).__name__}: {str(exc)[:90]}"
                        rows.append(row)
    return rows


def summary(rows):
    groups = {}
    for r in rows:
        c = r["classification"]
        key = "no valid comparison" if c.startswith("no valid comparison") else ("no scaffold" if c.startswith("no scaffold") else c.split(" (")[0])
        groups.setdefault(key, []).append(r)
    return {k: len(v) for k, v in groups.items()}


def s_witness():
    """S has no act-level consequence on a single act (axis_earn: 0 differences). Its consequence is across two acts: a resource
    (S=1) is in one place only (702); a record (S=0) may be placed twice. Executed on the kernel, same actor, same two boundaries."""
    out = {}
    for label, S, subj in (("S=1, an item (a resource)", 1, "IP"), ("S=0, a thing (a record)", 0, "MP")):
        w = world_items()
        s_reg = w.ids[subj]
        verdicts = []
        for _ in range(2):
            c = cell(0, S, 0, 0, 0, 0)
            carry, roles = {"s": {"reg": s_reg}, "o": {"new": True, "kind": KIND_BOUNDARY}}, "so"
            pos, v = w.add(fact(c, roles, carry, {"reg": w.ids["P"]}))
            verdicts.append(v)
        out[label] = {"first placement": verdicts[0], "second placement, another boundary": verdicts[1]}
    return out


def dead_prediction(rows):
    """Positions the phase laws leave without any admitted event (phase_laws.py) against the pairs the kernel refused in both twins."""
    import phase_laws as pl
    _, trans = pl.admitted()
    admitted_md = {(co[1], co[2]) for (_, co) in trans}                 # (M, D) of every admitted event coordinate
    predicted = {(M, D) for M in (0, 1) for D in (0, 1)} - admitted_md
    measured = {(r["M"], r["D"]) for r in rows if r["classification"].startswith("no valid comparison")}
    all_invalid_pairs = [r for r in rows if (r["M"], r["D"]) in predicted]
    return {"(M, D) with no admitted event, from the phase laws": sorted(predicted),
            "(M, D) of the pairs refused in both twins, measured": sorted(measured),
            "pairs predicted dead": len(all_invalid_pairs),
            "pairs predicted dead and measured dead": sum(1 for r in all_invalid_pairs if r["classification"].startswith("no valid comparison")),
            "pairs measured dead but not predicted": sum(1 for r in rows if r["classification"].startswith("no valid comparison")
                                                         and (r["M"], r["D"]) not in predicted),
            "positions of the 128 that no accepted entry can occupy (predicted = measured)": 2 * len(all_invalid_pairs)}


def axis_earn(rows):
    """Does each bit-axis change the act-level verdict triple (O0 own, O1 no grant, O1 grant) between twin positions that differ in
    that axis only? A pair needs both positions comparable (not 'no valid comparison'). Coarse: deferred consequences do not count."""
    key = {(r["relation"], r["F"], r["S"], r["M"], r["D"]): r for r in rows}
    out = {}
    for axis in ("F", "S", "M", "D", "R1", "R0"):
        n = differ = same = invalid = 0
        for (rel, F, S, M, D), r in key.items():
            R = REL.index(rel)
            bit = {"F": F, "S": S, "M": M, "D": D, "R1": R >> 1 & 1, "R0": R & 1}[axis]
            if bit:
                continue
            if axis in ("R1", "R0"):
                other_rel = REL[R | (2 if axis == "R1" else 1)]
                o = key[(other_rel, F, S, M, D)]
            else:
                o = key[(rel, F | (axis == "F"), S | (axis == "S"), M | (axis == "M"), D | (axis == "D"))]
            n += 1
            if r["classification"].startswith("no valid") or o["classification"].startswith("no valid"):
                invalid += 1
                continue
            t = lambda x: (x["O0_own"], x["O1_no_grant"], x["O1_grant"])    # noqa: E731
            if t(r) != t(o):
                differ += 1
            else:
                same += 1
        out[axis] = {"twin pairs": n, "not comparable": invalid, "comparable": n - invalid, "act-level verdicts differ": differ, "agree": same}
    return out


if __name__ == "__main__":
    rows = measure()
    if "--json" in sys.argv:
        print(json.dumps({"summary": summary(rows), "dead positions": dead_prediction(rows), "axis earn at the act": axis_earn(rows), "S witness (two acts)": s_witness(),
                          "rows": rows}, indent=1, sort_keys=True, default=str))
    else:
        for r in rows:
            print(f"{r['relation']:3} D{r['D']} F{r['F']} S{r['S']} M{r['M']}  [{r['source']:9}] "
                  f"{r.get('O0_own', '-'):12} {r.get('O1_no_grant', '-'):12} {r.get('O1_grant', '-'):12} {r['classification']}")
        print(len(rows), "positions;", summary(rows))
        print("dead positions:", dead_prediction(rows))
        print("axis earn at the act:", axis_earn(rows))
        print("S witness:", s_witness())
