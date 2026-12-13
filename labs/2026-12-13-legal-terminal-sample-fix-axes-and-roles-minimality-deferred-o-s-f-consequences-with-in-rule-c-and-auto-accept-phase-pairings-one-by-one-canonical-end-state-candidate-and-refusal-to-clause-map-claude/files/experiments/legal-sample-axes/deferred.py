"""Item 3: what O, S and F do beyond the single act, in-rule C, and the auto-acceptance grant (scope and revocation).

Standard library only. Run from the repo root: python3 -I experiments/legal-sample-axes/deferred.py [--json]

Parts (all on the unchanged v0.1c kernel unless it says variant C, the patched kernel of the in-rule lab; v0.1c is evidence, not oracle):
 A. O at settlement. The 12 pending (M=1, D=0) pairs had no consequence at the act. Here the actor settles each pending item; the O twins
    (O=0 own subject; O=1 no grant; O=1 under a grant naming the settlement cell) are compared.
 B. in-rule C (adopted d-110): the matrix of the in-rule lab re-run: O twins of an `in` act under A (v0.1c), B and C.
 C. F beyond the act: forged or lost-src entries (variant a, stored and checked, kept by d-111) against the derived variants.
 D. S beyond the act: a second placement of the same subject, enacted and reported (the S witness of earn_o64, with F).
 E. Auto-acceptance grant, as the existing grant machinery already supports it. Not adopted as a mechanism (in-rule-c-adopted note); this
    measures what an ordinary `may` grant over the member does under C: a standing grant removes the per-act prompt; uses bound it;
    revocation: a completed admission stands, a later admission is refused; for a pending admission the grant must name BOTH cells
    (the pending one and the settling one) and a revocation between them is tested.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import in_matrix as im  # noqa: E402
import earn_its_bit_kernel as eb  # noqa: E402
import earn_o64 as eo  # noqa: E402
import earn_slice2 as s2  # noqa: E402
import fbit_attacks as fa  # noqa: E402
import axes_minimal as am  # noqa: E402

REL = eb.REL
fact, cell = eb.fact, eb.cell


# ---- A. O at settlement -------------------------------------------------------------------------------
def settlement_twins(rel, F, S):
    out = {}
    for key, O, mode in (("O0_own", 0, "none"), ("O1_no_grant", 1, "none"), ("O1_grant", 1, "grant")):
        w = eo.world_items()
        f, tpos, target, c = eo.target_and_undo(w, rel, F, S, 1, O, maker_actor="P")      # P makes the pending item and P settles it
        cs = cell(F, S, 0, REL.index(rel), 0, O)
        f = dict(f, c=cs)
        if mode == "grant" and target is not None:
            s2.grant_for(w, target, cs)
        out[key] = s2.verdict(w, f, w.cites(tpos))[0]
    return out


def settlement_table():
    rows = []
    for rel in REL:
        for F in (0, 1):
            for S in (0, 1):
                row = {"relation": rel, "F": F, "S": S}
                try:
                    row.update(settlement_twins(rel, F, S))
                    if row["O0_own"] != "accepted":
                        row["classification"] = f"no valid comparison: the baseline settlement is {row['O0_own']}"
                    elif row["O1_no_grant"] != row["O0_own"]:
                        row["classification"] = "earned at settlement (twins differ without a grant)"
                    else:
                        row["classification"] = "no consequence at settlement (twins agree)"
                except Exception as exc:
                    row["classification"] = f"no scaffold: {type(exc).__name__}: {str(exc)[:80]}"
                rows.append(row)
    return rows


# ---- B. in-rule C evidence ------------------------------------------------------------------------------
def inrule_c():
    import inrule_report as ir
    t = ir.tables()
    keep = {}
    for k in ("t1_vs_v01c", "t2_o_twins"):
        v = t.get(k, {})
        keep[k] = {kk: (vv if not isinstance(vv, dict) else {a: b for a, b in vv.items() if a != "where"}) for kk, vv in v.items()}
    return keep


# ---- C. F beyond the act -----------------------------------------------------------------------------------
def f_beyond():
    kernel_rows, board_rows = fa.run_all()
    keep = []
    for r in kernel_rows:
        keep.append({"scenario": r["scenario"], "a (stored and checked)": r["a"], "b or c (derived or dropped)": r["b"]})
    return {"kernel scenarios": keep, "board cases": [{k: r[k] for k in ("case", "a", "b")} for r in board_rows]}


# ---- D. S beyond the act -----------------------------------------------------------------------------------
def s_beyond():
    out = {}
    for F in (0, 1):
        for S in (0, 1):
            sig = am.repeat_signature(F, S)
            out[f"F{F} S{S}: second placement of the same subject in another boundary"] = {"verdict": sig[0], "effect parts changed": list(sig[1])}
    return out


# ---- E. auto-acceptance grant ----------------------------------------------------------------------------------
def admit(w, member, boundary, M, rec="P"):
    """P places Q's member in P's own boundary: the O=1 `in` act (c names the cell)."""
    c = cell(0, 0, M, 0, 0, 1)
    return fact(c, "so", {"s": {"reg": member}, "o": {"reg": boundary}}, {"reg": w.ids[rec]}), c


def consent_grant(w, holder, member, cells, uses):
    pos, out = w.add(fact(cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": w.ids[holder]}, "o": {"reg": member}, "k": list(cells)},
                          {"reg": w.boss}, extras={"uses": uses}))
    assert out == "accepted", out
    return pos


def revoke(w, holder, member, cells, gpos):
    return w.add(fact(cell(0, 0, 0, 2, 1, 1), "sok", {"s": {"reg": w.ids[holder]}, "o": {"reg": member}, "k": list(cells)}, {"reg": w.boss}),
                 links=w.cites(gpos))


def new_boundary(w):
    pos, out = w.add(fact(cell(0, 0, 0, 0, 0, 0), "so", {"s": {"new": True, "kind": eb.KIND_THING}, "o": {"new": True, "kind": eb.KIND_BOUNDARY}},
                          {"reg": w.ids["P"]}))
    assert out == "accepted", out
    return w.reg(f"{pos}.0.o")


def members_of(w, member):
    k = am.kernel_of(w)
    return sorted(k.members["auth"].get(member, {}))


def auto_accept():
    out = {}
    j = lambda w, f, links=None: (lambda r: r["verdict"])(im.judge(w, f, "C", links))      # noqa: E731
    jA = lambda w, f, links=None: (lambda r: r["verdict"])(im.judge(w, f, "A", links))     # noqa: E731
    # 1. no consent: v0.1c (A) lets the boundary owner admit a foreign member; C refuses
    w = s2.world()
    MQ, BP = w.ids["MQ"], w.ids["BP"]
    f, c = admit(w, MQ, BP, 0)
    out["1 no consent held: A (v0.1c) / C"] = [jA(w, f), j(w, f)]
    # 2. a standing grant bounded by uses
    w = s2.world()
    MQ, BP = w.ids["MQ"], w.ids["BP"]
    BP2 = new_boundary(w)
    f, c = admit(w, MQ, BP, 0)
    consent_grant(w, "P", MQ, [c], uses=1)
    first = j(w, f)
    w.add(f)
    f2, _ = admit(w, MQ, BP2, 0)
    out["2 grant with uses=1: first admission / second admission (C)"] = [first, j(w, f2)]
    # 3. revocation: a completed admission stands; a later admission is refused
    w = s2.world()
    MQ, BP = w.ids["MQ"], w.ids["BP"]
    BP2 = new_boundary(w)
    f, c = admit(w, MQ, BP, 0)
    g = consent_grant(w, "P", MQ, [c], uses=5)
    pos, ok = w.add(f)
    before = members_of(w, MQ)
    rpos, rout = revoke(w, "P", MQ, [c], g)
    after = members_of(w, MQ)
    f2, _ = admit(w, MQ, BP2, 0)
    out["3 completed admission, then revoke, then another admission"] = {
        "admission (C)": ok, "revocation": rout, "member's boundaries before revoke": len(before), "after revoke": len(after),
        "completed admission stands": len(after) >= len(before), "later admission (C)": j(w, f2)}
    # 4. pending admission and the settling cell: the grant must name both; revoke between them
    res = {}
    for label, names_settle, do_revoke in (("grant names the pending cell only, no revoke", False, False),
                                           ("grant names pending and settling cells, no revoke", True, False),
                                           ("grant names both, revoked between request and settlement", True, True)):
        w = s2.world()
        MQ, BP = w.ids["MQ"], w.ids["BP"]
        fp, cp = admit(w, MQ, BP, 1)
        cs = cell(0, 0, 0, 0, 0, 1)
        g = consent_grant(w, "P", MQ, [cp] + ([cs] if names_settle else []), uses=5)
        v_pend = j(w, fp)
        ppos, pout = w.add(fp)
        if do_revoke:
            revoke(w, "P", MQ, [cp] + [cs], g)
        fs = fact(cs, "so", {"s": {"reg": MQ}, "o": {"reg": BP}}, {"reg": w.ids["P"]})
        res[label] = {"pending request (C)": v_pend, "settlement (C)": j(w, fs, w.cites(ppos))}
    out["4 pending admission and its settlement"] = res
    out["scope the existing grant can express"] = ["holder", "over (the member)", "the act cells it names", "uses", "validity window (alpha 6.4, not exercised here)",
                                                    "delegation chain"]
    out["scope it cannot express (design questions of the in-rule-C note)"] = ["counterparty", "kind of member", "expiry of a REQUEST", "rate limit", "provenance label for the Reader"]
    return out


def run():
    return {"A: O at settlement (pending pairs)": settlement_table(), "B: in-rule C (the in-rule lab's matrix, re-run)": inrule_c(),
            "C: F beyond the act": f_beyond(), "D: S beyond the act": s_beyond(), "E: auto-acceptance, as ordinary grants": auto_accept()}


if __name__ == "__main__":
    res = run()
    if "--json" in sys.argv:
        print(json.dumps(res, indent=1, default=str))
    else:
        for k, v in res.items():
            print(f"\n== {k}")
            print(json.dumps(v, indent=1, default=str))
