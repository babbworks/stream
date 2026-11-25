"""The 7-bit position model, tested against real STREAM entries.

encode(line) -> a position (7 bits), a phase, and a bundle of facts, each fact
being relation, direction, subject, object, kind, measure. decode(bundle) ->
the canonical line again. The test is decode(encode(line)) == line, byte for byte.
"""
import json
from decimal import Decimal

REL = {"in": 0, "is": 1, "may": 2, "to": 3}
RELN = {v: k for k, v in REL.items()}

def code(F, S, M, O, rel, D):
    return F * 64 + S * 32 + M * 16 + O * 8 + REL[rel] * 2 + D

def bits(c):
    return dict(F=c >> 6 & 1, S=c >> 5 & 1, M=c >> 4 & 1, O=c >> 3 & 1, rel=RELN[c >> 1 & 3], D=c & 1)

# ZAKO / STREAM verbs that are positions, by code (the 128-position grid).
POS = {
    "OPEN": 0x00, "COMMIT": 0x01, "CREATE": 0x02, "AMEND": 0x03, "BIND": 0x06,
    "REMOVE": 0x09, "ATTEST": 0x0A, "DISPUTE": 0x0B, "GRANT": 0x0C, "REVOKE": 0x0D, "ACK": 0x0F,
    "EXPIRE": 0x15, "DELEGATE": 0x1C,
    "RESUME": 0x20, "SUSPEND": 0x21, "MODE_CHANGE": 0x22, "CALIBRATE": 0x23, "RESTORE": 0x24,
    "GATE": 0x25, "POWER_CHANGE": 0x26, "ASSIGN_CLASS": 0x27, "AUTOMATE": 0x32,
    "CAPTURE": 0x40, "JOURNAL": 0x42, "LEARN": 0x46, "JOIN": 0x48, "LEAVE": 0x49, "NOTE": 0x4A,
    "RECEIVE": 0x4E, "SEND": 0x4F, "ESTIMATE": 0x52, "SCHEDULE": 0x58, "CANCEL": 0x59,
    "RECOMMEND": 0x5A, "RESCHEDULE": 0x5B, "DEFER": 0x5D, "QUERY": 0x5E, "REMIND": 0x5F,
    "ACT": 0x60, "START": 0x62, "FINISH": 0x63, "EXPENSE": 0x67, "ATTEND": 0x68, "INSPECT": 0x6A,
    "PAY": 0x6F, "AGREE": 0x7A, "COMPLETE": 0x7B, "ASSIGN": 0x7C, "DELEGATE_EVENT": 0x7D,
    "INVOICE": 0x7E, "QUOTE": 0x7F,
}
NAME = {v: k for k, v in POS.items()}
# The 13 that are not positions: (code, phase it implies or None, how)
OTHER = {
    "CLOSE": (0x00, "end", "phase"), "OBSERVE": (0x4A, "sample", "sensing"), "PROGRESS": (0x62, "sample", "sensing"),
    "COMPARE": (0x52, "sample", "sensing"), "VERIFY": (0x0A, "sample", "realising"), "TRIGGER": (0x58, None, "realising"),
    "RECUR": (0x58, None, "realising"), "ALERT": (0x5F, None, "anticipating"), "REPORT": (0x4F, None, "variant"),
    "RESPOND": (0x4F, None, "variant"), "TEACH": (0x4F, None, "variant"), "TRAVEL": (0x60, None, "variant"),
}
# Names belong to a position *and* a phase: a sample of a position can have its own word.
PHASE_NAME = {(0x26, "sample"): "MEASURE", (0x4A, "sample"): "OBSERVE", (0x62, "sample"): "PROGRESS",
              (0x52, "sample"): "COMPARE", (0x0A, "sample"): "VERIFY", (0x00, "end"): "CLOSE"}
PH = {"": "instant", "(": "begin", ")": "end", "*": "sample"}
PHM = {v: k for k, v in PH.items()}

# Payload keys with a role of their own. Every other key is an `is` property: kind = the key.
ROLE = {
    "actor": ("may", "subject", "actor"),
    "rec": ("may", "subject", "record"), "root": ("may", "subject", "root"),
    "run": ("in", "object", "run"), "parent": ("in", "object", "parent"), "scope": ("in", "object", "scope"),
    "book": ("in", "object", "book"),
    "ps": ("in", "measure", "ps"), "rk": ("in", "measure", "rk"), "n": ("in", "measure", "n"), "upto": ("in", "measure", "upto"),
    "kind": ("is", "object", "class"), "ref": ("is", "object", "supersedes"),
    "basis": ("to", "subject", "basis"), "pack": ("to", "subject", "pack"),
}


def place(verb, phase, payload):
    """Verb + phase -> (code, phase, label needed to get the verb back, how)."""
    if verb == "MEASURE":                       # a meter reading of energy: a sample of the power-flow position
        return 0x26, "sample", None, "sensing"
    if verb in POS:
        return POS[verb], phase, None, "position"
    c, ph, how = OTHER[verb]
    return c, ph or phase, verb, how


def encode(line):
    t, ty, obj, js = line.split(" ", 3)
    payload = json.loads(js)
    profile, _, rest = ty.rpartition(":") if ":" in ty else ("", "", ty)
    mark = rest[-1] if rest[-1] in "()*" else ""
    verb = rest[: len(rest) - len(mark)]
    c, phase, label, how = place(verb, PH[mark], payload)
    b = bits(c)
    main = {"rel": b["rel"], "dir": b["D"]}
    if b["rel"] == "is":
        main["subject"] = obj
    else:
        main["object"] = obj
    facts, defaulted = [], []
    p = dict(payload)
    if "actor" in p and b["rel"] != "is":
        main["subject"] = p.pop("actor")
    if verb == "GRANT" or verb == "REVOKE":           # a grant is one may-fact
        main.update(subject=p.pop("to", None), kind=p.pop("may", None))
        if "for" in p:
            main["scope"] = p.pop("for")
    if "q" in p:
        main["measure"] = p.pop("q")
    if "u" in p:
        main["kind"] = p.pop("u")
    if "legs" in p:
        legs = p.pop("legs")
        simple = (len(legs) == 2 and all(set(l) == {"a", "q", "u"} for l in legs) and legs[0]["u"] == legs[1]["u"]
                  and Decimal(legs[0]["q"]) == -Decimal(legs[1]["q"]))
        if simple:
            neg, pos = (legs[0], legs[1]) if legs[0]["q"].startswith("-") else (legs[1], legs[0])
            facts.append({"rel": "to", "dir": 1, "subject": neg["a"], "object": pos["a"], "kind": neg["u"],
                          "measure": pos["q"], "_legs": "pair", "_negfirst": legs[0] is neg})
        else:
            for l in legs:
                facts.append({"rel": "to", "subject": l["a"], "kind": l["u"], "measure": l["q"], "_legs": "leg",
                              **({"book": l["book"]} if "book" in l else {})})
    if "use" in p:
        pool = p.pop("pool", None)
        for unit, q in p.pop("use").items():
            facts.append({"rel": "to", "dir": 1, "subject": pool, "object": p.get("account", obj), "kind": unit,
                          "measure": q, "_use": True})
    for k in list(p):
        v = p.pop(k)
        if k == "set":
            for sk, sv in v.items():
                facts.append({"rel": "is", "kind": sk, "measure": sv, "_set": True})
        elif k in ROLE:
            rel, role, kind = ROLE[k]
            facts.append({"rel": rel, role: v, "kind": kind, "_key": k})
        else:
            defaulted.append(k)
            facts.append({"rel": "is", "kind": k, "measure": v, "_key": k})
    out = {"t": t, "code": c, "phase": phase, "profile": profile, "main": main, "facts": facts}
    if label:
        out["label"] = label
    return out, how, defaulted


def decode(e):
    c, phase = e["code"], e["phase"]
    verb = e.get("label") or PHASE_NAME.get((c, phase)) or NAME[c]
    if verb in OTHER and OTHER[verb][1] == phase:
        mark = ""                                       # the verb itself implies the phase
    else:
        mark = PHM[phase]
    if (c, phase) in PHASE_NAME and verb == PHASE_NAME[(c, phase)]:
        mark = "" if verb in OTHER and OTHER[verb][1] == phase else PHM[phase]
    ty = (e["profile"] + ":" if e["profile"] else "") + verb + mark
    m, p = e["main"], {}
    obj = m["subject"] if m["rel"] == "is" else m["object"]
    if verb in ("GRANT", "REVOKE"):
        if m.get("subject") is not None: p["to"] = m["subject"]
        if m.get("kind") is not None: p["may"] = m["kind"]
        if "scope" in m: p["for"] = m["scope"]
    else:
        if m["rel"] != "is" and "subject" in m:
            p["actor"] = m["subject"]
        if "measure" in m: p["q"] = m["measure"]
        if "kind" in m: p["u"] = m["kind"]
    legs = []
    for f in e["facts"]:
        if f.get("_legs") == "pair":
            a = {"a": f["subject"], "q": "-" + f["measure"], "u": f["kind"]}
            b = {"a": f["object"], "q": f["measure"], "u": f["kind"]}
            legs += [a, b] if f["_negfirst"] else [b, a]
        elif f.get("_legs") == "leg":
            legs.append({"a": f["subject"], "q": f["measure"], "u": f["kind"], **({"book": f["book"]} if "book" in f else {})})
        elif f.get("_use"):
            p.setdefault("use", {})[f["kind"]] = f["measure"]
            p["pool"] = f["subject"]
        elif f.get("_set"):
            p.setdefault("set", {})[f["kind"]] = f["measure"]
        else:
            k = f["_key"]
            role = next(r for r in ("subject", "object", "measure") if r in f)
            p[k] = f[role]
    if legs:
        p["legs"] = legs
    js = json.dumps(p, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return f"{e['t']} {ty} {obj} {js}"
