"""STREAM v0.1c wire format: reference encoder, decoder and resolver.

Standard library only. This module is the executable form of spec/versions/v0.1c.md
section 2 (the wire format) and section 3 (identity paths and batch references).
It does not run the kernel's guards; it turns bytes into resolved facts and back.

Logical items (JSON-able):
  {"control": "preamble", "kernel": hex64}
  {"control": "segment", "prev": hex64}
  {"control": "seal"}                         hash and chain are computed
  {"control": "refusal", "pos": int, "digest": hex64, "code": int}
  {"control": "batch", "mode": 0 | 1}         0 all or nothing, 1 each on its own (round 2, P8)
  {"control": "close"}
  {"entry": [fact, ...]}
Round 2 (spec v0.1c round 2): time anchors, binds and peer pins are entries (P1); an entry
names a context by number (P2, "context": n on fact 0); a context entry has the extra
"context": {"mask": "sokm"-subset, "cadence": n}; link fact indexes escape at 15 (P7).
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
CONTROL = {"preamble": 0x01, "segment": 0x02, "seal": 0x03, "refusal": 0x06, "batch": 0x07, "close": 0x08}
CONTROL_NAMES = {v: k for k, v in CONTROL.items()}
LINKS = {"cites": 0, "records": 1, "actuates": 2, "anticipates": 3, "realises": 4,
         "under": 5, "acknowledges": 6, "retire": 7, "peer": 8}
LINK_NAMES = {v: k for k, v in LINKS.items()}
MOVES = {"mu": 1, "nu": 2, "sigma": 4}
EXTRAS = ["rec", "for", "src", "valid", "uses", "adjust", "reason", "outcome", "model",
          "horizon", "reach", "genesis", "step", "context", "delegated", "unit"]
OUTCOMES = {"completed": 0, "failed": 1}
REACH = {"holder": 0, "members": 1, "transitive": 2}
ACTION_WORDS = ["record", "bind", "anchor", "pull", "grant"]
F_H, F_V, F_T, F_L, F_X, F_M, F_C = 0x40, 0x20, 0x10, 0x08, 0x04, 0x02, 0x01
SEED_REGISTER = ["seed:principal", "seed:boundary", "seed:kind", "seed:pack", "seed:book", "seed:thing",
                 "seed:unit", "seed:item", "kernel:time", "kernel:pack", "kernel:peer",
                 "seed:outside", "kernel:issuer"]    # births start at 13 (d-071, d-082, d-090)
SEED_KINDS = {0, 1, 2, 3, 4, 5, 6, 7, 11}           # Register indexes that are kinds at the start (P11)


class Register(list):
    """Identities in birth order, with each identity's kind (a Register index, or None for a role default)."""
    def __init__(self, items=()):
        super().__init__(items)
        self.kinds = [2] * len(self)                 # every seed item is a kind or a kernel property: kind "kind"
        self.kind_set = set(SEED_KINDS)

    def add(self, path, kind):
        self.append(path)
        self.kinds.append(kind)
        if kind == 2:
            self.kind_set.add(len(self) - 1)
        return len(self) - 1
KERNEL_PROPS = {8: "time", 9: "pack", 10: "peer", 12: "issuer"}
DEFAULT_MASK = {"to": "m", "is": "m", "may": "m", "in": "s"}                         # d-065, kernel table


def role_mask(roles):
    return sum(1 << (3 - i) for i, r in enumerate(ROLES) if r in roles)


def mask_roles(mask):
    return "".join(r for i, r in enumerate(ROLES) if mask & (1 << (3 - i)))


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
        k = r.get("kind")
        return uvarint((0 if k is None else 1 if k == "new" else k + 2) << 2 | 1)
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
    if tag == 1:                                     # born here; n names its kind (P11)
        return {"new": True, "kind": None if n == 0 else "new" if n == 1 else n - 2}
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
    if "hash" in v:
        return b"\x04" + bytes.fromhex(v["hash"])
    if "hash2" in v:
        return b"\x05" + bytes.fromhex(v["hash2"][0]) + bytes.fromhex(v["hash2"][1])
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
    if tag == 4:
        return {"hash": bytes(rd.take(32)).hex()}
    if tag == 5:
        return {"hash2": [bytes(rd.take(32)).hex(), bytes(rd.take(32)).hex()]}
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
        if k in ("rec", "for", "src", "unit"):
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
        elif k == "context":
            body += bytes([role_mask(v.get("mask", ""))]) + uvarint(v.get("cadence", 0))
        elif k == "delegated":
            pass
    return uvarint(mask) + body


# implements: v01c-extras-13-14
def dec_extras(rd):
    mask = rd.uvarint()
    if mask >> len(EXTRAS):
        raise WireError(122, "reserved extras bit")
    x = {}
    for i, k in enumerate(EXTRAS):
        if not mask & (1 << i):
            continue
        if k in ("rec", "for", "src", "unit"):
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
        elif k == "context":
            m = rd.byte()
            if m & 0xF0:
                raise WireError(122, "reserved context mask bits")
            x[k] = {"mask": mask_roles(m), "cadence": rd.uvarint()}
        elif k == "delegated":
            x[k] = True
    return x


# ---- header bytes ------------------------------------------------------------

# implements: v01c-stored-bits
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

# implements: v01c-default-mask d-065
def default_roles(roles, rel, ctx):
    """Roles a fact carries when V is clear (d-065): the named context's mask, else the kernel table.
    Pack and setup declarations (steps 2 and 3) are not known to the codec; see the spec, section 2.6."""
    if ctx is not None and ctx.get("mask") is not None:
        return "".join(r for r in ROLES if r in ctx["mask"] and r in roles)
    d = DEFAULT_MASK[rel]
    return d if d in roles else ""


def _needs_mask(f, eff, ctx):
    carry = f.get("carry", {})
    if "move" in f:
        return bool(carry)
    return "".join(r for r in ROLES if r in carry) != default_roles(eff["roles"], rel_of(eff["c"]), ctx)


# implements: v01c-lead-byte v01c-link-byte v01c-context-ref
def enc_fact(f, more, eff, ctx, first):
    lead, body = 0x80, b""
    if "c" in f:
        if "move" in f:
            raise ValueError("a move record carries no header")
        lead |= F_H
        body += enc_header(f)
    elif first and "move" not in f:
        if "context" not in f:
            raise ValueError("fact 0 without a header must name a context")
        body += uvarint(f["context"])
    if "move" in f:
        lead |= F_M
        m = 0
        for name in f["move"]:
            m |= MOVES[name]
        body += bytes([m]) + uvarint(f["cites"])
    carry = f.get("carry", {})
    if _needs_mask(f, eff, ctx):
        lead |= F_V
        body += bytes([role_mask(carry)])
    rel = rel_of(eff["c"])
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
                fi = ln.get("fact", 0)
                body += bytes([LINKS[ln["kind"]] << 4 | min(fi, 15)]) + uvarint(ln["back"])
                if fi >= 15:
                    body += uvarint(fi)
    if f.get("extras"):
        lead |= F_X
        body += enc_extras(f["extras"])
    if more:
        lead |= F_C
    return bytes([lead]) + body


# implements: v01c-header-source v01c-inheritance
def _effective(f, pos, facts_so_far, ctx, cells):
    """Header of a fact: explicit, by move from the cited entry, from the previous fact, or from the named context."""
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
    if ctx is not None:
        return {k: ctx[k] for k in ("c", "phase", "est", "roles")}
    raise WireError(123, "no header and no context")


# implements: v01c-move-record d-070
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


# implements: v01c-control-records v01c-seal-chain v01c-context-scope
def encode(items):
    """Encode logical items to bytes, computing seals."""
    out = bytearray()
    seg_start, prev = 0, bytes(32)
    first_segment = True
    contexts, pos, cells = [], 0, {}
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
                contexts = []                                  # contexts live within one segment (d-063)
            elif k == "seal":
                h = hashlib.sha256(bytes(out[seg_start:])).digest()
                chain = hashlib.sha256(prev + h).digest()
                out += code + h + chain
                prev, seg_start = chain, len(out)
            elif k == "refusal":
                out += code + uvarint(it["pos"]) + bytes.fromhex(it["digest"]) + uvarint(it["code"])
            elif k == "batch":
                out += code + bytes([it.get("mode", 0)])
            elif k == "close":
                out += code
        else:
            pos += 1
            facts = it["entry"]
            ctx = contexts[facts[0]["context"]] if "context" in facts[0] else None
            done = []
            for i, f in enumerate(facts):
                eff = _effective(f, pos, done, ctx, cells)
                out += enc_fact(f, i < len(facts) - 1, eff, ctx, i == 0)
                done.append(eff)
            cells[pos] = done[0]
            cx = facts[0].get("extras", {}).get("context")
            if cx is not None:
                contexts.append({**done[0], "mask": cx.get("mask", ""), "cadence": cx.get("cadence", 0)})
    return bytes(out)


# implements: v01c-control-records v01c-batches v01c-seal-chain v01c-bookkeeping-entries v01c-context-entry
def read_log(data):
    """Decode and resolve a whole log. Returns (items, entries, register).
    Verifies the preamble, segments, seals and chain; resolves headers, values,
    links and identities. Raises WireError with a refusal code."""
    rd = Reader(data)
    items, entries = [], []
    seg_start, prev = 0, bytes(32)
    batch, pos, cells, contexts = None, 0, {}, []
    first_segment = True
    register = Register(SEED_REGISTER)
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
            facts, ctx = [], None
            while True:
                f, ctx = _read_fact(rd, lead, pos, facts, ctx, contexts, cells, batch, register, born)
                facts.append(f)
                if not lead & F_C:
                    break
                lead = rd.byte()
                if not lead & 0x80:
                    raise WireError(126, "a compound continuation must be a fact")
            cells[pos] = facts[0]
            raw = bytes(data[start:rd.i])
            entries.append({"pos": pos, "size": len(raw), "digest": hashlib.sha256(raw).hexdigest(), "facts": facts})
            it = {"entry": pos}
            x = facts[0].get("extras", {})
            if "context" in x:
                if "c" not in facts[0] or facts[0].get("via") != "header":
                    raise WireError(123, "a context entry states its own header")
                contexts.append({k: facts[0][k] for k in ("c", "phase", "est", "roles", "slots")}
                                | {"mask": x["context"]["mask"], "cadence": x["context"]["cadence"],
                                   "rec": x.get("rec")})
                it["context"] = len(contexts) - 1
            k_slot = facts[0]["slots"].get("k")
            if facts[0]["c"] == 34 and isinstance(k_slot, dict) and k_slot.get("reg") in KERNEL_PROPS:
                it["kernel"] = KERNEL_PROPS[k_slot["reg"]]          # a bookkeeping entry (P1)
            items.append(it)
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
            contexts = []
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
        elif k == "refusal":
            it["pos"], it["digest"], it["code"] = rd.uvarint(), rd.take(32).hex(), rd.uvarint()
        elif k == "batch":
            if batch is not None:
                raise WireError(127, "batches do not nest")
            mode = rd.byte()
            if mode > 1:
                raise WireError(122, "unknown batch mode")
            it["mode"] = mode
            batch = {"first": pos + 1, "mode": mode}
        elif k == "close":
            if batch is None:
                raise WireError(127, "close without a batch")
            batch = None
        items.append(it)
    if batch is not None:
        raise WireError(127, "the log ends inside a batch")
    return items, entries, register


# implements: v01c-lead-byte v01c-header-source v01c-inheritance v01c-context-ref v01c-link-byte v01c-compound-groups
def _read_fact(rd, lead, pos, facts, ctx, contexts, cells, batch, register, born):
    fi = len(facts)
    f = {}
    if lead & F_H and lead & F_M:
        raise WireError(124, "a move record carries no header")
    if lead & F_H:
        f.update(dec_header(rd))
        f["via"] = "header"
    elif fi == 0 and not lead & F_M:
        n = rd.uvarint()
        if n >= len(contexts):
            raise WireError(128, "context number not assigned in this segment")
        ctx = contexts[n]
        f["context"] = n
    if lead & F_M:
        m = rd.byte()
        if m == 0 or m & ~7:
            raise WireError(122, "bad move code")
        f["move"] = [n for n, b in MOVES.items() if m & b]
        f["cites"] = rd.uvarint()
        if f["cites"] == 0:
            raise WireError(125, "a move must cite an earlier entry")
    eff = _effective(f, pos, facts, ctx, cells)
    for key in ("via", "context"):
        if key in f:
            eff[key] = f[key]
    rel = rel_of(eff["c"])
    if lead & F_V:
        mask = rd.byte()
        if mask & 0xF0:
            raise WireError(122, "reserved mask bits")
        carried = [r for i, r in enumerate(ROLES) if mask & (1 << (3 - i))]
    elif "move" in f:
        carried = []
    else:
        carried = list(default_roles(eff["roles"], rel, ctx))
    slots = {}
    if "move" in f:
        slots = dict(cells[pos - f["cites"]]["slots"])
        eff["cites"] = f"{pos - f['cites']}.0"
        eff["move"] = f["move"]
    for r in carried:
        if r not in eff["roles"]:
            raise WireError(123, f"value carried for absent role {r}")
        slots[r] = _identity(dec_value(rd, rel, r), pos, fi, r, facts, batch, register, born)
    missing = []
    for r in eff["roles"]:
        if r in slots:
            continue
        if facts and r in facts[-1]["slots"]:
            slots[r] = facts[-1]["slots"][r]
        elif ctx is not None and r in ctx["slots"]:
            slots[r] = ctx["slots"][r]
        else:
            missing.append(r)
    eff["slots"] = slots
    eff["t"] = rd.uvarint() if lead & F_T else (ctx["cadence"] if ctx else 0)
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
            tf = lb & 0x0F
            if tf == 15:
                tf = rd.uvarint()
                if tf < 15:
                    raise WireError(122, "escaped fact index below 15")
            links.append({"kind": LINK_NAMES[kind], "path": f"{pos - back}.{tf}"})
        eff["links"] = links
    if lead & F_X:
        x = dec_extras(rd)
        for k in ("rec", "for", "src", "unit"):
            if k in x:
                x[k] = _identity(x[k], pos, fi, k, facts, batch, register, born)
        eff["extras"] = x
    if missing and not (fi == 0 and "context" in eff.get("extras", {})):   # a context may leave roles open
        raise WireError(123, f"role {missing[0]} has no value and no context")
    if ctx is not None and ctx.get("rec") is not None and "rec" not in eff.get("extras", {}):
        eff["rec_from_context"] = ctx["rec"]
    eff["path"] = f"{pos}.{fi}"
    return eff, ctx


# implements: v01c-refs v01c-register v01c-kernel-births
def _identity(v, pos, fi, role, facts, batch, register, born):
    """Turn a decoded ref into an identity. Births get a path and the next Register index."""
    if not isinstance(v, dict):
        return v
    if "ref" in v:
        return {"ref": _identity(v["ref"], pos, fi, role, facts, batch, register, born)}
    if "steps" in v or "str" in v or "int" in v or "dec" in v or "hash" in v or "hash2" in v:
        return v
    if v.get("new"):
        path = f"{pos}.{fi}.{role}"
        kind = v.get("kind")
        if kind == "new":                            # a new kind, born just before the identity (P11)
            kind = register.add(path + "~kind", 2)
            born[path + "~kind"] = kind
        elif kind is not None and kind not in register.kind_set:
            raise WireError(400, "a birth names a kind that is not a kind")
        born[path] = register.add(path, kind)
        return {"id": path, "reg": born[path], "kind": kind}
    if "reg" in v:
        if v["reg"] >= len(register):
            raise WireError(400, "unknown Register index")
        return {"id": register[v["reg"]], "reg": v["reg"], "kind": register.kinds[v["reg"]]}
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
        return {"id": path, "reg": born[path], "kind": register.kinds[born[path]]}
    raise WireError(123, "unresolvable reference")
