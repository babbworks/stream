"""Everything a reader shows, as one JSON-ready dict (built from a LogFile)."""
import json
from decimal import Decimal
from pathlib import Path

from . import header as hdr, names, views
from .kernel import LogError, REL

LABELS = json.loads((Path(__file__).resolve().parent / "labels.json").read_text())
REFUSALS = {
    100: "body not in canonical form", 101: "not valid JSON, or an unknown key", 102: "line too long",
    200: "another kernel", 201: "segment hash mismatch", 202: "chain broken",
    210: "first entry is not GENESIS", 211: "a second GENESIS", 212: "GENESIS names no roots",
    213: "policy pack missing or incomplete", 300: "header not readable", 301: "reserved absence code",
    302: "time delta overflow: add a time anchor first", 303: "role presence disagrees with the body",
    400: "name not valid", 401: "birth refused by a strict policy", 402: "conflicting declaration",
    403: "actor unknown", 500: "stored F, S or O disagrees with the log", 501: "subject absent",
    600: "cited entry unknown, or an undo that cites nothing", 601: "not a legal continuation",
    602: "already undone or settled", 603: "an end without its begin", 610: "evidence link breaks its contract",
    611: "evidence already used for this purpose", 700: "form marked invalid by the workbook",
    701: "a report without a source", 702: "a resource in a second place", 703: "a book would go negative",
    704: "relation precondition fails", 705: "no authority", 706: "no grant to record for another",
    707: "exceeds the granter's authority", 708: "step limit reached", 709: "no right to write to this log",
    710: "quantity not valid", 711: "quantity too large", 800: "a pack policy fails", 801: "a pack would loosen policy",
}

NOTICE = {"inform": "something was done to something of yours", "await": "waiting for your response",
          "undone": "something earlier was undone", "answered": "your pending item was answered",
          "reported": "an outside source reported about something of yours"}


def _s(v):
    if isinstance(v, Decimal):
        return str(v)
    if isinstance(v, tuple):
        return list(v)
    return v


def reading(c, phase="instant"):
    h = hdr.Header(c=c, phase=phase)
    return views.reading(h)


def idiom(c):
    return (LABELS["idioms"].get(str(c)) or {}).get("name")


def positions(counts):
    out = []
    for c in range(128):
        h = hdr.Header(c=c, phase="instant")
        out.append({"c": c, "F": h.F, "S": h.S, "M": h.M, "O": h.O, "R": REL[h.R], "D": h.D,
                    "a": views.set_a(hdr.Header(c=c, phase="sample"))[1:], "b": chr(0x2800 + c),
                    "reading": views.reading(h), "idiom": idiom(c),
                    "weak": (LABELS["idioms"].get(str(c)) or {}).get("weak", False),
                    "counts": {p: counts.get((c, p), 0) for p in ("instant", "begin", "end", "sample")}})
    return out


def build(log):
    error = None
    lines = log.lines()
    try:
        r, results = log.reader()
    except LogError as e:
        error = {"code": e.code, "reason": e.reason, "line": e.line_no}
        r, results = None, []
    if r is None:
        return {"error": error, "lines": len(lines)}

    # map entry positions to their text lines
    texts, pos = {}, 0
    for line in lines[1:]:
        if line.startswith("STREAM/1 refused"):
            f = dict(p.split("=", 1) for p in line.split(" ")[2:] if "=" in p)
            pos = max(pos, int(f["pos"]))
            texts[pos] = ("refused", line)
        elif not line.startswith("STREAM/1 "):
            pos += 1
            texts[pos] = ("entry", line)

    cited_by = {}
    for it in r.items.values():
        if it.target:
            cited_by.setdefault(it.target, []).append({"pos": it.pos, "link": it.link})
        for kind, ps in (it.body.get("ev") or {}).items():
            for p in ps:
                cited_by.setdefault(p, []).append({"pos": it.pos, "link": kind})

    entries, counts, notices = [], {}, {}
    for p in range(1, r.n + 1):
        if p in r.items:
            it = r.items[p]
            kind_, text = texts.get(p, ("entry", ""))
            n = hdr.header_length(text)
            h = hdr.decode(text[:n])
            counts[(it.c, it.phase)] = counts.get((it.c, it.phase), 0) + 1
            labels = LABELS["slots"][REL[h.R]]
            e = {"pos": p, "accepted": True, "line": text, "c": it.c, "phase": it.phase,
                 "bits": {"F": h.F, "S": h.S, "M": h.M, "O": h.O, "R": REL[h.R], "D": h.D},
                 "header": {"delta": h.delta, "estimate": h.estimate, "change": h.change, "extended": h.extended,
                            "roles": list(h.roles), "absence": [hdr.ABSENCE[a] for a in h.absence], "index": h.index},
                 "views": {"t1": text[:n], "compact": views.compact(h), "complete": views.complete(h),
                           "a": views.set_a(h), "b": views.set_b(h), "reading": views.reading(h),
                           "idiom": idiom(it.c) if it.kind != "genesis" else "GENESIS"},
                 "kind": it.kind, "state": it.state, "actor": it.actor, "rec": it.rec,
                 "slots": {k: v for k, v in it.slots.items()}, "slot_labels": dict(zip("sokm", labels)),
                 "body": it.body, "link": it.link, "target": it.target, "cited_by": cited_by.get(p, []),
                 "evidence": it.body.get("ev") or {}, "effects": it.effects,
                 "time": str(it.time) if it.time is not None else None}
            entries.append(e)
            # notifications: every principal who owns a named object, other than the actor
            if it.kind != "genesis":
                who = set()
                for key in ("s", "o"):
                    name = it.slots.get(key)
                    sym = r.sym.get(name) if name else None
                    if sym is None:
                        continue
                    owners = sym.owner if isinstance(sym.owner, tuple) else (sym.owner,)
                    who.update(o for o in owners if o != it.actor and o != "kernel")
                    if sym.principal and name != it.actor:
                        who.add(name)
                cls = ("answered" if it.link in ("settle", "other side") else "undone" if h.D else
                       "reported" if h.F else "await" if h.M else "inform")
                for w in who:
                    notices.setdefault(w, []).append({"pos": p, "class": cls, "about": NOTICE[cls],
                                                      "reading": e["views"]["reading"], "idiom": e["views"]["idiom"]})
        else:
            ref = r.refusals.get(p, {})
            kind_, text = texts.get(p, ("refused", ""))
            entries.append({"pos": p, "accepted": False, "code": ref.get("code"),
                            "reason": ref.get("reason") or REFUSALS.get(ref.get("code"), ""),
                            "line": ref.get("line") or text})

    def part(d):
        return {f"{k[0]}|{k[1]}": v for k, v in d.items()}
    books = []
    keys = set(r.books["auth"]) | set(r.books["obs"]) | set(r.reserved)
    for (book, unit) in sorted(keys):
        a = r.books["auth"].get((book, unit), Decimal(0))
        o = r.books["obs"].get((book, unit))
        res = r.reserved.get((book, unit), Decimal(0))
        books.append({"book": book, "unit": names.split(unit)[1], "auth": str(a), "reserved": str(res),
                      "available": str(a - res), "observed": None if o is None else str(o),
                      "drift": None if o is None else str(o - a), "issuer": r._is_issuer(book, unit, {})})
    members = {}
    for m, where in r.members["auth"].items():
        for b, p in where.items():
            members.setdefault(b, []).append({"member": m, "since": p})
    registry = []
    for (s, prop) in sorted(set(r.reg["auth"]) | set(r.reg["obs"])):
        a = r.reg["auth"].get((s, prop))
        o = r.reg["obs"].get((s, prop))
        registry.append({"bearer": s, "property": prop, "value": a, "observed": o,
                         "drift": (o is not None and a is not None and o != a)})
    grants = [{**{k: _s(v) for k, v in g.items()}, "live_now": r._grant_live(g)} for g in r.grants]
    open_items = [{"pos": it.pos, "kind": it.kind, "c": it.c, "reading": reading(it.c, it.phase), "idiom": idiom(it.c),
                   "actor": it.actor} for it in r.items.values()
                  if it.kind in ("pending", "inprogress") and it.state == "live"]
    symbols = [{"name": k, "kind": v.kind, "class": v.cls if v.kind == "kind" else None,
                "owner": list(v.owner) if isinstance(v.owner, tuple) else v.owner, "born": v.born,
                "principal": v.principal} for k, v in sorted(r.sym.items())]
    principals = sorted(k for k, v in r.sym.items() if v.principal)
    return {
        "error": error,
        "meta": {"kernel": r.K, "log": r.log, "roots": list(r.roots), "policy": r.policy, "packs": r.packs,
                 "time": str(r.time) if r.time is not None else None, "unit_seconds": str(r.unit_seconds),
                 "segment": r.segment, "chain": r.chain, "seals": r.seals, "positions_used": r.n,
                 "file": str(log.path)},
        "entries": entries,
        "state": {"books": books, "members": members, "registry": registry, "grants": grants,
                  "open": open_items, "readings": r.readings, "symbols": symbols,
                  "scales": {names.split(k)[1]: v for k, v in r.scales.items()}},
        "principals": principals,
        "notices": notices,
        "positions": positions(counts),
        "coverage": {"forms_logged": len(counts), "forms_total": 512},
        "labels": LABELS,
        "refusal_codes": REFUSALS,
        "trace": r.trace[-3000:],
    }


def dumps(model):
    return json.dumps(model, ensure_ascii=False, default=_s)
