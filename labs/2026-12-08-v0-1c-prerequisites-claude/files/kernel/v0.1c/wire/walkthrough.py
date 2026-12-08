"""Annotated byte walkthrough of v0.1c wire vectors.

    python3 -I kernel/v0.1c/wire/walkthrough.py W01 W02 > docs/wire/byte-walkthrough.md

Every byte is labelled by tracing the reference codec as it reads the vector: the
label comes from the codec line that consumed the byte, so the walkthrough cannot
drift from the code. Meanings are computed from the decoded values.
"""
import inspect
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stream_wire as w  # noqa: E402

VECTORS = HERE.parent / "vectors" / "wire-v0.1c.jsonl"
SEED = HERE.parents[1] / "v0.1c2" / "seed" / "a1" / "label_sources.json"
VERBS = json.loads(SEED.read_text(encoding="utf-8"))["verbs"] if SEED.exists() else {}
TRACE, DEPTH = [], [0]


def traced(name):
    orig = getattr(w.Reader, name)

    def run(self, *a):
        start = self.i
        DEPTH[0] += 1
        try:
            v = orig(self, *a)
        finally:
            DEPTH[0] -= 1
        if DEPTH[0] == 0:
            fr = inspect.currentframe().f_back
            TRACE.append({"start": start, "end": self.i, "prim": name, "value": v, "fn": fr.f_code.co_name,
                          "line": inspect.getframeinfo(fr).code_context[0].strip(),
                          "loc": {k: fr.f_locals.get(k) for k in ("k", "r", "role", "rel", "tag", "lb", "lead", "first")}})
        return v
    setattr(w.Reader, name, run)


for _n in ("byte", "take", "uvarint", "text"):
    traced(_n)


def cell(c):
    bits = {"F": c >> 6 & 1, "S": c >> 5 & 1, "M": c >> 4 & 1, "O": c >> 3 & 1, "R": c >> 1 & 3, "D": c & 1}
    rd = ["enacted", "reported"][bits["F"]], ["sign", "substance"][bits["S"]], ["fact", "possible"][bits["M"]], \
        ["self", "other"][bits["O"]], ["in", "is", "may", "to"][bits["R"]], ["into", "out of"][bits["D"]]
    verb = VERBS.get(str(c)) or "regular reading"
    return f"c = {c} ({' '.join(f'{k}{v}' for k, v in bits.items())}): {', '.join(rd)}; label {verb}"


def lead_meaning(b):
    if not b & 0x80:
        return f"control record {w.CONTROL_NAMES.get(b, '?')}"
    flags = [n for n, m in zip("HVTLXMC", (0x40, 0x20, 0x10, 0x08, 0x04, 0x02, 0x01)) if b & m]
    return "entry fact; flags " + (" ".join(flags) or "none")


def ref_meaning(v):
    tag, n = v & 3, v >> 2
    born = "born here, of " + ("its role's default kind" if n == 0 else "a new kind born with it" if n == 1
                               else f"the kind at Register {n - 2}")
    return ["Register index %d" % n, born, "pack item %d (pack number follows)" % n,
            "back-reference %d (fact and role byte follows)" % n][tag]


def label(t, seen):
    ln, fn, v, loc = t["line"], t["fn"], t["value"], t["loc"]
    if fn == "read_log":
        if "lead = rd.byte()" in ln:
            return "lead byte", lead_meaning(v)
        if "MAGIC" in ln:
            return ("magic", "'STRM'") if t["prim"] == "take" else ("wire version", str(v))
        if '"kernel"' in ln:
            return "kernel hash", "the seed hash of the kernel this log obeys"
        if "got = bytes(rd.take(32))" in ln:
            return "previous chain", "32 zero bytes: this is the first segment" if not any(v) else "chain of the previous segment"
        if '"t"], it["rec"]' in ln:
            return "anchor time", f"{v} seconds since 1970 (becomes an entry under d-059)"
        if "got_h, got_c" in ln:
            seen["seal"] = seen.get("seal", 0) + 1
            return ("segment hash", "SHA-256 of every byte before this seal's lead byte") if seen["seal"] % 2 else \
                ("chain", "SHA-256(previous chain ‖ segment hash), over raw bytes")
    if fn == "dec_header":
        seen["hb"] = seen.get("hb", 0) + 1
        if seen["hb"] % 2:
            return "header byte 1", cell(v)
        roles = "".join(r for i, r in enumerate("sokm") if v >> 1 & (1 << (3 - i)))
        return "header byte 2", f"phase {w.PHASE_NAMES[v >> 6]}, {"estimate" if v & 0x20 else "not an estimate"}, roles present: {roles or 'none'}"
    if fn == "_read_fact":
        if "m = rd.byte()" in ln:
            return "move byte", "moves " + " ".join(n for n, b in w.MOVES.items() if v & b)
        if "n = rd.uvarint()" in ln:
            return "context number", f"names context {v} of this segment"
        if 'f["cites"]' in ln:
            return "cited entry", f"{v} entr{'y' if v == 1 else 'ies'} back"
        if "mask = rd.byte()" in ln:
            return "carried-values mask", "carries " + ("".join(r for i, r in enumerate("sokm") if v & (1 << (3 - i))) or "nothing")
        if 'eff["t"]' in ln:
            return "time delta", f"{v} time units after the previous entry"
        if "range(rd.uvarint())" in ln:
            return "link count", str(v)
        if "lb = rd.byte()" in ln:
            return "link byte", f"kind {w.LINK_NAMES.get(v >> 4, '?')}, target fact {v & 15}"
        if "back = rd.uvarint()" in ln:
            return "link distance", f"{v} entr{'y' if v == 1 else 'ies'} back"
    if fn == "dec_ref":
        if "v = rd.uvarint()" in ln:
            return "ref", ref_meaning(v)
        if "fb = rd.byte()" in ln:
            return "back-ref target", f"fact {v >> 3}, role {w.ROLE_NAMES.get(v & 7)}"
        return "pack number", str(v)
    if fn == "dec_value":
        if "tag = rd.byte()" in ln:
            return "value tag", ["text", "integer", "decimal", "ref", "hash", "two hashes"][v] if v < 6 else "?"
        if "steps = rd.uvarint()" in ln:
            return "quantity", f"{v} steps of the unit"
        if 'rd.text()' in ln:
            return "text value", repr(v)
        if "range(rd.uvarint())" in ln:
            return "action count", str(v)
        if "a = rd.uvarint()" in ln:
            return "action", (f"action word {w.ACTION_WORDS[v >> 1]}" if v & 1 else f"position {v >> 1}")
        return "value", str(v)
    if fn == "dec_extras":
        k = loc.get("k")
        if "mask = rd.uvarint()" in ln:
            return "extras mask", "present: " + ", ".join(n for i, n in enumerate(w.EXTRAS) if v >> i & 1)
        if k == "genesis":
            names = ["clock", "log label", "policy hash", "seed hash", "root count"]
            i = seen.get("g", 0)
            seen["g"] = i + 1
            if i < 5:
                name = names[i]
            else:
                left = seen["roots"] - (i - 5)
                name = "root label" if left > 0 else ["time unit", "time zone"][-left]
            if name == "root count":
                seen["roots"] = v
            return f"genesis: {name}", "32-byte hash" if "hash" in name else repr(v)
        return f"{k}", repr(v)
    return f"{fn}", repr(v)


def walk(vid):
    vec = next(json.loads(l) for l in VECTORS.open(encoding="utf-8") if json.loads(l)["id"] == vid)
    data = bytes.fromhex(vec["hex"])
    TRACE.clear()
    w.read_log(data)
    out = [f"## {vid}: {vec.get('note', '')}", "", f"{len(data)} bytes. Chain `{vec.get('chain', '')[:16]}…`.", "",
           "| Offset | Bytes | Field | Meaning |", "|---:|---|---|---|"]
    seen, record = {}, 0
    for t in TRACE:
        raw = data[t["start"]:t["end"]]
        field, meaning = label(t, seen)
        if t["fn"] == "dec_value" and t["prim"] == "take":
            field, meaning = "hash value", "32-byte hash"
        if field == "lead byte":
            record += 1
        hx = raw.hex(" ")
        if len(raw) > 8:
            hx = raw[:4].hex(" ") + " … " + raw[-2:].hex(" ") + f" ({len(raw)} bytes)"
        out.append(f"| {t['start']} | `{hx}` | {field} | {meaning.replace('|', '/')} |")
    covered = sum(t["end"] - t["start"] for t in TRACE)
    out += ["", f"Every byte accounted for: {covered} of {len(data)}.", ""]
    assert covered == len(data), (covered, len(data))
    return "\n".join(out)


if __name__ == "__main__":
    ids = sys.argv[1:] or ["W01", "W02"]
    print("# Byte walkthrough: v0.1c wire format\n")
    print("Generated by `python3 -I kernel/v0.1c/wire/walkthrough.py " + " ".join(ids) + "` from "
          "`kernel/v0.1c/vectors/wire-v0.1c.jsonl`. Each row is one read made by the reference codec; "
          "the field name comes from the codec line that read it. Do not edit by hand.\n")
    print("Status: vectors of v0.1c round 2. They follow the draft's proposals P1-P10 (spec/versions/v0.1c.md "
          "section 11.2), which await the owner's review: the time anchor is an entry on the log, GENESIS births the "
          "log at 1.0.s, and births start at Register 11.\n")
    for v in ids:
        print(walk(v))
