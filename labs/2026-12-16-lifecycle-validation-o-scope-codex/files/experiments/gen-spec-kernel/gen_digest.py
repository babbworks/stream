"""stream-end-state/2 for the gen-spec prototype: history and effect sections with their own digests. No v0.1c imports.

A TEST ARTEFACT, NOT A WIRE FORMAT; a candidate, nothing adopted. This is end_state.py (schema /1) and end_state_v2.py (the split) rebuilt on the
prototype's own state, with two changes the prototype needs: a grant's auto-acceptance `scope` is part of its identity, and the verdict digest is
over (position, accepted, clause, refusal family), not the shared numeric code.
Canonical bytes: UTF-8 JSON, sorted keys, "," and ":", ASCII, integers, identities by Register index.
  history  schema, kernel_hash, roots, log, policy, identities, units, issuers, items_identity, grants_identity, evidence_used, packs, peers
  effect   clock, books {auth, obs}, reserved, members {auth, obs}, registry {auth, obs}, item_state (non-live only), grants_effect
"""
import hashlib
import json

SCHEMA = "stream-end-state/2"


def cj(v):
    return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def norm(v):
    if isinstance(v, dict):
        return {str(k): norm(x) for k, x in v.items()}
    if isinstance(v, (set, frozenset)):
        return sorted((norm(x) for x in v), key=cj)
    if isinstance(v, (list, tuple)):
        return [norm(x) for x in v]
    if isinstance(v, (bytes, bytearray)):
        return {"hex": bytes(v).hex()}
    return v


def owner(o):
    return sorted(o) if isinstance(o, tuple) else o


def action(a):
    return ["w", a] if isinstance(a, str) else ["c", a]


def frame_of(k, pos):
    it = k.items.get(pos)
    return None if it is None else (it.c >> 6) & 1


def split(k):
    history = {
        "schema": SCHEMA, "kernel_hash": k.kernel_hash, "roots": list(k.roots), "log": k.log,
        "policy": sorted([str(p), norm(v)] for p, v in k.policy.items()),
        "identities": sorted([r, s.kind, owner(s.owner), bool(s.principal), s.cls] for r, s in k.sym.items()),
        "units": sorted([u, p] for u, p in k.steps.items()), "issuers": sorted(k.issuers),
        "items_identity": sorted([pos, it.c, it.phase, it.actor, it.rec, it.kind, it.link, it.target,
                                  (it.fact.get("slots", {}).get("m") or {}).get("steps") if isinstance(it.fact, dict) else None,
                                  norm({r: v for r, v in it.slots.items()})] for pos, it in k.items.items()),
        "grants_identity": [[g["pos"], g["holder"], g["over"], g["parent"], g["granter"], bool(g.get("delegated")), frame_of(k, g["pos"]),
                             norm(g.get("scope"))] for g in k.grants],
        "evidence_used": sorted((norm(u) for u in k.used), key=cj), "packs": [norm(p) for p in k.packs], "peers": [norm(p) for p in k.peers],
    }
    effect = {
        "clock": k.time,
        "books": {p: sorted([bk, u, n] for (bk, u), n in k.books[p].items() if n) for p in ("auth", "obs")},
        "reserved": sorted([bk, u, n] for (bk, u), n in k.reserved.items() if n),
        "members": {p: sorted([t, bd, at] for t, where in k.members[p].items() for bd, at in where.items()) for p in ("auth", "obs")},
        "registry": {p: sorted([s, o, norm(v)] for (s, o), v in k.reg[p].items()) for p in ("auth", "obs")},
        "item_state": sorted([pos, it.state] for pos, it in k.items.items() if it.state != "live"),
        "grants_effect": [[g["pos"], [action(a) for a in g["actions"]], norm(g["limit"]), g["uses"], norm(g.get("valid")), bool(g["live"])]
                          for g in k.grants],
    }
    return history, effect


def verdict_rows(k):
    return sorted([p, bool(v.accepted), v.clause, v.family] for p, v in k.verdicts.items())


def to_bytes(obj):
    return cj(obj).encode("ascii")


def digest(obj):
    return hashlib.sha256(to_bytes(obj)).hexdigest()


def digests(k):
    history, effect = split(k)
    h, e, v = digest(history), digest(effect), digest(verdict_rows(k))
    return {"history": h, "effect": e, "verdicts": v, "conformance": digest({"history": h, "effect": e, "verdicts": v})}


def effect_digest(k):
    return digest(split(k)[1])


def history_digest(k):
    return digest(split(k)[0])
