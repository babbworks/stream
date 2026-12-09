"""STREAM v0.1c reference kernel, native: section 13 over decoded entries.

    from kernel01c import Kernel
    k = Kernel(policy_resolver)            # policy_resolver: hex hash -> dict of policies
    verdicts = k.run(data)                 # bytes of a v0.1c log -> {position: Verdict}

Nothing here reads names or text. An identity is its Register index; its kind is a Register
index stated at birth (P11) or its role's default; quantities are whole steps of their unit
(d-057) and arithmetic is exact integers. The guards and effects follow section 13 and, where
13 says "unchanged", v0.1b section 5, in the same order and with the same codes. Decoding,
seals and the Register come from the reference codec (kernel/v0.1c/wire/stream_wire.py).
"""
# implements: v01c-kernel-identities v01c-kernel-derivation v01c-kernel-births v01c-kernel-laws v01c-kernel-links v01c-kernel-guards v01c-kernel-authority v01c-kernel-effects v01c-kernel-pipeline v01c-kernel-genesis v01c-anchor-authority v01c-anchor-limits v01c-grant-amendment v01c-deference v01c-context-entry v01c-batches v01c-bookkeeping-entries
import copy
import sys
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "wire"))
import stream_wire as w  # noqa: E402

PRINCIPAL, BOUNDARY, KIND, PACK, BOOK, THING, UNIT, ITEM = range(8)
TIME, PACKPROP, PEER, OUTSIDE, ISSUER = 8, 9, 10, 11, 12
REL = ["in", "is", "may", "to"]
CONTINUATION_BITS = 0b0011001
POLICIES = ["births.objects", "births.books", "births.kinds", "births.units", "births.principals",
            "class.inference", "ownership.for-without-grant", "resource.second-place", "issuer",
            "wire.type", "time.unit", "verbose-genesis", "step.limit"]


class Refusal(Exception):
    def __init__(self, code, reason):
        super().__init__(reason)
        self.code, self.reason = code, reason


@dataclass
class Verdict:
    pos: int
    accepted: bool
    code: int = 0
    reason: str = ""
    warnings: list = field(default_factory=list)


@dataclass
class Sym:
    kind: object                       # Register index of its kind
    owner: object                      # Register index, or a tuple of root indexes
    principal: bool = False
    cls: str = "record"                # for kinds: record | resource


@dataclass
class Item:
    pos: int
    c: int
    phase: str
    actor: int
    rec: int
    fact: dict
    slots: dict
    kind: str = "establishment"
    state: str = "live"
    link: str = None
    target: int = None
    anchor: int = None        # a time anchor: the time it set
    grant: int = None         # a time anchor: the grant it was made under, if any


class Kernel:
    def __init__(self, policy_resolver, kernel_hash=None):
        self.resolve_policy = policy_resolver
        self.kernel_hash = kernel_hash
        self.sym = {i: Sym(kind=KIND, owner="kernel", cls="resource" if i == ITEM else "record")
                    for i in (PRINCIPAL, BOUNDARY, KIND, PACK, BOOK, THING, UNIT, ITEM, OUTSIDE)}
        self.roots, self.log, self.policy, self.time = (), None, {}, None
        self.books = {"auth": {}, "obs": {}}
        self.reserved, self.members, self.reg = {}, {"auth": {}, "obs": {}}, {"auth": {}, "obs": {}}
        self.items, self.grants, self.used = {}, [], set()
        self.steps = {}                    # unit index -> decimal places (d-057)
        self.verdicts, self.warnings = {}, {}
        self.packs, self.peers = [], []
        self.issuers = set()                   # books declared issuers by a root (d-090)

    # ------------------------------------------------------------ the log
    def run(self, data):
        items, entries, register = w.read_log(data)
        self.register = register
        if self.kernel_hash is None:
            self.kernel_hash = items[0]["kernel"]
        by_pos = {e["pos"]: e for e in entries}
        batch = None
        for it in items:
            if it.get("control") == "batch":
                batch = (it["mode"], [])
            elif it.get("control") == "close":
                self._batch(batch[0], [by_pos[p] for p in batch[1]])
                batch = None
            elif "entry" in it:
                if batch is not None:
                    batch[1].append(it["entry"])
                else:
                    self.verdicts[it["entry"]] = self.submit(by_pos[it["entry"]])
        return self.verdicts

    def _batch(self, mode, entries):
        if mode == 1:
            for e in entries:
                self.verdicts[e["pos"]] = self.submit(e)
            return
        work = copy.deepcopy(self)
        results = [work.submit(e) for e in entries]
        bad = next((r for r in results if not r.accepted), None)
        if bad is None:
            self.__dict__.update(work.__dict__)
            for r in results:
                self.verdicts[r.pos] = r
            return
        for e in entries:
            self.verdicts[e["pos"]] = Verdict(e["pos"], False, bad.code, f"batch refused: entry {bad.pos} ({bad.reason})")

    def submit(self, entry):
        pos = entry["pos"]
        self.pos = pos
        work = copy.deepcopy(self) if len(entry["facts"]) > 1 else self
        try:
            if "genesis" in entry["facts"][0].get("extras", {}):
                work._genesis(pos, entry["facts"])
            else:
                for fact in entry["facts"]:
                    work._fact(pos, fact)
        except Refusal as r:
            return Verdict(pos, False, r.code, r.reason)
        if work is not self:
            self.__dict__.update(work.__dict__)
        return Verdict(pos, True, warnings=self.warnings.get(pos, []))

    # ------------------------------------------------------------ helpers
    def _id(self, x):
        return x["reg"] if isinstance(x, dict) and "reg" in x else None

    def _born_here(self, x, pos):
        return isinstance(x, dict) and "id" in x and x["id"].startswith(f"{pos}.")

    def _kind_of(self, x, default):
        k = x.get("kind")
        return default if k is None else k

    def _birth(self, x, pos, default_kind, actor, births, principal=False, cls_hint="record"):
        """A new identity: kind as stated (P11) or the role default; owner per section 13.3."""
        reg = self._id(x)
        if reg in self.sym or reg in births:
            return reg
        if not self._born_here(x, pos) and (reg is None or reg >= len(self.register)):
            raise Refusal(400, f"Register {reg} is not known")
        # Born here, or born by an entry that was refused: its index stays taken (P9), and the identity is
        # born where it is next used, with the kind its first birth stated (P14).
        kind = self._kind_of(x, default_kind) if self._born_here(x, pos) else \
            (self.register.kinds[reg] if self.register.kinds[reg] is not None else default_kind)
        if kind not in self.sym and kind not in births:            # a kind born with it
            if self.policy.get("births.kinds") != "allow":
                raise Refusal(401, "kind births are not allowed (births.kinds)")
            births[kind] = Sym(kind=KIND, owner=self.roots, cls=cls_hint)
        owner = self.roots if kind == OUTSIDE else (reg if principal else actor)
        pol = ("births.principals" if principal else "births.units" if kind == UNIT
               else "births.books" if kind in (BOOK, OUTSIDE) else "births.objects")
        if self.policy.get(pol) != "allow":
            raise Refusal(401, f"Register {reg} has not been declared ({pol} is {self.policy.get(pol)})")
        births[reg] = Sym(kind=kind, owner=owner, principal=principal)
        return reg

    def _look(self, reg, births):
        return births.get(reg) or self.sym.get(reg)

    def _owns(self, who, reg, births):
        s = self._look(reg, births)
        return s is not None and (s.owner == who or (isinstance(s.owner, tuple) and who in s.owner))

    def _root(self, who):
        return who in self.roots

    def _class(self, reg, births):
        s = self._look(reg, births)
        k = self._look(s.kind, births) if s else None
        return k.cls if k else "record"

    def _is_issuer(self, book, unit, births):
        """Outside books issue by their kind; a book a root declared an issuer issues record-class units (d-090)."""
        s = self._look(book, births)
        if s is not None and s.kind == OUTSIDE:
            return True
        return book in self.issuers and self._class(unit, births) != "resource"

    def _qty(self, unit, steps):
        return Decimal(steps).scaleb(-self.steps.get(unit, 0))

    @staticmethod
    def _within(amount, lim):
        """An amount (unit, steps) is within a limit (unit, steps) of the same unit (d-089)."""
        return lim is None or (amount is not None and amount[0] == lim[0] and amount[1] <= lim[1])

    @staticmethod
    def _min(a, b):
        if a is None or b is None:
            return a if b is None else b
        return (a[0], min(a[1], b[1])) if a[0] == b[0] else (a[0], -1)

    def _grant_limit(self, sl, x, actions):
        """A grant's limit counts steps of the unit it names (extra `unit`); an anchoring grant counts the
        log's time unit; a limit with neither is refused (412). d-089."""
        if "m" not in sl:
            return None
        if "unit" in x:
            return (self._id(x["unit"]), sl["m"]["steps"])
        if "anchor" in actions:
            return ("time", sl["m"]["steps"])
        raise Refusal(412, "a grant's limit names no unit")

    # ------------------------------------------------------------ authority
    def _grant_live(self, g, depth=0):
        if not g["live"] or g["uses"] == 0:
            return False
        v = g.get("valid") or {}
        if v and self.time is None:
            return False
        if self.time is not None and ("from" in v and self.time < v["from"] or "until" in v and self.time > v["until"]):
            return False
        if g["parent"] is None:
            return True
        if depth > int(self.policy.get("step.limit", 100000)):
            raise Refusal(708, "step limit reached while tracing authority")
        p = next((x for x in self.grants if x["pos"] == g["parent"]), None)
        return p is not None and self._grant_live(p, depth + 1)

    def _effective(self, g, depth=0):
        acts, lim = set(g["actions"]), g["limit"]
        if g["parent"] is None or depth > int(self.policy.get("step.limit", 100000)):
            return acts, lim
        p = next((x for x in self.grants if x["pos"] == g["parent"]), None)
        if p is None:
            return set(), lim
        pa, pl = self._effective(p, depth + 1)
        acts &= pa
        return acts, self._min(lim, pl)

    def _holds(self, actor, over, actions, limit, births, clip=True):
        if self._root(actor) or self._owns(actor, over, births):
            return "ok", None
        found = False
        for g in self.grants:
            if g["holder"] != actor or g["over"] != over or not self._grant_live(g):
                continue
            if self._under is not None and g["pos"] != self._under:
                continue
            found = True
            acts, lim = self._effective(g) if clip else (set(g["actions"]), g["limit"])
            if set(actions) <= acts and self._within(limit, lim):
                return "ok", g
        return ("exceeds" if found else "none"), None

    def _guard_rights(self, rec, actor, births):
        under, self._under = self._under, None
        try:
            if not self._root(rec) and self._holds(rec, self.log, ["record"], None, births)[0] != "ok":
                raise Refusal(709, "the recorder holds no right to write to this log")
            if rec != actor and self._holds(rec, actor, ["record"], None, births)[0] != "ok":
                raise Refusal(706, "the recorder holds no grant to record for the actor")
        finally:
            self._under = under

    # ------------------------------------------------------------ one fact
    def _fact(self, pos, fact):
        x = fact.get("extras", {})
        self._under = None
        if "genesis" in x:
            return self._genesis(pos, fact)
        if not self.roots:
            raise Refusal(210, "the first entry must be GENESIS")
        if "rec" not in x and "rec_from_context" not in fact:
            raise Refusal(403, "every entry names its recorder (rec)")
        rel = REL[fact["c"] >> 1 & 3]
        sl = fact["slots"]
        if rel == "is" and isinstance(sl.get("k"), dict) and sl["k"].get("reg") in (TIME, PACKPROP, PEER, ISSUER):
            return self._bookkeeping(pos, fact, x)
        if "context" in x:
            rec, actor = self._actor(fact, x, {})
            self.items[pos] = Item(pos, fact["c"], fact["phase"], actor, rec, fact, {}, kind="context")
            return None
        if rel == "may" and x.get("adjust") and any(l["kind"] == "cites" for l in fact.get("links", [])):
            self._amend(pos, fact, x)
        else:
            self._entry(pos, fact, x, rel)
        self._deference(pos, x)
        return None

    def _actor(self, fact, x, births):
        rec_x = x.get("rec") or fact.get("rec_from_context")
        rec = self._birth(rec_x, self.pos, PRINCIPAL, None, births, principal=True)
        actor = self._birth(x["for"], self.pos, PRINCIPAL, rec, births, principal=True) if "for" in x else rec
        for who in {rec, actor}:
            if self._look(who, births) is None:
                raise Refusal(403, "the recorder or actor is not known to this log")
        return rec, actor

    def _genesis(self, pos, facts):
        fact = facts[0]
        if self.roots:
            raise Refusal(211, "a log has one GENESIS")
        if pos != 1:
            raise Refusal(210, "GENESIS must be the first entry")
        g = fact["extras"]["genesis"]
        if not g["roots"]:
            raise Refusal(212, "GENESIS must name at least one root")
        if g["seed"] != self.kernel_hash:
            raise Refusal(200, "GENESIS seed is not this kernel")
        policy = self.resolve_policy(g["policy"])
        if not policy or any(p not in policy for p in POLICIES):
            raise Refusal(213, "the policy pack is missing or does not state every policy")
        self.policy = dict(policy)
        rec = self._id(fact["extras"]["rec"])
        self.roots = (rec,)                                   # P13: the recorder is the root
        births = {}
        kind = self._kind_of(fact["extras"]["rec"], PRINCIPAL)
        if kind not in self.sym:
            births[kind] = Sym(kind=KIND, owner=self.roots)
        births[rec] = Sym(kind=kind, owner=rec, principal=True)
        log = fact["slots"]["s"]
        self.log = self._id(log)
        lk = self._kind_of(log, BOUNDARY)
        if lk not in self.sym and lk not in births:
            births[lk] = Sym(kind=KIND, owner=self.roots)
        births[self.log] = Sym(kind=lk, owner=self.roots)
        # Further facts each birth a principal into the log; each is a root (d-091).
        for f in facts[1:]:
            sl = f["slots"]
            if w.rel_of(f["c"]) != "in" or "s" not in sl or self._id(sl.get("o")) != self.log \
                    or not self._born_here(sl["s"], pos):
                raise Refusal(212, "a further GENESIS fact births a root into the log")
            r = self._id(sl["s"])
            k = self._kind_of(sl["s"], PRINCIPAL)
            if k not in self.sym and k not in births:
                births[k] = Sym(kind=KIND, owner=None)
            births[r] = Sym(kind=k, owner=r, principal=True)
            self.roots = self.roots + (r,)
        for s in births.values():
            if s.kind == KIND and s.owner is None:
                s.owner = self.roots
        self.sym.update(births)
        for r in self.roots:
            self.members["auth"].setdefault(r, {})[self.log] = 1
        self.items[pos] = Item(pos, 0, "instant", rec, rec, fact, {}, kind="genesis")

    @staticmethod
    def _cited(fact):
        """The position a fact continues: the entry a move record cites (its fact 0, section 2.11), else
        its cites link."""
        if "move" in fact:
            return int(fact["cites"].split(".")[0])
        return next((int(l["path"].split(".")[0]) for l in fact.get("links", []) if l["kind"] == "cites"), None)

    # implements: v01c-anchor-reversal
    def _reverse_anchor(self, pos, fact, rec, actor, prop, cited):
        """mu on a time anchor (section 6): the clock returns to the previous live anchor. Only a time
        anchor can be continued; any other move or citation of a bookkeeping entry is refused."""
        if fact["c"] & 1 and cited is None:
            raise Refusal(600, "an undo cites the entry it undoes")
        t = self.items.get(cited)
        if t is None or t.kind == "genesis":
            raise Refusal(600, "cites: no such entry")
        if prop != TIME or t.anchor is None or fact["c"] ^ t.c != 1:
            raise Refusal(601, "of bookkeeping entries, only a time anchor can be continued, and only by undoing it")
        if t.state != "live":
            raise Refusal(602, "the anchor is already undone")
        granter = next((g["granter"] for g in self.grants if g["pos"] == t.grant), None)
        if not (self._root(actor) or (granter is not None and actor == granter)):
            raise Refusal(705, "only a root or the granter of the anchor's grant may reverse it")
        t.state = "undone"
        live = [i for i in self.items.values() if i.anchor is not None and i.state == "live"]
        self.time = max(live, key=lambda i: i.pos).anchor if live else None
        self.items[pos] = Item(pos, fact["c"], fact["phase"], actor, rec, fact, {}, kind="bookkeeping",
                               link="undo", target=t.pos)

    def _bookkeeping(self, pos, fact, x):
        rec, actor = self._actor(fact, x, {})
        prop = fact["slots"]["k"]["reg"]
        m = fact["slots"].get("m", {})
        cited = self._cited(fact)
        if fact["c"] & 1 or cited is not None:
            return self._reverse_anchor(pos, fact, rec, actor, prop, cited)
        if prop == ISSUER:
            if not self._root(actor):
                raise Refusal(705, "only a root may declare an issuer")
            book = self._id(fact["slots"].get("s"))
            if book not in self.sym:
                raise Refusal(400, "the book is not known")
            (self.issuers.add if m.get("int", 0) else self.issuers.discard)(book)
            self.items[pos] = Item(pos, fact["c"], fact["phase"], actor, rec, fact, {"s": book}, kind="bookkeeping")
            return
        if prop in (PACKPROP, PEER):
            action = "bind" if prop == PACKPROP else "record"
            if not self._root(actor) and self._holds(actor, self.log, [action], None, {})[0] != "ok":
                raise Refusal(705, f"no authority to {action} in this log")
            (self.packs if prop == PACKPROP else self.peers).append(m)
        else:
            if "int" not in m:
                raise Refusal(102, "time anchor not readable")
            t = m["int"]
            g = None
            if self.time is not None and t < self.time:
                raise Refusal(203, "time anchor goes backwards")
            if not self._root(actor):
                if self._holds(actor, self.log, ["anchor"], ("time", 0), {})[0] != "ok":
                    raise Refusal(705, "no authority to anchor time in this log")
                advance = ("time", t - (self.time if self.time is not None else t))
                verdict, g = self._holds(actor, self.log, ["anchor"], advance, {})
                if verdict != "ok":
                    raise Refusal(715, "the anchor advances the clock past its grant's limit")
                if g is not None and g["uses"] is not None:
                    g["uses"] -= 1
            self.time = t
            self.items[pos] = Item(pos, fact["c"], fact["phase"], actor, rec, fact, {}, kind="bookkeeping",
                                   anchor=t, grant=g["pos"] if g is not None else None)
            return
        self.items[pos] = Item(pos, fact["c"], fact["phase"], actor, rec, fact, {}, kind="bookkeeping")

    def _amend(self, pos, fact, x):
        rec, actor = self._actor(fact, x, {})
        cited = next(int(l["path"].split(".")[0]) for l in fact["links"] if l["kind"] == "cites")
        g = next((y for y in self.grants if y["pos"] == cited), None)
        if g is None or not g["live"]:
            raise Refusal(601, "adjust must cite a live grant")
        sl = fact["slots"]
        if self._id(sl.get("s")) != g["holder"]:
            raise Refusal(601, "an amendment names the same holder as its grant")
        acts = list(sl["k"]) if "k" in sl else list(g["actions"])
        if "m" in sl and "unit" not in x and g["limit"] is not None:
            lim = (g["limit"][0], sl["m"]["steps"])          # an amendment keeps the grant's unit
        else:
            lim = self._grant_limit(sl, x, acts) if "m" in sl else g["limit"]
        uses = x.get("uses", g["uses"])

        def le(a, b):
            return b is None or (a is not None and a <= b)
        if set(acts) <= set(g["actions"]) and self._within(lim, g["limit"]) and le(uses, g["uses"]):
            if not (actor in (g["granter"], g["holder"]) or self._root(actor) or self._owns(actor, g["over"], {})):
                raise Refusal(705, "no standing to amend this grant")
        elif self._holds(actor, g["over"], acts, lim, {}, clip=False)[0] != "ok" or \
                (actor == g["holder"] and not self._root(actor)):
            raise Refusal(707, "a widened grant exceeds what the amender holds")
        g["actions"], g["limit"], g["uses"] = acts, lim, uses
        self.items[pos] = Item(pos, fact["c"], fact["phase"], actor, rec, fact, {"o": g["over"]}, kind="amend")

    def _deference(self, pos, x):
        it = self.items.get(pos)
        if it is None or it.kind in ("genesis", "context", "bookkeeping"):
            return
        touched = {v for v in it.slots.values() if isinstance(v, int)}
        out = []
        for g in self.grants:
            if not (g.get("delegated") and g["live"] and g["over"] in touched and it.actor != g["holder"]):
                continue
            above, p = {g["granter"]}, g
            while p and p["parent"] is not None:
                p = next((y for y in self.grants if y["pos"] == p["parent"]), None)
                if p:
                    above.add(p["granter"])
            if self._root(it.actor) or it.actor in above:
                out.append(950)
                level = self.policy.get("deference", "warn")
                if level == "reason" and "reason" not in x:
                    out.append(951)
                if level == "acknowledge":
                    out.append(952)
        if out:
            self.warnings[pos] = out

    # ------------------------------------------------------------ ordinary entries
    def _entry(self, pos, fact, x, rel):
        c, phase, sl = fact["c"], fact["phase"], fact["slots"]
        F, S, M, O, D = c >> 6 & 1, c >> 5 & 1, c >> 4 & 1, c >> 3 & 1, c & 1
        births = {}
        rec, actor = self._actor(fact, x, births)
        links = fact.get("links", [])
        cites = self._cited(fact)                 # a move record's citation or a cites link (d-070, 13.5)

        # identities and births (13.3) --------------------------------------
        slots = {}
        located = "m" in sl
        if rel == "to":
            for r, d in (("s", BOOK), ("o", BOOK), ("k", UNIT)):
                if r in sl:
                    slots[r] = self._birth(sl[r], pos, d, actor, births)
            if "k" in slots and "step" in x and slots["k"] in births:
                self.steps[slots["k"]] = x["step"]
        elif rel == "in":
            member_default = THING
            if "k" in sl:
                kreg = self._id(sl["k"])
                if kreg not in self.sym and kreg not in births:
                    if self.policy.get("births.kinds") != "allow":
                        raise Refusal(401, "kind births are not allowed (births.kinds)")
                    births[kreg] = Sym(kind=KIND, owner=self.roots, cls="resource" if located else "record")
                member_default = kreg
                slots["k"] = kreg
            elif located:
                member_default = ITEM
            if "s" in sl:
                slots["s"] = self._birth(sl["s"], pos, member_default, actor, births)
            if "o" in sl:
                slots["o"] = self._birth(sl["o"], pos, BOUNDARY, actor, births)
            if "m" in sl:
                slots["m"] = self._birth(sl["m"], pos, THING, actor, births)
        elif rel == "is":
            for r in "so":
                if r in sl:
                    slots[r] = self._birth(sl[r], pos, THING, actor, births)
            if "k" in sl:
                kreg = self._id(sl["k"])
                if kreg not in self.sym and kreg not in births:
                    births[kreg] = Sym(kind=KIND, owner=self.roots)
                slots["k"] = kreg
        else:
            if "s" in sl:
                slots["s"] = self._birth(sl["s"], pos, PRINCIPAL, actor, births, principal=True)
            if "o" in sl:
                o = sl["o"]
                slots["o"] = self._birth(o, pos, BOUNDARY if self._id(o) == self.log else THING, actor, births)
            if "unit" in x:                                  # the unit of the grant's limit (d-089)
                u = self._birth(x["unit"], pos, UNIT, actor, births)
                if "step" in x and u in births:
                    self.steps[u] = x["step"]
        if "src" in x:
            slots["src"] = self._birth(x["src"], pos, PRINCIPAL, actor, births, principal=True)

        # derivation (13.2) ---------------------------------------------------
        if F == 1 and "src" not in x:
            raise Refusal(701, "a reported entry must name its source (src)")
        if "s" not in slots:
            raise Refusal(501, "the subject is absent, so O cannot be derived")
        dF = 1 if "src" in x else 0
        dS = 1 if self._class(slots["s"], births) == "resource" else 0
        dO = 0 if self._owns(actor, slots["s"], births) else 1
        if (dF, dS, dO) != (F, S, O):
            raise Refusal(500, f"stored F={F} S={S} O={O} but the log gives F={dF} S={dS} O={dO}")
        part = "obs" if F else "auth"

        # retire --------------------------------------------------------------
        retire = next((int(l["path"].split(".")[0]) for l in links if l["kind"] == "retire"), None)
        if retire is not None:
            t = self.items.get(retire)
            if not t:
                raise Refusal(600, "retire: no such entry")
            if t.kind not in ("pending", "inprogress") or t.state != "live":
                raise Refusal(602, "retire: not an open pending or in-progress item")
            if t.c != c or slots.get("s") != t.slots.get("s"):
                raise Refusal(601, "retire: the same position and subject as the item it closes")
            if not (actor == t.actor or self._root(actor) or self._owns(actor, t.slots.get("s"), {})):
                raise Refusal(705, "retire: no authority to close this item")
            self._guard_rights(rec, actor, births)
            self.sym.update(births)
            t.state = "retired"
            if t.kind == "pending" and REL[t.c >> 1 & 3] == "to" and "m" in t.fact["slots"]:
                key = (t.slots["s"], t.slots["k"])
                self.reserved[key] = self.reserved.get(key, 0) - t.fact["slots"]["m"]["steps"]
            self.items[pos] = Item(pos, c, phase, actor, rec, fact, slots, kind="retire", link="retire", target=t.pos)
            return

        # continuation links (13.5) --------------------------------------------
        target, link = None, None
        if phase == "end":
            t = self.items.get(cites)
            if not t or t.kind != "inprogress" or t.state != "live" or t.c != c:
                raise Refusal(603, "an end cites an open begin with the same position")
            target, link = t, "end"
        elif cites is not None:
            t = self.items.get(cites)
            if not t or t.kind == "genesis":
                raise Refusal(600, "cites: no such entry")
            d = c ^ t.c
            if d & ~CONTINUATION_BITS:
                raise Refusal(601, "the cells differ in bits a continuation can't change")
            if d & 16 and not (t.c & 16 and not c & 16):
                raise Refusal(601, "settling goes from pending to committed")
            if d & 16 and bool(d & 8) != (actor != t.actor):
                raise Refusal(601, "a settlement flips O exactly when the other party records it")
            for key in ("s", "o", "k"):
                if key in t.slots and slots.get(key) != t.slots.get(key):
                    raise Refusal(601, f"a continuation names the same {key} as what it cites")
            if d & 16:
                if t.kind != "pending" or t.state != "live":
                    raise Refusal(602, "the cited entry is not an open pending item")
                if rel == "to" and "m" in t.fact["slots"] and sl.get("m") != t.fact["slots"]["m"] \
                        and not (x.get("adjust") and x.get("reason")):
                    raise Refusal(601, "settling posts the pending amount, unless it adjusts with a reason (d-086)")
                link = "settle"
            elif d & 1 and D == 1:
                if t.kind != "establishment" or t.state != "live":
                    raise Refusal(602, "the cited entry is not live, or is already undone")
                link = "undo"
            else:
                link = "same act" if not d else "other side"
            target = t
        elif D == 1:
            raise Refusal(600, "an undo cites the entry it undoes")

        # evidence links -------------------------------------------------------
        under = None
        self._under = None
        for ln in links:
            kind = ln["kind"]
            if kind in ("cites", "retire", "peer"):
                continue
            p = int(ln["path"].split(".")[0])
            t = self.items.get(p)
            if not t or t.kind == "genesis":
                raise Refusal(610, f"{kind}: #{p} is not an entry")
            tF, tS, tM, tR = t.c >> 6 & 1, t.c >> 5 & 1, t.c >> 4 & 1, t.c >> 1 & 3
            R = REL.index(rel)
            if kind == "records":
                if not (tF == 1 and F == 0 and tR == R and tS == S):
                    raise Refusal(610, "records: turns a reported entry into an enacted one of the same relation and class")
                if rel == "to" and "m" in sl and t.fact["slots"].get("m") != sl["m"] and not x.get("adjust"):
                    raise Refusal(610, "records: the amount differs, so set adjust and give a reason")
                if x.get("adjust") and not x.get("reason"):
                    raise Refusal(610, "records: an adjustment needs a reason")
                if ("records", p, slots.get("o") or slots["s"]) in self.used:
                    raise Refusal(611, "already recorded into this book")
            elif kind == "actuates":
                if not (tF == 0 and (tM == 1 or t.phase == "begin") and F == 1 and tR == R):
                    raise Refusal(610, "actuates: links an intent to its reported outcome")
                if "outcome" not in x:
                    raise Refusal(610, "actuates: give the outcome")
                if ("actuates", p) in self.used:
                    raise Refusal(611, "already has a reported outcome")
            elif kind == "anticipates":
                if not (tM == 0 and M == 1):
                    raise Refusal(610, "anticipates: a forecast built from committed entries")
                if "model" not in x or "horizon" not in x:
                    raise Refusal(610, "anticipates: give the model and the horizon")
            elif kind == "realises":
                if not (tF == 1 and link == "settle"):
                    raise Refusal(610, "realises: an observation, cited by an entry that settles a pending item")
            elif kind == "under":
                if tR != 2 or t.state != "live":
                    raise Refusal(610, "under: cites a live grant")
                under = t.pos
            elif kind == "acknowledges":
                if t.state != "live":
                    raise Refusal(610, "acknowledges: cites a live entry")
                party = actor == t.actor or any(self._holds(actor, t.slots.get(s), [], None, {})[0] != "none"
                                                for s in ("s", "o"))
                if not party:
                    raise Refusal(610, "acknowledges: not a party to the entry")
                if ("acknowledges", p) in self.used:
                    raise Refusal(611, "already acknowledged")
        self._under = under
        if rel == "to" and M == 0 and phase in ("instant", "end") and not ("o" in slots and "k" in slots and "m" in sl):
            raise Refusal(704, "a transfer that posts needs from, to, unit and quantity")

        # quantities -------------------------------------------------------------
        q = sl["m"]["steps"] if rel == "to" and "m" in sl else None
        if q is not None and q <= 0:
            raise Refusal(710, "quantity must be greater than zero")
        limit = None

        if rel == "may" and limit is None and "m" in sl:
            limit = self._grant_limit(sl, x, list(sl.get("k") or []))

        # guards (13.6) ------------------------------------------------------------
        establishing = phase in ("instant", "end") and M == 0
        if rel == "in" and D == 0 and S == 1 and establishing:
            where = self.members[part].get(slots["s"], {})
            if any(bd != slots.get("o") for bd in where):
                raise Refusal(702, "a resource is already in another place")
        if rel == "to" and q is not None and "k" in slots and "o" in slots and part == "auth":
            kf, kt = (slots["s"], slots["k"]), (slots["o"], slots["k"])
            if D == 1:
                tq = target.fact["slots"]["m"]["steps"]
                if self.books[part].get(kt, 0) < tq and not self._is_issuer(slots["o"], slots["k"], births):
                    raise Refusal(703, "reversing would take the book below zero")
            elif phase != "sample":
                avail = self.books[part].get(kf, 0) - self.reserved.get(kf, 0)
                if link == "settle":
                    avail += target.fact["slots"]["m"]["steps"]
                if avail < q and not self._is_issuer(slots["s"], slots["k"], births):
                    raise Refusal(703, "not enough available")
        if D == 1 and link == "undo":
            if rel == "in" and slots.get("o") not in self.members[part].get(slots["s"], {}):
                raise Refusal(704, "not in that boundary")
            if rel == "is" and (slots["s"], slots.get("o")) not in self.reg[part]:
                raise Refusal(704, "nothing to withdraw")
        if rel == "to" and target is not None and link in ("undo", "settle") and target.slots.get("k") != slots.get("k"):
            raise Refusal(704, "unit differs from the cited entry")
        used_grant = None
        committed = not (M == 1 and link is None)
        if rel == "may" and committed and D == 0:
            uses = x.get("uses")
            valid = x.get("valid") or {}
            res, used_grant = self._holds(actor, slots.get("o"), list(sl.get("k") or []), limit, births)
            if res == "none":
                raise Refusal(705, "no authority over what is granted over")
            if res == "exceeds":
                raise Refusal(707, "this exceeds what the granter holds")
            if used_grant is not None:
                if 12 not in used_grant["actions"] and "grant" not in used_grant["actions"]:
                    raise Refusal(707, "re-granting needs the grant action")
                if used_grant.get("uses") is not None and (uses is None or uses > used_grant["uses"]):
                    raise Refusal(707, "uses may not exceed the granter's remaining uses")
                pv = used_grant.get("valid") or {}
                if "until" in pv and ("until" not in valid or valid["until"] > pv["until"]):
                    raise Refusal(707, "validity may not outlast the granter's")
                if "from" in pv and valid.get("from", pv["from"]) < pv["from"]:
                    raise Refusal(707, "validity may not start before the granter's")
        if rel == "may" and D == 1 and link == "undo":
            if not (self._root(actor) or target.actor == actor or self._owns(actor, target.slots.get("o"), {})):
                raise Refusal(705, "only the granter, the owner or a root may revoke")
        debit_grant = None
        if rel == "to" and D == 1 and link == "undo":
            debited = target.slots.get("o")
            if not (self._root(actor) or self._owns(actor, debited, {})):
                res_d, debit_grant = self._holds(actor, debited, ["pull"], (slots["k"], target.fact["slots"]["m"]["steps"]), {})
                if res_d != "ok":
                    raise Refusal(705, "reversing takes from a book that needs its owner's authority")
        if rel == "in" and committed and D == 0 and "o" in slots and not self._root(actor) \
                and not self._owns(actor, slots["o"], births):
            res, g = self._holds(actor, slots["o"], [c], None, births)
            if res != "ok":
                raise Refusal(705, "no authority over the boundary")
            used_grant = used_grant or g
        if O == 1 and committed and rel != "may":
            if rel == "to":
                qd = (slots["k"], q) if q is not None else None
                res, used_grant = self._holds(actor, slots["s"], [c], qd, births)
                if res != "ok":
                    res, used_grant = self._holds(actor, slots["s"], ["pull"], qd, births)
                res = "none" if res == "exceeds" else res
            elif rel == "in":
                if self._root(actor) or ("o" in slots and self._owns(actor, slots["o"], births)):
                    res = "ok"
                else:
                    res, used_grant = self._holds(actor, slots.get("o"), [c], None, births)
            else:
                res = "ok" if (self._root(actor) or F == 1) else self._holds(actor, slots["s"], [c], None, births)[0]
            if res == "none":
                raise Refusal(705, "no authority over the subject")
            if res == "exceeds":
                raise Refusal(707, "this exceeds what the granter holds")
        if debit_grant is not None:
            used_grant = debit_grant
        if under is not None:
            g = next((y for y in self.grants if y["pos"] == under), None)
            if g is None or g["holder"] != actor or not self._grant_live(g):
                raise Refusal(610, "under: the grant is not held by the actor, or is not live")
            used_grant = g
        self._guard_rights(rec, actor, births)

        # effects (13.8) -----------------------------------------------------------
        self.sym.update(births)
        kind = ("pending" if M == 1 else "inprogress" if phase == "begin" else "reading" if phase == "sample"
                else "establishment")
        item = Item(pos, c, phase, actor, rec, fact, slots, kind=kind, link=link, target=target.pos if target else None)
        if link == "end":
            target.state = "done"
        elif link == "settle":
            target.state = "settled"
        elif link == "undo":
            target.state = "undone"
        for ln in links:
            p = int(ln["path"].split(".")[0]) if "path" in ln else None
            if ln["kind"] == "records":
                self.used.add(("records", p, slots.get("o") or slots["s"]))
            elif ln["kind"] in ("actuates", "acknowledges"):
                self.used.add((ln["kind"], p))
        if used_grant is not None and used_grant.get("uses") is not None:
            if rel == "may" and D == 0 and M == 0 and phase in ("instant", "end"):
                used_grant["uses"] -= x["uses"]
            else:
                used_grant["uses"] -= 1
        if phase == "sample":
            pass
        elif M == 1:
            if rel == "to" and q is not None:
                key = (slots["s"], slots["k"])
                self.reserved[key] = self.reserved.get(key, 0) + q
        elif phase == "begin":
            pass
        else:
            self._apply(rel, D, part, slots, sl, x, q, limit, target, link, actor, used_grant, pos)
        self.items[pos] = item

    def _apply(self, rel, D, part, slots, sl, x, q, limit, target, link, actor, used_grant, pos):
        if rel == "to":
            unit = slots["k"]
            if link == "settle":
                key = (target.slots["s"], unit)
                self.reserved[key] = self.reserved.get(key, 0) - target.fact["slots"]["m"]["steps"]
            if D == 1:
                src, dst, q = target.slots["o"], target.slots["s"], target.fact["slots"]["m"]["steps"]
            else:
                src, dst = slots["s"], slots["o"]
            b = self.books[part]
            b[(src, unit)] = b.get((src, unit), 0) - q
            b[(dst, unit)] = b.get((dst, unit), 0) + q
        elif rel == "is":
            key = (slots["s"], slots.get("o"))
            self.reg[part][key] = None if D == 1 else sl.get("m")
        elif rel == "in":
            where = self.members[part].setdefault(slots["s"], {})
            if D == 1:
                where.pop(slots["o"], None)
            else:
                where[slots["o"]] = pos
        elif rel == "may":
            if D == 1 and target is not None:
                for g in self.grants:
                    if g["pos"] == target.pos:
                        g["live"] = False
            elif D == 0:
                parent = None if (self._root(actor) or self._owns(actor, slots.get("o"), {})) else (used_grant or {}).get("pos")
                self.grants.append({"pos": pos, "holder": slots["s"], "over": slots.get("o"),
                                    "actions": list(sl.get("k") or []), "limit": limit, "uses": x.get("uses"),
                                    "valid": x.get("valid"), "granter": actor, "parent": parent, "live": True,
                                    "delegated": bool(x.get("delegated"))})

    # ------------------------------------------------------------ views
    def balance(self, book, unit, part="auth"):
        return self._qty(unit, self.books[part].get((book, unit), 0))
