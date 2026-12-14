"""Canonical end-state serialisation, candidate 2: history and effect as two sections with their own digests.

Standard library only. Run from the repo root: python3 -I experiments/legal-sample-axes/end_state_v2.py [--json]

A TEST ARTEFACT, NOT A WIRE FORMAT; research guidance, never normative; a CANDIDATE, nothing adopted. Stage 3 (end_state.py, schema
stream-end-state/1) serialised the v0.1c native kernel's whole end state with one digest. The monotonicity catalogue (FND-116) shows that
state is two kinds of thing: what only ever grows with the log (the history: which items exist and how they were written, the evidence
used) and what moves up and down under payment, settlement, revocation and reversal (the effect: balances, reserves, membership,
properties, the clock, item state, grant liveness and uses). A claim such as "a sample posts nothing" is a claim about the EFFECT; it
cannot be tested against one digest that also changes when the log gains the reading itself.

Schema "stream-end-state/2" (candidate). Same canonical bytes as /1 (UTF-8 JSON, sorted keys, "," and ":", ASCII, integers, identities
by Register index). Sections:
  history  schema, kernel_hash, roots, log, policy, identities, units, issuers, items_identity [pos, cell, phase, actor, recorder, kind,
           link, target, amount, anchor, grant, slots], grants_identity [pos, holder, over, parent, granter, delegated, frame],
           evidence_used, packs, peers
  effect   clock, books {auth, obs}, reserved, members {auth, obs}, registry {auth, obs}, item_state [pos, state] for items not live (live is the default, so a new live item changes no effect),
           grants_effect [pos, actions, limit, uses, valid, live]
Digests: history_digest, effect_digest, verdict_digest, and conformance = SHA-256 over all three. Same verdicts plus same history plus
same effect is the conformance rule (beta-one clause D), now stated per section.
Checks (end_state_v2.check): the two sections are a partition of /1 (no field lost, none repeated), and the digests are deterministic.
"""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import end_state as es  # noqa: E402

SCHEMA = "stream-end-state/2"
HISTORY_KEYS = ("schema", "kernel_hash", "roots", "log", "policy", "identities", "units", "issuers", "evidence_used", "packs", "peers")
EFFECT_KEYS = ("clock", "books", "reserved", "members", "registry")


def split(k):
    cs = es.canonical_state(k)
    history = {key: cs[key] for key in HISTORY_KEYS}
    history["schema"] = SCHEMA
    history["items_identity"] = [[r[0], r[1], r[2], r[3], r[4], r[5], r[7], r[8], r[9], r[10], r[11], r[12]] for r in cs["items"]]
    history["grants_identity"] = [[g[0], g[1], g[2], g[8], g[9], g[10], g[11]] for g in cs["grants"]]
    effect = {key: cs[key] for key in EFFECT_KEYS}
    effect["item_state"] = [[r[0], r[6]] for r in cs["items"] if r[6] != "live"]      # live is the default: a new live item is history, not effect
    effect["grants_effect"] = [[g[0], g[3], g[4], g[5], g[6], g[7]] for g in cs["grants"]]
    return cs, history, effect


def digest(obj):
    return hashlib.sha256(es.to_bytes(obj)).hexdigest()


def digests(k):
    _, history, effect = split(k)
    h, e, v = digest(history), digest(effect), es.verdict_digest(k)
    return {"history": h, "effect": e, "verdicts": v, "conformance": digest({"history": h, "effect": e, "verdicts": v})}


def effect_digest(k):
    return digest(split(k)[2])


def check(k):
    cs, history, effect = split(k)
    v1_fields = {"schema", "kernel_hash", "roots", "log", "clock", "policy", "identities", "units", "issuers", "books", "reserved", "members",
                 "registry", "items", "grants", "evidence_used", "packs", "peers", "not_in_v0.1c"}
    covered = set(history) | set(effect)
    # items and grants are split across the two sections under new names; the rest must be present exactly once
    renamed = {"items": {"items_identity", "item_state"}, "grants": {"grants_identity", "grants_effect"}}
    expected = (v1_fields - {"items", "grants", "not_in_v0.1c"}) | renamed["items"] | renamed["grants"]
    n_items, n_grants = len(cs["items"]), len(cs["grants"])
    return {"fields covered exactly": covered == expected,
            "items split without loss": len(history["items_identity"]) == n_items
            and len(effect["item_state"]) == sum(1 for r in cs["items"] if r[6] != "live"),
            "grants split without loss": len(history["grants_identity"]) == n_grants == len(effect["grants_effect"]),
            "deterministic": digests(k) == digests(k)}


if __name__ == "__main__":
    rows = []
    for name, _data, k in es.vector_kernels():
        c = check(k)
        rows.append({"kernel": name, **c, **{f"{a} digest": b[:12] for a, b in digests(k).items()}})
    if "--json" in sys.argv:
        print(json.dumps(rows, indent=1))
    else:
        ok = sum(1 for r in rows if all(r[x] for x in ("fields covered exactly", "items split without loss", "grants split without loss", "deterministic")))
        print(f"{len(rows)} vector kernels; {ok} pass the partition and determinism checks")
        for r in rows[:5]:
            print(r)
