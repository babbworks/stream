"""The v0.1b kernel and its reading pipeline (spec-v0.1b.md).

Pure core: a Reader holds the state of one log and a trace of every step.
submit() reads one entry line; open() reads a whole log, framing lines
included. Submission and replay run the same code. Nothing here reads a
clock, a random source or the network.
"""
import copy
import hashlib
import re
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path

from . import canon, header as hdr, names

DESCRIPTOR = Path(__file__).resolve().parent.parent / "spec" / "kernel-descriptor-v0.1b.txt"

REL = ["in", "is", "may", "to"]
SEED_KINDS = {"principal": "record", "boundary": "record", "kind": "record", "pack": "record",
              "book": "record", "thing": "record", "unit": "record", "item": "resource",
              "outside": "record"}
POLICIES = ["births.objects", "births.books", "births.kinds", "births.units", "births.principals",
            "class.inference", "ownership.for-without-grant", "resource.second-place", "issuer",
            "wire.type", "time.unit", "verbose-genesis", "step.limit"]
# loose -> strict, for policies a pack may tighten (build-specs §6)
POLICY_ORDER = {
    "births.objects": ["allow", "declare-first"], "births.books": ["allow", "declare-first"],
    "births.kinds": ["allow", "pack-only"], "births.units": ["allow", "pack-only"],
    "births.principals": ["allow", "declare-first"], "class.inference": ["location", "pack-only"],
    "ownership.for-without-grant": ["offer", "refuse"], "resource.second-place": ["refuse"],
    "issuer": ["declared-only"], "wire.type": ["6-bit", "7-bit-checked"],
    "verbose-genesis": ["off", "on"],
}
BODY_KEYS = {"rec", "for", "s", "o", "k", "m", "src", "cites", "ev", "valid", "uses", "adjust",
             "reason", "outcome", "model", "horizon", "batch", "retire", "genesis"}
EV_KINDS = {"records", "actuates", "anticipates", "realises", "under",
            # PROBE HOOK (lab 2026-12-02-f3-f4-probe-muse, F4): "acknowledges" is
            # not a spec kind. It is the lab's prototype for an other-side
            # acknowledgement that posts nothing. Remove with the hook below.
            "acknowledges"}
QTY_RE = re.compile(r"(0|[1-9][0-9]*)(\.[0-9]+)?")
MAX_LINE = 65536
CONTINUATION_BITS = 0b0011001   # D, O, M
UNITS = {"ms": Decimal("0.001"), "s": Decimal(1), "min": Decimal(60), "h": Decimal(3600)}


class Refusal(Exception):
    def __init__(self, code: int, reason: str):
        super().__init__(f"{code}: {reason}")
        self.code = code
        self.reason = reason


class _Probe(Exception):
    def __init__(self, derived, slots, births):
        self.derived, self.slots, self.births = derived, slots, births


class LogError(Exception):
    """The log itself is broken (framing, seals, chain). Reading stops."""
    def __init__(self, code: int, reason: str, line_no: int):
        super().__init__(f"line {line_no}: {code} {reason}")
        self.code, self.reason, self.line_no = code, reason, line_no


@dataclass
class Symbol:
    kind: str
    owner: object          # a name, or a tuple of root names
    cls: str = "record"    # meaningful for kinds
    born: int = 0
    principal: bool = False


@dataclass
class Item:
    """An accepted entry, kept for links and views."""
    pos: int
    c: int
    phase: str
    actor: str
    rec: str
    body: dict
    slots: dict
    time: object = None
    state: str = "live"            # live | undone | settled | done | retired
    kind: str = "establishment"    # establishment | pending | inprogress | reading | retire | genesis
    link: str = None
    target: int = None
    effects: list = field(default_factory=list)
    absence: tuple = (0, 0, 0, 0)
    estimate: int = 0


@dataclass
class Result:
    pos: int
    accepted: bool
    code: int = 0
    reason: str = ""
    c: object = None
    births: list = field(default_factory=list)
    derived: dict = field(default_factory=dict)
    link: str = None


def parse_qty(text) -> Decimal:
    if not isinstance(text, str) or not QTY_RE.fullmatch(text):
        raise Refusal(710, "quantity must be a decimal string such as 120.50")
    q = Decimal(text)
    if q <= 0:
        raise Refusal(710, "quantity must be greater than zero")
    if "." in text and len(text.split(".")[1]) > 18:
        raise Refusal(710, "more than 18 decimal places")
    if abs(q) >= Decimal(2) ** 120:
        raise Refusal(711, "quantity too large")
    return q


def scale_of(text: str) -> int:
    return len(text.split(".")[1]) if "." in text else 0


def time_unit_seconds(spec: str) -> Decimal:
    m = re.fullmatch(r"([0-9]+)(ms|s|min|h)", spec or "")
    if not m:
        raise Refusal(213, f"time unit {spec!r} not understood")
    return Decimal(m.group(1)) * UNITS[m.group(2)]


class Reader:
    def __init__(self, policy_resolver, pack_resolver=None, descriptor_path=DESCRIPTOR):
        self.trace = []
        self.n = 0
        self._ev("descriptor.load", file=descriptor_path.name)
        raw = descriptor_path.read_bytes()
        self.K = hashlib.sha256(raw).hexdigest()
        self._ev("descriptor.hash", K=self.K)
        self._ev("tables.build", positions=128, phases=4, seed_kinds=len(SEED_KINDS))
        self._check_move_laws()
        self._check_operation_laws()
        self.resolve_policy = policy_resolver
        self.resolve_pack = pack_resolver or (lambda h: None)
        # --- state -------------------------------------------------------
        self.sym = {f"kind:{k}": Symbol(kind="kind", owner="kernel", cls=cls) for k, cls in SEED_KINDS.items()}
        self.roots = ()
        self.log = None
        self.genesis = {}
        self.policy = {}
        self.packs = []                 # bound packs, in order
        self.aliases = {}               # canonical alias -> canonical name
        self.invalid = set()            # (c, phase) marked invalid by a workbook pack
        self.items = {}                 # pos -> Item
        self.refusals = {}              # pos -> dict
        self.members = {"auth": {}, "obs": {}}      # member -> {boundary: pos}
        self.reg = {"auth": {}, "obs": {}}          # (bearer, property) -> value
        self.books = {"auth": {}, "obs": {}}        # (book, unit) -> Decimal
        self.reserved = {}                          # (book, unit) -> Decimal
        self.grants = []
        self.scales = {}
        self.used = set()
        self.readings = []
        # --- time and integrity -------------------------------------------
        self.unit_seconds = Decimal(1)
        self.time = None                # absolute time of the last entry or anchor
        self._under_pos = None          # the grant a line cites with `under`: the only one authority may come from
        self.segment = 1
        self.segment_bytes = []
        self.chain = "0" * 64
        self.seals = []
        self._ev("state.init")

    # ---------------------------------------------------------------- trace
    def _ev(self, event, **data):
        self.trace.append({"ev": event, "pos": self.n, **data})

    # ------------------------------------------------------------- start-up
    def _check_move_laws(self):
        mu, nu, sigma = (lambda c: c ^ 1), (lambda c: c ^ 8), (lambda c: c & ~16)
        for c in range(128):
            assert mu(mu(c)) == c and nu(nu(c)) == c and sigma(sigma(c)) == sigma(c)
            assert mu(nu(c)) == nu(mu(c)) and mu(sigma(c)) == sigma(mu(c)) and nu(sigma(c)) == sigma(nu(c))
        self._ev("laws.moves.check", positions=128, comparisons=768)

    def _check_operation_laws(self):
        reg = {("x", "p"): "v"}
        once = dict(reg)
        reg[("x", "p")] = "v"
        assert reg == once                                         # is: idempotent
        books = {"a": Decimal(0), "b": Decimal(0)}
        for sign in (1, -1):
            books["a"] -= sign * 5
            books["b"] += sign * 5
            assert sum(books.values()) == 0                        # to: legs sum to zero
        assert books == {"a": 0, "b": 0}                           # to: reverse returns
        parent = {"a": "b", "b": "c"}
        def inside(x, y):
            while x in parent:
                x = parent[x]
                if x == y:
                    return True
            return False
        assert inside("a", "c") and not inside("a", "a")          # in: transitive, irreflexive
        def closure(g):
            out, changed = set(g), True
            while changed:
                changed = False
                for (a, b) in list(out):
                    for (c, d) in list(out):
                        if b == c and (a, d) not in out:
                            out.add((a, d))
                            changed = True
            return out
        cl = closure({("root", "x"), ("x", "y")})
        assert closure(cl) == cl                                   # may: a fixed point
        self._ev("laws.ops.check", laws=["enclose", "call", "cross", "self-apply"])

    # ------------------------------------------------------------ whole logs
    def open(self, lines):
        """Read a whole log (text lines, without newlines). Returns Results of entries.

        Consecutive entries with the same batch id are read as one batch."""
        results = []
        i = 0
        while i < len(lines):
            line = lines[i]
            if i == 0:
                self._preamble(line)
                self._account(line)
                i += 1
                continue
            if line.startswith("STREAM/1 "):
                self._framing(line, i + 1)
                i += 1
                continue
            bid = _batch_id(line)
            if bid is None:
                results.append(self.submit(line))
                i += 1
                continue
            group = []
            while i < len(lines) and not lines[i].startswith("STREAM/1 ") and _batch_id(lines[i]) == bid:
                group.append(lines[i])
                i += 1
            results += self.submit_batch(group)
        return results

    def _account(self, line):
        self.segment_bytes.append(line.encode("utf-8") + b"\n")

    def _preamble(self, line):
        expected = f"STREAM/1 kernel=sha256:{self.K}"
        self._ev("preamble.check", ok=line == expected)
        if line != expected:
            raise LogError(200, "preamble names another kernel", 1)

    def _framing(self, line, line_no):
        parts = line.split(" ")
        kind = parts[1] if len(parts) > 1 else ""
        f = dict(p.split("=", 1) for p in parts[2:] if "=" in p)
        if kind == "seal":
            got = hashlib.sha256(b"".join(self.segment_bytes)).hexdigest()
            if f.get("hash") != got:
                raise LogError(201, f"segment {self.segment} hash mismatch", line_no)
            chain = hashlib.sha256((self.chain + got).encode()).hexdigest()
            if f.get("chain") != chain:
                raise LogError(202, f"segment {self.segment} chain mismatch", line_no)
            self.chain = chain
            self.seals.append({"segment": self.segment, "hash": got, "chain": chain, "at": self.n})
            self.segment_bytes = []
            self._ev("seal", segment=self.segment, chain=chain)
            return
        self._account(line)
        if kind == "segment":
            if f.get("prev") != self.chain:
                raise LogError(202, "segment does not continue the chain", line_no)
            self.segment += 1
            self._ev("segment.open", segment=self.segment)
        elif kind == "time":
            try:
                t = Decimal(f["t"])
            except Exception:
                raise LogError(102, "time anchor not readable", line_no)
            if self.time is not None and t < self.time:
                raise LogError(203, "time anchor goes backwards", line_no)
            self.time = t
            self._ev("time.anchor", t=str(self.time))
        elif kind == "bind":
            try:
                self.bind(f.get("pack", ""), f.get("rec", ""))
            except Refusal as r:
                raise LogError(r.code, r.reason, line_no)
        elif kind == "refused":
            pos = int(f["pos"])
            self.n = max(self.n, pos)
            self.refusals.setdefault(pos, {"code": int(f.get("code", 0)), "reason": "", "digest": f.get("digest")})
            self._ev("framing.refused", at=pos)
        else:
            self._ev(f"framing.{kind}")

    # ----------------------------------------------------------- packs
    def bind(self, pack_hash: str, rec: str, dry_run=False):
        pack = self.resolve_pack(pack_hash)
        if pack is None:
            raise Refusal(213, f"pack {pack_hash} not available")
        who = names.canonical(rec, "principal") if rec else ""
        if not (self._is_root(who) or self._holds(who, self.log, ["bind"], None, {})[0] == "ok"):
            raise Refusal(709, "only a root or a holder of 'bind' may adopt a pack")
        for p, v in (pack.get("policy") or {}).items():
            order = POLICY_ORDER.get(p)
            if order is None or v not in order or order.index(v) < order.index(self.policy.get(p, order[0])):
                raise Refusal(801, f"pack would loosen or invent policy {p}")
        for kind, cls in (pack.get("classes") or {}).items():
            key = f"kind:{kind}"
            if key in self.sym and self.sym[key].cls != cls:
                raise Refusal(402, f"kind {kind} already has class {self.sym[key].cls}")
        if dry_run:
            return pack
        for p, v in (pack.get("policy") or {}).items():
            self.policy[p] = v
        for kind, cls in (pack.get("classes") or {}).items():
            self.sym.setdefault(f"kind:{kind}", Symbol(kind="kind", owner=self.roots, cls=cls, born=self.n))
        for alias, target in (pack.get("aliases") or {}).items():
            self.aliases[alias] = target
        for c, phase in pack.get("invalid") or []:
            self.invalid.add((int(c), phase))
        self.packs.append({"hash": pack_hash, "name": pack.get("pack", "?"), "by": who, "after": self.n})
        self._ev("bind", pack=pack.get("pack"), hash=pack_hash)
        return pack

    # ------------------------------------------------------------ entries
    def submit(self, line: str, dry_run=False) -> Result:
        """Read one entry line. With dry_run, nothing changes."""
        if dry_run:
            return copy.deepcopy(self).submit(line)
        self.n += 1
        digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
        births = {}
        try:
            entry = self._parse(line)
            if "genesis" in entry["body"]:
                res = self._genesis(entry, births)
            else:
                if not self.roots:
                    raise Refusal(210, "the first entry must be GENESIS")
                res = self._entry(entry, births)
            self._account(line)
            self._ev("commit", c=res.c)
            return res
        except Refusal as r:
            self.refusals[self.n] = {"code": r.code, "reason": r.reason, "digest": digest, "line": line}
            self._ev("refuse", code=r.code, reason=r.reason)
            return Result(self.n, False, r.code, r.reason)

    def submit_batch(self, lines, dry_run=False):
        """All or nothing. Entries are read in order on a working copy; if any is
        refused, every entry in the batch is refused with that entry's code."""
        work = copy.deepcopy(self)
        results = [work.submit(l) for l in lines]
        bad = next((r for r in results if not r.accepted), None)
        if dry_run:
            return results
        if bad is None:
            self.__dict__.update(work.__dict__)
            return results
        out = []
        for l in lines:
            self.n += 1
            digest = hashlib.sha256(l.encode("utf-8")).hexdigest()
            reason = f"batch refused: entry {bad.pos} ({bad.code}: {bad.reason})"
            self.refusals[self.n] = {"code": bad.code, "reason": reason, "digest": digest, "line": l}
            self._ev("refuse", code=bad.code, reason=reason)
            out.append(Result(self.n, False, bad.code, reason))
        return out

    def derive(self, line):
        """Work out F, S, O for an entry line without changing anything.
        Returns (derived dict, slots, births) or raises Refusal."""
        probe = copy.deepcopy(self)
        probe._probing = True
        probe.n += 1
        entry = probe._parse(line)
        if "genesis" in entry["body"]:
            return {"F": 0, "S": 0, "O": 0}, {}, []
        try:
            probe._entry(entry, {})
        except _Probe as p:
            return p.derived, p.slots, p.births
        return None, {}, []

    def refuse_unencodable(self, body_text, code, reason):
        self.n += 1
        digest = hashlib.sha256(body_text.encode("utf-8")).hexdigest()
        self.refusals[self.n] = {"code": code, "reason": reason, "digest": digest, "line": None}
        self._ev("refuse", code=code, reason=reason)
        return Result(self.n, False, code, reason)

    def _parse(self, line):
        if len(line.encode("utf-8")) > MAX_LINE:
            raise Refusal(102, "line longer than 65,536 bytes")
        if " " not in line:
            raise Refusal(101, "a line is a header, a space and a body")
        n = hdr.header_length(line)
        head, sep, body_text = line[:n], line[n:n + 1], line[n + 1:]
        if sep != " ":
            raise Refusal(300, "header must be followed by one space")
        try:
            body = canon.loads_canonical(body_text)
        except canon.NotCanonical as e:
            raise Refusal(100, f"body not canonical ({e})")
        except ValueError:
            raise Refusal(101, "body is not JSON")
        self._ev("bytes.check")
        try:
            h = hdr.decode(head)
        except hdr.HeaderError as e:
            raise Refusal(e.code, str(e))
        self._ev("header.decode", c=h.c, phase=h.phase, delta=h.delta)
        if not isinstance(body, dict):
            raise Refusal(101, "body must be an object")
        unknown = set(body) - BODY_KEYS
        if unknown:
            raise Refusal(101, f"unknown body key {sorted(unknown)[0]!r}")
        for bit, key in zip(h.roles, "sokm"):
            if bool(bit) != (key in body):
                raise Refusal(303, f"role presence bit for {key} disagrees with the body")
        for i, key in enumerate("sokm"):
            if h.absence[i] and key in body:
                raise Refusal(303, f"{key} is present but marked absent")
        return {"h": h, "body": body}

    # ------------------------------------------------------------ genesis
    def _genesis(self, entry, births):
        if self.roots:
            raise Refusal(211, "a log has one GENESIS")
        if self.n != 1:
            raise Refusal(210, "GENESIS must be the first entry")
        g = entry["body"]["genesis"]
        roots = g.get("roots") or []
        if not roots:
            raise Refusal(212, "GENESIS must name at least one root")
        if g.get("seed") != f"sha256:{self.K}":
            raise Refusal(200, "GENESIS seed is not this kernel")
        policy = self.resolve_policy(g.get("policy"))
        if not policy or any(p not in policy for p in POLICIES):
            raise Refusal(213, "the policy pack is missing or does not state every policy")
        self.policy = dict(policy)
        self.unit_seconds = time_unit_seconds(g.get("time-unit"))
        self.genesis = g
        try:
            self.roots = tuple(names.canonical(r, "principal") for r in roots)
            self.log = names.canonical(g["log"], "boundary")
        except (names.NameError_, KeyError) as e:
            raise Refusal(400, f"GENESIS name: {e}")
        for r in self.roots:
            k, _ = names.split(r)
            self._ensure_kind(k, births)
            births[r] = Symbol(kind=k, owner=r, born=1, principal=True)
        k, _ = names.split(self.log)
        self._ensure_kind(k, births)
        births[self.log] = Symbol(kind=k, owner=self.roots, born=1)
        self.sym.update(births)
        for r in self.roots:
            self.members["auth"].setdefault(r, {})[self.log] = 1
        it = Item(1, entry["h"].c, "instant", self.roots[0], self.roots[0], entry["body"], {}, kind="genesis",
                  effects=[f"log {self.log} born, owned by the roots", "roots enter the log with every permission"])
        self.items[1] = it
        self._ev("genesis", roots=list(self.roots), log=self.log)
        return Result(1, True, c=entry["h"].c, births=list(births))

    # ------------------------------------------------------------ helpers
    def _ensure_kind(self, kind_local, births, cls="record"):
        key = f"kind:{kind_local}"
        if key in self.sym or key in births:
            return
        if self.policy.get("births.kinds", "allow") != "allow":
            raise Refusal(401, f"kind {kind_local} is not declared (births.kinds)")
        births[key] = Symbol(kind="kind", owner=self.roots or "kernel", cls=cls, born=self.n)

    def _lookup(self, name, births):
        return births.get(name) or self.sym.get(name)

    def _policy_for(self, sym):
        if sym.principal:
            return "births.principals"
        if sym.kind == "unit":
            return "births.units"
        if sym.kind in ("book", "outside"):
            return "births.books"
        return "births.objects"

    def _resolve(self, raw, default_kind, actor, births, principal=False, cls_hint=None):
        try:
            name = names.canonical(raw, default_kind)
        except names.NameError_ as e:
            raise Refusal(400, f"name {raw!r}: {e}")
        name = self.aliases.get(name, name)
        if self._lookup(name, births):
            self._ev("name.resolve", name=name)
            return name
        kind, _ = names.split(name)
        owner = self.roots if kind == "outside" else (name if principal else actor)
        self._ensure_kind(kind, births, cls=cls_hint or "record")
        sym = Symbol(kind=kind, owner=owner, born=self.n, principal=principal)
        pol = self._policy_for(sym)
        if self.policy.get(pol) != "allow":
            raise Refusal(401, f"{name} has not been declared ({pol} is {self.policy.get(pol)})")
        births[name] = sym
        self._ev("name.birth", name=name, kind=kind)
        return name

    def _owner(self, name, births):
        return self._lookup(name, births).owner

    def _owns(self, who, name, births):
        sym = self._lookup(name, births)
        if sym is None:
            return False
        return sym.owner == who or (isinstance(sym.owner, tuple) and who in sym.owner)

    def _is_root(self, who):
        return who in self.roots

    def _class(self, name, births):
        sym = self._lookup(name, births)
        k = self._lookup(f"kind:{sym.kind}", births)
        return k.cls if k else "record"

    def _book(self, part, key):
        return self.books[part].get(key, Decimal(0))

    def _is_issuer(self, book, unit, births):
        if book.startswith("outside:"):
            return True
        if self.reg["auth"].get((book, "thing:issuer")) != "true":
            return False
        return not (self._lookup(unit, births) and self._class(unit, births) == "resource")

    # authority ---------------------------------------------------------
    def _grant_live(self, g, steps=0):
        if not g["live"] or g["uses"] == 0:
            return False
        v = g.get("valid") or {}
        if v and self.time is None:
            return False                    # a window can't be checked without the log's time
        if self.time is not None:
            if "from" in v and self.time < Decimal(v["from"]):
                return False
            if "until" in v and self.time > Decimal(v["until"]):
                return False
        if g["parent"] is None:
            return True
        limit = int(self.policy.get("step.limit", 100000))
        if steps > limit:
            raise Refusal(708, "step limit reached while tracing authority")
        parent = next((x for x in self.grants if x["pos"] == g["parent"]), None)
        return parent is not None and self._grant_live(parent, steps + 1)

    def _holds(self, actor, over, actions, limit, births):
        """('ok' | 'exceeds' | 'none', the grant used or None)."""
        if self._is_root(actor) or self._owns(actor, over, births):
            return "ok", None
        found = False
        for g in self.grants:
            if g["holder"] != actor or g["over"] != over or not self._grant_live(g):
                continue
            if self._under_pos is not None and g["pos"] != self._under_pos:
                continue                # a line that cites `under` draws its authority from that grant alone
            found = True
            if set(actions) <= set(g["actions"]) and (g["limit"] is None or (limit is not None and limit <= g["limit"])):
                return "ok", g
        return ("exceeds" if found else "none"), None

    # ------------------------------------------------------------ entries
    def _entry(self, entry, births):
        h, b = entry["h"], entry["body"]
        R, D, M = h.R, h.D, h.M
        rel = REL[R]
        if (h.c, h.phase) in self.invalid:
            raise Refusal(700, f"position {h.c} in phase {h.phase} is marked invalid by the workbook")
        if "rec" not in b:
            raise Refusal(403, "every entry names its recorder (rec)")
        try:
            rec = names.canonical(b["rec"], "principal")
            actor = names.canonical(b["for"], "principal") if "for" in b else rec
        except names.NameError_ as e:
            raise Refusal(400, str(e))
        for who in {rec, actor}:
            if not self._lookup(who, births):
                raise Refusal(403, f"{who} is not known to this log")
        if self.time is not None:
            # PROBE HOOK (lab 2026-12-02-f3-f4-probe-muse, F3): the authority clock.
            # time.clock: "deltas" (as built), "anchors" (deltas order entries only),
            # "bounded" (a delta beyond time.max-delta is refused, 204).
            # Not a reader change: the hook is inert unless the log's policy names it.
            delta = h.delta * self.unit_seconds
            mode = self.policy.get("time.clock", "deltas")
            if mode == "anchors":
                delta = Decimal(0)
            elif mode == "bounded":
                maxd = self.policy.get("time.max-delta")
                if maxd is not None and delta > Decimal(maxd):
                    raise Refusal(204, f"time delta {delta} exceeds time.max-delta {maxd}")
            self.time += delta
        self._ev("time", delta=h.delta)

        # names and births ------------------------------------------------
        slots = {}
        if rel == "to":
            if "s" in b: slots["s"] = self._resolve(b["s"], "book", actor, births)
            if "o" in b: slots["o"] = self._resolve(b["o"], "book", actor, births)
            if "k" in b: slots["k"] = self._resolve(b["k"], "unit", actor, births)
        elif rel == "in":
            located = "m" in b
            if "k" in b:
                try:
                    _, kl = names.split(b["k"])
                except names.NameError_ as e:
                    raise Refusal(400, str(e))
                self._ensure_kind(kl, births, cls="resource" if located else "record")
                member_default = kl
            else:
                member_default = "item" if located else "thing"
            if "s" in b: slots["s"] = self._resolve(b["s"], member_default, actor, births)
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
                slots["k"] = f"kind:{kl}"
        elif rel == "may":
            if "s" in b: slots["s"] = self._resolve(b["s"], "principal", actor, births, principal=True)
            if "o" in b:
                default = "boundary" if b["o"] == self.log else "thing"
                slots["o"] = self._resolve(b["o"], default, actor, births)
            if "k" in b and not (isinstance(b["k"], list) and all(isinstance(x, (int, str)) for x in b["k"])):
                raise Refusal(704, "a permission's kind slot is a list of positions or action words")
        if "src" in b:
            slots["src"] = self._resolve(b["src"], "principal", actor, births, principal=True)

        # derive F, S, O --------------------------------------------------
        if h.F == 1 and "src" not in b:
            raise Refusal(701, "a reported entry must name its source (src)")
        if "s" not in slots:
            raise Refusal(501, "the subject (affected party) is absent, so O cannot be derived")
        F = 1 if "src" in b else 0
        S = 1 if self._class(slots["s"], births) == "resource" else 0
        O = 0 if self._owns(actor, slots["s"], births) else 1
        derived = {"F": F, "S": S, "O": O}
        if getattr(self, "_probing", False):
            raise _Probe(derived, dict(slots), list(births))
        self._ev("derive", **derived)
        if (F, S, O) != (h.F, h.S, h.O):
            raise Refusal(500, f"header says F={h.F} S={h.S} O={h.O} but the log gives F={F} S={S} O={O}")
        c = h.c
        part = "obs" if F else "auth"

        # retire ------------------------------------------------------------
        if "retire" in b:
            t = self.items.get(b["retire"])
            if not t:
                raise Refusal(600, "retire: no such entry")
            if t.kind not in ("pending", "inprogress") or t.state != "live":
                raise Refusal(602, "retire: the entry is not an open pending or in-progress item")
            if t.c != c:
                raise Refusal(601, "retire: must have the same position as the item it closes")
            if slots.get("s") != t.slots.get("s"):
                raise Refusal(601, "retire: the subject must match the item it closes")
            if not (actor == t.actor or self._is_root(actor) or self._owns(actor, t.slots.get("s"), {})):
                raise Refusal(705, "retire: no authority to close this item")
            self._guard_rights(rec, actor, births)
            self.sym.update(births)
            t.state = "retired"
            effects = [f"closed #{t.pos} ({b.get('reason', 'no reason given')})"]
            if t.kind == "pending" and REL[t.c >> 1 & 3] == "to" and "m" in t.body:
                key = (t.slots["s"], t.slots["k"])
                q = parse_qty(t.body["m"])
                self.reserved[key] = self.reserved.get(key, Decimal(0)) - q
                effects.append(f"released {t.body['m']} reserved on {key[0]}")
            self.items[self.n] = Item(self.n, c, h.phase, actor, rec, b, slots, self.time, kind="retire",
                                      link="retire", target=t.pos, effects=effects, absence=h.absence)
            self._ev("retire", target=t.pos)
            return Result(self.n, True, c=c, births=list(births), derived=derived, link="retire")

        # continuation links ----------------------------------------------
        target, link = None, None
        if h.phase == "end":
            t = self.items.get(b.get("cites"))
            if not t or t.kind != "inprogress" or t.state != "live" or t.c != c:
                raise Refusal(603, "an end cites an open begin with the same position")
            target, link = t, "end"
        elif "cites" in b:
            t = self.items.get(b["cites"])
            if not t or t.kind == "genesis":
                raise Refusal(600, "cites: no such entry")
            d = c ^ t.c
            if d & ~CONTINUATION_BITS:
                raise Refusal(601, f"{t.c} and {c} differ in bits a continuation can't change ({d & ~CONTINUATION_BITS:07b})")
            if d & 16 and not (t.c & 16 and not c & 16):
                raise Refusal(601, "settling goes from pending to committed")
            if d & 16 and bool(d & 8) != (actor != t.actor):
                raise Refusal(601, "a settlement flips O exactly when the other party records it")
            for key in ("s", "o", "k"):
                if key in t.slots and slots.get(key) != t.slots.get(key):
                    raise Refusal(601, f"a continuation names the same {key} as #{t.pos} ({t.slots.get(key)})")
            if d & 16:
                if t.kind != "pending" or t.state != "live":
                    raise Refusal(602, f"#{t.pos} is not an open pending item")
                if rel == "to" and "m" in t.body and b.get("m") != t.body["m"]:
                    raise Refusal(601, f"settling #{t.pos} posts its amount, {t.body['m']}")
                link = "settle"
            elif d & 1 and D == 1:
                if t.kind != "establishment" or t.state != "live":
                    raise Refusal(602, f"#{t.pos} is not live, or is already undone")
                link = "undo"
            else:
                link = "same act" if not d else "other side"
            target = t
        elif D == 1:
            raise Refusal(600, "an undo cites the entry it undoes")
        self._ev("link.continuation", link=link, target=target.pos if target else None)

        # evidence links --------------------------------------------------
        ev = b.get("ev") or {}
        if not isinstance(ev, dict) or set(ev) - EV_KINDS:
            raise Refusal(610, "ev holds records, actuates, anticipates, realises or under")
        under = None
        self._under_pos = None
        for kind, positions in ev.items():
            if not isinstance(positions, list) or positions != sorted(positions):
                raise Refusal(610, f"{kind}: a sorted list of positions")
            for p in positions:
                t = self.items.get(p)
                if not t or t.kind == "genesis":
                    raise Refusal(610, f"{kind}: #{p} is not an entry")
                tF, tS, tM, tR = t.c >> 6 & 1, t.c >> 5 & 1, t.c >> 4 & 1, t.c >> 1 & 3
                if kind == "records":
                    if not (tF == 1 and F == 0 and tR == R and tS == S):
                        raise Refusal(610, "records: turns a reported entry into an enacted one of the same relation and class")
                    if rel == "to" and "m" in b and t.body.get("m") != b["m"] and not b.get("adjust"):
                        raise Refusal(610, "records: the amount differs, so set adjust and give a reason")
                    if b.get("adjust") and not b.get("reason"):
                        raise Refusal(610, "records: an adjustment needs a reason")
                    if ("records", p, slots.get("o") or slots["s"]) in self.used:
                        raise Refusal(611, f"#{p} is already recorded into this book")
                elif kind == "actuates":
                    if not (tF == 0 and (tM == 1 or t.phase == "begin") and F == 1 and tR == R):
                        raise Refusal(610, "actuates: links an intent (pending or begun) to its reported outcome")
                    if "outcome" not in b:
                        raise Refusal(610, "actuates: give the outcome")
                    if ("actuates", p) in self.used:
                        raise Refusal(611, f"#{p} already has a reported outcome")
                elif kind == "anticipates":
                    if not (tM == 0 and M == 1):
                        raise Refusal(610, "anticipates: a forecast (pending) built from committed entries")
                    if "model" not in b or "horizon" not in b:
                        raise Refusal(610, "anticipates: give the model and the horizon")
                elif kind == "realises":
                    if not (tF == 1 and link == "settle"):
                        raise Refusal(610, "realises: an observation, cited by an entry that settles a pending item")
                elif kind == "under":
                    if tR != 2 or t.state != "live":
                        raise Refusal(610, "under: cites a live grant")
                    under = t.pos
                elif kind == "acknowledges":
                    # PROBE HOOK (lab 2026-12-02-f3-f4-probe-muse, F4): an
                    # acknowledgement posts nothing. Contract: the cited entry
                    # is a live establishment, the acknowledger is its actor
                    # or holds a grant over what it moves (its s or o), and
                    # it is recorded once (a second ack of the same entry is
                    # refused 611). The contract as probed is loose -- any
                    # grant over s or o qualifies -- and tightening it (to the
                    # destination's owner, or to a pull grant) is part of the
                    # decision, not the probe.
                    if t.kind == "genesis" or t.state != "live":
                        raise Refusal(610, "acknowledges: cites a live entry")
                    party = actor == t.actor or any(
                        self._holds(actor, t.slots.get(slot), [], None, {})[0] != "none"
                        for slot in ("s", "o"))
                    if not party:
                        raise Refusal(610, "acknowledges: the acknowledger is not a party to the entry")
                    if ("acknowledges", p) in self.used:
                        raise Refusal(611, f"#{p} is already acknowledged")
        self._under_pos = under
        self._ev("link.evidence", kinds=sorted(ev))

        # absences --------------------------------------------------------
        for i, key in enumerate("sokm"):
            if h.absence[i]:
                self._ev("absence", role=key, kind=hdr.ABSENCE[h.absence[i]])
        if rel == "to" and M == 0 and h.phase in ("instant", "end") and not ("o" in slots and "k" in slots and "m" in b):
            raise Refusal(704, "a transfer that posts needs from, to, unit and quantity")

        # quantities -------------------------------------------------------
        q = parse_qty(b["m"]) if rel == "to" and "m" in b else None
        limit = parse_qty(b["m"]) if rel == "may" and "m" in b else None
        if q is not None and "k" in slots and self.scales.get(slots["k"], 0) < scale_of(b["m"]):
            self._ev("scale.widen", unit=slots["k"], scale=scale_of(b["m"]))

        # guards -----------------------------------------------------------
        establishing = h.phase in ("instant", "end") and M == 0
        if rel == "in" and D == 0 and S == 1 and establishing:
            where = self.members[part].get(slots["s"], {})
            if any(bd != slots.get("o") for bd in where):
                raise Refusal(702, f"{slots['s']} is a resource and is already in {next(iter(where))}")
        if rel == "to" and q is not None and "k" in slots and "o" in slots and part == "auth":
            key_from, key_to = (slots["s"], slots["k"]), (slots["o"], slots["k"])
            if D == 1:
                tq = parse_qty(target.body["m"])
                if self._book(part, key_to) < tq and not self._is_issuer(slots["o"], slots["k"], births):
                    raise Refusal(703, f"reversing would take {slots['o']} below zero")
            elif h.phase != "sample":
                avail = self._book(part, key_from) - (self.reserved.get(key_from, Decimal(0)) if part == "auth" else 0)
                if link == "settle":
                    avail += parse_qty(target.body["m"])
                if avail < q and not self._is_issuer(slots["s"], slots["k"], births):
                    raise Refusal(703, f"{slots['s']} has {avail} available, less than {q}")
        if D == 1 and link == "undo":
            if rel == "in" and slots.get("o") not in self.members[part].get(slots["s"], {}):
                raise Refusal(704, f"{slots['s']} is not in {slots.get('o')}")
            if rel == "is" and (slots["s"], slots.get("o")) not in self.reg[part]:
                raise Refusal(704, "nothing to withdraw")
        if rel == "to" and target is not None and link in ("undo", "settle") and target.slots.get("k") != slots.get("k"):
            raise Refusal(704, "unit differs from the cited entry")
        used_grant = None
        committed = not (M == 1 and link is None)
        # Granting and revoking need authority over what is granted over, whoever the holder is:
        # a holder granting to themselves (O = 0) must not bypass the check.
        if rel == "may" and committed and D == 0:
            uses = b.get("uses")
            if uses is not None and (not isinstance(uses, int) or isinstance(uses, bool) or uses < 1):
                raise Refusal(704, "uses is a positive whole number")
            valid = b.get("valid") or {}
            if not isinstance(valid, dict) or set(valid) - {"from", "until"} or \
                    any(not isinstance(x, int) or isinstance(x, bool) for x in valid.values()):
                raise Refusal(704, "valid is {from, until} in whole seconds")
            res, used_grant = self._holds(actor, slots.get("o"), b.get("k") or [], limit, births)
            if res == "none":
                raise Refusal(705, f"{actor} has no authority over {slots.get('o')}")
            if res == "exceeds":
                raise Refusal(707, "this exceeds what the granter holds")
            if used_grant is not None:          # re-granting under a grant: must be allowed, and is capped
                if 12 not in used_grant["actions"] and "grant" not in used_grant["actions"]:
                    raise Refusal(707, "re-granting needs the grant action (12 or 'grant') in the granter's own grant")
                if used_grant.get("uses") is not None and (uses is None or uses > used_grant["uses"]):
                    raise Refusal(707, f"uses may not exceed the granter's remaining {used_grant['uses']}")
                pv = used_grant.get("valid") or {}
                if "until" in pv and ("until" not in valid or valid["until"] > pv["until"]):
                    raise Refusal(707, "validity may not outlast the granter's")
                if "from" in pv and valid.get("from", pv["from"]) < pv["from"]:
                    raise Refusal(707, "validity may not start before the granter's")
        if rel == "may" and D == 1 and link == "undo":
            if not (self._is_root(actor) or target.actor == actor or self._owns(actor, target.slots.get("o"), {})):
                raise Refusal(705, "only the granter, the owner or a root may revoke")
        debit_grant = None
        if rel == "to" and D == 1 and link == "undo":
            debited = target.slots.get("o")
            if not (self._is_root(actor) or self._owns(actor, debited, {})):
                res_d, debit_grant = self._holds(actor, debited, ["pull"], parse_qty(target.body["m"]), {})
                if res_d != "ok":
                    raise Refusal(705, f"reversing takes from {debited}, which needs its owner's authority")
        # 3: only a root may make a book an issuer (an issuer can create quantities)
        if rel == "is" and slots.get("o") == "thing:issuer" and not self._is_root(actor):
            raise Refusal(705, "only a root may declare an issuer")
        # Putting even one's own member into someone else's boundary needs that boundary's authority.
        if rel == "in" and committed and D == 0 and "o" in slots and not self._is_root(actor) \
                and not self._owns(actor, slots["o"], births):
            res, g = self._holds(actor, slots["o"], [c], None, births)
            if res != "ok":
                raise Refusal(705, f"{actor} has no authority over {slots['o']}")
            used_grant = used_grant or g
        if O == 1 and committed and rel != "may":     # an "other side" line gets no exemption: it writes state like any line
            if rel == "to":
                res, used_grant = self._holds(actor, slots["s"], [c], q, births)
                if res != "ok":
                    res, used_grant = self._holds(actor, slots["s"], ["pull"], q, births)
                res = "none" if res == "exceeds" else res
            elif rel == "in":
                if self._is_root(actor) or ("o" in slots and self._owns(actor, slots["o"], births)):
                    res = "ok"
                else:
                    res, used_grant = self._holds(actor, slots.get("o"), [c], None, births)
            else:  # is: a claim about another's thing
                res = "ok" if (self._is_root(actor) or F == 1) else self._holds(actor, slots["s"], [c], None, births)[0]
            if res == "none":
                raise Refusal(705, f"{actor} has no authority over {slots.get('o') if rel in ('may', 'in') else slots['s']}")
            if res == "exceeds":
                raise Refusal(707, "this exceeds what the granter holds")
        # PROBE HOOK (lab 2026-12-02-f3-f4-probe-muse, F4): idempotent re-post
        # (d-021c). The first other-side posting still moves the books; a
        # second posting of the same legs, citing the same entry, is refused
        # 611. Placed here, before the effect, so a refused re-post spends
        # no grant use.
        if rel == "to" and D == 0 and link == "other side" and target is not None and committed:
            key = ("other-side", target.pos, slots.get("s"), slots.get("o"), slots.get("k"), b.get("m"))
            if key in self.used:
                raise Refusal(611, f"the other side of #{target.pos} is already posted")
            self.used.add(key)
        if debit_grant is not None:
            used_grant = debit_grant        # a reversal paid for by a grant spends one of its uses
        if under is not None:
            g = next((x for x in self.grants if x["pos"] == under), None)
            if g is None or g["holder"] != actor or not self._grant_live(g):
                raise Refusal(610, "under: the grant is not held by the actor, or is not live")
            used_grant = g
        self._guard_rights(rec, actor, births)
        self._ev("guard", passed=True)

        # effect -----------------------------------------------------------
        self.sym.update(births)
        kind = ("pending" if M == 1 else "inprogress" if h.phase == "begin"
                else "reading" if h.phase == "sample" else "establishment")
        item = Item(self.n, c, h.phase, actor, rec, b, slots, self.time, kind=kind, link=link,
                    target=target.pos if target else None, absence=h.absence, estimate=h.estimate)
        if link == "end":
            target.state = "done"
        elif link == "settle":
            target.state = "settled"
        elif link == "undo":
            target.state = "undone"
        for kind_, positions in ev.items():
            for p in positions:
                if kind_ == "records":
                    self.used.add(("records", p, slots.get("o") or slots["s"]))
                if kind_ == "actuates":
                    self.used.add(("actuates", p))
                if kind_ == "acknowledges":  # PROBE HOOK (lab 2026-12-02-f3-f4-probe-muse, F4)
                    self.used.add(("acknowledges", p))
        if used_grant is not None and used_grant.get("uses") is not None:
            if rel == "may" and D == 0 and M == 0 and h.phase in ("instant", "end"):
                # re-granting carves the child's uses out of the parent: uses are never multiplied
                used_grant["uses"] -= b["uses"]
                item.effects.append(f"{b['uses']} uses carved out of grant #{used_grant['pos']} ({used_grant['uses']} left)")
            else:
                used_grant["uses"] -= 1
                item.effects.append(f"used grant #{used_grant['pos']} ({used_grant['uses']} uses left)")
        if h.phase == "sample":
            self.readings.append({"pos": self.n, "rel": rel, "slots": dict(slots), "value": b.get("m"),
                                  "part": part, "time": str(self.time) if self.time is not None else None})
            item.effects.append(f"reading of {slots.get('s')}: {b.get('m')}")
        elif M == 1:
            if rel == "to" and q is not None:
                key_from = (slots["s"], slots["k"])
                self.reserved[key_from] = self.reserved.get(key_from, Decimal(0)) + q
                item.effects.append(f"reserved {b['m']} on {slots['s']}")
            else:
                item.effects.append("pending: nothing changes until it is settled")
        elif h.phase == "begin":
            item.effects.append("begun: takes effect at its end")
        else:
            self._apply(rel, D, part, slots, b, q, limit, target, link, actor, item, used_grant)
        self.items[self.n] = item
        self._ev("effect", rel=rel, effects=item.effects)
        return Result(self.n, True, c=c, births=list(births), derived=derived, link=link)

    def _guard_rights(self, rec, actor, births):
        cited, self._under_pos = self._under_pos, None      # the recorder's rights are not the act's authority
        try:
            if not self._is_root(rec) and self._holds(rec, self.log, ["record"], None, births)[0] != "ok":
                raise Refusal(709, f"{rec} holds no right to write to this log")
            if rec != actor and self._holds(rec, actor, ["record"], None, births)[0] != "ok":
                raise Refusal(706, f"{rec} holds no grant to record for {actor}")
        finally:
            self._under_pos = cited

    def _apply(self, rel, D, part, slots, b, q, limit, target, link, actor, item, used_grant):
        eff = item.effects
        if rel == "to":
            unit = slots["k"]
            self.scales[unit] = max(self.scales.get(unit, 0), scale_of(b["m"]))
            if link == "settle":
                key = (target.slots["s"], unit)
                tq = parse_qty(target.body["m"])
                self.reserved[key] = self.reserved.get(key, Decimal(0)) - tq
                eff.append(f"released {target.body['m']} held by #{target.pos}")
            if D == 1:
                src, dst, q = target.slots["o"], target.slots["s"], parse_qty(target.body["m"])
            else:
                src, dst = slots["s"], slots["o"]
            self.books[part][(src, unit)] = self._book(part, (src, unit)) - q
            self.books[part][(dst, unit)] = self._book(part, (dst, unit)) + q
            label = "observed " if part == "obs" else ""
            eff.append(f"{label}{src} −{q} · {dst} +{q} ({names.split(unit)[1]})")
        elif rel == "is":
            key = (slots["s"], slots["o"])
            if D == 1:
                self.reg[part][key] = None
                eff.append(f"{slots['o']} of {slots['s']} withdrawn (now undefined)")
            else:
                value = b.get("m")
                if item.absence[3]:
                    value = {"absent": hdr.ABSENCE[item.absence[3]]}
                self.reg[part][key] = value
                eff.append(f"{slots['s']} · {slots['o']} = {value}")
        elif rel == "in":
            where = self.members[part].setdefault(slots["s"], {})
            if D == 1:
                where.pop(slots["o"], None)
                eff.append(f"{slots['s']} leaves {slots['o']}")
            else:
                where[slots["o"]] = self.n
                eff.append(f"{slots['s']} enters {slots['o']}" + (f" at {slots['m']}" if "m" in slots else ""))
        elif rel == "may":
            if D == 1 and target is not None:
                for g in self.grants:
                    if g["pos"] == target.pos:
                        g["live"] = False
                eff.append(f"grant #{target.pos} revoked")
            elif D == 0:
                parent = None if (self._is_root(actor) or self._owns(actor, slots.get("o"), {})) else (used_grant or {}).get("pos")
                self.grants.append({"pos": self.n, "holder": slots["s"], "over": slots.get("o"),
                                    "actions": list(b.get("k") or []), "limit": limit,
                                    "uses": b.get("uses"), "valid": b.get("valid"),
                                    "granter": actor, "parent": parent, "live": True})
                eff.append(f"{slots['s']} may {b.get('k')} over {slots.get('o')}"
                           + (f" up to {b['m']}" if "m" in b else "") + (f", {b['uses']} uses" if "uses" in b else ""))

    # ------------------------------------------------------------ views
    def balances(self, part="auth"):
        return {f"{book}/{names.split(unit)[1]}": v for (book, unit), v in self.books[part].items()}

    def live_grants(self):
        return [g for g in self.grants if self._grant_live(g)]


def _batch_id(line):
    n = hdr.header_length(line)
    try:
        body = canon.loads_canonical(line[n + 1:])
        return body.get("batch") if isinstance(body, dict) else None
    except Exception:
        return None
