"""A gen-spec kernel PROTOTYPE: its own state, the Legal clauses, an atomic effect fold, in-rule C, scoped auto-acceptance grants, end-state/2.

Standard library only. A research prototype, never normative; nothing adopted. It imports NOTHING from the v0.1c kernel: state, births, verdicts and
effects are this file's; legality is gen_legal (the Legal() lab's clause core, copied, reading THIS state); serialisation is gen_digest. v0.1c is
evidence to compare against, never called to decide.

Scope (a bounded vertical slice, stated): genesis (roots, log; births policy assumed 'allow', a stipulation); single-fact entries of the four relations,
the four phases, pending, settle, retire, undo; grants (actions, uses, unit limit, parent, frame) and their revocation; conservation with reserves;
frame partitions (reported and enacted); one place for a resource; in-rule C (d-110) with consent by standing grant; scoped auto-acceptance (d-112:
counterparty, kind, boundary, bounded by uses or validity). NOT modelled, and each such entry TAINTS the log from that position (every later entry is
reported 'not modelled', never as agreement): compound entries, contexts and batches, bookkeeping (time anchors, binds, peers), move records, amend,
deference, validity windows (needs the clock), the reversal interval (end of a pending begin), unknown register references.

Gen-spec rules where it differs from v0.1c on purpose (declared; alpha 8.3 and d-096, d-097): a sample is a reading and changes nothing; a sample may cite a
terminal item; a grant's use is consumed by the COMPLETING act only (instant, end, settle, undo), not by a begin, a pending creation or a sample.

Atomicity: an entry is judged on the pre-state without mutating it; the effects are a PLAN of small operations; the plan is applied to a COPY of the state
and the copy replaces the state only when every operation has run. fail_at injects a fault before operation n to test that.
"""
import collections
import copy
import sys
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_model as m  # noqa: E402
import gen_legal as gl  # noqa: E402
import gen_digest as gd  # noqa: E402

REL = m.REL
STATE_FIELDS = ("sym", "roots", "log", "policy", "time", "books", "reserved", "members", "reg", "items", "grants", "used", "steps", "issuers", "packs", "peers")
COMPLETING = {"i0", "e0", "st", "un", "rt"}          # events that consume a grant use (a begin, a pending creation and a sample do not)


class InjectedFault(Exception):
    pass


class Verdict:
    def __init__(self, pos, accepted, clause=None, rule=None, family=None, reason="", modelled=True, downstream=False, warnings=None):
        self.pos, self.accepted, self.clause, self.rule, self.family = pos, accepted, clause, rule, family
        self.reason, self.modelled, self.downstream = reason, modelled, downstream
        self.warnings = warnings or []
        self.code = None
        self.downstream_of = None           # set by a comparison harness, never by the kernel

    def __repr__(self):
        return f"Verdict({self.pos}, {'ok' if self.accepted else 'refused'}, clause={self.clause}, rule={self.rule}, modelled={self.modelled})"


# ---- refusal families: the proposed split of the codes v0.1c shares across clauses (601, 603, 703) ----------------------------------------
def family_of(clause, rule, why):
    w = why or ""
    if clause == 1:
        return "address/derived-bit-mismatch" if "stored" in w else "address/stratum-board"
    if clause == 2:
        return "roles/absent" if "absent" in w or "without src" in w else "roles/shape"
    if clause == 3:
        if "coordinate" in w:
            return "phase/coordinate"
        if "needs a cited item" in w:
            return "phase/no-target"
        if "same" in w and "names" in w:
            return "phase/identity-mismatch"
        if "withdraw" in w:
            return "phase/second-withdraw"
        return "phase/pairing"
    if clause == 4:
        if "bounded by uses" in w:
            return "authority/unbounded-scope"
        if "uses" in w:
            return "authority/uses"
        if "needs both" in w or "in act" in w:
            return "authority/in-act-standing"
        if "no authority" in w or "recorder" in w or "grant" in w:
            return "authority/standing"
        return "authority/other"
    if clause == 5:
        if "continuation crosses frames" in w:
            return "stratum/frame-crossing"
        if "promot" in w or "records" in w:
            return "stratum/promotion"
        return "stratum/other"
    if clause == 6:
        if "place" in w:
            return "conservation/one-place"
        if "negative" in w or "below zero" in w:
            return "conservation/reversal-below-zero"
        return "conservation/balance"
    return "other"


class GenKernel:
    def __init__(self, kernel_hash="gen-spec-proto", fail_at=None):
        self.kernel_hash = kernel_hash
        self.fail_at = fail_at
        sym = {i: m.Sym(kind=m.KIND, owner="kernel", cls="resource" if i == m.ITEM else "record")
               for i in (m.PRINCIPAL, m.BOUNDARY, m.KIND, m.PACK, m.BOOK, m.THING, m.UNIT, m.ITEM, m.OUTSIDE)}
        # ALL derived state lives in one object, so a commit is ONE assignment (atomic in-process); see __getattr__ and _commit
        object.__setattr__(self, "_s", SimpleNamespace(
            sym=sym, roots=(), log=None, policy={"births": "allow"}, time=None, books={"auth": {}, "obs": {}}, reserved={},
            members={"auth": {}, "obs": {}}, reg={"auth": {}, "obs": {}}, items={}, grants=[], used=set(), steps={}, issuers=set(), packs=[], peers=[]))
        self.verdicts = {}
        self.tainted = None                       # the position of the first entry this prototype does not model
        self.checks = {}                          # pos -> counters of the checks that entry caused
        self._under = None
        self._grants_used, self._scope_ctx = [], None
        self.ops_run = 0

    def __getattr__(self, name):
        # reached only for names not found normally: the derived-state fields live in self._s
        if name in STATE_FIELDS:
            return getattr(object.__getattribute__(self, "_s"), name)
        raise AttributeError(name)

    # ---- helpers Legal() reads ------------------------------------------------------------
    def _root(self, who):
        return who in self.roots

    def _class(self, reg):
        s = self.sym.get(reg)
        k = self.sym.get(s.kind) if s else None
        return k.cls if k else "record"

    def _is_issuer(self, book, unit, births):
        s = births.get(book) or self.sym.get(book)
        if s is not None and s.kind == m.OUTSIDE:
            return True
        return book in self.issuers and self._class(unit) != "resource"

    @staticmethod
    def _within(amount, lim):
        return lim is None or (amount is not None and amount[0] == lim[0] and amount[1] <= lim[1])

    @staticmethod
    def _min(a, b):
        if a is None or b is None:
            return a if b is None else b
        return (a[0], min(a[1], b[1])) if a[0] == b[0] else (a[0], -1)

    def _grant_limit(self, sl, x, actions):
        if "m" not in sl:
            return None
        if "unit" in x:
            return (x["unit"]["reg"], sl["m"]["steps"])
        if "anchor" in actions:
            return ("time", sl["m"]["steps"])
        raise m.Refusal(412, "a grant's limit names no unit")

    # ---- the entry point ----------------------------------------------------------------------
    def submit(self, entry):
        pos = entry["pos"]
        before = collections.Counter(gl.CHECKS)
        self._last_ops = 0
        v = self._submit(entry)
        self.verdicts[pos] = v
        after = gl.CHECKS
        self.checks[pos] = {k: after[k] - before.get(k, 0) for k in after if after[k] - before.get(k, 0)}
        self.checks[pos]["ops"] = self._last_ops
        return v

    def submit_batch(self, entries, mode):
        """A batch. Mode 1: each entry on its own. Mode 0 (all or nothing): staged on a copy; committed only if every entry is accepted, else every
        entry is refused with the first refusal's clause (rule 'batch')."""
        if mode == 1 or "batch-atomic" in gl.DISABLED:
            return [self.submit(e) for e in entries]
        work = copy.deepcopy(self)
        work.fail_at = None
        results = [work.submit(e) for e in entries]
        if any(r.accepted is None for r in results):
            for e, r in zip(entries, results):
                self.verdicts[e["pos"]] = r
            self.tainted = work.tainted
            return results
        bad = next((r for r in results if r.accepted is False), None)
        if bad is None:
            self.__dict__.update({k: v for k, v in work.__dict__.items() if k != "fail_at"})
            return results
        out = []
        for e in entries:
            v = Verdict(e["pos"], False, clause=bad.clause, rule="batch", family="batch/all-or-nothing", reason=f"batch refused: entry {bad.pos} ({bad.reason})")
            self.verdicts[e["pos"]] = v
            out.append(v)
        return out

    def _taint(self, pos, why):
        if self.tainted is None:
            self.tainted = pos
        return Verdict(pos, None, reason=why, modelled=False)

    def _unmodelled_reason(self, entry):
        facts = entry["facts"]
        if len(facts) != 1:
            return "compound entry"
        f = facts[0]
        x = f.get("extras", {})
        if "context" in x:
            return "context entry"
        if "move" in f:
            return "move record"
        sl = f["slots"]
        rel = REL[f["c"] >> 1 & 3]
        if rel == "is" and isinstance(sl.get("k"), dict) and sl["k"].get("reg") in (m.TIME, m.PACKPROP, m.PEER, m.ISSUER):
            return "bookkeeping entry"
        if rel == "may" and x.get("adjust") and any(ln["kind"] == "cites" for ln in f.get("links", [])):
            return "amend"
        if x.get("valid"):
            return "validity window (needs the clock)"
        return None

    def _submit(self, entry):
        pos = entry["pos"]
        f0 = entry["facts"][0]
        if "genesis" in f0.get("extras", {}):
            return self._genesis(entry)
        if self.tainted is not None:
            return Verdict(pos, None, reason=f"state tainted by an unmodelled entry at {self.tainted}", modelled=False)
        if not self.roots:
            return Verdict(pos, False, clause=2, rule="genesis", family="roles/no-genesis", reason="the first entry must be GENESIS")
        why = self._unmodelled_reason(entry)
        if why:
            return self._taint(pos, why)
        try:
            verdict, clause, text, rule = gl.legal(self, pos, entry)
        except m.Refusal as r:
            return self._taint(pos, f"refusal outside the clauses: {r.reason}")
        if verdict == "unmodelled":
            return self._taint(pos, text)
        if verdict == "illegal":
            return Verdict(pos, False, clause=clause, rule=rule, family=family_of(clause, rule, text), reason=text)
        try:
            ops, unmodelled = self._plan(entry)
        except KeyError as exc:
            return self._taint(pos, f"unknown reference {exc}")
        if unmodelled:
            return self._taint(pos, unmodelled)
        self._commit(ops)
        return Verdict(pos, True, rule=rule)

    # ---- genesis --------------------------------------------------------------------------------
    def _genesis(self, entry):
        pos = entry["pos"]
        facts = entry["facts"]
        f = facts[0]
        if self.roots:
            return Verdict(pos, False, clause=2, rule="genesis", family="roles/second-genesis", reason="a log has one GENESIS")
        g = f["extras"]["genesis"]
        if not g.get("roots"):
            return Verdict(pos, False, clause=2, rule="genesis", family="roles/no-root", reason="GENESIS names no root")
        rec = f["extras"]["rec"]["reg"]
        kind = f["extras"]["rec"].get("kind", m.PRINCIPAL)
        ops = [("root_add", rec)]
        if kind not in self.sym:
            ops.append(("sym", kind, m.Sym(kind=m.KIND, owner=(rec,))))
        ops.append(("sym", rec, m.Sym(kind=kind, owner=rec, principal=True)))
        log = f["slots"]["s"]
        lk = log.get("kind", m.BOUNDARY)
        if lk not in self.sym:
            ops.append(("sym", lk, m.Sym(kind=m.KIND, owner=(rec,))))
        ops.append(("sym", log["reg"], m.Sym(kind=lk, owner=(rec,))))
        ops.append(("log", log["reg"]))
        roots = [rec]
        for extra in facts[1:]:
            r = extra["slots"]["s"]
            k = r.get("kind", m.PRINCIPAL)
            if k not in self.sym:
                ops.append(("sym", k, m.Sym(kind=m.KIND, owner=None)))
            ops.append(("sym", r["reg"], m.Sym(kind=k, owner=r["reg"], principal=True)))
            ops.append(("root_add", r["reg"]))
            roots.append(r["reg"])
        for r in roots:
            ops.append(("member_add", "auth", r, log["reg"], pos))
        ops.append(("item_add", m.Item(pos, 0, "instant", rec, rec, f, {}, kind="genesis")))
        self._commit(ops)
        return Verdict(pos, True)

    # ---- the effect plan --------------------------------------------------------------------------
    def _births(self, pos, f, rel, actor_hint):
        """Identities born in this entry (data model, spec v0.1c section 13.3): kind as stated or the role default; owner per the rule."""
        x, sl = f.get("extras", {}), f["slots"]
        births = {}

        def birth(xx, default, owner, principal=False, cls_hint="record"):
            reg = xx["reg"]
            if reg in self.sym or reg in births:
                return reg
            if not ("id" in xx and xx["id"].startswith(f"{pos}.")):
                raise KeyError(f"register {reg}")
            kind = xx.get("kind") if xx.get("kind") is not None else default
            if kind not in self.sym and kind not in births:
                births[kind] = m.Sym(kind=m.KIND, owner=self.roots, cls=cls_hint)
            births[reg] = m.Sym(kind=kind, owner=self.roots if kind == m.OUTSIDE else (reg if principal else owner), principal=principal)
            return reg
        rec = birth(x["rec"], m.PRINCIPAL, None, True) if "rec" in x else None
        actor = birth(x["for"], m.PRINCIPAL, rec, True) if "for" in x else rec
        slots = {}
        located = "m" in sl
        if rel == "to":
            for r, d in (("s", m.BOOK), ("o", m.BOOK), ("k", m.UNIT)):
                if r in sl:
                    slots[r] = birth(sl[r], d, actor)
            if "k" in slots and "step" in x and slots["k"] in births:
                births[("step", slots["k"])] = x["step"]
        elif rel == "in":
            member_default = m.THING
            if "k" in sl:
                kreg = sl["k"]["reg"]
                if kreg not in self.sym and kreg not in births:
                    births[kreg] = m.Sym(kind=m.KIND, owner=self.roots, cls="resource" if located else "record")
                member_default = kreg
                slots["k"] = kreg
            elif located:
                member_default = m.ITEM
            if "s" in sl:
                slots["s"] = birth(sl["s"], member_default, actor)
            if "o" in sl:
                slots["o"] = birth(sl["o"], m.BOUNDARY, actor)
            if "m" in sl:
                slots["m"] = birth(sl["m"], m.THING, actor)
        elif rel == "is":
            for r in "so":
                if r in sl:
                    slots[r] = birth(sl[r], m.THING, actor)
            if "k" in sl:
                kreg = sl["k"]["reg"]
                if kreg not in self.sym and kreg not in births:
                    births[kreg] = m.Sym(kind=m.KIND, owner=self.roots)
                slots["k"] = kreg
        else:
            if "s" in sl:
                slots["s"] = birth(sl["s"], m.PRINCIPAL, actor, True)
            if "o" in sl:
                o = sl["o"]
                slots["o"] = birth(o, m.BOUNDARY if o["reg"] == self.log else m.THING, actor)
            if "unit" in x:
                u = birth(x["unit"], m.UNIT, actor)
                if "step" in x and u in births:
                    births[("step", u)] = x["step"]
        if "src" in x:
            slots["src"] = birth(x["src"], m.PRINCIPAL, actor, True)
        return births, slots, rec, actor

    def _plan(self, entry):
        pos = entry["pos"]
        f = entry["facts"][0]
        c, phase, sl, x = f["c"], f["phase"], f["slots"], f.get("extras", {})
        F, M, D = c >> 6 & 1, c >> 4 & 1, c & 1
        rel = REL[c >> 1 & 3]
        part = "obs" if F else "auth"
        births, slots, rec, actor = self._births(pos, f, rel, None)
        cited_pos = m.cited(f)
        target = self.items.get(cited_pos) if cited_pos is not None else None
        ev = gl.event_for(f, target)
        ops = []
        for key, val in births.items():
            if isinstance(key, tuple):
                ops.append(("step", key[1], val))
            else:
                ops.append(("sym", key, val))
        q = sl["m"]["steps"] if rel == "to" and "m" in sl and isinstance(sl.get("m"), dict) and "steps" in sl["m"] else None
        if ev == "e1":
            return None, "end of a pending begin (the reversal interval is not modelled)"
        kind = "pending" if M == 1 else "inprogress" if phase == "begin" else "reading" if phase == "sample" else "establishment"
        link = {"s": None, "st": "settle", "un": "undo", "rt": "retire", "e0": "end", "e1": "end"}.get(ev)
        if ev == "rt":
            kind = "retire"
        item = m.Item(pos, c, phase, actor, rec, f, slots, kind=kind, link=link, target=target.pos if target else None)
        if ev == "rt":
            ops.append(("item_state", target.pos, "retired"))
            if target.kind == "pending" and REL[target.c >> 1 & 3] == "to" and "m" in target.fact["slots"]:
                ops.append(("reserve", (target.slots["s"], target.slots["k"]), -target.fact["slots"]["m"]["steps"]))
        elif ev == "e0":
            ops.append(("item_state", target.pos, "done"))
        elif ev == "st":
            ops.append(("item_state", target.pos, "settled"))
        elif ev == "un":
            ops.append(("item_state", target.pos, "undone"))
        for ln in f.get("links", []):
            p = int(ln["path"].split(".")[0]) if "path" in ln else None
            if ln["kind"] == "records":
                ops.append(("used_add", ("records", p, slots.get("o") or slots["s"])))
            elif ln["kind"] in ("actuates", "acknowledges"):
                ops.append(("used_add", (ln["kind"], p)))
        if "uses-never" not in gl.DISABLED and (ev in COMPLETING or ("uses-at-completion" in gl.DISABLED and ev in ("i0", "i1", "b0", "b1", "s", "e0", "st", "un", "rt"))):
            for gpos in dict.fromkeys(self._grants_used):
                g = next((y for y in self.grants if y["pos"] == gpos), None)
                if g is not None and g.get("uses") is not None:
                    delta = -x["uses"] if (rel == "may" and D == 0 and ev == "i0" and x.get("uses")) else -1
                    ops.append(("grant_uses", gpos, delta))
        if ev == "s":
            if "sample-no-transition" in gl.DISABLED and target is not None and target.kind == "pending":
                ops.append(("item_state", target.pos, "settled"))      # the mutation: v0.1c's behaviour, a sample that settles a pending item
        elif M == 1 and ev in ("i1", "b1"):
            if rel == "to" and q is not None:
                ops.append(("reserve", (slots["s"], slots["k"]), q))
        elif ev in ("b0", "b1"):
            pass
        else:
            ops += self._apply(rel, D, part, slots, sl, x, q, target, ev, actor, pos, F)
        ops.append(("item_add", item))
        return ops, None

    def _apply(self, rel, D, part, slots, sl, x, q, target, ev, actor, pos, F):
        ops = []
        if rel == "to":
            unit = slots["k"]
            if ev == "st":
                ops.append(("reserve", (target.slots["s"], unit), -target.fact["slots"]["m"]["steps"]))
            if D == 1:
                src, dst, qq = target.slots["o"], target.slots["s"], target.fact["slots"]["m"]["steps"]
            else:
                src, dst, qq = slots["s"], slots["o"], q
            ops.append(("book", part, (src, unit), -qq))
            ops.append(("book", part, (dst, unit), qq))
        elif rel == "is":
            ops.append(("reg_set", part, (slots["s"], slots.get("o")), None if D == 1 else sl.get("m")))
        elif rel == "in":
            if D == 1:
                ops.append(("member_del", part, slots["s"], slots["o"]))
            else:
                ops.append(("member_add", part, slots["s"], slots["o"], pos))
        elif rel == "may":
            if D == 1 and target is not None:
                ops.append(("grant_live", target.pos, False))
            elif D == 0:
                owns = self.sym.get(slots.get("o")) is not None and (self.sym[slots["o"]].owner == actor or (isinstance(self.sym[slots["o"]].owner, tuple) and actor in self.sym[slots["o"]].owner))
                used = self._grants_used[0] if self._grants_used else None
                parent = None if (self._root(actor) or owns) else used
                limit = self._grant_limit(sl, x, list(sl.get("k") or [])) if "m" in sl else None
                ops.append(("grant_add", {"pos": pos, "holder": slots["s"], "over": slots.get("o"), "actions": list(sl.get("k") or []), "limit": limit,
                                          "uses": x.get("uses"), "valid": x.get("valid"), "granter": actor, "parent": parent, "live": True,
                                          "delegated": bool(x.get("delegated")), "scope": x.get("scope")}))
        return ops

    # ---- the atomic commit --------------------------------------------------------------------------
    def _commit(self, ops):
        st = self._s if "atomic-commit" in gl.DISABLED else copy.deepcopy(self._s)          # the mutation applies operations to the LIVE state
        for i, op in enumerate(ops):
            if self.fail_at is not None and i == self.fail_at:
                raise InjectedFault(f"fault injected before operation {i} of {len(ops)}")
            self._run(st, op)
        if self.fail_at is not None and self.fail_at == len(ops):
            raise InjectedFault(f"fault injected before the swap ({len(ops)} operations done)")
        self._s = st                                   # the commit: one assignment replaces all derived state
        self.ops_run += len(ops)
        self._last_ops = len(ops)

    @staticmethod
    def _run(st, op):
        kind = op[0]
        if kind == "sym":
            st.sym[op[1]] = op[2]
        elif kind == "step":
            st.steps[op[1]] = op[2]
        elif kind == "root_add":
            st.roots = st.roots + (op[1],)
        elif kind == "log":
            st.log = op[1]
        elif kind == "book":
            b = st.books[op[1]]
            b[op[2]] = b.get(op[2], 0) + op[3]
        elif kind == "reserve":
            st.reserved[op[1]] = st.reserved.get(op[1], 0) + op[2]
        elif kind == "member_add":
            st.members[op[1]].setdefault(op[2], {})[op[3]] = op[4]
        elif kind == "member_del":
            st.members[op[1]].setdefault(op[2], {}).pop(op[3], None)
        elif kind == "reg_set":
            st.reg[op[1]][op[2]] = op[3]
        elif kind == "grant_add":
            st.grants.append(op[1])
        elif kind == "grant_live":
            for g in st.grants:
                if g["pos"] == op[1]:
                    g["live"] = op[2]
        elif kind == "grant_uses":
            for g in st.grants:
                if g["pos"] == op[1] and g.get("uses") is not None:
                    g["uses"] += op[2]
        elif kind == "item_add":
            st.items[op[1].pos] = op[1]
        elif kind == "item_state":
            st.items[op[1]].state = op[2]
        elif kind == "used_add":
            st.used.add(op[1])
        else:
            raise ValueError(f"unknown operation {kind}")

    # ---- digests ------------------------------------------------------------------------------------
    def digests(self):
        return gd.digests(self)

    def effect_digest(self):
        return gd.effect_digest(self)
