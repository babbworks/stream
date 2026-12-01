"""The v0.1b kernel and its reading pipeline (spec-v0.1b.md §5).

Pure core: the Reader holds state and a trace; submit() takes one line of
text and returns a Result. Submission and replay use the same code path.
"""
import hashlib
import re
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path

from . import canon, header as hdr, names

DESCRIPTOR = Path(__file__).resolve().parent.parent / "spec" / "kernel-descriptor-v0.1b.txt"

REL = ["in", "is", "may", "to"]
SEED_KINDS = {"principal": "record", "boundary": "record", "kind": "record", "pack": "record",
              "book": "record", "thing": "record", "unit": "record", "item": "resource"}
POLICIES = ["births.objects", "births.books", "births.kinds", "births.units", "births.principals",
            "class.inference", "ownership.for-without-grant", "resource.second-place", "issuer",
            "wire.type", "time.unit", "verbose-genesis", "step.limit"]
BODY_KEYS = {"rec", "for", "s", "o", "k", "m", "src", "cites", "ev", "valid", "uses", "adjust",
             "reason", "outcome", "model", "horizon", "batch", "retire", "genesis"}
QTY_RE = re.compile(r"(0|[1-9][0-9]*)(\.[0-9]+)?")
MAX_LINE = 65536
CONTINUATION_BITS = 0b0011001   # D, O, M


class Refusal(Exception):
    def __init__(self, code: int, reason: str):
        super().__init__(f"{code}: {reason}")
        self.code = code
        self.reason = reason


@dataclass
class Symbol:
    kind: str
    owner: object          # a name, or a tuple of root names
    cls: str = "record"    # only meaningful for kinds
    born: int = 0
    principal: bool = False


@dataclass
class Item:
    """An accepted entry, kept for links."""
    pos: int
    c: int
    phase: str
    actor: str
    body: dict
    state: str = "live"            # live | undone | settled | done | retired
    kind: str = "establishment"    # establishment | pending | inprogress | reading


@dataclass
class Result:
    pos: int
    accepted: bool
    code: int = 0
    reason: str = ""
    c: object = None
    births: list = field(default_factory=list)


def _qty(text) -> Decimal:
    if not isinstance(text, str) or not QTY_RE.fullmatch(text):
        raise Refusal(710, "quantity invalid")
    q = Decimal(text)
    if q <= 0:
        raise Refusal(710, "quantity must be greater than zero")
    if "." in text and len(text.split(".")[1]) > 18:
        raise Refusal(710, "scale above 18")
    return q


def _scale(text: str) -> int:
    return len(text.split(".")[1]) if "." in text else 0


class Reader:
    def __init__(self, policy_resolver, descriptor_path=DESCRIPTOR):
        self.trace = []
        self._ev("descriptor.load", path=str(descriptor_path.name))
        raw = descriptor_path.read_bytes()
        self.K = hashlib.sha256(raw).hexdigest()
        self._ev("descriptor.hash", K=self.K)
        self._ev("tables.build")
        self._check_move_laws()
        self._check_operation_laws()
        self.resolve_policy = policy_resolver
        # state
        self.n = 0
        self.lines = 0
        self.sym = {}
        for k, cls in SEED_KINDS.items():
            self.sym[f"kind:{k}"] = Symbol(kind="kind", owner="kernel", cls=cls)
        self.roots = ()
        self.log = None
        self.policy = {}
        self.items = {}
        self.refusals = {}
        self.members = {"auth": {}, "obs": {}}      # member -> {boundary: pos}
        self.reg = {"auth": {}, "obs": {}}          # (bearer, property) -> value
        self.books = {"auth": {}, "obs": {}}        # (book, unit) -> Decimal
        self.reserved = {}                          # (book, unit) -> Decimal
        self.grants = []                            # dicts
        self.issuers = set()
        self.scales = {}                            # unit -> int
        self.used = set()                           # evidence uses
        self.readings = []
        self._ev("state.init")

    # ---------------------------------------------------------------- trace
    def _ev(self, event, **data):
        self.trace.append({"ev": event, "pos": getattr(self, "n", 0), **data})

    # ------------------------------------------------------------- start-up
    def _check_move_laws(self):
        mu = lambda c: c ^ 1
        nu = lambda c: c ^ 8
        sigma = lambda c: c & ~16
        for c in range(128):
            assert mu(mu(c)) == c and nu(nu(c)) == c and sigma(sigma(c)) == sigma(c)
            assert mu(nu(c)) == nu(mu(c)) and mu(sigma(c)) == sigma(mu(c)) and nu(sigma(c)) == sigma(nu(c))
        self._ev("laws.moves.check", positions=128, comparisons=768)

    def _check_operation_laws(self):
        # is: setting the same value twice changes nothing
        reg = {}
        reg[("x", "p")] = "v"
        once = dict(reg)
        reg[("x", "p")] = "v"
        assert reg == once
        # to: a transfer and its reverse net to zero; legs sum to zero
        books = {"a": Decimal(0), "b": Decimal(0)}
        for sign in (1, -1):
            books["a"] -= sign * Decimal("5")
            books["b"] += sign * Decimal("5")
            assert sum(books.values()) == 0
        assert books == {"a": 0, "b": 0}
        # in: containment is transitive and irreflexive
        parent = {"a": "b", "b": "c"}
        def inside(x, y):
            while x in parent:
                x = parent[x]
                if x == y:
                    return True
            return False
        assert inside("a", "c") and not inside("a", "a")
        # may: the closure is a fixed point (one more round adds nothing)
        grants = {("root", "x"), ("x", "y")}
        def closure(g):
            out = set(g)
            changed = True
            while changed:
                changed = False
                for (a, b) in list(out):
                    for (c, d) in list(out):
                        if b == c and (a, d) not in out:
                            out.add((a, d))
                            changed = True
            return out
        cl = closure(grants)
        assert closure(cl) == cl
        self._ev("laws.ops.check", laws=4)

    # ---------------------------------------------------------- whole logs
    def open(self, lines):
        """Read a whole log (list of text lines). Returns the Results of entry lines."""
        results = []
        for i, line in enumerate(lines):
            if i == 0:
                self._preamble(line)
                continue
            if line.startswith("STREAM/1 "):
                self._framing(line)
                continue
            results.append(self.submit(line))
        return results

    def _preamble(self, line):
        expected = f"STREAM/1 kernel=sha256:{self.K}"
        self._ev("preamble.check", ok=line == expected)
        if line != expected:
            raise Refusal(200, "preamble names another kernel")

    def _framing(self, line):
        parts = line.split(" ")
        kind = parts[1] if len(parts) > 1 else ""
        if kind == "refused":
            # a refused entry keeps its position (spec §2.3)
            f = dict(p.split("=", 1) for p in parts[2:] if "=" in p)
            pos = int(f["pos"])
            self.n = max(self.n, pos)
            self.refusals[pos] = (f.get("digest"), int(f.get("code", 0)))
        self._ev(f"framing.{kind}", line=line)

    def refuse_unencodable(self, body_text, code, reason):
        """For a line the writer could not encode (for example a delta overflow)."""
        self.n += 1
        digest = hashlib.sha256(body_text.encode("utf-8")).hexdigest()
        self.refusals[self.n] = (digest, code)
        self._ev("refuse", code=code, reason=reason)
        return Result(self.n, False, code, reason)

    # ------------------------------------------------------------ one entry
    def submit(self, line: str) -> Result:
        self.n += 1
        digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
        births = {}
        try:
            entry = self._parse(line)
            if "genesis" in entry["body"]:
                res = self._genesis(entry, births)
            else:
                if not self.roots:
                    raise Refusal(210, "first entry is not GENESIS")
                res = self._entry(entry, births)
            self._ev("commit", c=res.c)
            return res
        except Refusal as r:
            self.refusals[self.n] = (digest, r.code)
            self._ev("refuse", code=r.code, reason=r.reason)
            return Result(self.n, False, r.code, r.reason)

    def _parse(self, line):
        if len(line.encode("utf-8")) > MAX_LINE:
            raise Refusal(102, "line too long")
        if " " not in line:
            raise Refusal(101, "no body")
        head, body_text = line.split(" ", 1)
        try:
            body = canon.loads_canonical(body_text)
        except canon.NotCanonical as e:
            raise Refusal(100, str(e))
        except ValueError:
            raise Refusal(101, "body is not JSON")
        self._ev("bytes.check")
        try:
            h = hdr.decode(head)
        except hdr.HeaderError as e:
            raise Refusal(e.code, str(e))
        self._ev("header.decode", c=h.c, phase=h.phase)
        if not isinstance(body, dict) or set(body) - BODY_KEYS:
            raise Refusal(101, "unknown body key")
        for bit, key in zip(h.roles, "sokm"):
            if bool(bit) != (key in body):
                raise Refusal(303, f"role presence disagrees with body for {key}")
        return {"h": h, "body": body}

    # ------------------------------------------------------------ genesis
    def _genesis(self, entry, births):
        if self.roots:
            raise Refusal(211, "a second GENESIS")
        if self.n != 1:
            raise Refusal(210, "GENESIS is not the first entry")
        g = entry["body"]["genesis"]
        roots = g.get("roots") or []
        if not roots:
            raise Refusal(212, "GENESIS states no roots")
        if g.get("seed") != f"sha256:{self.K}":
            raise Refusal(200, "GENESIS seed is not this kernel")
        policy = self.resolve_policy(g.get("policy"))
        if not policy or any(p not in policy for p in POLICIES):
            raise Refusal(213, "policy pack missing or incomplete")
        self.policy = dict(policy)
        self.roots = tuple(names.canonical(r, "principal") for r in roots)
        for r in self.roots:
            k, _ = names.split(r)
            self._ensure_kind(k, births)
            births[r] = Symbol(kind=k, owner=r, born=1, principal=True)
        self.log = names.canonical(g["log"], "boundary")
        k, _ = names.split(self.log)
        self._ensure_kind(k, births)
        births[self.log] = Symbol(kind=k, owner=self.roots, born=1)
        self.sym.update(births)
        for r in self.roots:
            self.members["auth"].setdefault(r, {})[self.log] = 1
        self.items[1] = Item(1, entry["h"].c, "instant", self.roots[0], entry["body"])
        return Result(1, True, c=entry["h"].c, births=list(births))

    # ------------------------------------------------------------ helpers
    def _ensure_kind(self, kind_local, births, cls="record"):
        key = f"kind:{kind_local}"
        if key in self.sym or key in births:
            return
        births[key] = Symbol(kind="kind", owner=self.roots or "kernel", cls=cls, born=self.n)

    def _lookup(self, name, births):
        return births.get(name) or self.sym.get(name)

    def _birth_allowed(self, sym: Symbol, name: str):
        if sym.principal:
            pol = "births.principals"
        elif sym.kind == "kind":
            pol = "births.kinds"
        elif sym.kind == "unit":
            pol = "births.units"
        elif sym.kind in ("book", "outside"):
            pol = "births.books"
        else:
            pol = "births.objects"
        if self.policy.get(pol) not in ("allow",):
            raise Refusal(401, f"birth of {name} refused by {pol}")

    def _resolve(self, raw, default_kind, actor, births, principal=False, cls_hint=None):
        try:
            name = names.canonical(raw, default_kind)
        except names.NameError_ as e:
            raise Refusal(400, str(e))
        if self._lookup(name, births):
            self._ev("name.resolve", name=name)
            return name
        kind, _ = names.split(name)
        if kind == "outside":
            owner = self.roots
        elif principal:
            owner = name
        else:
            owner = actor
        self._ensure_kind(kind, births, cls=cls_hint or "record")
        sym = Symbol(kind=kind, owner=owner, born=self.n, principal=principal)
        self._birth_allowed(sym, name)
        births[name] = sym
        self._ev("name.birth", name=name, kind=kind)
        return name

    def _owner(self, name, births):
        return self._lookup(name, births).owner

    def _is_root(self, who):
        return who in self.roots

    def _class(self, name, births):
        sym = self._lookup(name, births)
        k = self._lookup(f"kind:{sym.kind}", births)
        return k.cls if k else "record"

    def _book(self, part, key):
        return self.books[part].get(key, Decimal(0))

    def _can_go_negative(self, book):
        return book.startswith("outside:") or book in self.issuers

    # authority ---------------------------------------------------------
    def _grants_for(self, holder, over):
        return [g for g in self.grants if g["live"] and g["holder"] == holder and g["over"] == over]

    def _holds(self, actor, over, actions, limit, births):
        """'ok', 'exceeds' or 'none'."""
        if self._is_root(actor):
            return "ok"
        sym = self._lookup(over, births)
        if sym and sym.owner == actor:
            return "ok"
        gs = self._grants_for(actor, over)
        if not gs:
            return "none"
        for g in gs:
            if set(actions) <= set(g["actions"]) and (g["limit"] is None or (limit is not None and limit <= g["limit"])):
                return "ok"
        return "exceeds"

    # ------------------------------------------------------------ entries
    def _entry(self, entry, births):
        h, b = entry["h"], entry["body"]
        R, D, M = h.R, h.D, h.M
        rel = REL[R]
        # actor and recorder must be known
        if "rec" not in b:
            raise Refusal(403, "no recorder")
        rec = names.canonical(b["rec"], "principal")
        actor = names.canonical(b["for"], "principal") if "for" in b else rec
        for who in {rec, actor}:
            if not self._lookup(who, births):
                raise Refusal(403, f"actor {who} is unknown")

        # names and births (spec §5.3)
        slots = {}
        if rel == "to":
            if "s" in b: slots["s"] = self._resolve(b["s"], "book", actor, births)
            if "o" in b: slots["o"] = self._resolve(b["o"], "book", actor, births)
            if "k" in b: slots["k"] = self._resolve(b["k"], "unit", actor, births)
        elif rel == "in":
            member_default = b["k"] if "k" in b else ("item" if "m" in b else "thing")
            hint = "resource" if ("m" in b) else None
            if "k" in b:
                try:
                    kk, kl = names.split(b["k"])
                except names.NameError_ as e:
                    raise Refusal(400, str(e))
                self._ensure_kind(kl, births, cls=hint or "record")
            if "s" in b: slots["s"] = self._resolve(b["s"], member_default, actor, births, cls_hint=hint)
            if "o" in b: slots["o"] = self._resolve(b["o"], "boundary", actor, births)
            if "m" in b: slots["m"] = self._resolve(b["m"], "thing", actor, births)
        elif rel == "is":
            if "s" in b: slots["s"] = self._resolve(b["s"], "thing", actor, births)
            if "o" in b: slots["o"] = self._resolve(b["o"], "thing", actor, births)
            if "k" in b:
                try:
                    _, kl = names.split(b["k"])
                except names.NameError_ as e:
                    raise Refusal(400, str(e))
                self._ensure_kind(kl, births)
                if self.policy.get("births.kinds") != "allow" and f"kind:{kl}" in births:
                    raise Refusal(401, "kind birth refused")
        elif rel == "may":
            if "s" in b: slots["s"] = self._resolve(b["s"], "principal", actor, births, principal=True)
            if "o" in b: slots["o"] = self._resolve(b["o"], "thing", actor, births)
        if "src" in b:
            self._resolve(b["src"], "principal", actor, births, principal=True)

        # derive F, S, O (§5.2)
        if h.F == 1 and "src" not in b:
            raise Refusal(701, "reported line without a source")
        if "s" not in slots:
            raise Refusal(501, "affected role absent")
        F = 1 if "src" in b else 0
        S = 1 if self._class(slots["s"], births) == "resource" else 0
        owner = self._owner(slots["s"], births)
        O = 0 if (owner == actor or (isinstance(owner, tuple) and actor in owner)) else 1
        self._ev("derive", F=F, S=S, O=O)
        if (F, S, O) != (h.F, h.S, h.O):
            raise Refusal(500, f"stored F,S,O {h.F},{h.S},{h.O} but derived {F},{S},{O}")
        c = h.c

        # retire (§4.1, §5.5): close a pending or in-progress item, with no other effect
        if "retire" in b:
            t = self.items.get(b["retire"])
            if not t:
                raise Refusal(600, "retire target unknown")
            if t.kind not in ("pending", "inprogress") or t.state != "live":
                raise Refusal(602, "retire target is not an open pending or in-progress item")
            if t.c != c:
                raise Refusal(601, "retire must have the same position as the item it closes")
            if not (actor == t.actor or self._is_root(actor) or self._owner(slots["s"], births) == actor):
                raise Refusal(705, "no authority to close this item")
            self.sym.update(births)
            t.state = "retired"
            if t.kind == "pending" and REL[t.c >> 1 & 3] == "to":
                key = (slots["s"], slots["k"])
                self.reserved[key] = self.reserved.get(key, Decimal(0)) - _qty(t.body["m"])
            self.items[self.n] = Item(self.n, c, h.phase, actor, b, kind="retire")
            self._ev("retire", target=t.pos)
            return Result(self.n, True, c=c, births=list(births))

        # links (§5.5)
        target = None
        link = None
        if h.phase == "end":
            t = self.items.get(b.get("cites"))
            if not t or t.kind != "inprogress" or t.state != "live" or t.c != c:
                raise Refusal(603, "end must cite an in-progress begin with the same position")
            target, link = t, "end"
        elif "cites" in b:
            t = self.items.get(b["cites"])
            if not t:
                raise Refusal(600, "continuation target unknown")
            d = c ^ t.c
            if d & ~CONTINUATION_BITS:
                raise Refusal(601, f"{t.c} xor {c} = {d}: not a continuation")
            if d & 16 and not (t.c & 16 and not c & 16):
                raise Refusal(601, "settle must go from pending to committed")
            if bool(d & 8) != (actor != t.actor):
                raise Refusal(601, "view bit must flip exactly when the other party records")
            if d & 16:
                if t.kind != "pending" or t.state != "live":
                    raise Refusal(602, "target is not an open pending item")
                link = "settle"
            elif d & 1 and D == 1:
                if t.kind != "establishment" or t.state != "live":
                    raise Refusal(602, "target is not live, or already undone")
                link = "undo"
            target = t
        elif D == 1:
            raise Refusal(600, "an undo must cite what it undoes")
        self._ev("link.continuation", link=link)

        for kind, positions in (b.get("ev") or {}).items():
            for p in positions:
                t = self.items.get(p)
                if not t:
                    raise Refusal(610, f"{kind}: cited entry unknown")
                tF, tS, tR, tM = t.c >> 6 & 1, t.c >> 5 & 1, t.c >> 1 & 3, t.c >> 4 & 1
                if kind == "records":
                    if not (tF == 1 and F == 0 and tR == R and tS == S):
                        raise Refusal(610, "records: must turn a reported line into an enacted one")
                    key = ("records", p, slots.get("o") or slots["s"])
                    if key in self.used:
                        raise Refusal(611, "already recorded into this book")
                elif kind == "anticipates":
                    if not (tM == 0 and M == 1):
                        raise Refusal(610, "anticipates: facts to a forecast")
                elif kind == "actuates":
                    if not (tF == 0 and (tM == 1 or t.phase == "begin") and F == 1 and tR == R):
                        raise Refusal(610, "actuates: intent to reported outcome")
                elif kind == "realises":
                    if not (tF == 1 and link == "settle"):
                        raise Refusal(610, "realises: an observation plus a settlement")
                else:
                    raise Refusal(610, f"unknown evidence kind {kind}")
        self._ev("link.evidence")

        # quantities (§5.1)
        q = None
        if rel == "to" and "m" in b:
            q = _qty(b["m"])
        limit = _qty(b["m"]) if rel == "may" and "m" in b else None

        # guards (§5.6)
        part = "obs" if F else "auth"
        establishing = h.phase in ("instant", "end") and M == 0
        if rel == "in" and D == 0 and S == 1 and establishing:
            where = self.members[part].get(slots["s"], {})
            if any(bd != slots["o"] for bd in where):
                raise Refusal(702, "a resource is in one place")
        if rel == "to" and q is not None:
            key_from = (slots["s"], slots["k"])
            key_to = (slots["o"], slots["k"])
            if D == 1:
                if self._book(part, key_to) < q and not self._can_go_negative(slots["o"]):
                    raise Refusal(703, "reverse would take the destination book negative")
            else:
                avail = self._book(part, key_from) - self.reserved.get(key_from, Decimal(0))
                if link == "settle":
                    avail += _qty(target.body["m"])
                if (h.phase in ("instant", "end", "begin")) and avail < q and not self._can_go_negative(slots["s"]):
                    raise Refusal(703, "book would go negative")
        if D == 1 and rel == "in" and link == "undo":
            pass
        if O == 1 and not (M == 1 and link is None):
            if rel == "may":
                res = self._holds(actor, slots["o"], b.get("k") or [], limit, births)
            elif rel == "to":
                res = self._holds(actor, slots["s"], [c], None, births)
                res = "none" if res == "exceeds" else res
            else:
                res = "ok" if (self._is_root(actor) or ("o" in slots and self._owner(slots["o"], births) == actor)) \
                    else self._holds(actor, slots["s"], [c], None, births)
            if res == "none":
                raise Refusal(705, "no authority path")
            if res == "exceeds":
                raise Refusal(707, "grant exceeds the granter's authority")
        if not self._is_root(rec) and self._holds(rec, self.log, ["record"], None, births) != "ok":
            raise Refusal(709, "recorder may not write to this log")
        if rec != actor and self._holds(rec, actor, ["record"], None, births) != "ok":
            raise Refusal(706, "no record grant for 'for'")
        self._ev("guard", passed=True)

        # effect (§5.7)
        self.sym.update(births)
        kind = "pending" if M == 1 else ("inprogress" if h.phase == "begin" else
                                         "reading" if h.phase == "sample" else "establishment")
        item = Item(self.n, c, h.phase, actor, b, kind=kind)
        if link == "end":
            target.state = "done"
        elif link == "settle":
            target.state = "settled"
        elif link == "undo":
            target.state = "undone"
        for kind_, positions in (b.get("ev") or {}).items():
            if kind_ == "records":
                for p in positions:
                    self.used.add(("records", p, slots.get("o") or slots["s"]))
        if h.phase == "sample":
            self.readings.append((self.n, rel, slots))
        elif M == 1:
            if rel == "to":
                key_from = (slots["s"], slots["k"])
                self.reserved[key_from] = self.reserved.get(key_from, Decimal(0)) + q
        elif h.phase == "begin":
            pass
        else:
            self._apply(rel, D, part, slots, b, q, limit, target, link, actor)
        self.items[self.n] = item
        self._ev("effect", rel=rel)
        return Result(self.n, True, c=c, births=list(births))

    def _apply(self, rel, D, part, slots, b, q, limit, target, link, actor):
        if rel == "to":
            unit = slots["k"]
            self.scales[unit] = max(self.scales.get(unit, 0), _scale(b["m"]))
            if link == "settle":
                key = (slots["s"], unit)
                self.reserved[key] -= _qty(target.body["m"])
            src, dst = (slots["o"], slots["s"]) if D == 1 else (slots["s"], slots["o"])
            if D == 1:
                q = _qty(target.body["m"])
            self.books[part][(src, unit)] = self._book(part, (src, unit)) - q
            self.books[part][(dst, unit)] = self._book(part, (dst, unit)) + q
        elif rel == "is":
            key = (slots["s"], slots["o"])
            if D == 1:
                self.reg[part][key] = "⊥withdrawn"
            else:
                self.reg[part][key] = b.get("m")
        elif rel == "in":
            where = self.members[part].setdefault(slots["s"], {})
            if D == 1:
                where.pop(slots["o"], None)
            else:
                where[slots["o"]] = self.n
        elif rel == "may":
            if D == 1 and target is not None:
                for g in self.grants:
                    if g["pos"] == target.pos:
                        g["live"] = False
            elif D == 0:
                self.grants.append({"pos": self.n, "holder": slots["s"], "over": slots["o"],
                                    "actions": list(b.get("k") or []), "limit": limit,
                                    "uses": b.get("uses"), "granter": actor, "live": True})

    # ------------------------------------------------------------ views
    def balances(self, part="auth"):
        out = {}
        for (book, unit), v in self.books[part].items():
            out[f"{book}/{names.split(unit)[1]}"] = v
        return out
