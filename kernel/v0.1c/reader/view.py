"""Read a v0.1c log as text or JSON: the Reader's first view (spec v0.1c section 14, proposed).

    python3 -I kernel/v0.1c/reader/view.py --vector K-T03            # a stored vector, with its label pack
    python3 -I kernel/v0.1c/reader/view.py LOG.bin --labels PACK.json
    python3 -I kernel/v0.1c/reader/view.py --vector K-T03 --json     # one JSON object per record
    python3 -I kernel/v0.1c/reader/view.py --vector K-T03 --verdicts # run the native kernel and show its verdicts
    python3 -I kernel/v0.1c/reader/view.py --vector K-T03 --pack-out labels.json   # write the label pack, print its hash

The log decides everything; names are only labels. Cell names come from the seed's label pack
(kernel/v0.1c2/seed/a1/label_sources.json); identity names from a log label pack, if given;
without one, an identity shows as its kind and Register index (`book:r17`).

A label pack is canonical JSON (sorted keys, no spaces, UTF-8):
  {"labels": {"<birth path>": "<label>", ...}, "pack": "stream/labels", "steps": {...}, "version": 1}
and its hash is the SHA-256 of those bytes, which a bind entry can name (proposal P1).
"""
# implements: v01c-views v01c-label-pack
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "wire"))
import stream_wire as w  # noqa: E402

SEED_LABELS = ROOT / "kernel/v0.1c2/seed/a1/label_sources.json"
STORED = HERE.parent / "vectors" / "kernel-v0.1b-in-v0.1c.jsonl"
SEED_KIND = {0: "principal", 1: "boundary", 2: "kind", 3: "pack", 4: "book", 5: "thing", 6: "unit", 7: "item",
             8: "kernel:time", 9: "kernel:pack", 10: "kernel:peer", 11: "outside"}


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def make_pack(labels, steps=None):
    """A label pack and its hash (P1, P15)."""
    doc = {"labels": dict(sorted(labels.items())), "pack": "stream/labels", "steps": steps or {}, "version": 1}
    raw = canonical(doc)
    return doc, hashlib.sha256(raw).hexdigest()


def format_scaled_integer(value, places):
    """Format whole steps exactly without Decimal context rounding."""
    sign = "-" if value < 0 else ""
    digits = str(abs(value))
    if places == 0:
        return sign + digits
    digits = digits.zfill(places + 1)
    return sign + digits[:-places] + "." + digits[-places:]


class View:
    def __init__(self, data, labels=None):
        self.items, self.entries, self.register = w.read_log(data)
        self.labels = labels or {}
        self.verbs = json.loads(SEED_LABELS.read_text(encoding="utf-8"))["verbs"] if SEED_LABELS.exists() else {}
        self.steps = {}
        self.step_origins = {}

    def name(self, x):
        if not isinstance(x, dict):
            return str(x)
        if "id" in x and x["id"] in self.labels:
            return self.labels[x["id"]]
        reg = x.get("reg")
        if reg in SEED_KIND:
            return SEED_KIND[reg]
        kind = x.get("kind")
        kn = SEED_KIND.get(kind, f"k{kind}" if kind is not None else "?")
        return f"{kn}:r{reg}"

    def value(self, fact, role, v):
        rel = w.rel_of(fact["c"])
        if isinstance(v, list):
            return "[" + ", ".join(str(a) for a in v) + "]"
        if isinstance(v, dict) and "steps" in v:
            u = fact["slots"].get("k") if rel == "to" else fact.get("extras", {}).get("unit")
            places = self.steps.get(u.get("reg") if isinstance(u, dict) else None)
            return format_scaled_integer(v["steps"], places) if places is not None else f"{v['steps']} steps (precision unavailable)"
        if isinstance(v, dict) and ("id" in v or "reg" in v):
            return self.name(v)
        for k in ("str", "int"):
            if isinstance(v, dict) and k in v:
                return json.dumps(v[k])
        if isinstance(v, dict) and "dec" in v:
            return format_scaled_integer(v["dec"], v["scale"])
        if isinstance(v, dict) and "hash" in v:
            return "sha256:" + v["hash"][:12] + "…"
        return json.dumps(v)

    def fact_record(self, pos, fact):
        c = fact["c"]
        verb = self.verbs.get(str(c)) or "(reading)"
        rec = {"pos": pos, "path": fact.get("path"), "c": c, "verb": verb, "phase": fact["phase"],
               "relation": w.rel_of(c)}
        for r in "sokm":
            if r in fact["slots"]:
                rec[r] = self.value(fact, r, fact["slots"][r])
        measure = fact["slots"].get("m")
        if isinstance(measure, dict) and "steps" in measure:
            unit = fact["slots"].get("k") if w.rel_of(c) == "to" else fact.get("extras", {}).get("unit")
            reg = unit.get("reg") if isinstance(unit, dict) else None
            rec["quantity"] = {"steps": str(measure["steps"]), "unit_register": reg,
                               "decimal_places": self.steps.get(reg), "step_source_position": self.step_origins.get(reg)}
        x = fact.get("extras", {})
        for k in ("rec", "for", "src"):
            if k in x:
                rec[k] = self.name(x[k])
        if "rec" not in rec and fact.get("rec_from_context"):
            rec["rec"] = self.name(fact["rec_from_context"])
        if fact.get("move"):
            rec["move"] = " ".join(fact["move"])
        if fact.get("links"):
            rec["links"] = [f"{l['kind']} {l.get('path', 'peer')}" for l in fact["links"]]
        if fact.get("t"):
            rec["t"] = fact["t"]
        other = {k: v for k, v in x.items() if k not in ("rec", "for", "src", "genesis")}
        if "genesis" in x:
            other["genesis"] = {"log": x["genesis"]["log"], "roots": x["genesis"]["roots"]}
        if other:
            rec["extras"] = other
        return rec

    def records(self, verdicts=None, assessments=None, step_verdicts=None):
        self.steps = {}
        self.step_origins = {}
        step_verdicts = step_verdicts if step_verdicts is not None else verdicts
        by_pos = {e["pos"]: e for e in self.entries}
        out = []
        for it in self.items:
            if "control" in it:
                r = {"control": it["control"]}
                if it["control"] == "seal":
                    r["chain"] = it["chain"][:16] + "…"
                if it["control"] == "batch":
                    r["mode"] = "all or nothing" if it["mode"] == 0 else "each on its own"
                if it["control"] == "refusal":
                    r.update(pos=it["pos"], code=it["code"])
                out.append(r)
                continue
            e = by_pos[it["entry"]]
            accepted = step_verdicts.get(e["pos"]) if step_verdicts else None
            for f in e["facts"]:
                if accepted and accepted.accepted:
                    extra = f.get("extras", {})
                    unit = extra.get("unit") or f["slots"].get("k")
                    if "step" in extra and isinstance(unit, dict) and "reg" in unit:
                        self.steps[unit["reg"]] = extra["step"]
                        self.step_origins[unit["reg"]] = e["pos"]
                r = self.fact_record(e["pos"], f)
                if assessments and e["pos"] in assessments and f is e["facts"][0]:
                    r["support"] = "unsupported"
                    r["support_details"] = assessments[e["pos"]]
                if verdicts and e["pos"] in verdicts and f is e["facts"][0]:
                    v = verdicts[e["pos"]]
                    r["verdict"] = "accepted" if v.accepted else f"refused {v.code}"
                    if v.warnings:
                        r["warnings"] = v.warnings
                out.append(r)
        return out

    def text(self, verdicts=None, assessments=None, step_verdicts=None):
        lines = []
        for r in self.records(verdicts, assessments, step_verdicts):
            if "control" in r:
                extra = " ".join(f"{k}={v}" for k, v in r.items() if k != "control")
                lines.append(f"     · {r['control']}" + (f"  {extra}" if extra else ""))
                continue
            head = f"{r['pos']:>4}  {r['verb']:<12} {r['phase']:<7}"
            body = "  ".join(f"{k}={r[k]}" for k in ("s", "o", "k", "m") if k in r)
            tail = []
            for k in ("rec", "for", "src", "move", "t"):
                if k in r:
                    tail.append(f"{k}={r[k]}")
            if "links" in r:
                tail.append("(" + "; ".join(r["links"]) + ")")
            if "extras" in r:
                tail.append(json.dumps(r["extras"], ensure_ascii=False))
            if "support" in r:
                tail.append("unsupported " + json.dumps(r["support_details"], ensure_ascii=False))
            if "verdict" in r:
                tail.append("-> " + r["verdict"] + (f" warn {r['warnings']}" if r.get("warnings") else ""))
            lines.append(f"{head} {body}" + ("   " + "  ".join(tail) if tail else ""))
        return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("log", nargs="?", help="a v0.1c log file (binary)")
    ap.add_argument("--vector", help="a stored vector id, such as K-T03 (kernel-v0.1b-in-v0.1c.jsonl)")
    ap.add_argument("--labels", help="a label pack (JSON)")
    ap.add_argument("--json", action="store_true", help="one JSON object per record")
    ap.add_argument("--verdicts", action="store_true", help="run the native kernel (starter policy) and show verdicts")
    ap.add_argument("--pack-out", help="write the label pack used to this file and print its hash")
    a = ap.parse_args(argv)
    labels = {}
    if a.vector:
        vec = next(json.loads(l) for l in STORED.read_text(encoding="utf-8").splitlines() if json.loads(l)["id"] == a.vector)
        data, labels = bytes.fromhex(vec["hex"]), vec["labels"]
    else:
        data = Path(a.log).read_bytes()
    if a.labels:
        labels = json.loads(Path(a.labels).read_text(encoding="utf-8"))["labels"]
    v = View(data, labels)
    verdicts = None
    if a.verdicts:
        sys.path.insert(0, str(HERE.parent / "kernel"))
        sys.path.insert(0, str(ROOT / "reader" / "python"))
        from kernel01c import Kernel
        from stream01b import vectors as v1
        by_hash, _ = v1._packs()
        verdicts = Kernel(lambda h: by_hash.get("sha256:" + h)).run(data)
    if a.json:
        for r in v.records(verdicts):
            print(json.dumps(r, ensure_ascii=False, sort_keys=True))
    else:
        print(v.text(verdicts))
    if a.pack_out:
        doc, h = make_pack(labels)
        Path(a.pack_out).write_bytes(canonical(doc))
        print(f"\nlabel pack {a.pack_out}: sha256:{h}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
