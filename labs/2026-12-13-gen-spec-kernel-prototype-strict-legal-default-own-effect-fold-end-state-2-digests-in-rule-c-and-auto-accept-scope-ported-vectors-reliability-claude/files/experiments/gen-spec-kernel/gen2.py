"""gen-2: the 128 positions, the moves, the monoid, continuations, roots and stems, from stated laws.

Standard library only. Run: python3 -I experiments/generator-phase/gen2.py [--json]

Research guidance, never normative; registration is not adoption. No verb-table lookup: nothing here reads
design/verb-table. Seed A1 (kernel/v0.1c2/seed/a1/seed.py) is read ONLY to cross-check the result, as sets.

What it adds to A1. A1 types in its generators (ST07: toggle D, toggle O, clear M) and its axis order (ST05). Here:
  * the generators are CHOSEN BY LAW: all 21 candidate moves (3 one-bit functions on each of 7 bit-axes) are searched
    and the stated laws select the set; every law is dropped in turn to show which law does which work;
  * the axis order is shown to be a LABEL: the whole construction is re-run under all 720 axis orders and the content
    (continuations as pairs of axis-value vectors) is identical, so only the integer c depends on the order.

The laws (each is a predicate; ids are this module's own):
  LM1  a correction keeps where, what kind and which relation: it never changes F, S or R.
  LM3  a correction never makes an entry pending: a move on M must send everything to committed (M = 0).
  LM4  every other move is information-preserving (a bijection of positions): the log is memory, so a correction
       may not erase what it corrected; only closing a pending may.
  LM5  every axis that LM1 does not fix is moved by some generator (else the axis would never change under correction).
  LM6  no axis has two generators (the set is minimal).
Roles are stipulated: F frame (0 enacted, 1 reported), S subject class, M pending, O whose standpoint, R the relation
(four values from (direction, comparison)), D direction (do or undo).
"""
import importlib.util
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

CARRIER = (0, 1)
AXES = ["F", "S", "M", "O", "R", "D"]                      # the stipulated list and its canonical reading order (labels only)
WIDTH = {"F": 2, "S": 2, "M": 2, "O": 2, "R": 4, "D": 2}   # R has |carrier|^2 values: the relation positions (d, q)
BIT_AXES = ["F", "S", "M", "O", "R1", "R0", "D"]           # R is two bits; the candidate moves are on bits
FUNCTIONS = {                                              # all four maps carrier -> carrier, named by what they do
    "identity": lambda x: x,
    "toggle": lambda x: 1 - x,
    "clear": lambda x: 0,
    "set": lambda x: 1,
}
MOVE_FUNCTIONS = ("toggle", "clear", "set")                # identity is not a move


# ---- positions ---------------------------------------------------------------------------------------
class Space:
    """The 128 positions under one axis order. c is the product-order index; position vectors are order-free."""

    def __init__(self, order=AXES):
        self.order = list(order)
        widths = [WIDTH[a] for a in self.order]
        self.weights = [1] * len(widths)
        for i in range(len(widths) - 2, -1, -1):
            self.weights[i] = self.weights[i + 1] * widths[i + 1]
        self.vectors = list(itertools.product(*[range(w) for w in widths]))
        self.n = len(self.vectors)
        self.index = {v: c for c, v in enumerate(self.vectors)}

    def value(self, c, axis):
        return self.vectors[c][self.order.index(axis)]

    def canonical(self, c):
        """The position as a vector in the canonical axis order, whatever the numbering."""
        return tuple(self.value(c, a) for a in AXES)

    def with_axis(self, c, axis, v):
        vec = list(self.vectors[c])
        vec[self.order.index(axis)] = v
        return self.index[tuple(vec)]

    def bit(self, c, name):
        if name in ("R1", "R0"):
            r = self.value(c, "R")
            return r >> 1 & 1 if name == "R1" else r & 1
        return self.value(c, name)

    def with_bit(self, c, name, v):
        if name in ("R1", "R0"):
            r = self.value(c, "R")
            r = (r & 1 | v << 1) if name == "R1" else (r & 2 | v)
            return self.with_axis(c, "R", r)
        return self.with_axis(c, name, v)


def move_map(space, bit, fn):
    f = FUNCTIONS[fn]
    return tuple(space.with_bit(c, bit, f(space.bit(c, bit))) for c in range(space.n))


# ---- laws over candidate moves and sets of moves -------------------------------------------------------
CANDIDATES = [(b, fn) for b in BIT_AXES for fn in MOVE_FUNCTIONS]                  # 21
STEM_BITS = {"F", "S", "R1", "R0"}


def law_lm1(cand):
    return cand[0] not in STEM_BITS


def law_lm3(cand):
    return cand[0] != "M" or cand[1] == "clear"


def law_lm4(cand):
    return cand[0] == "M" or cand[1] == "toggle"


def fixed_by_lm1(on):
    return STEM_BITS if on else set()


def law_lm5(gens, lm1_on):
    free = [b for b in BIT_AXES if b not in fixed_by_lm1(lm1_on)]
    return all(any(g[0] == b for g in gens) for b in free)


def law_lm6(gens):
    axes = [g[0] for g in gens]
    return len(axes) == len(set(axes))


LAWS = ("LM1", "LM3", "LM4", "LM5", "LM6")


def admissible_sets(active):
    """All non-empty sets of candidate moves that satisfy every law in `active`."""
    cand = [c for c in CANDIDATES
            if ("LM1" not in active or law_lm1(c)) and ("LM3" not in active or law_lm3(c)) and ("LM4" not in active or law_lm4(c))]
    out = []
    for r in range(1, len(cand) + 1):
        for gens in itertools.combinations(cand, r):
            if "LM5" in active and not law_lm5(gens, "LM1" in active):
                continue
            if "LM6" in active and not law_lm6(gens):
                continue
            out.append(gens)
    return out


def necessity_table():
    """Drop each law in turn: how many generator sets survive the other four, and whether the chosen set is among them."""
    chosen = tuple(sorted(chosen_generators()))
    rows = []
    for label, active in [("all five", set(LAWS))] + [("all but " + d, set(LAWS) - {d}) for d in LAWS]:
        sets = admissible_sets(active)
        rows.append({"laws active": label, "sets": len(sets),
                     "chosen set among them": any(tuple(sorted(g)) == chosen for g in sets),
                     "sizes of surviving sets": sorted({len(g) for g in sets})})
    return rows


def chosen_generators():
    sets = admissible_sets(set(LAWS))
    assert len(sets) == 1, f"the laws should select one generator set, got {len(sets)}"
    return sets[0]


# ---- the monoid, continuations, roots, stems ----------------------------------------------------------
def build(space, gens):
    maps = [move_map(space, b, fn) for b, fn in gens]
    identity = tuple(range(space.n))
    elements, queue = [identity], [identity]
    while queue:
        e = queue.pop(0)
        for g in maps:
            n = tuple(g[e[c]] for c in range(space.n))
            if n not in elements:
                elements.append(n)
                queue.append(n)
    continuations = sorted({(c, e[c]) for e in elements for c in range(space.n)})
    parent = list(range(space.n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for g in maps:
        for c in range(space.n):
            parent[find(c)] = find(g[c])
    groups = {}
    for c in range(space.n):
        groups.setdefault(find(c), []).append(c)
    stems = sorted(sorted(m) for m in groups.values())
    roots = {}
    for c in range(space.n):
        roots.setdefault((space.value(c, "R"), space.value(c, "D")), []).append(c)
    return {"maps": maps, "elements": elements, "continuations": continuations, "stems": stems,
            "roots": {k: sorted(v) for k, v in sorted(roots.items())}}


def canonical_content(space, result):
    """Label-free content: continuations as pairs of axis-value vectors; stems as sets of vectors; monoid size."""
    cont = frozenset((space.canonical(a), space.canonical(b)) for a, b in result["continuations"])
    stems = frozenset(frozenset(space.canonical(c) for c in m) for m in result["stems"])
    return {"continuations": cont, "stems": stems, "elements": len(result["elements"])}


def axis_order_invariance(gens):
    """Rebuild everything under all 720 axis orders; the label-free content must be identical to the canonical order."""
    base = canonical_content(Space(AXES), build(Space(AXES), gens))
    bad = []
    for perm in itertools.permutations(AXES):
        sp = Space(perm)
        content = canonical_content(sp, build(sp, gens))
        if content != base:
            bad.append("".join(perm))
    return {"orders tested": 720, "orders whose content differs": bad}


# ---- cross-check against seed A1, as sets ---------------------------------------------------------------
def load_a1():
    path = ROOT / "kernel/v0.1c2/seed/a1/seed.py"
    spec = importlib.util.spec_from_file_location("seed_a1", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def compare_with_a1(space, result):
    a1 = load_a1()
    # A1 numbers positions with the same product order F S M O R D, so c means the same thing: compare as sets.
    a1_cont = set(a1.CONTINUATIONS)
    a1_stems = {frozenset(m) for _, m in a1.STEMS}
    a1_roots = {(r, d): sorted(c for c in range(len(a1.POSITIONS)) if a1.POSITIONS[c][a1.A["R"]] == r and a1.POSITIONS[c][a1.A["D"]] == d)
                for _, r, d, _ in a1.ROOTS}
    a1_elements = {tuple(e) for e in a1.ELEMENTS}
    a1_positions = [tuple(p) for p in a1.POSITIONS]
    return {
        "positions equal": [space.vectors[c] for c in range(space.n)] == a1_positions,
        "monoid elements equal (as set of maps)": {tuple(e) for e in result["elements"]} == a1_elements,
        "monoid size": [len(result["elements"]), len(a1.ELEMENTS)],
        "continuations equal (as set of pairs)": set(result["continuations"]) == a1_cont,
        "continuation count": [len(result["continuations"]), len(a1_cont)],
        "stems equal (as partition)": {frozenset(m) for m in result["stems"]} == a1_stems,
        "stem count and size": [len(result["stems"]), len(result["stems"][0])],
        "roots equal": {k: v for k, v in result["roots"].items()} == a1_roots,
    }


# ---- the stipulation ledger -----------------------------------------------------------------------------
LEDGER_A1 = [  # (id, kind, what A1 says, status in gen-2, how that is shown)
    ("ST01", "machine", "representation, equality, iteration, integers", "kept", "needed by any executable construction"),
    ("ST02", "machine", "SHA-256 for the seal", "not needed", "gen-2 builds no seal; the seal belongs to A1's canonical bytes"),
    ("ST03", "reading", "the two states read as 0 and 1", "kept", "the carrier"),
    ("ST04", "reading", "each later axis is a further two-state distinction (and the list F S M O R D with roles)", "kept, named",
     "the axis list and roles are the one stipulation that cannot be derived; earn-its-bit (README) is the evidence for it"),
    ("ST05", "order", "axis order F S M O R D", "label only", "all 720 orders give identical label-free content (axis_order_invariance)"),
    ("ST06", "bridge", "relation order by (crossed q, d)", "label only", "relation positions are the 4 pairs (d, q); only the integer R depends on the order"),
    ("ST07", "choice", "generators toggle D, toggle O, clear M", "replaced by laws", "LM1, LM3, LM4, LM5 select it uniquely; LM6 is implied (necessity table)"),
    ("ST08", "format", "canonical byte layout", "not needed", "gen-2 compares content as sets, not bytes"),
    ("ST09", "reading", "direction defined only where a change happened (table 7)", "not needed", "table 7 feeds no position, move, monoid, continuation or stem"),
]


def ledger():
    kept = [r for r in LEDGER_A1 if r[3].startswith("kept")]
    needed = [r for r in necessity_table()[1:] if not (r["sets"] == 1 and r["chosen set among them"])]
    laws = len(needed)                       # a law is needed when dropping it leaves either more sets or a different set
    return {
        "A1 stipulations": len(LEDGER_A1),
        "kept (machine, carrier reading, axis list and roles)": len(kept),
        "label only (shown by exhaustive relabelling)": sum(1 for r in LEDGER_A1 if r[3] == "label only"),
        "not needed by this generator": sum(1 for r in LEDGER_A1 if r[3] == "not needed"),
        "replaced by stated laws (needed ones; LM6 is implied by LM3 and LM4)": laws,
        "gen-2 stipulations in all": len(kept) + laws,
        "rows": LEDGER_A1,
    }


def dead_continuations(space, result):
    """Positions with M=1 and D=1 (a pending reversal) are admitted by no phase law (phase_laws.py) and refused in every measured
    twin (earn_o64.py). The monoid still reaches them: count the continuations that touch one."""
    dead = {c for c in range(space.n) if space.value(c, "M") == 1 and space.value(c, "D") == 1}
    cont = result["continuations"]
    return {"dead positions (M=1, D=1)": len(dead), "continuations": len(cont),
            "touching a dead position": sum(1 for a, b in cont if a in dead or b in dead),
            "from a live position to a dead one": sum(1 for a, b in cont if a not in dead and b in dead),
            "between positions that can be acts": sum(1 for a, b in cont if a not in dead and b not in dead)}


def run():
    gens = chosen_generators()
    space = Space(AXES)
    result = build(space, gens)
    return {
        "generators chosen by the laws": [list(g) for g in gens],
        "necessity of each law": necessity_table(),
        "positions": space.n,
        "monoid elements": len(result["elements"]),
        "continuations": len(result["continuations"]),
        "stems": len(result["stems"]),
        "stem size": sorted({len(m) for m in result["stems"]}),
        "roots": len(result["roots"]),
        "root sizes": sorted({len(v) for v in result["roots"].values()}),
        "axis order invariance": axis_order_invariance(gens),
        "against seed A1": compare_with_a1(space, result),
        "continuations and dead positions": dead_continuations(space, result),
        "ledger": ledger(),
    }, space, result


if __name__ == "__main__":
    out, _, _ = run()
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1, default=str))
    else:
        for k, v in out.items():
            if k == "ledger":
                print("\nledger:")
                for kk, vv in v.items():
                    if kk != "rows":
                        print(f"  {kk}: {vv}")
                for r in v["rows"]:
                    print("   ", " | ".join(r))
            else:
                print(f"{k}: {v}")
