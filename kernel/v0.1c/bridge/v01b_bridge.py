"""Re-encode the v0.1b kernel vectors in the v0.1c wire format, and prove nothing the kernel needs is lost.

    python3 -I kernel/v0.1c/bridge/v01b_bridge.py          # writes kernel/v0.1c/vectors/kernel-v0.1b-in-v0.1c.jsonl

For each v0.1b vector (reader/python/spec/core-v0.1b.jsonl and hardening-v0.1c.jsonl):

1. Each line is written as a v0.1c entry: names become identities (a birth on first mention,
   a Register index after), quantities become step counts of the unit's declared step, `cites`
   and `ev` become links, the rest become extras. Names go into a label pack (path -> name),
   which is how v0.1c keeps names out of the log (d-047).
2. A line the v0.1c wire cannot carry is refused by the writer with the wire's code and
   kept out of the log; that is a verdict too.
3. The v0.1c bytes are decoded, turned back into v0.1b lines using the label pack, and
   replayed through the v0.1b reference kernel (reader/python/stream01b).
4. Each line's verdict (accepted, or refused with a code) and the vector's end state must
   equal the v0.1b expectations, except where a v0.1c decision changes the outcome on
   purpose (DIVERGENCES, each with its decision).

This checks that the v0.1c wire carries what the kernel needs. It is not yet a v0.1c
kernel: the guards still run in the v0.1b reference kernel (spec v0.1c section 13).
"""
# implements: v01c-kernel-pipeline v01c-kernel-identities
import json
import sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "wire"))
sys.path.insert(0, str(ROOT / "reader" / "python"))
import stream_wire as w  # noqa: E402
from stream01b import header as hdr, vectors as v1, writer  # noqa: E402
from stream01b.kernel import Reader  # noqa: E402
sys.path.insert(0, str(HERE.parent / "kernel"))
from stream01c import Reader01c  # noqa: E402

KERNEL_REFS = {"kernel:time": 8, "kernel:pack": 9, "kernel:peer": 10, "kernel:issuer": 12}   # seed items (d-071, d-090)
SEED_KIND_REG = {"principal": 0, "boundary": 1, "kind": 2, "pack": 3, "book": 4, "thing": 5, "unit": 6, "item": 7,
                 "outside": 11}                                       # seed kinds (P11, P12)
SEED_KIND_NAME = {v: k for k, v in SEED_KIND_REG.items()}
from stream01b import names  # noqa: E402

SOURCES = [ROOT / "reader/python/spec/core-v0.1b.jsonl", ROOT / "reader/python/spec/hardening-v0.1c.jsonl"]
OUT = HERE.parent / "vectors" / "kernel-v0.1b-in-v0.1c.jsonl"
REL = ["in", "is", "may", "to"]
LIMIT_STEP = 2                      # grant limits: two decimal places (v0.1b vectors use 50.00)
DIVERGENCES = {
    # CASE-01: N01 source expectation updated to accept (declared break), no divergence.
    # source#vector id (ids repeat across files): (line, v0.1c verdict, basis, why). Lines differ on purpose; every other line must match.
    "core-v0.1b#T07": (4, {"accept": False, "code": 412}, "d-057",
            "v0.1b widens a unit's scale on use; v0.1c fixes the step at birth, so 0.001 EUR (step 0.01) cannot be written"),
    "core-v0.1b#H02": (2, {"accept": False, "code": 125}, "v01c-link-byte",
            "the line cites itself; a v0.1c link can only point back, so the wire refuses it before the kernel's 603"),
}
KERNEL_DIVERGENCES = {
    # CASE-01: N01 source expectation updated to accept (declared break), no divergence.
    # where the v0.1c kernel (stream01c) decides differently from v0.1b, on purpose
    "core-v0.1b#X01": (2, {"accept": True}, "d-061",
                       "a time delta of 16384 is ordinary in v0.1c; v0.1b's 14-bit header refused it (302)"),
}
# Carried but not yet different under the v0.1b kernel: X01's delta of 16384 is written by the v0.1c wire as a varint (d-061), but the
# v0.1b kernel used for replay still refuses it with 302. It will accept once the guards run on v0.1c rules.


class Unencodable(Exception):
    def __init__(self, code, why):
        super().__init__(why)
        self.code = code


def places(q):
    return len(q.split(".")[1]) if "." in q else 0


class Writer:
    """Turns v0.1b lines into v0.1c items, keeping the label pack."""

    def __init__(self, kernel_hex, policy_hex):
        self.items = [{"control": "preamble", "kernel": kernel_hex}, {"control": "segment", "prev": "00" * 32}]
        self.policy_hex, self.kernel_hex = policy_hex, kernel_hex
        self.labels = {}          # identity path -> name
        self.paths = {}           # name -> identity path
        self.steps = {}           # unit name -> decimal places
        self.pos = 0
        self.contexts = []        # (relation, unit) of each context in the segment, for lines that name one
        self.open_batch = False
        self.unit_at = {}         # v0.1b line -> the unit of its transfer, for move records that carry an amount

    def ref(self, name, role, fi, pending, default):
        """An identity ref for a name: a Register index if known, else a birth that states its kind (P11).
        Names fold in names.canonical (CASE-01), so case twins birth
        one identity; kernel refs match folded too."""
        try:
            canon = names.canonical(name, default)
        except names.NameError_ as e:
            raise Unencodable(400, str(e))
        if canon in KERNEL_REFS:
            return {"reg": KERNEL_REFS[canon]}
        if canon in self.paths:
            return {"reg": self.register.index(self.paths[canon])}
        if canon in pending:
            raise Unencodable(125, f"{name} named twice in the line that first mentions it")
        path = f"{self.pos + 1}.{fi}.{role}"
        kind = self.kind_ref(names.split(canon)[0], path, pending)
        pending[canon] = path
        self.next_reg += 1                            # the identity's Register index, in decode order
        return {"new": True, "kind": kind}

    def kind_ref(self, kl, path, pending):
        """The kind of a birth: a seed kind, a kind already born, or a new kind born with it."""
        if kl in SEED_KIND_REG:
            return SEED_KIND_REG[kl]
        if f"kind:{kl}" in self.paths:
            return self.register.index(self.paths[f"kind:{kl}"])
        if f"kind:{kl}" in pending:                   # born earlier in this entry: its index is already fixed
            return self.pending_index[f"kind:{kl}"]
        pending[f"kind:{kl}"] = path + "~kind"
        self.pending_index[f"kind:{kl}"] = self.next_reg
        self.next_reg += 1
        return "new"

    def kind_as_value(self, kl, role, pending):
        """A kind named in a k slot (`in`, `is`): the kind identity itself."""
        if kl in SEED_KIND_REG:
            return {"reg": SEED_KIND_REG[kl]}
        if f"kind:{kl}" in self.paths:
            return {"reg": self.register.index(self.paths[f"kind:{kl}"])}
        if f"kind:{kl}" in pending:
            raise Unencodable(125, f"kind {kl} named twice in the line that first mentions it")
        pending[f"kind:{kl}"] = f"{self.pos + 1}.0.{role}"
        self.pending_index[f"kind:{kl}"] = self.next_reg
        self.next_reg += 1
        return {"new": True, "kind": 2}

    def entry(self, f):
        pending = {}
        closing = [{"control": "close"}] if self.open_batch else []
        self.register = w.read_log(w.encode(self.items + closing))[2] if len(self.items) > 2 else list(w.SEED_REGISTER)
        self.next_reg, self.pending_index = len(self.register), {}
        if "genesis" in f:
            g = f["genesis"]
            self.log_name = names.canonical(g["log"], "boundary")
            fact = {"c": 0, "phase": "instant", "est": False, "roles": "s",
                    "carry": {"s": self.ref(g["log"], "s", 0, pending, "boundary")},
                    "extras": {"rec": self.ref(g["roots"][0] if g["roots"] else "actor:none", "rec", 0, pending, "principal"),
                               # log/root labels are names: folded, so
                               # replay names the same identities.
                               # clock/tz/time-unit are exact code.
                               "genesis": {"clock": g["clock"],
                                           "log": names.canonical(g["log"], "boundary"),
                                           "policy": self.policy_hex(g["policy"]),
                                           "seed": self.kernel_hex,
                                           "roots": [names.canonical(r, "principal") for r in g["roots"]],
                                           "time-unit": g["time-unit"],
                                           "tz": g["tz"]}}}
            facts = [fact]
            for i, root in enumerate(g["roots"][1:], 1):     # each further root is born into the log (d-091)
                facts.append({"c": 0, "phase": "instant", "est": False, "roles": "so",
                              "carry": {"s": self.ref(root, "s", i, pending, "principal"),
                                        "o": {"back": 0, "fact": 0, "role": "s"}}})
            return {"entry": facts}, pending
        if "use_context" in f:                        # a line that names a context and carries only m
            n = f["use_context"]
            rel, unit = self.contexts[n]
            m = f["m"]
            if rel == "to":
                if places(m) > self.steps[unit]:
                    raise Unencodable(412, f"{m} is finer than the step of {unit}")
                mv = {"steps": int(Decimal(m).scaleb(self.steps[unit]))}
            else:
                mv = {"str": m} if isinstance(m, str) else {"int": m}
            return {"entry": [{"context": n, "carry": {"m": mv}}]}, pending
        if "move" in f:                               # a move record: {"move": ["mu"|"nu"|"sigma", ...], "cites": line}
            fact = {"move": list(f["move"]), "cites": self.pos + 1 - self.v1_to_v1c(f["cites"])}
            if "m" in f:                              # a value that differs from the cited entry's, in its unit
                unit = self.unit_at[f["cites"]]
                if places(f["m"]) > self.steps[unit]:
                    raise Unencodable(412, f"{f['m']} is finer than the step of {unit}")
                fact["carry"] = {"m": {"steps": int(Decimal(f["m"]).scaleb(self.steps[unit]))}}
            extras = {k: self.ref(f[k], k, 0, pending, "principal") for k in ("rec", "for", "src") if k in f}
            extras.update({k: f[k] for k in ("reason", "adjust") if k in f})
            if extras:
                fact["extras"] = extras
            return {"entry": [fact]}, pending
        st = f.get("stored") or {"F": 1 if "src" in f else 0, "S": 0, "O": 0}
        rel = f["R"]
        c = 64 * st["F"] + 32 * st["S"] + 16 * f["M"] + 8 * st["O"] + 2 * REL.index(rel) + f["D"]
        body = {k: v for k, v in writer.body_of(f).items() if k != "context"}
        roles = "".join(r for r in "sokm" if r in body)
        carry = {}
        kl = None
        if rel in ("in", "is") and "k" in body:
            try:
                kl = names.split(body["k"])[1]
            except names.NameError_ as e:
                raise Unencodable(400, str(e))
        if rel == "to":
            dflt = {"s": "book", "o": "book"}
        elif rel == "in":
            dflt = {"s": kl or ("item" if "m" in body else "thing"), "o": "boundary"}
        elif rel == "is":
            dflt = {"s": "thing", "o": "thing"}
        else:
            dflt = {"s": "principal", "o": "boundary" if body.get("o") == getattr(self, "log_name", None) else "thing"}
        for r in "so":
            if r in body:
                carry[r] = self.ref(body[r], r, 0, pending, dflt[r])
        if "k" in body:
            if rel == "may":
                # Grant action words fold (closed vocabulary).
                carry["k"] = [a.translate(str.maketrans(
                    "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                    "abcdefghijklmnopqrstuvwxyz"))
                    if isinstance(a, str) and a.isascii() else a
                    for a in body["k"]]
                if any(isinstance(a, str) and a not in w.ACTION_WORDS for a in carry["k"]):
                    raise Unencodable(122, "unknown action word")
            elif rel == "to":
                carry["k"] = self.ref(body["k"], "k", 0, pending, "unit")
            elif body["k"] in KERNEL_REFS:
                carry["k"] = {"reg": KERNEL_REFS[body["k"]]}
            else:
                carry["k"] = self.kind_as_value(kl, "k", pending)
        extras = {}
        if "m" in body:
            m = body["m"]
            if rel == "to":
                unit = names.canonical(body["k"], "unit")
                self.last_unit = self.line_unit = unit
                if unit not in self.steps:
                    self.steps[unit] = places(m)
                    extras["step"] = self.steps[unit]
                if places(m) > self.steps[unit]:
                    raise Unencodable(412, f"{m} is finer than the step of {unit}")
                carry["m"] = {"steps": int(Decimal(m).scaleb(self.steps[unit]))}
            elif rel == "may":
                acts = body.get("k") or []
                # The v0.1b vectors write limits without a unit; their only currency is EUR.
                unit = None if "anchor" in acts else f.get("unit", getattr(self, "last_unit", None) or "unit:EUR")
                if unit is not None:                         # the grant names the unit of its limit (d-089)
                    unit = names.canonical(unit, "unit")
                    if unit not in self.steps:               # a unit first named by a grant declares its step
                        self.steps[unit] = LIMIT_STEP
                        extras["step"] = LIMIT_STEP
                    places_u = self.steps[unit]
                    if places(m) > places_u:
                        raise Unencodable(412, "limit finer than its unit's step")
                    carry["m"] = {"steps": int(Decimal(m).scaleb(places_u))}
                    extras["unit"] = self.ref(unit, "unit", 0, pending, "unit")
                else:                                        # an anchoring grant counts the log's time unit
                    if Decimal(m) != Decimal(m).to_integral_value():
                        raise Unencodable(412, "a time limit counts whole time units")
                    carry["m"] = {"steps": int(Decimal(m))}
            elif rel == "in":
                carry["m"] = self.ref(m, "m", 0, pending, "thing")
            else:
                carry["m"] = {"str": m} if isinstance(m, str) else {"int": m}
        fact = {"c": c, "phase": f.get("phase", "instant"), "est": bool(f.get("estimate")), "roles": roles, "carry": carry}
        if f.get("delta"):
            fact["t"] = f["delta"]
        links = []
        if "cites" in f:
            links.append({"kind": "cites", "back": self.pos + 1 - self.v1_to_v1c(f["cites"])})
        for kind, targets in (f.get("ev") or {}).items():
            for t in targets:
                links.append({"kind": kind, "back": self.pos + 1 - self.v1_to_v1c(t)})
        if links:
            fact["links"] = links
        for k in ("rec", "for", "src"):
            if k in body:
                extras[k] = self.ref(body[k], k, 0, pending, "principal")
        for k in ("uses", "reason", "outcome", "adjust", "delegated"):
            if k in body:
                extras[k] = body[k]
        if "context" in f:
            extras["context"] = f["context"]
            self.contexts.append((rel, names.canonical(body["k"], "unit") if rel == "to" else body.get("k")))
        if extras:
            fact["extras"] = extras
        return {"entry": [fact]}, pending

    def v1_to_v1c(self, v1pos):
        if v1pos not in self.posmap:
            raise Unencodable(125, f"cites v0.1b position {v1pos}, which is not in the v0.1c log")
        return self.posmap[v1pos]

    def add(self, f, v1pos):
        if "batch" in f:                              # {"batch": "open", "mode": 0|1} or {"batch": "close"}
            _batch = f["batch"].translate(str.maketrans(
                "ABCDEFGHIJKLMNOPQRSTUVWXYZ",
                "abcdefghijklmnopqrstuvwxyz")) if isinstance(f["batch"], str) else f["batch"]
            self.items.append({"control": "batch", "mode": f.get("mode", 0)} if _batch == "open" else {"control": "close"})
            self.open_batch = _batch == "open"
            return None
        try:
            self.line_unit = None
            item, pending = self.entry(f)
            trial = self.items + [item]
            tail = [{"control": "close"}] if self.open_batch else []
            w.read_log(w.encode(trial + tail + [{"control": "seal"}]))
        except Unencodable as e:
            return {"accept": False, "code": e.code, "at": "writer"}
        except w.WireError as e:
            return {"accept": False, "code": e.code, "at": "wire"}
        self.items = trial
        self.pos += 1
        self.posmap[v1pos] = self.pos
        self.unit_at[v1pos] = self.line_unit
        for name, path in pending.items():
            self.paths[name] = path
            self.labels[path] = name
        return None


def token(x):
    """The kernel's name for an identity in identity mode: its kind and its Register index, no label."""
    reg, kind = x["reg"], x.get("kind")
    if reg in (8, 9, 10):
        return x["id"]
    if kind == 2 or reg in SEED_KIND_NAME:            # a kind itself
        return "kind:" + SEED_KIND_NAME.get(reg, f"k{reg}")
    return f"{SEED_KIND_NAME.get(kind, f'k{kind}')}:r{reg}"


def to_v01b(fact, labels, posmap_back, steps, identity=False):
    """A decoded v0.1c fact back to a v0.1b line: names from the label pack, or in identity mode
    tokens made from each identity's kind and Register index (section 13.1)."""
    def name(x):
        if identity:
            return token(x)
        return labels.get(x["id"], x["id"])          # kernel:time and the other seed items keep their own ids
    x = fact.get("extras", {})
    if "genesis" in x:
        g = x["genesis"]
        roots = [name(x["rec"])] if identity else g["roots"]
        return {"genesis": {"clock": g["clock"], "log": name(fact["slots"]["s"]) if identity else g["log"],
                            "policy": "sha256:" + g["policy"], "roots": roots, "seed": "sha256:" + g["seed"],
                            "time-unit": g["time-unit"], "tz": g["tz"]}}
    c = fact["c"]
    rel = REL[c >> 1 & 3]
    f = {"D": c & 1, "M": c >> 4 & 1, "R": rel, "phase": fact["phase"],
         "stored": {"F": c >> 6 & 1, "S": c >> 5 & 1, "O": c >> 3 & 1}}
    sl = fact["slots"]
    for r in "so":
        if r in sl:
            f[r] = name(sl[r])
    if "k" in sl:
        f["k"] = list(sl["k"]) if rel == "may" else name(sl["k"])
    if "m" in sl:
        m = sl["m"]
        if rel == "to":
            q = Decimal(m["steps"]).scaleb(-steps[sl["k"]["reg"]])   # the unit's step, from its birth on the wire
            f["m"] = format(q, "f")
        elif rel == "may":
            u = x.get("unit")
            f["m"] = format(Decimal(m["steps"]).scaleb(-steps.get(u["reg"], LIMIT_STEP)), "f") if u else str(m["steps"])
        elif rel == "in":
            f["m"] = name(m)
        else:
            f["m"] = m.get("str", m.get("int"))
    elif rel == "may":
        f["m"] = None
    if fact.get("t"):
        f["delta"] = fact["t"]
    for ln in fact.get("links", []):
        tgt = posmap_back[int(ln["path"].split(".")[0])]
        if ln["kind"] == "cites":
            f["cites"] = tgt
        else:
            f.setdefault("ev", {}).setdefault(ln["kind"], []).append(tgt)
    for k in ("rec", "for", "src"):
        if k in x:
            f[k] = name(x[k])
    if "rec" not in f and fact.get("rec_from_context"):
        f["rec"] = name(fact["rec_from_context"])
    for k in ("uses", "reason", "outcome", "adjust", "delegated"):
        if k in x:
            f[k] = x[k]
    if "context" in x:
        f["context"] = x["context"]
    return f


def bridge(vec, kernel="v0.1b", identity=False):
    by_hash, by_placeholder = v1._packs()
    probe = Reader(policy_resolver=by_hash.get)
    wr = Writer(probe.K, lambda p: by_placeholder.get(p, p).split(":", 1)[-1] if p in by_placeholder
                else "ee" * 32)
    wr.posmap = {}
    verdicts = {}                     # v0.1b line index (1-based) -> writer verdict, for lines kept out of the log
    for i, f in enumerate(vec["lines"], 1):
        ff = json.loads(json.dumps(f))
        if "genesis" in ff:
            ff["genesis"]["policy"] = ff["genesis"]["policy"]
        bad = wr.add(ff, i)
        if bad:
            verdicts[i] = bad
    data = w.encode(wr.items + [{"control": "seal"}])
    items, entries, _ = w.read_log(data)
    back = {v1c: v1p for v1p, v1c in wr.posmap.items()}
    by_pos = {e["pos"]: e for e in entries}
    unit_steps = {}                                   # unit Register index -> places, from `step` on the wire (d-057)
    for e in entries:
        for fct in e["facts"]:
            x = fct.get("extras", {})
            if "step" in x:                          # the unit born with this fact: its k, or a grant's unit
                u = x.get("unit") or fct["slots"].get("k")
                if isinstance(u, dict):
                    unit_steps[u["reg"]] = x["step"]
    reader = (Reader01c if kernel == "v0.1c" else Reader)(policy_resolver=by_hash.get)
    reader.open([f"STREAM/1 kernel=sha256:{reader.K}"])

    def fields_of(e):
        f = to_v01b(e["facts"][0], wr.labels, back, unit_steps, identity)
        if "genesis" in f:
            f["rec"] = f["genesis"]["roots"][0] if f["genesis"]["roots"] else "actor:none"
        return f

    def record(pos, res):
        verdicts[back[pos]] = {"accept": res.accepted, **({} if res.accepted else {"code": res.code}), "at": "kernel",
                               **({"warnings": [x["code"] for x in res.warnings]} if getattr(res, "warnings", None) else {})}

    group, mode = None, 0
    for it in items:
        if it.get("control") == "batch":
            group, mode = [], it["mode"]
        elif it.get("control") == "close":
            if kernel == "v0.1c":
                for pos, res in zip(group, reader.submit_batch_01c([fields_of(by_pos[p]) for p in group], mode,
                                                                    [by_pos[p]["digest"] for p in group])):
                    record(pos, res)
            else:
                for pos, res in zip(group, reader.submit_batch([writer.line_of(fields_of(by_pos[p])) for p in group])):
                    record(pos, res)
            group = None
        elif "entry" in it:
            if group is not None:
                group.append(it["entry"])
                continue
            e = by_pos[it["entry"]]
            f = fields_of(e)
            try:
                res = reader.submit_fact(f, e["digest"]) if kernel == "v0.1c" else reader.submit(writer.line_of(f))
            except hdr.HeaderError as ex:
                res = type("R", (), {"accepted": False, "code": ex.code})()
            record(e["pos"], res)
    wr.tokens = {}
    if identity:                                       # label -> token, to read expected states in identity mode
        reg = w.read_log(data)[2]
        for canon, path in wr.paths.items():
            i = reg.index(path)
            wr.tokens[canon] = token({"id": path, "reg": i, "kind": reg.kinds[i]})
    return data, wr, verdicts, reader


def compare(vec, verdicts, reader, key, kernel="v0.1b", tokens=None):
    """Differences from the v0.1b expectations, minus the declared divergences."""
    problems, diverged = [], []
    want = {e["pos"]: e for e in vec["expect"]}
    div = (KERNEL_DIVERGENCES if kernel == "v0.1c" else {}).get(key) or DIVERGENCES.get(key)
    for i in sorted(set(want) | set(verdicts)):
        if i not in want:
            continue
        got, exp = verdicts.get(i, {}), want[i]
        same = got.get("accept") == exp["accept"] and (exp["accept"] or got.get("code") == exp.get("code")) \
            and ("warnings" not in exp or got.get("warnings", []) == exp["warnings"])
        if div and div[0] == i:
            ok = got.get("accept") == div[1]["accept"] and got.get("code") == div[1].get("code")
            (diverged if ok else problems).append(f"line {i}: v0.1b {exp}, v0.1c {got} ({div[2]}: {div[3]})")
        elif not same:
            problems.append(f"line {i}: expected {exp}, got {got}")
    if "state" in vec and reader is not None and \
            (not div or div[2] == "CASE-01"):
        state = _fold_state(vec["state"])
        state = translate(state, tokens) if tokens else state
        problems += v1._check_state(vec["id"], "end", state, reader)
    return problems, diverged


def _fold_state(state):
    """Expected end state was written pre-CASE-01 with exact-case
    names (outside:EUR); fold name positions, keep units exact."""
    def canon(name, default):
        try:
            return names.canonical(name, default)
        except Exception:
            return name
    out = dict(state)
    for part in ("books", "observed", "reserved"):
        if part in out:
            folded = {}
            for k, v in out[part].items():
                book, _, unit = k.rpartition("/")
                folded[f"{canon(book, 'book')}/{unit}"] = v
            out[part] = folded
    if "members" in out:
        out["members"] = {canon(b, "boundary"):
                          [canon(m, "thing") for m in members]
                          for b, members in out["members"].items()}
    if "owners" in out:
        out["owners"] = {canon(k, "thing"):
                         ([canon(x, "thing") for x in v]
                          if isinstance(v, list) else canon(v, "thing"))
                         for k, v in out["owners"].items()}
    if "grants" in out:
        out["grants"] = [dict(g, holder=canon(g["holder"], "principal"),
                              over=canon(g["over"], "boundary"))
                         for g in out["grants"]]
    return out


def translate(state, tok):
    """Expected end state written with names, rewritten with identity-mode tokens."""
    def t(n):
        return tok.get(n, n)

    def unit_local(u):
        return t(f"unit:{u}").split(":", 1)[1]
    out = {}
    for part in ("books", "observed", "reserved"):
        if part in state:
            out[part] = {f"{t(k.rsplit('/', 1)[0])}/{unit_local(k.rsplit('/', 1)[1])}": v for k, v in state[part].items()}
    if "reg" in state:
        out["reg"] = {f"{t(k.split('/')[0])}/{t('thing:' + k.split('/', 1)[1]).split(':', 1)[1]}": v
                      for k, v in state["reg"].items()}
    if "owners" in state:
        out["owners"] = {t(k): (t(v) if isinstance(v, str) else [t(x) for x in v]) for k, v in state["owners"].items()}
    if "members" in state:
        out["members"] = {t(k): [t(x) for x in v] for k, v in state["members"].items()}
    if "grants" in state:
        out["grants"] = [dict(g, holder=t(g["holder"]), over=t(g["over"])) for g in state["grants"]]
    for k in state:
        out.setdefault(k, state[k])
    return out


def main():
    out, failed = [], 0
    for src in SOURCES:
        for line in src.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            vec = json.loads(line)
            data, wr, verdicts, reader = bridge(vec)
            key = f"{src.stem}#{vec['id']}"
            problems, diverged = compare(vec, verdicts, reader, key)
            failed += bool(problems)
            print(("ok   " if not problems else "FAIL ") + f"{vec['id']:4} {len(data):4} bytes  {vec['title'][:60]}")
            for p in problems + diverged:
                print("       " + p)
            out.append({"id": ("K-" if src.stem == "core-v0.1b" else "KX-") + vec["id"], "source": f"{src.relative_to(ROOT)}#{vec['id']}", "title": vec["title"],
                        "hex": data.hex(), "bytes": len(data), "labels": wr.labels, "steps": wr.steps,
                        "verdicts": {str(k): v for k, v in sorted(verdicts.items())},
                        "diverges": [{"basis": DIVERGENCES[key][2], "note": d} for d in diverged],
                        "covers": ["v01c-kernel-pipeline", "v01c-kernel-identities", "v01c-kernel-guards"]})
    OUT.write_text("".join(json.dumps(v, sort_keys=True) + "\n" for v in out), encoding="utf-8")
    print(f"\n{len(out) - failed} of {len(out)} v0.1b vectors carried by the v0.1c wire -> {OUT.relative_to(ROOT)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())


# ---------------------------------------------------------------- the native v0.1c kernel
def native(vec):
    """Run a vector through the native v0.1c kernel (kernel01c): bytes in, verdicts and state out.
    The writer's own refusals (lines the wire cannot carry) are verdicts too."""
    sys.path.insert(0, str(HERE.parent / "kernel"))
    from kernel01c import Kernel
    by_hash, _ = v1._packs()
    data, wr, writer_verdicts, _ = bridge(vec, "v0.1c", identity=True)
    k = Kernel(lambda h: by_hash.get("sha256:" + h))
    got = k.run(data)
    back = {v1c: v1p for v1p, v1c in wr.posmap.items()}
    verdicts = {i: v for i, v in writer_verdicts.items() if v.get("at") in ("writer", "wire")}
    for pos, v in got.items():
        verdicts[back[pos]] = {"accept": v.accepted, **({} if v.accepted else {"code": v.code}), "at": "native",
                               **({"warnings": v.warnings} if v.warnings else {})}
    return data, wr, verdicts, k


def native_state_problems(vec, wr, k):
    """The vector's expected end state, read against the native kernel by Register index."""
    if "state" not in vec:
        return []
    reg = w.read_log(w.encode(wr.items + [{"control": "seal"}]))[2]
    back = {v1c: v1p for v1p, v1c in wr.posmap.items()}

    def r(name, default):
        canon = names.canonical(name, default)
        return reg.index(wr.paths[canon]) if canon in wr.paths else None
    out, st = [], vec["state"]
    for part, store in (("books", "auth"), ("observed", "obs")):
        for key, want in st.get(part, {}).items():
            book, unit = key.rsplit("/", 1)
            b, u = r(book, "book"), r(unit, "unit")
            have = k.balance(b, u, store) if b is not None and u is not None else Decimal(0)
            if have != Decimal(want):
                out.append(f"{part} {key}: expected {want}, got {have}")
    if "time" in st and k.time != st["time"]:
        out.append(f"time: expected {st['time']}, got {k.time}")
    for key, want in st.get("reserved", {}).items():
        book, unit = key.rsplit("/", 1)
        b, u = r(book, "book"), r(unit, "unit")
        have = k._qty(u, k.reserved.get((b, u), 0)) if b is not None else Decimal(0)
        if have != Decimal(want):
            out.append(f"reserved {key}: expected {want}, got {have}")
    for boundary, members in st.get("members", {}).items():
        bd = r(boundary, "boundary")
        have = sorted(m for m, where in k.members["auth"].items() if bd in where)
        if have != sorted(r(m, "thing") for m in members):
            out.append(f"members of {boundary}: expected {members}, got Register {have}")
    if "in_progress" in st:
        have = sorted(back[p] for p, it in k.items.items() if it.kind == "inprogress" and it.state == "live")
        if have != sorted(st["in_progress"]):
            out.append(f"in progress: expected {st['in_progress']}, got {have}")
    for g in st.get("grants", []):
        holder, over = r(g["holder"], "principal"), r(g["over"], "book")
        def limit_of(x):
            lim = x["limit"]
            return None if lim is None else (k._qty(lim[0], lim[1]) if isinstance(lim[0], int) else Decimal(lim[1]))
        ok = any(x["live"] and x["holder"] == holder and x["over"] == over and x["actions"] == g["actions"]
                 and (g.get("limit") is None or limit_of(x) == Decimal(g["limit"])) for x in k.grants)
        if not ok:
            out.append(f"grant {g} not found")
    for name, owner in st.get("owners", {}).items():
        s = k.sym.get(r(name, "thing"))
        want = r(owner, "principal") if isinstance(owner, str) else tuple(r(o, "principal") for o in owner)
        if s is None or s.owner != want:
            out.append(f"owner of {name}: expected {owner}")
    return out
