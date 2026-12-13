"""Items 2 and 4: O twins and attack cases for the in-act authority rule, on patched native kernels.

Standard library only. Run: python3 -I experiments/in-rule-variants/in_matrix.py [--json]

World: root `boss`; non-root principals P (the actor under test) and Q; for each owner X in {P, Q, boss}
a boundary Bx and a member Mx (placed in a separate nest so it is never already in Bx). The candidate
is an in act by P: member s in boundary o, c with the O bit derived from who owns s. Grants (from the
root, naming exactly the candidate's cell) are over the boundary, the member, both, or none.

Each situation is judged on three native kernels (A = v0.1c unchanged, B member only, C both; see
variant_kernel.py) and by Legal() under the same variant, on the kernel's own pre-state. The agreement
of Legal() with the patched kernel is itself checked: they were written independently.
"""
import collections
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import legal_core as lc  # noqa: E402
import variant_kernel as vk  # noqa: E402
import earn_its_bit_kernel as eb  # noqa: E402

stream = eb.stream
REAL = sys.modules["kernel01c"]
KERNELS = {v: vk.build(v) for v in ("A", "B", "C", "C1")}
LEGAL_AS = {"A": "A", "B": "B", "C": "C", "C1": "C"}      # Legal() variant that judges each patched kernel
KIND_THING, KIND_BOUNDARY = eb.KIND_THING, eb.KIND_BOUNDARY
OWNERS = ("P", "Q", "boss")


def cell(S, O, M=0, D=0):
    return eb.cell(0, S, M, 0, D, O)


class World:
    """Append-by-full-replay log; replays use the unchanged kernel for setup (all variants accept setup)."""

    def __init__(self, data=None, policy=None):
        if data is None:
            base = eb.Log()
            self.data, self.policy = base.data, base.policy
            self.boss, self.log = base.boss, base.log
        else:
            self.data, self.policy = data, policy
            self.boss = self.reg("1.0.rec")
            self.log = self.reg("1.0.s")
        self.ids = {}

    def copy(self):
        w = World(self.data, self.policy)
        w.ids = dict(self.ids)
        return w

    def reg(self, path):
        return stream.w.read_log(self.data)[2].index(path)

    def _extend(self, f, links=None):
        if links:
            f = dict(f, links=links)
        items, _, _ = stream.w.read_log(self.data)
        return self.data + stream.w.encode([{"control": "segment", "prev": items[-1]["chain"]}, {"entry": [f]}, {"control": "seal"}])

    def cur(self):
        return stream.w.read_log(self.data)[1][-1]["pos"]

    def cites(self, target):
        return [{"kind": "cites", "path": f"{target}.0", "back": self.cur() + 1 - target}]

    def add(self, f, links=None):
        upd = self._extend(f, links)
        status, kernel = stream.replay_kernel(upd, self.policy)
        assert status["status"] == "complete", status
        pos = stream.w.read_log(upd)[1][-1]["pos"]
        v = kernel.verdicts[pos]
        self.data = upd
        return pos, ("accepted" if v.accepted else f"refused {v.code}")


def build_world():
    w = World()
    # principals P and Q, each with a record grant over the log (as slice 1)
    for name in ("P", "Q"):
        pos, out = w.add(eb.fact(eb.cell(0, 0, 0, 2, 0, 1), "sok",
                                 {"s": {"new": True, "kind": eb.KIND_PRINCIPAL}, "o": {"reg": w.log}, "k": ["record"]}, {"reg": w.boss}))
        assert out == "accepted", out
        w.ids[name] = w.reg(f"{pos}.0.s")
    w.ids["boss"] = w.boss

    def place(actor, s, o):
        carry = {"s": s, "o": o}
        return w.add(eb.fact(cell(0, 0), "so", carry, {"reg": w.ids[actor]}))
    for x in OWNERS:
        for label in ("B", "N"):          # boundary Bx and nest Nx, each born by x with a dummy first member
            pos, out = place(x, {"new": True, "kind": KIND_THING}, {"new": True, "kind": KIND_BOUNDARY})
            assert out == "accepted", (x, label, out)
            w.ids[f"{label}{x}"] = w.reg(f"{pos}.0.o")
        pos, out = place(x, {"new": True, "kind": KIND_THING}, {"reg": w.ids[f"N{x}"]})   # member Mx, in the nest
        assert out == "accepted", (x, "M", out)
        w.ids[f"M{x}"] = w.reg(f"{pos}.0.s")
        w.ids[f"placed{x}"] = pos
    return w


def grant(w, to, over, c):
    pos, out = w.add(eb.fact(eb.cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": w.ids[to]}, "o": {"reg": over}, "k": [c]},
                             {"reg": w.boss}, extras={"uses": 5}))
    assert out == "accepted", out


def judge(w, f, variant, links=None):
    """Candidate verdict on the patched native kernel for `variant`, with Legal() under the same variant on the pre-state."""
    upd = w._extend(f, links)
    pos = stream.w.read_log(upd)[1][-1]["pos"]
    K = KERNELS[variant].Kernel
    got = {"legal": None, "owns": 0, "holds": 0}
    orig_submit, orig_owns, orig_holds = K.submit, K._owns, K._holds
    live = {"on": False}

    def submit(self, entry):
        if entry["pos"] == pos:
            lc.IN_VARIANT = LEGAL_AS[variant]
            lc.CHECKS.clear()
            try:
                got["legal"] = lc.legal(self, pos, entry)
            except Exception as exc:
                got["legal"] = lc.res("unmodelled", None, f"observer error {type(exc).__name__}: {exc}")
            got["checks"] = dict(lc.CHECKS)
            live["on"] = True
        try:
            return orig_submit(self, entry)
        finally:
            live["on"] = False

    def owns(self, *a, **k):
        if live["on"]:
            got["owns"] += 1
        return orig_owns(self, *a, **k)

    def holds(self, *a, **k):
        if live["on"]:
            got["holds"] += 1
        return orig_holds(self, *a, **k)
    K.submit, K._owns, K._holds = submit, owns, holds
    saved = REAL.Kernel
    REAL.Kernel = K
    try:
        status, kernel = stream.replay_kernel(upd, w.policy)
    finally:
        REAL.Kernel = saved
        K.submit, K._owns, K._holds = orig_submit, orig_owns, orig_holds
        lc.IN_VARIANT = "C"
    assert status["status"] == "complete", status
    v = kernel.verdicts[pos]
    return {"verdict": "accepted" if v.accepted else f"refused {v.code}", "reason": v.reason, "legal": got["legal"],
            "kernel_owns_calls": got["owns"], "kernel_holds_calls": got["holds"], "legal_checks": got.get("checks", {})}


def derived_O(w, s_owner):
    return 0 if s_owner == "P" else 1


GRANTS = {"none": (), "boundary": ("o",), "member": ("s",), "both": ("o", "s")}


def situations():
    for bo, mo, g in itertools.product(OWNERS, OWNERS, GRANTS):
        yield bo, mo, g


def run_situation(base, bo, mo, g, variant_list=("A", "B", "C", "C1"), S=0):
    w = base.copy()
    O = derived_O(w, mo)
    c = cell(S, O)
    o, s = w.ids[f"B{bo}"], w.ids[f"M{mo}"]
    for what in GRANTS[g]:
        if what == "o" and bo != "P":
            grant(w, "P", o, c)
        if what == "s" and mo != "P":
            grant(w, "P", s, c)
    f = eb.fact(c, "so", {"s": {"reg": s}, "o": {"reg": o}}, {"reg": w.ids["P"]})
    return {v: judge(w, f, v) for v in variant_list}


def measure():
    base = build_world()
    rows = []
    for bo, mo, g in situations():
        res = run_situation(base, bo, mo, g)
        row = {"boundary_owner": bo, "member_owner": mo, "grant": g, "O": derived_O(base, mo)}
        for v, r in res.items():
            row[f"kernel_{v}"] = r["verdict"]
            lg = r["legal"]
            row[f"legal_{v}"] = lg[0] if lg else None
            row[f"owns_{v}"], row[f"holds_{v}"] = r["kernel_owns_calls"], r["kernel_holds_calls"]
            row[f"legal_checks_{v}"] = r["legal_checks"]
        rows.append(row)
    return rows


def agree(row, v):
    k_acc = row[f"kernel_{v}"] == "accepted"
    lg = row[f"legal_{v}"]
    return lg == "unmodelled" and "unmodelled" or ((lg == "legal") == k_acc and "agree" or "DISAGREE")


def settle_c_for(w, settler, base_c_fn, f_builder, variant):
    """The O bit of a settlement is derived relative to the settler: use the one the kernel does not refuse 500."""
    out = {}
    for O in (0, 1):
        f = f_builder(O)
        r = judge(w, f, variant, links=w.cites(w.pending_pos))
        if r["verdict"] != "refused 500":
            return O, r
        out = (O, r)
    return out


def pending_settlement(base):
    """P records a PENDING in act (M=1: no authority runs), then a settler commits it. Which variant refuses where."""
    rows = []
    for bo, mo, settler in itertools.product(OWNERS, OWNERS, ("P", "Q", "boss")):
        w = base.copy()
        o, s = w.ids[f"B{bo}"], w.ids[f"M{mo}"]
        c_pend = cell(0, derived_O(w, mo), M=1)
        f = eb.fact(c_pend, "so", {"s": {"reg": s}, "o": {"reg": o}}, {"reg": w.ids["P"]})
        pend = {v: judge(w, f, v)["verdict"] for v in "ABC"}
        w.pending_pos, out = w.add(f)
        row = {"boundary_owner": bo, "member_owner": mo, "settler": settler, "pending": pend}
        for v in "ABC":
            def build(O, settler=settler, o=o, s=s):
                return eb.fact(cell(0, O), "so", {"s": {"reg": s}, "o": {"reg": o}}, {"reg": w.ids[settler]})
            O, r = settle_c_for(w, settler, None, build, v)
            row[f"settle_{v}"] = r["verdict"]
            row[f"settle_O_{v}"] = O
            lg = r["legal"]
            row[f"settle_legal_{v}"] = lg[0] if lg else None
        rows.append(row)
    return rows


def withdraw(base):
    """D=1 in act (withdraw a member from a boundary) by P, on members P does not own: is it guarded at all?"""
    rows = []
    for mo in OWNERS:
        w = base.copy()
        s, nest = w.ids[f"M{mo}"], w.ids[f"N{mo}"]
        O = derived_O(w, mo)
        f = eb.fact(cell(0, O, D=1), "so", {"s": {"reg": s}, "o": {"reg": nest}}, {"reg": w.ids["P"]})
        row = {"member_owner": mo, "nest_owner": mo}
        for v in "ABC":
            r = judge(w, f, v, links=w.cites(w.ids[f"placed{mo}"]))
            row[f"withdraw_{v}"] = r["verdict"]
        rows.append(row)
    return rows


if __name__ == "__main__":
    rows = measure()
    if "--json" in sys.argv:
        print(json.dumps(rows, indent=1, sort_keys=True, default=str))
    else:
        for r in rows:
            print(f"B:{r['boundary_owner']:4} M:{r['member_owner']:4} grant:{r['grant']:8} O{r['O']}  "
                  + "  ".join(f"{v}:{r['kernel_'+v]:12}{agree(r, v)[:3]}" for v in "ABC"))
        c = collections.Counter(agree(r, v) for r in rows for v in "ABC")
        print(dict(c))
        base = build_world()
        print("\npending then settlement (settler P/Q/boss)")
        for r in pending_settlement(base):
            if r["settler"] == "P":
                print(r)
        print("\nwithdraw (D=1) by P")
        for r in withdraw(base):
            print(r)
