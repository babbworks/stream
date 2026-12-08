"""STREAM v0.1c wire format: reference encoder, decoder and resolver.

Standard library only. This module is the executable form of spec/versions/v0.1c.md
section 2 (the wire format) and section 3 (identity paths and batch references).
It does not run the kernel's guards; it turns bytes into resolved facts and back.

Logical items (JSON-able):
  {"control": "preamble", "kernel": hex64}
  {"control": "segment", "prev": hex64}
  {"control": "seal"}                         hash and chain are computed
  {"control": "anchor", "t": int, "rec": ref}
  {"control": "bind", "pack": hex64, "rec": ref}
  {"control": "refusal", "pos": int, "digest": hex64, "code": int}
  {"control": "batch", "context": {...}}      context keys: c, phase, est, roles, s, o, k, rec, cadence
  {"control": "close"}
  {"control": "peer", "log": hex64, "chain": hex64}
  {"entry": [fact, ...]}
A fact: {"c", "phase", "est", "roles"} (header), "move" + "cites" (move record),
"carry": {role: value}, "t", "links": [...], "extras": {...}.
A ref: {"reg": n} | {"new": true} | {"pack": p, "item": i} | {"back": n, "fact": f, "role": r}.
"""
import hashlib

MAGIC = b"STRM"
WIRE_VERSION = 1
PHASES = {"sample": 0b00, "begin": 0b10, "end": 0b01, "instant": 0b11}
PHASE_NAMES = {v: k for k, v in PHASES.items()}
ROLES = "sokm"
ROLE_CODES = {"s": 0, "o": 1, "k": 2, "m": 3, "rec": 4, "for": 5, "src": 6}
ROLE_NAMES = {v: k for k, v in ROLE_CODES.items()}
CONTROL = {"preamble": 0x01, "segment": 0x02, "seal": 0x03, "anchor": 0x04, "bind": 0x05,
           "refusal": 0x06, "batch": 0x07, "close": 0x08, "peer": 0x09}
CONTROL_NAMES = {v: k for k, v in CONTROL.items()}
LINKS = {"cites": 0, "records": 1, "actuates": 2, "anticipates": 3, "realises": 4,
         "under": 5, "acknowledges": 6, "retire": 7, "peer": 8}
LINK_NAMES = {v: k for k, v in LINKS.items()}
MOVES = {"mu": 1, "nu": 2, "sigma": 4}
EXTRAS = ["rec", "for", "src", "valid", "uses", "adjust", "reason", "outcome", "model",
          "horizon", "reach", "genesis", "step"]
OUTCOMES = {"completed": 0, "failed": 1}
REACH = {"holder": 0, "members": 1, "transitive": 2}
ACTION_WORDS = ["record", "bind", "anchor", "pull", "grant"]
F_H, F_V, F_T, F_L, F_X, F_M, F_C = 0x40, 0x20, 0x10, 0x08, 0x04, 0x02, 0x01


class WireError(Exception):
    """A refusal at the byte stage; code is the refusal code."""
    def __init__(self, code, msg):
        super().__init__(f"{code}: {msg}")
        self.code = code


# ---- primitives -------------------------------------------------------------

def uvarint(n):
    if n < 0:
        raise ValueError("uvarint of a negative number")
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b)
            return bytes(out)


def zigzag(n):
    return (n << 1) ^ (n >> 63) if n < 0 else n << 1


def unzigzag(n):
    return (n >> 1) ^ -(n & 1)


class Reader:
    def __init__(self, data):
        self.b, self.i = data, 0

    def done(self):
        return self.i >= len(self.b)

    def byte(self):
        if self.i >= len(self.b):
            raise WireError(120, "truncated")
        v = self.b[self.i]
        self.i += 1
        return v

    def take(self, n):
        if self.i + n > len(self.b):
            raise WireError(120, "truncated")
        v = self.b[self.i:self.i + n]
        self.i += n
        return v

    def uvarint(self):
        start, shift, n = self.i, 0, 0
        while True:
            b = self.byte()
            n |= (b & 0x7F) << shift
            shift += 7
            if not b & 0x80:
                break
            if shift > 63:
                raise WireError(120, "varint too long")
        if self.b[start:self.i] != uvarint(n):
            raise WireError(120, "non-minimal varint")
        return n

    def text(self):
        raw = bytes(self.take(self.uvarint()))
        try:
            s = raw.decode("utf-8")
        except UnicodeDecodeError:
            raise WireError(120, "invalid UTF-8")
        import unicodedata
        if unicodedata.normalize("NFC", s) != s:
            raise WireError(120, "text not NFC")
        return s


def text(s):
    raw = s.encode("utf-8")
    return uvarint(len(raw)) + raw


# ---- refs and values ---------------------------------------------------------

def enc_ref(r):
    if "reg" in r:
        return uvarint(r["reg"] << 2 | 0)
    if r.get("new"):
        return uvarint(0 << 2 | 1)
    if "pack" in r:
        return uvarint(r["item"] << 2 | 2) + uvarint(r["pack"])
    if "back" in r:
        return uvarint(r["back"] << 2 | 3) + bytes([r["fact"] << 3 | ROLE_CODES[r["role"]]])
    raise ValueError(f"bad ref {r}")


def dec_ref(rd):
    v = rd.uvarint()
    tag, n = v & 3, v >> 2
    if tag == 0:
        return {"reg": n}
    if tag == 1:
        if n != 0:
            raise WireError(122, "reserved birth hint")
        return {"new": True}
    if tag == 2:
        return {"pack": rd.uvarint(), "item": n}
    fb = rd.byte()
    if fb & 0x07 == 7:
        raise WireError(122, "reserved role code")
    return {"back": n, "fact": fb >> 3, "role": ROLE_NAMES[fb & 0x07]}


def enc_value(rel, role, v):
    """Slot value for role s, o, k or m under relation rel."""
    if role in "so" or (role == "k" and rel != "may") or (role == "m" and rel == "in"):
        return enc_ref(v)
    if role == "k":                                     # may: action list
        out = uvarint(len(v))
        for a in v:
            out += uvarint(ACTION_WORDS.index(a) << 1 | 1) if isinstance(a, str) else uvarint(a << 1)
        return out
    if rel in ("to", "may"):                            # quantity in steps
        return uvarint(v["steps"])
    if "str" in v:                                      # is: typed value
        return b"\x00" + text(v["str"])
    if "int" in v:
        return b"\x01" + uvarint(zigzag(v["int"]))
    if "dec" in v:
        return b"\x02" + uvarint(zigzag(v["dec"])) + bytes([v["scale"]])
    if "ref" in v:
        return b"\x03" + enc_ref(v["ref"])
    raise ValueError(f"bad value {v}")


def dec_value(rd, rel, role):
    if role in "so" or (role == "k" and rel != "may") or (role == "m" and rel == "in"):
        return dec_ref(rd)
    if role == "k":
        acts = []
        for _ in range(rd.uvarint()):
            a = rd.uvarint()
            if a & 1:
                if (a >> 1) >= len(ACTION_WORDS):
                    raise WireError(122, "unknown action word")
                acts.append(ACTION_WORDS[a >> 1])
            else:
                acts.append(a >> 1)
        return acts
    if rel in ("to", "may"):
        steps = rd.uvarint()
        if rel == "to" and steps == 0:
            raise WireError(710, "zero quantity")
        return {"steps": steps}
    tag = rd.byte()
    if tag == 0:
        return {"str": rd.text()}
    if tag == 1:
        return {"int": unzigzag(rd.uvarint())}
    if tag == 2:
        return {"dec": unzigzag(rd.uvarint()), "scale": rd.byte()}
    if tag == 3:
        return {"ref": dec_ref(rd)}
    raise WireError(122, "unknown value tag")


def rel_of(c):
    return ["in", "is", "may", "to"][(c >> 1) & 3]


# ---- extras ------------------------------------------------------------------

def enc_extras(x):
    mask, body = 0, b""
    for i, k in enumerate(EXTRAS):
        if k not in x:
            continue
        mask |= 1 << i
        v = x[k]
        if k in ("rec", "for", "src"):
            body += enc_ref(v)
        elif k == "valid":
            flags = (1 if "from" in v else 0) | (2 if "until" in v else 0)
            body += bytes([flags]) + (uvarint(v["from"]) if "from" in v else b"") + (uvarint(v["until"]) if "until" in v else b"")
        elif k == "uses":
            body += uvarint(v)
        elif k == "adjust":
            pass
        elif k in ("reason", "model", "horizon"):
            body += text(v)
        elif k == "outcome":
            body += bytes([OUTCOMES[v]])
        elif k == "reach":
            body += bytes([REACH[v]])
        elif k == "genesis":
            g = v
            body += text(g["clock"]) + text(g["log"]) + bytes.fromhex(g["policy"]) + bytes.fromhex(g["seed"])
            body += uvarint(len(g["roots"])) + b"".join(text(r) for r in g["roots"])
            body += text(g["time-unit"]) + text(g["tz"])
        elif k == "step":
            if not 0 <= v <= 18:
                raise ValueError("step places 0-18")
            body += bytes([v])
    return uvarint(mask) + body


def dec_extras(rd):
    mask = rd.uvarint()
    if mask >> len(EXTRAS):
        raise WireError(122, "reserved extras bit")
    x = {}
    for i, k in enumerate(EXTRAS):
        if not mask & (1 << i):
            continue
        if k in ("rec", "for", "src"):
            x[k] = dec_ref(rd)
        elif k == "valid":
            flags = rd.byte()
            if flags & ~3:
                raise WireError(122, "reserved valid bits")
            v = {}
            if flags & 1:
                v["from"] = rd.uvarint()
            if flags & 2:
                v["until"] = rd.uvarint()
            x[k] = v
        elif k == "uses":
            x[k] = rd.uvarint()
        elif k == "adjust":
            x[k] = True
        elif k in ("reason", "model", "horizon"):
            x[k] = rd.text()
        elif k == "outcome":
            b = rd.byte()
            if b > 1:
                raise WireError(122, "unknown outcome")
            x[k] = ["completed", "failed"][b]
        elif k == "reach":
            b = rd.byte()
            if b > 2:
                raise WireError(122, "unknown reach")
            x[k] = ["holder", "members", "transitive"][b]
        elif k == "genesis":
            g = {"clock": rd.text(), "log": rd.text(), "policy": rd.take(32).hex(), "seed": rd.take(32).hex()}
            g["roots"] = [rd.text() for _ in range(rd.uvarint())]
            g["time-unit"], g["tz"] = rd.text(), rd.text()
            x[k] = g
        elif k == "step":
            b = rd.byte()
            if b > 18:
                raise WireError(710, "step above 18 places")
            x[k] = b
    return x


# ---- header bytes ------------------------------------------------------------

def enc_header(f):
    roles = 0
    for i, r in enumerate(ROLES):
        if r in f.get("roles", ""):
            roles |= 1 << (3 - i)
    hb2 = PHASES[f["phase"]] << 6 | (0x20 if f.get("est") else 0) | roles << 1
    if not 0 <= f["c"] < 128:
        raise ValueError("c out of range")
    return bytes([f["c"], hb2])


def dec_header(rd):
    c, hb2 = rd.byte(), rd.byte()
    if c & 0x80 or hb2 & 0x01:
        raise WireError(122, "reserved header bit")
    roles = "".join(r for i, r in enumerate(ROLES) if hb2 >> 1 & (1 << (3 - i)))
    return {"c": c, "phase": PHASE_NAMES[hb2 >> 6], "est": bool(hb2 & 0x20), "roles": roles}


# ---- facts and items ---------------------------------------------------------

def _needs_mask(f):
    carry = f.get("carry", {})
    if "move" in f:
        return bool(carry)
    if set(carry) == {"m"}:
        return False
    if not carry and "c" in f and "m" not in f.get("roles", ""):
        return False
    return True


def enc_fact(f, more, rel):
    lead, body = 0x80, b""
    if "c" in f:
        if "move" in f:
            raise ValueError("a move record carries no header")
        lead |= F_H
        body += enc_header(f)
    if "move" in f:
        lead |= F_M
        m = 0
        for name in f["move"]:
            m |= MOVES[name]
        body += bytes([m]) + uvarint(f["cites"])
    carry = f.get("carry", {})
    if _needs_mask(f):
        lead |= F_V
        body += bytes([sum(1 << (3 - i) for i, r in enumerate(ROLES) if r in carry)])
    for r in ROLES:
        if r in carry:
            body += enc_value(rel, r, carry[r])
    if "t" in f:
        lead |= F_T
        body += uvarint(f["t"])
    if f.get("links"):
        lead |= F_L
        body += uvarint(len(f["links"]))
        for ln in f["links"]:
            if ln["kind"] == "peer":
                body += bytes([LINKS["peer"] << 4]) + uvarint(ln["peer"]) + uvarint(ln["pos"])
            else:
                body += bytes([LINKS[ln["kind"]] << 4 | ln.get("fact", 0)]) + uvarint(ln["back"])
    if f.get("extras"):
        lead |= F_X
        body += enc_extras(f["extras"])
    if more:
        lead |= F_C
    return bytes([lead]) + body


def _effective(f, pos, facts_so_far, ctx, cells):
    """Header of a fact: explicit, by move from the cited entry, from the previous fact, or from the batch."""
    if "c" in f:
        return {k: f[k] for k in ("c", "phase", "est", "roles")}
    if "move" in f:
        tgt = pos - f["cites"]
        if tgt not in cells:
            raise WireError(125, "move cites an unknown position")
        cited = cells[tgt]
        return {"c": apply_moves(cited["c"], f["move"]), "phase": cited["phase"], "est": cited["est"],
                "roles": cited["roles"]}
    if facts_so_far:
        p = facts_so_far[-1]
        return {k: p[k] for k in ("c", "phase", "est", "roles")}
    if "c" in ctx:
        return {k: ctx[k] for k in ("c", "phase", "est", "roles")}
    raise WireError(123, "no header and no context")


def apply_moves(c, moves):
    for m in moves:
        if m == "mu":
            c ^= 1
        elif m == "nu":
            c ^= 8
        elif m == "sigma":
            if not c & 16:
                raise WireError(602, "settle cites a committed entry")
            c &= ~16
    return c


def encode(items):
    """Encode logical items to bytes, computing seals."""
    out = bytearray()
    seg_start, prev = 0, bytes(32)
    first_segment = True
    ctx, pos, cells = {}, 0, {}
    for it in items:
        if "control" in it:
            k = it["control"]
            code = bytes([CONTROL[k]])
            if k == "preamble":
                out += code + MAGIC + bytes([WIRE_VERSION]) + bytes.fromhex(it["kernel"])
            elif k == "segment":
                seg_start = 0 if first_segment else len(out)   # the first segment's seal covers the preamble
                first_segment = False
                prev = bytes.fromhex(it["prev"])
                out += code + prev
            elif k == "seal":
                h = hashlib.sha256(bytes(out[seg_start:])).digest()
                chain = hashlib.sha256(prev + h).digest()
                out += code + h + chain
                prev, seg_start = chain, len(out)
            elif k == "anchor":
                out += code + uvarint(it["t"]) + enc_ref(it["rec"])
            elif k == "bind":
                out += code + bytes.fromhex(it["pack"]) + enc_ref(it["rec"])
            elif k == "refusal":
                out += code + uvarint(it["pos"]) + bytes.fromhex(it["digest"]) + uvarint(it["code"])
                pos += 0
            elif k == "batch":
                ctx = dict(it.get("context", {}))
                mask, body = 0, b""
                if "c" in ctx:
                    mask |= 1
                    body += enc_header(ctx)
                for i, r in enumerate(["s", "o", "k", "rec"]):
                    if r in ctx:
                        mask |= 2 << i
                        body += enc_ref(ctx[r])
                if "cadence" in ctx:
                    mask |= 0x20
                    body += uvarint(ctx["cadence"])
                out += code + bytes([mask]) + body
            elif k == "close":
                out += code
                ctx = {}
            elif k == "peer":
                out += code + bytes.fromhex(it["log"]) + bytes.fromhex(it["chain"])
        else:
            pos += 1
            facts = it["entry"]
            done = []
            for i, f in enumerate(facts):
                eff = _effective(f, pos, done, ctx, cells)
                out += enc_fact(f, i < len(facts) - 1, rel_of(eff["c"]))
                done.append(eff)
            cells[pos] = done[0]
    return bytes(out)


def read_log(data):
    """Decode and resolve a whole log. Returns (items, entries, register).
    Verifies the preamble, segments, seals and chain; resolves headers, values,
    links and identities. Raises WireError with a refusal code."""
    rd = Reader(data)
    items, entries = [], []
    seg_start, prev = 0, bytes(32)
    batch, pos, cells = None, 0, {}
    first_segment = True
    register = [f"seed:{k}" for k in ["principal", "boundary", "kind", "pack", "book", "thing", "unit", "item"]]
    born = {}
    first = True
    while not rd.done():
        start = rd.i
        lead = rd.byte()
        if first and lead != CONTROL["preamble"]:
            raise WireError(110, "the log must open with the preamble")
        first = False
        if lead & 0x80:
            pos += 1
            ctx = batch["ctx"] if batch else {}
            facts = []
            while True:
                facts.append(_read_fact(rd, lead, pos, facts, ctx, cells, batch, register, born))
                if not lead & F_C:
                    break
                if len(facts) >= 16:
                    raise WireError(126, "at most 16 facts in an entry")
                lead = rd.byte()
                if not lead & 0x80:
                    raise WireError(126, "a compound continuation must be a fact")
            cells[pos] = facts[0]
            raw = bytes(data[start:rd.i])
            entries.append({"pos": pos, "size": len(raw), "digest": hashlib.sha256(raw).hexdigest(), "facts": facts})
            items.append({"entry": pos})
            continue
        if lead not in CONTROL_NAMES:
            raise WireError(121, f"unknown control code {lead:#04x}")
        k = CONTROL_NAMES[lead]
        it = {"control": k}
        if k == "preamble":
            if start != 0:
                raise WireError(110, "second preamble")
            if bytes(rd.take(4)) != MAGIC or rd.byte() != WIRE_VERSION:
                raise WireError(110, "bad magic or wire version")
            it["kernel"] = rd.take(32).hex()
        elif k == "segment":
            seg_start = 0 if first_segment else start      # the first segment's seal covers the preamble
            first_segment = False
            got = bytes(rd.take(32))
            if got != prev:
                raise WireError(201, "segment does not cite the previous chain")
            it["prev"] = got.hex()
        elif k == "seal":
            if batch is not None:
                raise WireError(127, "a batch is open at a seal")
            h = hashlib.sha256(bytes(data[seg_start:start])).digest()
            got_h, got_c = bytes(rd.take(32)), bytes(rd.take(32))
            chain = hashlib.sha256(prev + h).digest()
            if got_h != h or got_c != chain:
                raise WireError(202, "seal or chain mismatch")
            it["hash"], it["chain"] = h.hex(), chain.hex()
            prev, seg_start = chain, rd.i
        elif k == "anchor":
            it["t"], it["rec"] = rd.uvarint(), _identity(dec_ref(rd), pos, 0, "rec", [], batch, register, born)
        elif k == "bind":
            it["pack"] = rd.take(32).hex()
            it["rec"] = _identity(dec_ref(rd), pos, 0, "rec", [], batch, register, born)
        elif k == "refusal":
            it["pos"], it["digest"], it["code"] = rd.uvarint(), rd.take(32).hex(), rd.uvarint()
        elif k == "batch":
            if batch is not None:
                raise WireError(127, "batches do not nest")
            mask = rd.byte()
            if mask & 0xC0:
                raise WireError(122, "reserved batch context bits")
            ctx = {}
            if mask & 1:
                ctx.update(dec_header(rd))
            for i, r in enumerate(["s", "o", "k", "rec"]):
                if mask & (2 << i):
                    ctx[r] = dec_ref(rd)
                    if "new" in ctx[r] or "back" in ctx[r]:
                        raise WireError(122, "batch context names only existing identities")
            if mask & 0x20:
                ctx["cadence"] = rd.uvarint()
            it["context"] = dict(ctx)
            batch = {"ctx": ctx, "first": pos + 1}
        elif k == "close":
            if batch is None:
                raise WireError(127, "close without a batch")
            batch = None
        elif k == "peer":
            it["log"], it["chain"] = rd.take(32).hex(), rd.take(32).hex()
        items.append(it)
    if batch is not None:
        raise WireError(127, "the log ends inside a batch")
    return items, entries, register


def _read_fact(rd, lead, pos, facts, ctx, cells, batch, register, born):
    fi = len(facts)
    f = {}
    if lead & F_H and lead & F_M:
        raise WireError(124, "a move record carries no header")
    if lead & F_H:
        f.update(dec_header(rd))
    if lead & F_M:
        m = rd.byte()
        if m == 0 or m & ~7:
            raise WireError(122, "bad move code")
        f["move"] = [n for n, b in MOVES.items() if m & b]
        f["cites"] = rd.uvarint()
        if f["cites"] == 0:
            raise WireError(125, "a move must cite an earlier entry")
    eff = _effective(f, pos, facts, ctx, cells)
    rel = rel_of(eff["c"])
    if lead & F_V:
        mask = rd.byte()
        if mask & 0xF0:
            raise WireError(122, "reserved mask bits")
        carried = [r for i, r in enumerate(ROLES) if mask & (1 << (3 - i))]
    elif "move" in f:
        carried = []
    else:
        carried = ["m"] if "m" in eff["roles"] else []
    slots = {}
    if "move" in f:
        slots = dict(cells[pos - f["cites"]]["slots"])
        eff["cites"] = f"{pos - f['cites']}.0"
        eff["move"] = f["move"]
    for r in carried:
        if r not in eff["roles"]:
            raise WireError(123, f"value carried for absent role {r}")
        slots[r] = _identity(dec_value(rd, rel, r), pos, fi, r, facts, batch, register, born)
    for r in eff["roles"]:
        if r in slots:
            continue
        if facts and r in facts[-1]["slots"]:
            slots[r] = facts[-1]["slots"][r]
        elif r in ctx:
            slots[r] = _identity(ctx[r], pos, fi, r, facts, batch, register, born)
        else:
            raise WireError(123, f"role {r} has no value and no context")
    eff["slots"] = slots
    eff["t"] = rd.uvarint() if lead & F_T else ctx.get("cadence", 0)
    if lead & F_L:
        links = []
        for _ in range(rd.uvarint()):
            lb = rd.byte()
            kind = lb >> 4
            if kind not in LINK_NAMES:
                raise WireError(122, "unknown link kind")
            if LINK_NAMES[kind] == "peer":
                if lb & 0x0F:
                    raise WireError(122, "reserved peer link bits")
                links.append({"kind": "peer", "peer": rd.uvarint(), "pos": rd.uvarint()})
                continue
            back = rd.uvarint()
            if back == 0 or pos - back < 1:
                raise WireError(125, "a link must point back to an existing entry")
            links.append({"kind": LINK_NAMES[kind], "path": f"{pos - back}.{lb & 0x0F}"})
        eff["links"] = links
    if lead & F_X:
        x = dec_extras(rd)
        for k in ("rec", "for", "src"):
            if k in x:
                x[k] = _identity(x[k], pos, fi, k, facts, batch, register, born)
        eff["extras"] = x
    eff["path"] = f"{pos}.{fi}"
    return eff


def _identity(v, pos, fi, role, facts, batch, register, born):
    """Turn a decoded ref into an identity. Births get a path and the next Register index."""
    if not isinstance(v, dict):
        return v
    if "ref" in v:
        return {"ref": _identity(v["ref"], pos, fi, role, facts, batch, register, born)}
    if "steps" in v or "str" in v or "int" in v or "dec" in v:
        return v
    if v.get("new"):
        path = f"{pos}.{fi}.{role}"
        register.append(path)
        born[path] = len(register) - 1
        return {"id": path, "reg": born[path]}
    if "reg" in v:
        if v["reg"] >= len(register):
            raise WireError(400, "unknown Register index")
        return {"id": register[v["reg"]], "reg": v["reg"]}
    if "pack" in v:
        return {"id": f"pack{v['pack']}#{v['item']}"}
    if "back" in v:
        if v["back"] == 0:
            if v["fact"] >= fi:
                raise WireError(125, "reference to the current or a later fact")
        elif batch is None or pos - v["back"] < batch["first"]:
            raise WireError(125, "back-reference outside the batch")
        path = f"{pos - v['back']}.{v['fact']}.{v['role']}"
        if path not in born:
            raise WireError(125, f"back-reference {path} names nothing born there")
        return {"id": path, "reg": born[path]}
    raise WireError(123, "unresolvable reference")
