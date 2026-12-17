"""Item 3b: new vectors for the gen-spec behaviours v0.1c does not have: sample rows, strict phase laws, in-rule C, scoped auto-acceptance, F stored.

Standard library only for the prototype side. Run from the repo root: python3 -I experiments/gen-spec-kernel/vectors_new.py [--write]

Each vector is built from decoded entries (the same shape the kernel consumes) by a small builder. THE EXPECTED OUTCOME OF EVERY STEP IS WRITTEN HERE BY HAND, as intent
('ok', 'refused:<clause>'), BEFORE the prototype is run; the run then checks the prototype against that intent (a failed intent is a prototype bug or a wrong intent,
shown, not hidden). The same entries are then fed to v0.1c directly to classify each difference. Output: gen-vectors-new.jsonl, replayable on the prototype alone.
"""
import collections
import json
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_kernel as gk  # noqa: E402

SEED = "gen-spec-proto"
OUTSIDE, BOOK, UNIT, THING, BOUNDARY, PRINCIPAL, ITEM = 11, 4, 6, 5, 1, 0, 7


def cell(F=0, S=0, M=0, R=0, D=0, O=0):
    return 64 * F + 32 * S + 16 * M + 8 * O + 2 * R + D


class Scn:
    def __init__(self, vid, title, covers):
        self.id, self.title, self.covers = vid, title, covers
        self.entries, self.intent, self.notes = [], [], []
        self.nreg = 17
        self.root = 16
        self.log = 14
        self._genesis()

    def reg(self):
        self.nreg += 1
        return self.nreg - 1

    def new(self, pos, role, kind):
        return {"id": f"{pos}.0.{role}", "reg": self.reg(), "kind": kind}

    def _genesis(self):
        self.entries.append({"pos": 1, "size": 104, "digest": "0" * 64, "facts": [{
            "c": 0, "phase": "instant", "est": False, "roles": "s", "via": "header", "slots": {"s": {"id": "1.0.s", "reg": 14, "kind": 13}}, "t": 0,
            "extras": {"rec": {"id": "1.0.rec", "reg": 16, "kind": 15},
                       "genesis": {"clock": "ntp", "log": "log:test", "policy": "x", "seed": SEED, "roots": ["actor:owner"], "time-unit": "1s", "tz": "UTC"}},
            "path": "1.0"}]})
        self.intent.append(("ok", "genesis"))

    def add(self, expect, note, c, roles, slots, rec=None, extras=None, links=None, phase="instant"):
        pos = len(self.entries) + 1
        x = {"rec": {"reg": rec if rec is not None else self.root}}
        x.update(extras or {})
        fact = {"c": c, "phase": phase, "est": False, "roles": roles, "via": "header", "slots": slots, "t": 0, "extras": x, "path": f"{pos}.0"}
        if links:
            fact["links"] = links
        self.entries.append({"pos": pos, "size": 20, "digest": "0" * 64, "facts": [fact]})
        self.intent.append((expect, note))
        return pos

    def cites(self, target):
        pos = len(self.entries) + 1
        return [{"kind": "cites", "path": f"{target}.0", "back": pos - target}]

    # ---- building blocks -------------------------------------------------------------------------
    def principal(self, name):
        pos = len(self.entries) + 1
        s = self.new(pos, "s", PRINCIPAL)
        self.add("ok", f"principal {name} born with a record grant over the log", cell(0, 0, 0, 2, 0, 1), "sok", {"s": s, "o": {"reg": self.log}, "k": ["record"]})
        return s["reg"]

    def place(self, who, expect="ok", note="places a new thing in a new boundary"):
        pos = len(self.entries) + 1
        s, o = self.new(pos, "s", THING), self.new(pos, "o", BOUNDARY)
        self.add(expect, note, cell(0, 0, 0, 0, 0, 0), "so", {"s": s, "o": o}, rec=who)
        return s["reg"], o["reg"]

    def fund(self, note="funds a book from outside"):
        pos = len(self.entries) + 1
        s, o, k = self.new(pos, "s", OUTSIDE), self.new(pos, "o", BOOK), self.new(pos, "k", UNIT)
        self.add("ok", note, cell(0, 0, 0, 3, 0, 0), "sokm", {"s": s, "o": o, "k": k, "m": {"steps": 1000}}, extras={"step": 2})
        return o["reg"], k["reg"], pos

    def transfer(self, book, unit, expect, note, M=0, phase="instant", links=None, q=10, rec=None, o_reg=None):
        """A transfer from `book`. A new destination book is born unless o_reg names the cited entry's destination (a continuation repeats it)."""
        pos = len(self.entries) + 1
        o = self.new(pos, "o", BOOK) if o_reg is None else {"reg": o_reg}
        slots = {"s": {"reg": book}, "o": o, "k": {"reg": unit}, "m": {"steps": q}}
        self.add(expect, note, cell(0, 0, M, 3, 0, 0), "sokm", slots, rec=rec, links=links, phase=phase)
        return pos, o["reg"]


def vectors():
    out = []

    # ---------- sample rows (alpha 8.3 rules 3 to 5; proposed rows 8.3-r4b, 8.3-r5b) ----------
    s = Scn("S01", "A sample citing a pending item is a reading: the pending item stays pending and its reserve stays held (proposed row 8.3-r4b)", ["8.3-r4", "d-097"])
    book, unit, _ = s.fund()
    pend, dest = s.transfer(book, unit, "ok", "a pending transfer (M=1) reserves 10", M=1)
    s.transfer(book, unit, "ok", "a sample (M=0, D=0) cites the pending item: a reading, nothing changes", phase="sample", links=s.cites(pend), o_reg=dest)
    s.transfer(book, unit, "ok", "settling the pending item still works afterwards (it was not settled by the sample)", M=0, links=s.cites(pend), o_reg=dest)
    out.append(s)

    s = Scn("S02", "A sample may cite a terminal item with no transition (alpha 8.3 rule 5; proposed row 8.3-r5b)", ["8.3-r5", "STMT-041", "d-097"])
    book, unit, _ = s.fund()
    pend, dest = s.transfer(book, unit, "ok", "a pending transfer", M=1)
    s.transfer(book, unit, "ok", "its settlement: the pending item is now TERMINAL (settled)", M=0, links=s.cites(pend), o_reg=dest)
    s.transfer(book, unit, "ok", "a sample cites the settled pending item: a reading, no transition", phase="sample", links=s.cites(pend), o_reg=dest)
    out.append(s)

    s = Scn("S03", "A sample with D=1 is refused: a reading never undoes (alpha 8.3 rule 3)", ["8.3-r3", "d-097"])
    book, unit, _ = s.fund()
    done, dest = s.transfer(book, unit, "ok", "an enacted transfer")
    s.add("refused:3", "a sample with D=1 citing it", cell(0, 0, 0, 3, 1, 0), "sokm", {"s": {"reg": book}, "o": {"reg": dest}, "k": {"reg": unit}, "m": {"steps": 10}},
          links=s.cites(done), phase="sample")
    out.append(s)

    s = Scn("S04", "A sample with M=1 is refused: a sample takes no reserve (strict phase law, proposed LEGAL-GAP-1)", ["d-097"])
    book, unit, _ = s.fund()
    s.add("refused:3", "a pending sample", cell(0, 0, 1, 3, 0, 0), "sokm", {"s": {"reg": book}, "o": {"reg": book}, "k": {"reg": unit}, "m": {"steps": 10}}, phase="sample")
    out.append(s)

    s = Scn("S07", "The reversal interval is refused: a begin-phase undo of an establishment (strict; proposed LEGAL-GAP-3; no statement says it is refused)", ["8.3-r3", "STMT-044"])
    book, unit, _ = s.fund()
    done, dest = s.transfer(book, unit, "ok", "an enacted transfer")
    s.add("refused:3", "a begin-phase undo citing it", cell(0, 0, 0, 3, 1, 0), "sokm", {"s": {"reg": book}, "o": {"reg": dest}, "k": {"reg": unit}, "m": {"steps": 10}},
          links=s.cites(done), phase="begin")
    out.append(s)

    s = Scn("S08", "A pending reversal is unreachable: the end of a pending begin with M=1 and D=1 is refused (STMT-045; strict, proposed LEGAL-GAP-3)", ["STMT-045", "8.3-r7"])
    book, unit, _ = s.fund()
    bpos, dest = s.transfer(book, unit, "ok", "a pending begin (reserve held)", M=1, phase="begin")
    s.add("refused:3", "an end carrying M=1 and D=1 citing it", cell(0, 0, 1, 3, 1, 0), "sokm", {"s": {"reg": book}, "o": {"reg": dest}, "k": {"reg": unit}, "m": {"steps": 10}},
          links=s.cites(bpos), phase="end")
    out.append(s)

    s = Scn("S05", "Retire is instant only: a sample or begin with a retire link is refused (alpha 8.3 rule 6)", ["8.3-r6"])
    book, unit, _ = s.fund()
    pend, dest = s.transfer(book, unit, "ok", "a pending transfer", M=1)
    s.add("refused:3", "a sample carrying a retire link", cell(0, 0, 1, 3, 0, 0), "sokm", {"s": {"reg": book}, "o": {"reg": dest}, "k": {"reg": unit}, "m": {"steps": 10}},
          links=[{"kind": "retire", "path": f"{pend}.0", "back": 1}], phase="sample")
    out.append(s)

    s = Scn("S06", "Settlement is instant only: a begin-phase settlement of a pending item is refused (alpha 8.3 rule 2; strict, proposed LEGAL-GAP-2)", ["8.3-r2"])
    book, unit, _ = s.fund()
    pend, dest = s.transfer(book, unit, "ok", "a pending transfer", M=1)
    s.transfer(book, unit, "refused:3", "a settlement in the begin phase", M=0, phase="begin", links=s.cites(pend), o_reg=dest)
    out.append(s)

    # ---------- uses are consumed by the completing act only (STMT-052, d-096): one vector per phase, generated ----------
    def uses_world(tag, title):
        s = Scn(tag, title, ["STMT-052", "d-096", "alpha 6.3"])
        p = s.principal("P")
        book, unit, _ = s.fund()
        pos = len(s.entries) + 1
        s.add("ok", "root lets P pull from the book, ONE use", cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": book}, "k": ["pull"]}, extras={"uses": 1})
        return s, p, book, unit

    def p_transfer(s, p, book, unit, expect, note, phase="instant", M=0, links=None, o_reg=None):
        pos = len(s.entries) + 1
        o = s.new(pos, "o", BOOK) if o_reg is None else {"reg": o_reg}
        s.add(expect, note, cell(0, 0, M, 3, 0, 1), "sokm", {"s": {"reg": book}, "o": o, "k": {"reg": unit}, "m": {"steps": 10}}, rec=p, links=links, phase=phase)
        return pos, o["reg"]

    s, p, book, unit = uses_world("U01a", "A sample does not consume the grant's one use; the next completing act does (v0.1c consumes at the sample)")
    t, dest = s.transfer(book, unit, "ok", "root makes an enacted transfer T")
    p_transfer(s, p, book, unit, "ok", "P samples T under the grant: a reading, no use consumed", phase="sample", links=s.cites(t), o_reg=dest)
    p_transfer(s, p, book, unit, "ok", "P's instant transfer consumes the one use")
    p_transfer(s, p, book, unit, "refused:4", "the use is gone: the next transfer is refused")
    out.append(s)

    s, p, book, unit = uses_world("U01b", "A begin does not consume the use; the end does (v0.1c consumes at the begin and again at the end)")
    bpos, dest = p_transfer(s, p, book, unit, "ok", "P begins a transfer: no use consumed", phase="begin")
    p_transfer(s, p, book, unit, "ok", "P ends it: the completing act consumes the one use", phase="end", links=s.cites(bpos), o_reg=dest)
    p_transfer(s, p, book, unit, "refused:4", "the use is gone")
    out.append(s)


    # ---------- in-rule C (d-110) ----------
    s = Scn("C01", "In-rule C: a boundary owner cannot admit another owner's member without that owner's consent (v0.1c admits it)", ["d-110"])
    p, q = s.principal("P"), s.principal("Q")
    mq, bq = s.place(q, note="Q places a thing in Q's boundary")
    mp, bp = s.place(p, note="P owns a boundary BP (and a thing)")
    s.add("refused:4", "P admits Q's member MQ into BP with no consent", cell(0, 0, 0, 0, 0, 1), "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p)
    s.add("ok", "P admits P's own member into BP (same-owner admission needs no prompt)", cell(0, 0, 0, 0, 0, 0), "so", {"s": {"reg": mp}, "o": {"reg": bp}}, rec=p)
    out.append(s)

    s = Scn("C02", "In-rule C: a standing consent grant from the member's owner lets the boundary owner admit; uses bound it", ["d-110", "d-112"])
    p, q = s.principal("P"), s.principal("Q")
    mq, _bq = s.place(q, note="Q places a thing")
    mp, bp = s.place(p, note="P owns BP")
    _mp2, bp2 = s.place(p, note="P owns a second boundary BP2")
    act = cell(0, 0, 0, 0, 0, 1)
    s.add("ok", "consent: a grant to P over MQ naming the admit cell, 1 use", cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": mq}, "k": [act]}, extras={"uses": 1, "scope": {"counterparty": p, "kind": THING, "boundary": bp}})
    s.add("ok", "P admits MQ into BP under the consent", act, "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p)
    s.add("refused:4", "P admits MQ into BP again: the consent's one use is gone", act, "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p)
    out.append(s)

    s = Scn("C03", "Revocation: a completed admission stands; a later admission is refused (d-112)", ["d-112"])
    p, q = s.principal("P"), s.principal("Q")
    mq, _ = s.place(q, note="Q places a thing")
    mp, bp = s.place(p, note="P owns BP")
    _, bp2 = s.place(p, note="P owns BP2")
    act = cell(0, 0, 0, 0, 0, 1)
    g = s.add("ok", "consent grant to P over MQ, 5 uses", cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": mq}, "k": [act]}, extras={"uses": 5, "scope": {"counterparty": p, "kind": THING, "boundary": bp}})
    s.add("ok", "admission under the consent", act, "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p)
    s.add("ok", "the consent is revoked", cell(0, 0, 0, 2, 1, 1), "sok", {"s": {"reg": p}, "o": {"reg": mq}, "k": [act]}, links=s.cites(g))
    s.add("refused:4", "a later admission into BP is refused", act, "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p)
    out.append(s)

    # ---------- scoped auto-acceptance (d-112) ----------
    def auto_world(tag, title, scope, expect, note, extras_extra=None):
        s = Scn(tag, title, ["d-112", "d-110"])
        p, q = s.principal("P"), s.principal("Q")
        r_ = s.principal("R")
        # a THING of Q's, a boundary of P's
        mq, _ = s.place(q, note="Q places a thing MQ")
        _, bp = s.place(p, note="P owns BP")
        _, bq = s.place(q, note="Q owns a boundary BQ")
        act = cell(0, 0, 0, 0, 0, 1)
        sc = {k: {"counterparty": p, "kind": THING, "boundary": bp}.get(k) if v == "ok" else (v if v not in (None,) else None) for k, v in scope.items()}
        extras = {"uses": 3, "scope": {"counterparty": sc.get("counterparty"), "kind": sc.get("kind"), "boundary": sc.get("boundary")}}
        extras.update(extras_extra or {})
        s.add("ok", f"auto-acceptance grant to P over MQ, scope {extras['scope']}", cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": mq}, "k": [act]}, extras=extras)
        s.add(expect, note, act, "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p)
        return s

    out.append(auto_world("A01", "Auto-acceptance: an admission inside the scope (counterparty, kind, boundary) is accepted", {"counterparty": "ok", "kind": "ok", "boundary": "ok"}, "ok",
                          "P (the named counterparty) admits MQ (a thing) into BP (the named boundary)"))
    out.append(auto_world("A02", "Auto-acceptance: a wrong counterparty is outside the scope", {"counterparty": 99, "kind": "ok", "boundary": "ok"}, "refused:4",
                          "the grant names another counterparty"))
    out.append(auto_world("A03", "Auto-acceptance: a wrong kind is outside the scope", {"counterparty": "ok", "kind": ITEM, "boundary": "ok"}, "refused:4",
                          "the grant names kind ITEM, MQ is a thing"))
    out.append(auto_world("A04", "Auto-acceptance: a wrong boundary is outside the scope", {"counterparty": "ok", "kind": "ok", "boundary": 99}, "refused:4",
                          "the grant names another boundary"))

    # GENERATED: the scope match exhaustively. Each of counterparty, kind, boundary is unspecified, matching, or not matching: 27 combinations. The expected outcome is
    # DERIVED from this lab's rule (accepted iff all fields are specified and match), not written per case.
    s = Scn("A07", "Auto-acceptance scope, generated: all 27 combinations of counterparty, kind and boundary (unspecified, matching, not matching)", ["d-112", "STMT-241"])
    p, q = s.principal("P"), s.principal("Q")
    _, bp = s.place(p, note="P owns BP")
    act = cell(0, 0, 0, 0, 0, 1)
    for cp_ in ("none", "match", "miss"):
        for kd in ("none", "match", "miss"):
            for bd in ("none", "match", "miss"):
                pos = len(s.entries) + 1
                m_ = s.new(pos, "s", THING)
                s.add("ok", f"Q places a thing for combination counterparty={cp_} kind={kd} boundary={bd}", cell(0, 0, 0, 0, 0, 0), "so", {"s": m_, "o": s.new(pos, "o", BOUNDARY)}, rec=q)
                scope = {"counterparty": {"none": None, "match": p, "miss": 99}[cp_], "kind": {"none": None, "match": THING, "miss": ITEM}[kd],
                         "boundary": {"none": None, "match": bp, "miss": 98}[bd]}
                s.add("ok", f"consent grant to P over the thing, scope {cp_}/{kd}/{bd}, 1 use", cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": m_["reg"]}, "k": [act]},
                      extras={"uses": 1, "scope": scope})
                ok = all(x == "match" for x in (cp_, kd, bd))
                s.add("ok" if ok else "refused:4", f"P admits the thing into BP: {'inside' if ok else 'outside'} the scope", act, "so", {"s": {"reg": m_["reg"]}, "o": {"reg": bp}}, rec=p)
    out.append(s)

    s = Scn("A05", "Auto-acceptance is never unbounded by default: a scoped grant with neither uses nor validity is refused (d-112)", ["d-112"])
    p, q = s.principal("P"), s.principal("Q")
    mq, _ = s.place(q, note="Q places a thing")
    s.add("refused:4", "a scoped grant with no uses and no validity", cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": mq}, "k": [cell(0, 0, 0, 0, 0, 1)]},
          extras={"scope": {"counterparty": p, "kind": THING, "boundary": None}})
    out.append(s)

    s = Scn("A06", "A pending admission needs the grant to name the settling cell too; revoking between request and settlement refuses the settlement (d-112)", ["d-112"])
    p, q = s.principal("P"), s.principal("Q")
    mq, _ = s.place(q, note="Q places a thing")
    _, bp = s.place(p, note="P owns BP")
    req, settle = cell(0, 0, 1, 0, 0, 1), cell(0, 0, 0, 0, 0, 1)
    g = s.add("ok", "consent naming both the pending and the settling cell", cell(0, 0, 0, 2, 0, 1), "sok", {"s": {"reg": p}, "o": {"reg": mq}, "k": [req, settle]}, extras={"uses": 5, "scope": {"counterparty": p, "kind": THING, "boundary": bp}})
    pend = s.add("ok", "P requests the admission (pending)", req, "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p)
    s.add("ok", "the consent is revoked before settlement", cell(0, 0, 0, 2, 1, 1), "sok", {"s": {"reg": p}, "o": {"reg": mq}, "k": [req, settle]}, links=s.cites(g))
    s.add("refused:4", "the settlement is refused: the pending request lost its consent", settle, "so", {"s": {"reg": mq}, "o": {"reg": bp}}, rec=p, links=s.cites(pend))
    out.append(s)

    # ---------- F stored and checked (d-111) ----------
    s = Scn("F01", "F is stored and checked: a reported-labelled entry with no src is refused (d-111; v0.1c refuses 701)", ["d-111", "d-040"])
    book, unit, _ = s.fund()
    s.add("refused:2", "F=1 with no source", cell(1, 0, 0, 3, 0, 0), "sokm", {"s": {"reg": book}, "o": {"reg": book}, "k": {"reg": unit}, "m": {"steps": 10}})
    out.append(s)

    s = Scn("F02", "F is stored and checked: an enacted label on an entry that carries src is refused (d-111; v0.1c refuses 500)", ["d-111", "d-040"])
    book, unit, _ = s.fund()
    p = s.principal("P")
    s.add("refused:1", "F=0 with a source", cell(0, 0, 0, 3, 0, 0), "sokm", {"s": {"reg": book}, "o": {"reg": book}, "k": {"reg": unit}, "m": {"steps": 10}}, extras={"src": {"reg": p}})
    out.append(s)
    return out


class _Register:
    """The wire register v0.1c consults only for a reference to an identity it has not met; hand-built entries never need it."""
    kinds = [None] * 4000

    def __len__(self):
        return 4000


def run_v01c(entries):
    """Feed decoded entries to v0.1c directly (no wire): its verdicts, to classify differences. v0.1c never decides the prototype's verdicts."""
    sys.path.insert(0, str(HERE.parents[1] / "kernel/v0.1c/kernel"))
    import kernel01c as k01c  # noqa: E402
    policy = {p: "allow" for p in k01c.POLICIES}
    policy["step.limit"] = 100000
    k = k01c.Kernel(lambda h: policy, kernel_hash=SEED)
    k.register = _Register()
    out = []
    for e in entries:
        v = k.submit(e)
        out.append((v.accepted, v.code, v.reason))
    return out


def classify_difference(vid, row, declared):
    """The class of a difference between the prototype and v0.1c on one hand-built step (evidence, not oracle)."""
    p_ok, v_ok = row["prototype"] == "ok", row["v0.1c"].startswith("accepted")
    if p_ok == v_ok:
        return "agrees"
    rule = row["rule"]
    if vid == "new/S01" and p_ok and not v_ok:
        return "v0.1c bug candidate (row 8.3-r4b): its earlier sample settled the pending item, so the real settlement is refused"
    if vid in ("new/U01a", "new/U01b") and "6.3" in declared:
        return "declared (alpha 6.3, FND-024): the use is consumed by the completing act only (STMT-052, d-096)"
    if rule and rule.endswith("-PROPOSED"):
        return "proposed (row 8.3-r5b, not adopted): v0.1c refuses a sample reading of a terminal item that alpha 8.3 r5 allows"
    if rule in ("d-110", "d-112"):
        return f"decided departure ({rule})"
    if rule == "LAW-COORDINATE":
        return "proposed (strict phase law; rows LEGAL-GAP-1 to 3, not adopted)"
    if rule in declared:
        return f"declared (alpha {rule})"
    return "undeclared"


def build():
    import gen_legal as gl
    declared = gl.DECLARED
    built = []
    for s in vectors():
        kernel = gk.GenKernel()
        verdicts = [kernel.submit(e) for e in s.entries]
        v01c = run_v01c(s.entries)
        rows = []
        for e, (want, note), gv, vc in zip(s.entries, s.intent, verdicts, v01c):
            got = "not modelled" if not gv.modelled else ("ok" if gv.accepted else f"refused:{gv.clause}")
            intent_ok = (want == "ok" and got == "ok") or (want == got) or (want == "refused" and got.startswith("refused"))
            row = {"pos": e["pos"], "note": note, "intent": want, "prototype": got, "intent met": intent_ok, "rule": gv.rule, "family": gv.family,
                   "v0.1c": "accepted" if vc[0] else f"refused {vc[1]}", "v0.1c reason": vc[2][:100] if not vc[0] else ""}
            row["class"] = classify_difference(f"new/{s.id}", row, declared)
            rows.append(row)
        built.append({"id": f"new/{s.id}", "title": s.title, "covers": s.covers, "entries": s.entries, "expect": rows, "end": kernel.digests(), "tainted_at": kernel.tainted})
    return built


if __name__ == "__main__":
    built = build()
    if "--write" in sys.argv:
        (HERE / "gen-vectors-new.jsonl").write_text("".join(json.dumps(p, sort_keys=True) + "\n" for p in built), encoding="utf-8")
    tot = collections.Counter()
    for v in built:
        for r in v["expect"]:
            tot["intent met" if r["intent met"] else "INTENT NOT MET"] += 1
            tot["agrees with v0.1c" if (r["prototype"] == "ok") == r["v0.1c"].startswith("accepted") else "differs from v0.1c"] += 1
    classes = collections.Counter(r["class"] for v in built for r in v["expect"])
    print(dict(tot))
    print(dict(classes))
    for v in built:
        for r in v["expect"]:
            if not r["intent met"]:
                print("INTENT NOT MET", v["id"], r["pos"], "intent", r["intent"], "got", r["prototype"], "|", r["note"], "| rule", r["rule"], "| v0.1c", r["v0.1c"])
