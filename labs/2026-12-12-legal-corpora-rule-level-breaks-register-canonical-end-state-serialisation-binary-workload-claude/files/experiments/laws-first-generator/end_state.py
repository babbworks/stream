"""Canonical end-state serialisation of the v0.1c native kernel (stage 3). FND-055.

Standard library only. Run: python3 -I experiments/laws-first-generator/end_state.py [--digests]

A TEST ARTEFACT, NOT A WIRE FORMAT. Research guidance, never normative. Beta-one section 14 requires
"a stated, sorted, implementation-independent encoding of that whole end state, hashed for comparison"
before any conformance claim, and says it "must not become a second log format by accretion".
This states one for the v0.1c native kernel and checks it.

The existing fixture (kernel/v0.1c/bridge/export_native.py, `state`) is sorted and plain but incomplete
against beta-one section 14. Gaps closed here: the registry keeps its VALUE (the fixture keeps only
"is set"); a withdrawn value (null) is distinct from a key never set (absent); items keep position,
cell, phase, actor, recorder, link, target, amount, anchor and grant (the fixture keeps kind and
state); grants keep their validity window and their FRAME (derived from the cell that created them).
Fields v0.1c does not have are listed under `not_in_v0.1c` and are absent, not defaulted.

Schema "stream-end-state/1". Canonical bytes: UTF-8 JSON, keys sorted, separators "," and ":", ASCII
only, no whitespace. All numbers are integers (whole steps, Register indexes, positions). Rules:
  - every collection is sorted by the key stated below, unless marked ORDERED;
  - zero balances and zero reserves are omitted (a book touched and returned to zero must not change
    the digest);
  - a value that is a set in the kernel is sorted by its canonical JSON text;
  - bytes are written as {"hex": ...}; actions are ["c", position] or ["w", word];
  - identities are by Register index, never by name.
Fields:
  schema, kernel_hash, roots (ORDERED, genesis order), log, clock (null before the first anchor),
  policy (sorted pairs), identities [index, kind, owner, principal, class] by index,
  units [unit, places], issuers, books {auth, obs} [book, unit, steps] by (book, unit),
  reserved [book, unit, steps], members {auth, obs} [member, boundary, at] by (member, boundary),
  registry {auth, obs} [subject, property, value] by (subject, property) with value null = withdrawn,
  items [pos, cell, phase, actor, recorder, kind, state, link, target, amount, anchor, grant, slots]
  by pos, grants (ORDERED, creation order) [pos, holder, over, actions, limit, uses, valid, live, parent,
  granter, delegated, frame], evidence_used [kind, ...] by canonical text, packs (ORDERED), peers (ORDERED).
Verdicts are a SEPARATE digest (same verdicts plus same end state is the conformance rule, clause D):
verdicts [pos, accepted, code, warnings] by pos.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "kernel/v0.1c/bridge"))
sys.path.insert(0, str(ROOT / "kernel/v0.1c/kernel"))
import v01b_bridge as b  # noqa: E402

SCHEMA = "stream-end-state/1"
NOT_IN_V01C = ["provisional flags (alpha 7.5)", "grant reach (FND-056)", "item identity pos.fact (alpha 8.1)",
               "frame on reserves and evidence use (alpha 7.1)"]


def cj(v):
    return json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def norm(v):
    """Plain, order-free values: tuples and lists to lists, sets sorted, bytes to hex, dict keys to str."""
    if isinstance(v, dict):
        return {str(k): norm(x) for k, x in v.items()}
    if isinstance(v, (set, frozenset)):
        return sorted((norm(x) for x in v), key=cj)
    if isinstance(v, (list, tuple)):
        return [norm(x) for x in v]
    if isinstance(v, (bytes, bytearray)):
        return {"hex": bytes(v).hex()}
    return v


def action(a):
    return ["w", a] if isinstance(a, str) else ["c", a]


def owner(o):
    return sorted(o) if isinstance(o, tuple) else o


def frame_of(k, pos):
    it = k.items.get(pos)
    return None if it is None else (it.c >> 6) & 1


def canonical_state(k):
    """The kernel's whole end state as a plain object (see the module docstring)."""
    return {
        "schema": SCHEMA,
        "kernel_hash": k.kernel_hash,
        "roots": list(k.roots),
        "log": k.log,
        "clock": k.time,
        "policy": sorted([str(p), norm(v)] for p, v in k.policy.items()),
        "identities": sorted([r, s.kind, owner(s.owner), bool(s.principal), s.cls] for r, s in k.sym.items()),
        "units": sorted([u, p] for u, p in k.steps.items()),
        "issuers": sorted(k.issuers),
        "books": {p: sorted([bk, u, n] for (bk, u), n in k.books[p].items() if n) for p in ("auth", "obs")},
        "reserved": sorted([bk, u, n] for (bk, u), n in k.reserved.items() if n),
        "members": {p: sorted([t, bd, at] for t, where in k.members[p].items() for bd, at in where.items())
                    for p in ("auth", "obs")},
        "registry": {p: sorted([s, o, norm(v)] for (s, o), v in k.reg[p].items()) for p in ("auth", "obs")},
        "items": sorted([pos, it.c, it.phase, it.actor, it.rec, it.kind, it.state, it.link, it.target,
                         (it.fact.get("slots", {}).get("m") or {}).get("steps") if isinstance(it.fact, dict) else None,
                         it.anchor, it.grant, norm({r: v for r, v in it.slots.items()})] for pos, it in k.items.items()),
        "grants": [[g["pos"], g["holder"], g["over"], [action(a) for a in g["actions"]], norm(g["limit"]), g["uses"],
                    norm(g.get("valid")), bool(g["live"]), g["parent"], g["granter"], bool(g.get("delegated")),
                    frame_of(k, g["pos"])] for g in k.grants],
        "evidence_used": sorted((norm(u) for u in k.used), key=cj),
        "packs": [norm(p) for p in k.packs],
        "peers": [norm(p) for p in k.peers],
        "not_in_v0.1c": NOT_IN_V01C,
    }


def canonical_verdicts(k):
    return sorted([p, bool(v.accepted), v.code, sorted(v.warnings)] for p, v in k.verdicts.items())


def to_bytes(obj):
    return cj(obj).encode("ascii")


def state_digest(k):
    return hashlib.sha256(to_bytes(canonical_state(k))).hexdigest()


def verdict_digest(k):
    return hashlib.sha256(to_bytes(canonical_verdicts(k))).hexdigest()


def conformance_digest(k):
    """Same verdicts plus same end state (beta-one clause D): one digest over both."""
    return hashlib.sha256(to_bytes({"state": canonical_state(k), "verdicts": canonical_verdicts(k)})).hexdigest()


# ---- cross-check against the existing fixture --------------------------------------------------
def legacy_projection(cs):
    """Recompute export_native.state from the canonical state. Equality on every vector shows the
    canonical form loses nothing the fixture holds."""
    def pk(lst, p):
        return [[p] + e for e in lst]
    return {
        "roots": cs["roots"], "log": cs["log"], "time": cs["clock"],
        "books": sorted(pk(cs["books"]["auth"], "auth") + pk(cs["books"]["obs"], "obs")),
        "reserved": cs["reserved"],
        "members": sorted(pk(cs["members"]["auth"], "auth") + pk(cs["members"]["obs"], "obs")),
        "registry": sorted([p, s, o, v is not None] for p in ("auth", "obs") for s, o, v in cs["registry"][p]),
        "items": sorted([it[0], it[5], it[6]] for it in cs["items"]),
        "steps": cs["units"], "issuers": cs["issuers"],
        "packs": len(cs["packs"]), "peers": len(cs["peers"]),
    }


def vector_kernels():
    files = [(s, s.stem) for s in b.SOURCES] + [(ROOT / "kernel/v0.1c/vectors" / n, n) for n in (
        "kernel-v0.1c-anchors.jsonl", "kernel-v0.1c-step2.jsonl", "kernel-v0.1c-step3.jsonl",
        "kernel-v0.1c-coverage.jsonl", "kernel-v0.1c-moves.jsonl")]
    for src, stem in files:
        for line in src.read_text(encoding="utf-8").splitlines():
            vec = json.loads(line)
            data, wr, verdicts, k = b.native(vec)
            yield f"{stem}#{vec['id']}", data, k


if __name__ == "__main__":
    if "--digests" in sys.argv:
        print("vector,log_sha256,state_digest,verdict_digest,conformance_digest")
        for vid, data, k in vector_kernels():
            print(",".join([vid, hashlib.sha256(data).hexdigest(), state_digest(k), verdict_digest(k), conformance_digest(k)]))
    else:
        for vid, data, k in vector_kernels():
            print(vid, len(to_bytes(canonical_state(k))), "bytes", state_digest(k)[:16])
            break
