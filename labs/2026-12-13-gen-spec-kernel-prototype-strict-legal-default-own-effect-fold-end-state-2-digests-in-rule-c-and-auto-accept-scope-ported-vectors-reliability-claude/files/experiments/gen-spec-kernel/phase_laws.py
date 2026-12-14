"""The phase relation from stated laws: states, events and transitions are DERIVED, then composed.

Standard library only. Run: python3 -I experiments/generator-phase/phase_laws.py [--json] [--csv]

Research guidance, never normative. Stage 1 (phase_relation.py) TYPED the chain-state automaton from alpha 8.2 and 8.3: eight
states, ten events, a table of 13 transitions. Here the same relation is produced from a few laws over four flags of one act
chain, and then compared with the typed table (phase_relation is read only for that comparison).

Flags of one act chain:  eff (the effect has been applied), res (a reserve is held), itv (0 no interval, 1 open, 2 ended),
fin (0 live, 1 retired, 2 undone). A state is a value of the four flags; the names N E P B PB PI Rt U are attached afterwards
by matching against stage 1, never computed from.

An entry's EVENT coordinates are (phase, M, D, ref): phase in {sample, begin, end, instant} (the two header bits), M, D, and
ref in {fresh, cites, retire} (what it points at). That is 4 x 2 x 2 x 3 = 48 combinations; a combination no law admits is an
ILLEGAL PAIRING of coordinates, independent of any state.

Laws (this module's ids; each is a guard and an update):
  PL1  sample reads and changes nothing; it carries no direction and takes no reserve (M = 0, D = 0); it may be fresh or cite.
  PL2  begin starts a chain: fresh, D = 0, from an empty chain. It opens an interval; with M = 1 it also takes a reserve.
  PL3  instant starts a chain: fresh, D = 0, from an empty chain. M = 0 applies the effect; M = 1 takes a reserve.
  PL4  end closes the interval it cites (an interval is open): M must equal the reserve held. Without a reserve it applies the
       effect (begin then end equals instant); with one it only ends the interval and keeps the reserve.
  PL5  settle: an instant, M = 0, citing a chain that holds a reserve and has no open interval, releases the reserve and applies
       the effect once.
  PL6  retire: an instant, M = 0, with a retire reference, on a live chain holding a reserve or an open interval, closes it and
       releases both.
  PL7  undo: an instant, D = 1, M = 0, citing a live chain whose effect is applied, withdraws that effect once and closes it.
  PL8  a retired or undone chain admits only a sample.
"""
import itertools
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import phase_relation as pr  # noqa: E402  (read for the comparison only)

PHASES = [("sample", 0, 0), ("end", 0, 1), ("begin", 1, 0), ("instant", 1, 1)]   # (name, opens, closes): the header bits
REFS = ("fresh", "cites", "retire")
START = (0, 0, 0, 0)                                                             # eff, res, itv, fin


def step(state, coord):
    """The law applying to (state, event coordinates): the next state and the signed effect, or None if no law admits it."""
    eff, res, itv, fin = state
    phase, M, D, ref = coord
    if fin != 0:                                                                  # PL8
        return (state, 0) if (phase, M, D) == ("sample", 0, 0) and ref in ("fresh", "cites") else None
    empty = state == START
    if phase == "sample":                                                         # PL1
        return (state, 0) if (M, D) == (0, 0) and ref in ("fresh", "cites") else None
    if phase in ("begin", "instant") and ref == "fresh" and D == 0:               # PL2, PL3
        if not empty:
            return None
        if phase == "begin":
            return ((0, M, 1, 0), 0)
        return ((1, 0, 0, 0), +1) if M == 0 else ((0, 1, 0, 0), 0)
    if phase == "end" and ref == "cites" and D == 0 and itv == 1 and M == res:    # PL4
        return ((1, 0, 0, 0), +1) if res == 0 else ((0, 1, 2, 0), 0)
    if phase == "instant" and M == 0:
        if ref == "cites" and D == 0 and res == 1 and itv != 1:                   # PL5
            return ((1, 0, 0, 0), +1)
        if ref == "retire" and D == 0 and (res == 1 or itv == 1):                 # PL6
            return ((0, 0, 0, 1), 0)
        if ref == "cites" and D == 1 and eff == 1:                                # PL7
            return ((0, 0, 0, 2), -1)
    return None


COORDS = [(p, M, D, r) for p, _, _ in PHASES for M in (0, 1) for D in (0, 1) for r in REFS]       # 48


def admitted():
    """Event coordinates some law admits from some reachable state, and the reachable states."""
    states, queue, trans = [START], [START], {}
    while queue:
        s = queue.pop(0)
        for co in COORDS:
            r = step(s, co)
            if r is None:
                continue
            trans[(s, co)] = r
            if r[0] not in states:
                states.append(r[0])
                queue.append(r[0])
    return states, trans


_ADMITTED = []


def admitted_coordinates():
    """The set of event coordinates some law admits from some reachable state (cached)."""
    if not _ADMITTED:
        _, trans = admitted()
        _ADMITTED.append({co for (_, co) in trans})
    return _ADMITTED[0]


# ---- naming against stage 1 (names attached afterwards) -------------------------------------------------
NAMES = {  # state flags -> stage-1 name, read off the definitions of the flags (not computed): checked by the comparison
    (0, 0, 0, 0): "N", (1, 0, 0, 0): "E", (0, 1, 0, 0): "P", (0, 0, 1, 0): "B", (0, 1, 1, 0): "PB", (0, 1, 2, 0): "PI",
    (0, 0, 0, 1): "Rt", (0, 0, 0, 2): "U"}
EVENT_COORD = {  # stage-1 event -> its coordinates (phase, M, D, ref); the sample event is two coordinate rows
    "i0": ("instant", 0, 0, "fresh"), "i1": ("instant", 1, 0, "fresh"), "b0": ("begin", 0, 0, "fresh"), "b1": ("begin", 1, 0, "fresh"),
    "e0": ("end", 0, 0, "cites"), "e1": ("end", 1, 0, "cites"), "st": ("instant", 0, 0, "cites"), "rt": ("instant", 0, 0, "retire"),
    "un": ("instant", 0, 1, "cites"), "s": ("sample", 0, 0, "cites")}


def compare_with_stage1():
    states, trans = admitted()
    derived = {(NAMES[s], co, NAMES[r[0]], r[1]) for (s, co), r in trans.items()}
    sample_fresh = {(NAMES[s], ("sample", 0, 0, "fresh"), NAMES[r[0]], r[1]) for (s, co), r in trans.items() if co == ("sample", 0, 0, "fresh")}
    typed = {(s, EVENT_COORD[e], t[0], t[1]) for (s, e), t in pr.T.items()}
    typed |= {(s, ("sample", 0, 0, "fresh"), t, d) for (s, e), (t, d) in pr.T.items() if e == "s"}
    return {
        "states derived": len(states), "states in stage 1": len(pr.STATES),
        "state names match": {NAMES[s] for s in states} == set(pr.STATES),
        "transitions derived (coordinate rows, sample twice)": len(derived), "typed (same counting)": len(typed),
        "derived minus typed": sorted(map(str, derived - typed)), "typed minus derived": sorted(map(str, typed - derived)),
        "equal": derived == typed or (derived - sample_fresh) == (typed - sample_fresh),
        "sample fresh rows": len(sample_fresh),
    }


def illegal_coordinates():
    """Coordinate combinations no law admits from ANY state: illegal pairings of (phase, M, D, ref) on their own."""
    _, trans = admitted()
    used = {co for (_, co) in trans}
    return sorted(c for c in COORDS if c not in used)


# ---- composition and category ---------------------------------------------------------------------------
def event_maps():
    """Each of the ten stage-1 events as a partial map on states with its effect (sample fresh merged into s)."""
    states, trans = admitted()
    maps = {}
    for e, co in EVENT_COORD.items():
        maps[e] = {NAMES[s]: (NAMES[trans[(s, co)][0]], trans[(s, co)][1]) for s in states if (s, co) in trans}
    for s in states:                                   # the fresh sample is the same reading: the map is the same on every state
        pass
    return maps


def compose(m1, m2):
    out = {}
    for s, (t, d1) in m1.items():
        if t in m2:
            u, d2 = m2[t]
            out[s] = (u, d1 + d2)
    return out


def composition_table():
    maps = event_maps()
    names = sorted(maps)
    table = {}
    for a in names:
        for b in names:
            table[(a, b)] = compose(maps[a], maps[b])
    return names, maps, table


def sample_identity(maps, table):
    s = maps["s"]
    ident_on_states = all(s[x] == (x, 0) for x in pr.STATES)
    left = all(table[("s", e)] == maps[e] for e in maps)
    right = all(table[(e, "s")] == maps[e] for e in maps)
    return {"sample is defined on every state and is the identity there, effect 0": ident_on_states,
            "s;e equals e for all ten events (e = s included)": left, "e;s equals e for all ten events": right}


def paths_category(maps, max_len=5):
    """Arrows of the category: objects are the eight states; an arrow is a non-sample event path from x, identified by
    (target, summed effect). Identity at each object is the sample. Counted: distinct arrows per ordered pair of objects."""
    evs = [e for e in maps if e != "s"]
    arrows = {}                                         # (x, y) -> {(effect, shortest word)}
    for x in pr.STATES:
        frontier = [(x, 0, ())]
        arrows.setdefault((x, x), {})[0] = ()
        for _ in range(max_len):
            nxt = []
            for cur, eff, word in frontier:
                for e in evs:
                    if cur in maps[e]:
                        t, d = maps[e][cur]
                        w = word + (e,)
                        nxt.append((t, eff + d, w))
                        arrows.setdefault((x, t), {}).setdefault(eff + d, w)
            frontier = nxt
            if not frontier:
                break
    longest = max((len(w) for v in arrows.values() for w in v.values()), default=0)
    non_thin = {k: sorted(v) for k, v in arrows.items() if len(v) > 1}
    return arrows, longest, non_thin


def run():
    cmp_ = compare_with_stage1()
    names, maps, table = composition_table()
    arrows, longest, non_thin = paths_category(maps)
    empty = [(a, b) for (a, b), m in table.items() if not m]
    return {
        "stage-1 comparison": cmp_,
        "coordinate combinations no law admits (of 48)": [list(c) for c in illegal_coordinates()],
        "events": names,
        "composition: ordered event pairs": len(table),
        "composition: pairs with an empty composite (no state admits both in order)": len(empty),
        "composition: pairs defined on at least one state": len(table) - len(empty),
        "sample identity": sample_identity(maps, table),
        "category: objects": len(pr.STATES), "category: longest path found": longest,
        "category: pairs of objects with an arrow": len(arrows),
        "category: pairs with two arrows of different effect (non-thin)": {f"{k[0]}->{k[1]}": v for k, v in non_thin.items()},
    }, maps, table


def composition_csv(names, table):
    lines = ["first;second," + ",".join(names)]
    for a in names:
        row = []
        for b in names:
            m = table[(a, b)]
            row.append("-" if not m else "+".join(f"{s}>{t}" for s, (t, _) in sorted(m.items())))
        lines.append(a + "," + ",".join(f'"{x}"' for x in row))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    out, maps, table = run()
    names = sorted(maps)
    if "--csv" in sys.argv:
        sys.stdout.write(composition_csv(names, table))
    elif "--json" in sys.argv:
        print(json.dumps(out, indent=1, default=str))
    else:
        for k, v in out.items():
            print(f"{k}: {v}")
