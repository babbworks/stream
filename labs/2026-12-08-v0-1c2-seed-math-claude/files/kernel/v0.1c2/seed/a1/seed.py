"""Attempt A1: the kernel's tables computed from a first distinction.

Standard library only. Run:
    python3 -I kernel/v0.1c2/seed/a1/seed.py            # canonical bytes to stdout
    python3 -I kernel/v0.1c2/seed/a1/seed.py --trace    # the trace, one JSON record per step
    python3 -I kernel/v0.1c2/seed/a1/seed.py --hash     # the seed hash

Rules this file holds itself to (see STIPULATIONS for what it cannot avoid):
- no typed-in numbers for structure: 0 and 1 come from the first distinction, larger
  numbers are counts of things already made;
- no typed-in tables: every table is computed from earlier steps;
- names are never used in a computation; they are attached afterwards (labels.py);
- every law is checked before the next step uses what it governs.
The canonical byte layout is in CANON.md; seed.c and seed.s must produce the same bytes.
"""
import hashlib
import json
import sys
from itertools import product

TRACE = []
STIPULATIONS = [
    ("ST01", "machine", "Representation, equality, iteration, sequencing and Python integers are supplied by the machine."),
    ("ST02", "machine", "SHA-256 is supplied, for the seal."),
    ("ST03", "reading", "The two states of the first distinction are read as 0 (unmarked) and 1 (marked), counted as len(()) and len(((),))."),
    ("ST04", "reading", "Each later axis is a further distinction of the same kind (a carrier of two states)."),
    ("ST05", "order", "The order of the axes is F, S, M, O, R, D; it fixes the weights."),
    ("ST06", "bridge", "The four relation positions are ordered by (crossed q, d): this is the white paper's interpretive bridge R = 2(1 - q) + d."),
    ("ST07", "choice", "Generators: toggle on D (mu), toggle on O (nu), clear on M (sigma); set is left out (d-041 and round 1 decisions)."),
    ("ST08", "format", "Canonical bytes use 8-bit entries, a one-byte table tag, a two-byte big-endian count and a one-byte entry width (CANON.md)."),
    ("ST09", "reading", "Direction is defined only where a change happened; 'no direction' is written as the size of the carrier (2)."),
]


def step(sid, name, op, result, law=None, table=None):
    rec = {"step": sid, "name": name, "op": op, "result": result}
    if law is not None:
        rec["law"] = law
    if table is not None:
        rec["table"] = table
    TRACE.append(rec)


def check(cond, law):
    if not cond:
        raise SystemExit(f"law failed: {law}")
    return law


# ---- S0 the void --------------------------------------------------------------------
VOID = ()
step("S0", "void", "start with nothing", {"state": "empty"})

# ---- S1 a distinction: the carrier ---------------------------------------------------
ZERO = len(VOID)                 # unmarked: nothing counted
ONE = len((VOID,))               # marked: one mark counted
CARRIER = (ZERO, ONE)
TWO = len(CARRIER)
step("S1", "distinction", "draw a mark: unmarked and marked", {"carrier": list(CARRIER)}, table=1)


# ---- S2 crossing and calling ----------------------------------------------------------
def cross(x):
    """The other state: defined by equality alone."""
    return [s for s in CARRIER if s != x][ZERO]


def call(a, b):
    """A mark beside a mark: marked if either is marked."""
    return ONE if ONE in (a, b) else ZERO


law_cross = check(all(cross(cross(x)) == x for x in CARRIER), "crossing twice returns")
law_call = check(all(call(a, a) == a for a in CARRIER) and call(ONE, ONE) == ONE, "calling is idempotent")
step("S2", "crossing and calling", "X(x) = the other state; call(a, b)", {"X": [cross(x) for x in CARRIER]},
     law=[law_cross, law_call], table=[2, 3])


# ---- S3 comparison and relations ------------------------------------------------------
def eq(a, b):
    return ONE if a == b else ZERO


def q(d, r):
    return eq(cross(d), r)


RELATIONS = []                                   # (d, q) ordered by (crossed q, d)
for cq, d in product(CARRIER, CARRIER):
    RELATIONS.append((d, cross(cq)))
check(len(set(RELATIONS)) == len(RELATIONS) == TWO * TWO, "four distinct relation positions")
law_recover = check(all(q(d, r) == ONE or q(d, r) == ZERO for d in CARRIER for r in CARRIER)
                    and all(eq(r, eq(cross(d), r)) in CARRIER for d in CARRIER for r in CARRIER), "comparison is total")
step("S3", "comparison", "eq; q(d, r) = eq(X(d), r); relate(d, r) = (d, q)", {"relations": len(RELATIONS)},
     law=law_recover, table=[4, 5, 6])


# ---- S4 change -------------------------------------------------------------------------
def change(before, after):
    return cross(eq(before, after))


def direction(before, after):
    return before if change(before, after) == ONE else TWO


law_change = check(all(len([b for b in CARRIER if change(b, a) == c]) == ONE for a in CARRIER for c in CARRIER),
                   "before is recoverable from after and change")
step("S4", "change", "change = X(eq(before, after)); direction = before where changed", {}, law=law_change, table=7)

# ---- S5 every function from one bit to one bit -----------------------------------------
FUNCTIONS = list(product(CARRIER, CARRIER))      # (f(0), f(1)) in product order
FN_TOGGLE = FUNCTIONS.index(tuple(cross(x) for x in CARRIER))
FN_CLEAR = FUNCTIONS.index(tuple(ZERO for _ in CARRIER))
FN_IDENT = FUNCTIONS.index(tuple(CARRIER))
FN_SET = FUNCTIONS.index(tuple(ONE for _ in CARRIER))
check(len({FN_TOGGLE, FN_CLEAR, FN_IDENT, FN_SET}) == len(FUNCTIONS), "four distinct one-bit functions")
step("S5", "one-bit functions", "enumerate all maps from the carrier to itself", {"count": len(FUNCTIONS)}, table=8)

# ---- S6 axes, positions, phases --------------------------------------------------------
AXES = ["F", "S", "M", "O", "R", "D"]            # names are labels only; order is ST05
VALUES = [CARRIER, CARRIER, CARRIER, CARRIER, tuple(range(len(RELATIONS))), CARRIER]
WIDTHS = [len(v) for v in VALUES]
WEIGHTS = [len(list(product(*VALUES[i + ONE:]))) for i in range(len(VALUES))]
POSITIONS = list(product(*VALUES))               # enumeration index is c
INDEX = {p: c for c, p in enumerate(POSITIONS)}
law_weights = check(all(INDEX[p] == sum(v * w for v, w in zip(p, WEIGHTS)) for p in POSITIONS),
                    "enumeration index equals the weighted sum (weights fall out of the product order)")
PHASES = list(product(CARRIER, CARRIER))         # (opens, closes)
ENTRY_TYPES = len(POSITIONS) * len(PHASES)
A = {name: i for i, name in enumerate(AXES)}     # axis lookup by label, used only to address axes
step("S6", "axes and positions", "product of the axes; phases as (opens, closes)",
     {"positions": len(POSITIONS), "weights": WEIGHTS, "phases": len(PHASES), "entry_types": ENTRY_TYPES},
     law=law_weights, table=[9, 10, 11, 12])


# ---- S7 moves, monoid, continuations, roots, stems -------------------------------------
def apply_fn(fid, x):
    return FUNCTIONS[fid][x]


def on_axis(fid, axis):
    def g(c):
        p = list(POSITIONS[c])
        p[A[axis]] = apply_fn(fid, p[A[axis]])
        return INDEX[tuple(p)]
    return g


GENS = [on_axis(FN_TOGGLE, "D"), on_axis(FN_TOGGLE, "O"), on_axis(FN_CLEAR, "M")]   # mu, nu, sigma (ST07)
MOVES = [(c, GENS[ZERO](c), GENS[ONE](c), GENS[TWO](c)) for c in range(len(POSITIONS))]
law_moves = check(all(GENS[ZERO](GENS[ZERO](c)) == c and GENS[ONE](GENS[ONE](c)) == c
                      and GENS[TWO](GENS[TWO](c)) == GENS[TWO](c) for c in range(len(POSITIONS))),
                  "mu and nu are involutions; sigma is idempotent")

identity = tuple(range(len(POSITIONS)))
ELEMENTS, queue = [identity], [identity]
while queue:
    e = queue.pop(ZERO)
    for g in GENS:
        n = tuple(g(e[c]) for c in range(len(POSITIONS)))
        if n not in ELEMENTS:
            ELEMENTS.append(n)
            queue.append(n)
CAYLEY = []
for i, ei in enumerate(ELEMENTS):
    for j, ej in enumerate(ELEMENTS):
        CAYLEY.append((i, j, ELEMENTS.index(tuple(ej[ei[c]] for c in range(len(POSITIONS))))))
law_closed = check(all(k < len(ELEMENTS) for _, _, k in CAYLEY), "the generated set is closed under composition")
CONTINUATIONS = sorted({(c, e[c]) for e in ELEMENTS for c in range(len(POSITIONS))})

ROOTS = []
for r, d in product(range(len(RELATIONS)), CARRIER):
    members = [c for c in range(len(POSITIONS)) if POSITIONS[c][A["R"]] == r and POSITIONS[c][A["D"]] == d]
    ROOTS.append((len(ROOTS), r, d, len(members)))

label = list(range(len(POSITIONS)))
changed = True
while changed:
    changed = False
    for c in range(len(POSITIONS)):
        for g in GENS:
            m = min(label[c], label[g(c)])
            if label[c] != m or label[g(c)] != m:
                label[c] = label[g(c)] = m
                changed = True
STEM_KEYS = sorted(set(label))
STEMS = [(i, [c for c in range(len(POSITIONS)) if label[c] == k]) for i, k in enumerate(STEM_KEYS)]
law_stems = check(all(len({(POSITIONS[c][A["F"]], POSITIONS[c][A["S"]], POSITIONS[c][A["R"]]) for c in m}) == ONE
                      for _, m in STEMS), "each stem shares F, S and R")
step("S7", "moves and monoid", "generators from one-bit functions; closure; orbits",
     {"elements": len(ELEMENTS), "continuations": len(CONTINUATIONS), "roots": len(ROOTS), "stems": len(STEMS),
      "stem_size": len(STEMS[ZERO][ONE])},
     law=[law_moves, law_closed, law_stems], table=[13, 14, 15, 16, 17])


# ---- S8 the four relation laws on small built structures -------------------------------
def enclose(x):
    return (x,)


a = enclose(enclose(enclose(VOID)))              # three nested marks
parent = {}
node = a
while node != VOID:
    parent[id(node[ZERO])] = node
    node = node[ZERO]


def inside(x, y):
    while id(x) in parent:
        x = parent[id(x)]
        if x is y:
            return True
    return False


inner = a[ZERO][ZERO]
law_in = check(inside(inner, a) and not inside(a, a) and inside(inner, a[ZERO]), "in: containment transitive and irreflexive")
law_is = check(all(call(call(x, x), x) == call(x, x) for x in CARRIER), "is: the same value twice changes nothing")
marks_a, marks_b = [VOID] * len(POSITIONS), []
moved = [marks_a.pop() for _ in range(len(ELEMENTS))]
marks_b.extend(moved)
total = len(marks_a) + len(marks_b)
marks_a.extend(marks_b.pop() for _ in range(len(moved)))
law_to = check(total == len(POSITIONS) and len(marks_a) == len(POSITIONS) and not marks_b,
               "to: legs conserve the total; the reverse returns")
grants = {(ZERO, ONE), (ONE, TWO)}


def closure(g):
    out = set(g)
    grew = True
    while grew:
        grew = False
        for (p, r) in list(out):
            for (s, t) in list(out):
                if r == s and (p, t) not in out:
                    out.add((p, t))
                    grew = True
    return out


law_may = check(closure(closure(grants)) == closure(grants) and (ZERO, TWO) in closure(grants),
                "may: authority is a fixed point and chains reach the root")
LAWS = [(i, ONE) for i in range(len(RELATIONS))]
step("S8", "relation laws", "each law checked on a structure built from the carrier", {},
     law=[law_in, law_is, law_to, law_may], table=18)


# ---- S9 canonical bytes and the seal ---------------------------------------------------
def table(tag, rows, width):
    out = bytes([tag]) + len(rows).to_bytes(TWO, "big") + bytes([width])
    for r in rows:
        assert len(r) == width
        out += bytes(r)
    return out


def canonical():
    t = []
    t.append(table(1, [(s,) for s in CARRIER], 1))
    t.append(table(2, [(x, cross(x)) for x in CARRIER], 2))
    t.append(table(3, [(x, y, call(x, y)) for x in CARRIER for y in CARRIER], 3))
    t.append(table(4, [(x, y, eq(x, y)) for x in CARRIER for y in CARRIER], 3))
    t.append(table(5, [(d, r, q(d, r)) for d in CARRIER for r in CARRIER], 3))
    t.append(table(6, [(i, d, qq) for i, (d, qq) in enumerate(RELATIONS)], 3))
    t.append(table(7, [(b, aa, change(b, aa), direction(b, aa)) for b in CARRIER for aa in CARRIER], 4))
    t.append(table(8, [(fid, x, FUNCTIONS[fid][x]) for fid in range(len(FUNCTIONS)) for x in CARRIER], 3))
    t.append(table(9, [(i, WIDTHS[i], WEIGHTS[i]) for i in range(len(AXES))], 3))
    t.append(table(10, [(i, o, c) for i, (o, c) in enumerate(PHASES)], 3))
    t.append(table(11, [(c,) + POSITIONS[c] for c in range(len(POSITIONS))], 7))
    t.append(bytes([12]) + ENTRY_TYPES.to_bytes(2, "big") + bytes([0]))
    t.append(table(13, MOVES, 4))
    t.append(table(14, CAYLEY, 3))
    t.append(table(15, CONTINUATIONS, 2))
    t.append(table(16, ROOTS, 4))
    t.append(table(17, [(i,) + tuple(m) for i, m in STEMS], 9))
    t.append(table(18, LAWS, 2))
    return b"".join(t) + bytes([0])


CANON = canonical()
SEED = hashlib.sha256(CANON).hexdigest()
for rec in TRACE:
    tabs = rec.get("table")
    if tabs is not None:
        rec["table"] = tabs if isinstance(tabs, list) else [tabs]
step("S9", "seal", "SHA-256 of the canonical tables", {"bytes": len(CANON), "seed": SEED})

if __name__ == "__main__":
    if "--trace" in sys.argv:
        for rec in TRACE:
            print(json.dumps(rec, sort_keys=True))
    elif "--hash" in sys.argv:
        print(SEED)
    elif "--stipulations" in sys.argv:
        for s in STIPULATIONS:
            print("\t".join(s))
    else:
        sys.stdout.buffer.write(CANON)
