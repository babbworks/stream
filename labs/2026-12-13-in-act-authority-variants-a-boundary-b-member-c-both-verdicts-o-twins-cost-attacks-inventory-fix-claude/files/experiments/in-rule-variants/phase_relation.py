"""Stage 1: the phase relation stated as its own relation, and the partial-monoid reading (KEX-Q004).

Standard library only. Run: python3 -I experiments/laws-first-generator/phase_relation.py

What this is. Research guidance, never normative. Seed A1 (kernel/v0.1c2/seed/a1/seed.py) makes
phase a bare 2x2 product with no relation of its own. This module states the relation that
alpha section 8 describes (lifecycle of one act chain), takes phase as two bits from A1's own
carrier, and computes: the transition monoid, which legal sequences collapse, and where the
Klein-four XOR structure of the phase bits is a homomorphism and where it is not.

What it assumes (stipulations of this module, named so they can be challenged):
  P1. The model is the cited-item lifecycle of ONE act chain, abstracting away the position c
      and the relation effect except as a signed count. Dependence on c is not tested.
  P2. The transitions are alpha section 8.2 and 8.3 read as written; each carries its rule
      reference. Where alpha is silent (a begin or instant starting a chain from a non-empty
      state) the chain is not modelled.
  P3. Names (sample, end, begin, instant) are attached after the structure, from the glossary,
      as seed A1 does. Nothing here computes from a name.
  P4. The reversal interval (begin D=1 then end D=1) is not modelled; undo is the instant form.

Composition of partial maps is associative and the identity map exists, so 'is a partial monoid'
is automatic for any such set. The non-trivial results are the collapse relations and the
domain of the XOR homomorphism; those are what the report states.
"""
import hashlib
import importlib.util
import itertools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

# ---- phase bits come from seed A1's carrier, not from a typed table ------------------------
_spec = importlib.util.spec_from_file_location("seed_a1", os.path.join(ROOT, "kernel/v0.1c2/seed/a1/seed.py"))
_seed = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_seed)
PHASE_BITS = list(_seed.PHASES)                       # [(opens, closes)] in product order
# names attached afterwards (glossary: sample 00, end 01, begin 10, instant 11)
PHASE_NAME = {(0, 0): "sample", (0, 1): "end", (1, 0): "begin", (1, 1): "instant"}
assert sorted(PHASE_BITS) == sorted(PHASE_NAME), "A1's phase carrier is the four glossary phases"


def xor(a, b):
    return (a[0] ^ b[0], a[1] ^ b[1])


SAMPLE, END, BEGIN, INSTANT = (0, 0), (0, 1), (1, 0), (1, 1)

# ---- states of one act chain ---------------------------------------------------------------
STATES = ["N", "E", "P", "B", "PB", "PI", "Rt", "U"]
# N none; E establishment (live); P pending item (instant, M=1); B in-progress (begin, M=0);
# PB pending in-progress (begin, M=1); PI pending whose interval has ended (alpha 8.3 rule 1);
# Rt retired; U undone.

# event name -> (phase bits, M, D, rule references)
EVENTS = {
    "i0": (INSTANT, 0, 0, "8.2 instant M=0 D=0: apply effect, establishment"),
    "i1": (INSTANT, 1, 0, "8.2 instant M=1: pending item, reserve"),
    "b0": (BEGIN, 0, 0, "8.2 begin M=0: open in-progress, no effect yet"),
    "b1": (BEGIN, 1, 0, "8.1/8.2 begin M=1: pending in-progress, reserve"),
    "s":  (SAMPLE, 0, 0, "8.2 sample: reading only; 8.3 rules 3-5: never transitions, may cite any item"),
    "e0": (END, 0, 0, "8.3 rule 1: end of in-progress begin closes it, applies effect"),
    "e1": (END, 1, 0, "8.3 rule 1: end of a pending begin closes the interval only"),
    "st": (INSTANT, 0, 0, "8.3 rule 2: settlement M 1->0, instant only; begin or sample settlement refused"),
    "rt": (INSTANT, 0, 0, "8.3 rule 6: retire, instant only; closes pending or in-progress"),
    "un": (INSTANT, 0, 1, "8.3 rule 3: undo D=1 instant citing an establishment"),
}
# (state, event) -> (next state, signed relation-effect delta). Absent = refused.
T = {}
for st in STATES:
    T[(st, "s")] = (st, 0)                            # sample is a reading everywhere (rules 3-5)
T[("N", "i0")] = ("E", +1)
T[("N", "i1")] = ("P", 0)
T[("N", "b0")] = ("B", 0)
T[("N", "b1")] = ("PB", 0)
T[("B", "e0")] = ("E", +1)
T[("PB", "e1")] = ("PI", 0)
T[("P", "st")] = ("E", +1)
T[("PI", "st")] = ("E", +1)
for st in ("P", "PB", "PI", "B"):
    T[(st, "rt")] = ("Rt", 0)
T[("E", "un")] = ("U", -1)

ALPHABET = sorted(EVENTS)


def step(state, ev):
    return T.get((state, ev))


def run(word, state):
    """Apply a word left to right from a state. Returns (state, delta) or None if refused."""
    delta = 0
    for ev in word:
        r = step(state, ev)
        if r is None:
            return None
        state, d = r
        delta += d
    return state, delta


def as_map(word):
    return tuple(run(word, s) for s in STATES)       # partial transformation: None = undefined


def phase_xor(word):
    acc = SAMPLE
    for ev in word:
        acc = xor(acc, EVENTS[ev][0])
    return acc


# ---- the transition monoid ------------------------------------------------------------------
def closure():
    identity = ()
    elems = {as_map(identity): identity}
    frontier = [identity]
    while frontier:
        nxt = []
        for w in frontier:
            for ev in ALPHABET:
                w2 = w + (ev,)
                m = as_map(w2)
                if m not in elems:
                    elems[m] = w2
                    nxt.append(w2)
        frontier = nxt
    return elems                                       # map -> a shortest word


# ---- behavioural equivalence of states (Moore minimisation) ---------------------------------
def equivalence_classes():
    cls = {s: 0 for s in STATES}
    while True:
        sig = {}
        for s in STATES:
            sig[s] = (cls[s],) + tuple(
                (None if step(s, ev) is None else (cls[step(s, ev)[0]], step(s, ev)[1])) for ev in ALPHABET)
        ids = {}
        new = {}
        for s in STATES:
            new[s] = ids.setdefault(sig[s], len(ids))
        if new == cls:
            break
        cls = new
    groups = {}
    for s, c in cls.items():
        groups.setdefault(c, []).append(s)
    return sorted(sorted(g) for g in groups.values())


# ---- the XOR homomorphism test --------------------------------------------------------------
def xor_conflicts(events, max_len, quotient=None):
    """Group all words up to max_len by their map; report maps whose words disagree on phase XOR."""
    quotient = quotient or {s: s for s in STATES}

    def qmap(word):
        out = []
        for s in STATES:
            r = run(word, s)
            out.append(None if r is None else (quotient[r[0]], r[1]))
        return tuple(out)

    seen = {}
    for n in range(0, max_len + 1):
        for word in itertools.product(events, repeat=n):
            m = qmap(word)
            if all(r is None for r in m):
                continue                  # the zero map (refused from every state): XOR is meaningless there
            seen.setdefault(m, {}).setdefault(phase_xor(word), word)
    conflicts = [(m, v) for m, v in seen.items() if len(v) > 1]
    return len(seen), conflicts


def name(bits):
    return PHASE_NAME[bits]


def report(max_len=5):
    elems = closure()
    classes = equivalence_classes()
    quotient = {}
    for g in classes:
        for s in g:
            quotient[s] = g[0]
    out = {
        "phase_bits_from_A1": [list(p) for p in PHASE_BITS],
        "klein_four": {"identity": name(SAMPLE),
                       "products": {f"{name(a)}+{name(b)}": name(xor(a, b)) for a in PHASE_BITS for b in PHASE_BITS if a < b}},
        "states": STATES,
        "events": {k: {"phase": name(v[0]), "M": v[1], "D": v[2], "rule": v[3]} for k, v in sorted(EVENTS.items())},
        "monoid_elements": len(elems),
        "monoid_elements_excluding_zero_map": len(elems) - 1,
        "sample_is_identity": as_map(("s",)) == as_map(()),
        "behavioural_classes": classes,
    }
    # collapse relations asked in the gen-spec note
    out["collapse"] = {
        "begin_end_equals_instant": as_map(("b0", "e0")) == as_map(("i0",)),
        "pending_begin_end_settle_equals_pending_settle": as_map(("b1", "e1", "st")) == as_map(("i1", "st")),
        "pending_interval_ended_equals_pending_instant_before_quotient": as_map(("b1", "e1")) == as_map(("i1",)),
    }
    qb = quotient
    out["collapse"]["pending_interval_ended_equals_pending_instant_after_quotient"] = (
        tuple(None if r is None else (qb[r[0]], r[1]) for r in as_map(("b1", "e1")))
        == tuple(None if r is None else (qb[r[0]], r[1]) for r in as_map(("i1",))))
    # XOR homomorphism: whole alphabet vs fragments
    frags = {
        "interval fragment {s,b0,e0,i0}": ["s", "b0", "e0", "i0"],
        "pending fragment {s,b1,e1,i1}": ["s", "b1", "e1", "i1"],
        "with settlement {s,i1,st,i0}": ["s", "i1", "st", "i0"],
        "whole alphabet": ALPHABET,
    }
    out["xor_homomorphism"] = {}
    for label, evs in frags.items():
        for qlabel, q in (("raw states", None), ("quotient states", quotient)):
            n, conf = xor_conflicts(evs, max_len if label != "whole alphabet" else min(max_len, 4), q)
            ex = None
            if conf:
                m, v = conf[0]
                ex = {name(k): "".join(f"{e} " for e in w).strip() for k, w in v.items()}
            out["xor_homomorphism"][f"{label} | {qlabel}"] = {"distinct_nonzero_maps": n, "maps_with_conflicting_xor": len(conf),
                                                               "first_example_phase_xor_to_word": ex}
    return out


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()


if __name__ == "__main__":
    rep = report()
    if "--hash" in sys.argv:
        print(hashlib.sha256(canonical(rep)).hexdigest())
    else:
        print(json.dumps(rep, indent=1, sort_keys=True))
