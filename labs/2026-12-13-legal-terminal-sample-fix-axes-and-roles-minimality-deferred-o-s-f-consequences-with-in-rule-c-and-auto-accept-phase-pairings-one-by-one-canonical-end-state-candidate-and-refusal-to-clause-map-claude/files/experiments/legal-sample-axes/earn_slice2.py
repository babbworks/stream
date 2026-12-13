"""Slice 2 of the earn-its-bit measurement: may and to at D=0, and undo (D=1), with a NON-ROOT actor.

Standard library only. Run: python3 -I experiments/in-rule-variants/earn_slice2.py [--json]

Slice 1 (the earlier lab) covered in and is at D=0. This adds, on the unchanged v0.1c kernel (variant A):
  may, to  at D=0, F in {0,1}, M in {0,1}, S=0   (8 positions)
  in, is, may, to at D=1 (undo), F=0, S=0, M=0   (4 positions)
Not covered, stated: S=1 (resource-class subjects), reported undo, undo of a pending (M=1 D=1).
For each position the O twins are: O=0 (the actor owns the subject), O=1 with no grant, O=1 under a
grant naming the exact cell. "Earned at the act" means the verdict differs between the twins. Legal()
(variant A, which is v0.1c's rule) judges every act on the kernel's pre-state and is reported beside it.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import in_matrix as im  # noqa: E402
import earn_its_bit_kernel as eb  # noqa: E402

KIND_OUTSIDE, KIND_BOOK, KIND_UNIT = 11, 4, 6
fact, cell = eb.fact, eb.cell


def fund(w, who):
    """The root opens a book with a unit (v0.1c: only a root opens one, a non-root actor gets 705 on the outside subject),
    grants `who` a pull over it, and `who` moves part of it into a NEW book that `who` then owns."""
    pos, out = w.add(fact(6, "sokm", {"s": {"new": True, "kind": KIND_OUTSIDE}, "o": {"new": True, "kind": KIND_BOOK},
                                      "k": {"new": True, "kind": KIND_UNIT}, "m": {"steps": 1000}},
                          {"reg": w.boss}, extras={"step": 2}))
    if out != "accepted":
        return None, out
    root_book, unit = w.reg(f"{pos}.0.o"), w.reg(f"{pos}.0.k")
    c = cell(0, 0, 0, 3, 0, 1)
    im.grant(w, who, root_book, c)
    pos2, out = w.add(fact(c, "sokm", {"s": {"reg": root_book}, "o": {"new": True, "kind": KIND_BOOK}, "k": {"reg": unit},
                                       "m": {"steps": 500}}, {"reg": w.ids[who]}))
    if out != "accepted":
        return None, out
    return (w.reg(f"{pos2}.0.o"), unit), out


def world():
    w = im.build_world()
    w.books = {}
    for who in ("P", "Q"):
        b, out = fund(w, who)
        assert b is not None, (who, out)
        w.books[who] = b
    return w


def grant_for(w, over, c):
    im.grant(w, "P", over, c)


def act_d0(w, rel, F, M, O):
    """(fact, authority target for the O=1 grant)."""
    owner = "Q" if O else "P"
    c = cell(F, 0, M, eb.REL.index(rel), 0, O)
    extras = {"src": {"reg": w.boss}} if F else None
    if rel == "may":
        s = w.ids[owner]
        f = fact(c, "sok", {"s": {"reg": s}, "o": {"new": True, "kind": eb.KIND_BOUNDARY}, "k": ["record"]}, {"reg": w.ids["P"]}, extras=extras)
        return f, s, c
    book, unit = w.books[owner]
    f = fact(c, "sokm", {"s": {"reg": book}, "o": {"new": True, "kind": KIND_BOOK}, "k": {"reg": unit}, "m": {"steps": 10}},
             {"reg": w.ids["P"]}, extras=extras)
    return f, book, c


def act_d1(w, rel, O):
    """Create the target, then P undoes it. O=0: P made it on its own subject. O=1: the root made it on Q's subject,
    so the undo carries the same O bit (a continuation cannot change O: 601). Returns (fact, links, authority target, c)."""
    maker = "P" if O == 0 else "boss"
    owner = "P" if O == 0 else "Q"
    c0 = cell(0, 0, 0, eb.REL.index(rel), 0, O)
    x = w.ids[owner]
    if rel == "in":
        s = {"reg": w.ids[f"M{owner}"]} if O else {"new": True, "kind": eb.KIND_THING}
        o = {"reg": w.ids[f"N{owner}"]} if O == 0 else {"new": True, "kind": eb.KIND_BOUNDARY}
        carry, roles = {"s": s, "o": o}, "so"
    elif rel == "is":
        s = {"reg": w.ids[f"M{owner}"]} if O else {"new": True, "kind": eb.KIND_THING}
        carry, roles = {"s": s, "o": {"new": True, "kind": eb.KIND_THING}, "m": {"str": "v"}}, "som"
    elif rel == "may":
        carry, roles = {"s": {"reg": x}, "o": {"new": True, "kind": eb.KIND_BOUNDARY}, "k": ["record"]}, "sok"
    else:
        book, unit = w.books[owner]
        carry, roles = {"s": {"reg": book}, "o": {"new": True, "kind": KIND_BOOK}, "k": {"reg": unit}, "m": {"steps": 10}}, "sokm"
    pos, out = w.add(fact(c0, roles, carry, {"reg": w.ids[maker]}))
    assert out == "accepted", (rel, owner, maker, out)
    regs = {r: ({"reg": w.reg(f"{pos}.0.{r}")} if isinstance(v, dict) and v.get("new") else v) for r, v in carry.items()}
    c = cell(0, 0, 0, eb.REL.index(rel), 1, O)
    f = fact(c, roles, regs, {"reg": w.ids["P"]})
    target = regs["o"]["reg"] if rel == "in" else regs["s"]["reg"]       # in: authority is over the boundary
    return f, pos, target, c


def verdict(w, f, links=None):
    r = im.judge(w, f, "A", links=links)
    lg = r["legal"]
    return r["verdict"], (lg[0] if lg else None), r["reason"]


def measure():
    rows = []
    for rel in ("may", "to"):
        for F in (0, 1):
            for M in (0, 1):
                row = {"relation": rel, "D": 0, "F": F, "S": 0, "M": M}
                for key, O, mode in (("O0_own", 0, "none"), ("O1_no_grant", 1, "none"), ("O1_grant", 1, "grant")):
                    w = world()
                    f, target, c = act_d0(w, rel, F, M, O)
                    if mode == "grant":
                        grant_for(w, target, c)
                    row[key], row[key + "_legal"], row[key + "_why"] = verdict(w, f)
                rows.append(row)
    for rel in ("in", "is", "may", "to"):
        row = {"relation": rel, "D": 1, "F": 0, "S": 0, "M": 0}
        for key, O, mode in (("O0_own", 0, "none"), ("O1_no_grant", 1, "none"), ("O1_grant", 1, "grant")):
            w = world()
            f, tpos, target, c = act_d1(w, rel, O)
            if mode == "grant" and target is not None:
                grant_for(w, target, c)
            links = w.cites(tpos)           # distance computed after any grant entry, which sits between
            row[key], row[key + "_legal"], row[key + "_why"] = verdict(w, f, links)
        rows.append(row)
    return rows


def classify(r):
    if not r["O0_own"] == "accepted":
        return "baseline not accepted: twin comparison not valid"
    if r["O0_own"] != r["O1_no_grant"]:
        return "earned at the act (twins differ without a grant)"
    return "no consequence at the act (twins agree)"


if __name__ == "__main__":
    rows = measure()
    for r in rows:
        r["classification"] = classify(r)
    if "--json" in sys.argv:
        print(json.dumps(rows, indent=1, sort_keys=True))
    else:
        for r in rows:
            print(f"{r['relation']:3} D{r['D']} F{r['F']} M{r['M']}  O0 {r['O0_own']:12} O1 {r['O1_no_grant']:12} O1+grant {r['O1_grant']:12} legal(A) {r['O0_own_legal']}/{r['O1_no_grant_legal']}/{r['O1_grant_legal']}  {r['classification']}")
