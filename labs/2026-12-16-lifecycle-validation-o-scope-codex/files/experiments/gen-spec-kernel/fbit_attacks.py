"""Item 1, attack cases: forged or mismatched F under each F rule, run on the unchanged v0.1c kernel.

Standard library only. Run: python3 -I experiments/fbit-variants/fbit_attacks.py [--json]

How a variant is realised on the unchanged kernel. In variant a the entry is written as the author wrote it, with its
stored F bit, and v0.1c checks the bit against src (500, 701). In variants b and c the bit is either ignored (b) or does
not exist (c); either way the reader takes F from the stratum, which in v0.1c is "src present" (d-040). So the entry the
kernel sees has its bit rewritten to that derivation, and everything that follows is the real kernel's own behaviour.

Scenarios reuse the frame-fence builders (design/frame-fence/probes.py). 'forged' means the stored bit disagrees with src.
The board-stratum scenarios (a reported board, an enacted board) cannot run on v0.1c, which has one board: they run
through Legal() with the lab's board_stratum stand-in and are labelled so. Nothing here is adopted; each row is evidence.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "design/verb-table"))
import legal_core as lc  # noqa: E402
import fbit_classify as fc  # noqa: E402
from signatures_batch1 import Log as TwoRootLog, fact, setup, stream  # noqa: E402
import argparse  # noqa: E402

k01c = lc.k01c


class Log(TwoRootLog):
    """One root owner; alice is born as src principal (as in design/frame-fence/probes.py)."""

    def __init__(self):
        args = argparse.Namespace(log="fbit", root="owner", clock="ntp", time_unit="1s", tz="UTC", time=None, policy_document=None)
        p = stream.prepare_genesis(args)
        self.data, self.policy = p["data"], p["policy"]
        self.owner = self.reg("1.0.rec")
        self.log = self.reg("1.0.s")
        self.alice = None

    def birth_alice(self):
        pos, out = self.add(fact(66, "som", {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 5}, "m": {"str": "x"}},
                                 {"reg": self.owner}, extras={"src": {"new": True, "kind": 0}}))
        assert out == "accepted", out
        self.alice = self.reg(f"{pos}.0.src")
        return pos

    def kern(self):
        return stream.replay_kernel(self.data, self.policy)[1]


def src(L):
    return {"src": {"reg": L.alice}}


def link(kind, L, target):
    return [{"kind": kind, "path": f"{target}.0", "back": L.cur() + 1 - target}]


class Run:
    """One scenario under one variant: add() writes the entry as the variant's reader would see it."""

    def __init__(self, variant):
        self.v = variant
        self.L = Log()
        self.L.birth_alice()

    def add(self, c, roles, carry, rec, extras=None, links=None):
        c_seen = c if self.v == "a" else ((c & ~64) | (64 if extras and "src" in extras else 0))
        return self.L.add(fact(c_seen, roles, carry, rec, extras=extras, links=links))


def scen_reported_grant_forged_label(v):
    """A grant the author meant as REPORTED (c76) but that lost its src. Does it become live enacted authority?"""
    r = Run(v)
    L = r.L
    carry = {"s": {"reg": L.alice}, "o": {"reg": L.log}, "k": ["record"]}
    pg, og = r.add(76, "sok", carry, {"reg": L.owner})                      # reported label, no src: forged
    pa, oa = L.add(fact(2, "som", {"s": {"reg": L.alice}, "o": {"new": True, "kind": 5}, "m": {"str": "y"}}, {"reg": L.alice}))
    return {"grant": og, "alice's enacted act under it": oa, "live grants": len(L.kern().grants)}


def scen_reported_grant_honest(v):
    """Control: a reported grant with its src, then alice acts enacted under it."""
    r = Run(v)
    L = r.L
    carry = {"s": {"reg": L.alice}, "o": {"reg": L.log}, "k": ["record"]}
    pg, og = r.add(76, "sok", carry, {"reg": L.owner}, extras=src(L))
    pa, oa = L.add(fact(2, "som", {"s": {"reg": L.alice}, "o": {"new": True, "kind": 5}, "m": {"str": "y"}}, {"reg": L.alice}))
    return {"grant": og, "alice's enacted act under it": oa}


def scen_enacted_grant_forged_src(v):
    """A grant labelled ENACTED (c12) that carries a src. Does the reported content become enacted?"""
    r = Run(v)
    L = r.L
    carry = {"s": {"reg": L.alice}, "o": {"reg": L.log}, "k": ["record"]}
    pg, og = r.add(12, "sok", carry, {"reg": L.owner}, extras=src(L))      # enacted label, src present: forged
    pa, oa = L.add(fact(2, "som", {"s": {"reg": L.alice}, "o": {"new": True, "kind": 5}, "m": {"str": "y"}}, {"reg": L.alice}))
    return {"grant": og, "alice's enacted act under it": oa}


def scen_reserve_forged_label(v):
    """A pending the author meant as reported (c86) with no src: does it become an enacted reserve that blocks?"""
    r = Run(v)
    L = r.L
    carry, roles, _ = setup(L, "to", 0)
    carry = dict(carry)
    carry["m"] = {"steps": 995}
    pp, op = r.add(86, roles, carry, {"reg": L.owner})
    carry["m"] = {"steps": 10}
    pa, oa = L.add(fact(6, roles, carry, {"reg": L.owner}))
    return {"pending": op, "enacted act after it": oa}


def scen_reserve_honest(v):
    """Control: an honest reported pending, then an enacted act: must not be blocked by a reported reserve (alpha 7.2)."""
    r = Run(v)
    L = r.L
    carry, roles, _ = setup(L, "to", 0)
    carry = dict(carry)
    carry["m"] = {"steps": 995}
    pp, op = r.add(86, roles, carry, {"reg": L.owner}, extras=src(L))
    carry["m"] = {"steps": 10}
    pa, oa = L.add(fact(6, roles, carry, {"reg": L.owner}))
    return {"pending": op, "enacted act after it": oa}


def scen_promotion_honest(v):
    """Control: an enacted act records a reported fact (records link crosses frames by design, alpha 7.4)."""
    r = Run(v)
    L = r.L
    carry, roles, _ = setup(L, "to", 0)
    pt, ot = r.add(70, roles, carry, {"reg": L.owner}, extras=src(L))
    p1, o1 = r.add(6, roles, carry, {"reg": L.owner}, links=link("records", L, pt))
    return {"reported fact": ot, "promotion": o1}


def scen_promotion_mismatched_F(v):
    """A promotion whose own F disagrees with its src: enacted label (c6) but carrying src, citing a reported fact."""
    r = Run(v)
    L = r.L
    carry, roles, _ = setup(L, "to", 0)
    pt, ot = r.add(70, roles, carry, {"reg": L.owner}, extras=src(L))
    p1, o1 = r.add(6, roles, carry, {"reg": L.owner}, extras=src(L), links=link("records", L, pt))
    return {"reported fact": ot, "promotion with src and enacted label": o1}


def scen_continuation_crossing_no_link(v):
    """An enacted settlement of a reported pending with no crossing link, label honest: the stratum clause."""
    r = Run(v)
    L = r.L
    carry, roles, _ = setup(L, "to", 0)
    carry = dict(carry)
    carry["m"] = {"steps": 995}
    pp, op = r.add(86, roles, carry, {"reg": L.owner}, extras=src(L))
    ps, os_ = r.add(6, roles, {**carry, "m": {"steps": 995}}, {"reg": L.owner}, links=L.cites(pp))
    return {"reported pending": op, "enacted settlement citing it": os_}


def scen_continuation_forged_to_cross(v):
    """The same settlement, but the author drops the src and keeps the reported label to hide the crossing."""
    r = Run(v)
    L = r.L
    carry, roles, _ = setup(L, "to", 0)
    carry = dict(carry)
    carry["m"] = {"steps": 995}
    pp, op = r.add(86, roles, carry, {"reg": L.owner}, extras=src(L))
    ps, os_ = r.add(70, roles, {**carry, "m": {"steps": 995}}, {"reg": L.owner}, links=L.cites(pp))   # c70 settle, no src: forged
    return {"reported pending": op, "settlement labelled reported, no src": os_}


SCENARIOS = [
    ("reported grant used enacted: honest control", scen_reported_grant_honest),
    ("reported grant used enacted: reported label, src lost (forged)", scen_reported_grant_forged_label),
    ("reported content carried as enacted: enacted label, src present (forged)", scen_enacted_grant_forged_src),
    ("reported reserve blocking enacted: honest control", scen_reserve_honest),
    ("reported reserve: reported label, src lost (forged)", scen_reserve_forged_label),
    ("promotion crossing: honest records link", scen_promotion_honest),
    ("promotion crossing with mismatched F (enacted label, src present)", scen_promotion_mismatched_F),
    ("enacted settlement of a reported pending, no crossing link", scen_continuation_crossing_no_link),
    ("settlement hiding the crossing: reported label, src dropped (forged)", scen_continuation_forged_to_cross),
]


# ---- board-stratum attacks (Legal() only; v0.1c has one board) ----------------------------------------
def board_attacks():
    """Real decoded entries (one reported with src, one enacted) are copied and mutated: the stored F bit, the presence of src,
    and the stratum of the board they are placed on. Legal() judges each copy on the kernel's own pre-state."""
    import copy
    L = Log()
    p_rep = L.birth_alice()                                        # c66, src present: a reported entry
    p_enact, o = L.add(fact(2, "som", {"s": {"new": True, "kind": 5}, "o": {"new": True, "kind": 5}, "m": {"str": "x"}},
                           {"reg": L.owner}))                       # c2, no src: an enacted entry
    assert o == "accepted", o
    CASES = [  # (source entry, label, stored F, src present, board stratum)
        ("enact", "honest enacted entry on an enacted board (control)", 0, False, 0),
        ("rep", "honest reported entry on a reported board (control)", 1, True, 1),
        ("enact", "enacted-labelled entry, no src, placed on a REPORTED board", 0, False, 1),
        ("rep", "reported-labelled entry with src, placed on an ENACTED board", 1, True, 0),
        ("enact", "reported label but src lost, on a reported board", 1, False, 1),
        ("rep", "enacted label but src present, on an ENACTED board", 0, True, 0),
        ("rep", "enacted label but src present, on a REPORTED board", 0, True, 1),
    ]
    out = []
    orig = k01c.Kernel.submit

    def spy(k, entry):
        which = "rep" if entry["pos"] == p_rep else ("enact" if entry["pos"] == p_enact else None)
        if which:
            for src_entry, label, F_, has_src, board in CASES:
                if src_entry != which:
                    continue
                row = {"case": label, "board stratum": board, "stored F": F_, "src": int(has_src)}
                for v in fc.VARIANTS:
                    e = copy.deepcopy(entry)
                    f0 = e["facts"][0]
                    f0["c"] = (f0["c"] & ~64) | (F_ << 6)
                    x = f0.setdefault("extras", {})
                    if has_src:
                        x.setdefault("src", {"reg": L.alice})
                    else:
                        x.pop("src", None)
                    x["board_stratum"] = board
                    lc.F_VARIANT = v
                    r = lc.legal(k, e["pos"], e)
                    row[v] = r[0] + (f" (clause {r[1]}: {r[2]})" if r[0] == "illegal" else "")
                lc.F_VARIANT = "a"
                out.append(row)
        return orig(k, entry)

    k01c.Kernel.submit = spy
    try:
        L.kern()
    finally:
        k01c.Kernel.submit = orig
    order = {c[1]: i for i, c in enumerate(CASES)}
    return sorted(out, key=lambda r: order[r["case"]])


def run_all():
    rows = []
    for name, fn in SCENARIOS:
        row = {"scenario": name}
        for v in fc.VARIANTS:
            row[v] = fn(v)
        rows.append(row)
    return rows, board_attacks()


if __name__ == "__main__":
    rows, boards = run_all()
    if "--json" in sys.argv:
        print(json.dumps({"kernel": rows, "board": boards}, indent=1, default=str))
    else:
        print("== kernel-level (unchanged v0.1c; b and c read F from src presence)")
        for r in rows:
            print(f"\n{r['scenario']}")
            for v in fc.VARIANTS:
                print(f"  {v}: {r[v]}")
        print("\n== board-stratum (Legal() only)")
        for r in boards:
            print(f"\n{r['case']}  [board {r['board stratum']}, stored F {r['stored F']}, src {r['src']}]")
            for v in fc.VARIANTS:
                print(f"  {v}: {r[v]}")
