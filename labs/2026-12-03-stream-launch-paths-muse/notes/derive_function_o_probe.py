#!/usr/bin/env python3
"""O-function probe — implements the derive-function-o-001.md rule over the
constructed new-form entries and compares against expected values.

Discipline (from the B probe): the derive function never sees the expected
values and never sees a verb name. Entries carry a fact-kind (a kind, defined
by behaviour in the kind-definition table), not a verb label. The probe strips
"expected" before calling derive_context. The function reads: fact_kind (for
S, via the kind table), anchor + anchor_relation (for F), the O-relevant
principal per act + the owner boundary + legs (for O). It never reads the
entry's "k" field for S (the C2 falsifier: kind-field presence must not
decide S).

Usage: python3 derive_function_o_probe.py [entries.json] [out.csv]
Defaults: traces/derive-function-o-entries-001.json (relative to this file's
lab folder) and traces/derive-function-o-results-001.csv.
"""

import csv
import hashlib
import json
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
DEFAULT_ENTRIES = LAB / "traces" / "derive-function-o-entries-001.json"
DEFAULT_OUT = LAB / "traces" / "derive-function-o-results-001.csv"

AMB = "AMB"
REL_TO_F = {"defines": 0, "amends": 0, "uses": 1, "reads": 1, "about": 1}
# O-relevant party by fact-kind (derive-function-o-001.md §2). The actor is
# the fallback ONLY for acts with no defined O-relevant party distinct
# from the actor. TO with legs uses the legs rule, not a principal.
O_PARTY_ROLE = {
    "create-entity": "subject",       # the created principal (o)
    "grant-permission": "for",
    "query-representation": "for",    # the intended respondent
    "acknowledge": "for",             # the party whose recording is acked
    "note-representation": "for",     # the owner of the noted work
    # transfer-conserved, amend-claim, estimate-representation,
    # measure-conserved: the actor (s). No entry: actor fallback.
}
R_CODE = {"in": 0, "is": 1, "may": 2, "to": 3}


def _side(principal, fx):
    """0 if the principal is inside the owner boundary, 1 if a known
    principal outside it, AMB if unregistered/absent."""
    if principal is None:
        return AMB, "absent principal"
    if principal not in fx["registered"]:
        return AMB, "unregistered principal"
    if principal in fx["owner_boundary"]:
        return 0, "in boundary"
    return 1, "outside boundary"


def derive_o(entry, fx):
    """O per derive-function-o-001.md §2. Returns (value, reason)."""
    fk = entry["fact_kind"]
    # TO with legs: the boundary-crossing rule takes precedence.
    if entry["R"] == "to" and entry.get("m") is not None:
        s, o = entry["s"], entry["o"]
        if s in fx["owner_boundary"] and o in fx["owner_boundary"]:
            return 0, "legs wholly inside"
        if s not in fx["registered"] or o not in fx["registered"]:
            return AMB, "unregistered leg endpoint"
        return 1, "legs spanning the boundary"
    role = O_PARTY_ROLE.get(fk, "actor")
    if role == "subject":
        principal = entry["o"]
    elif role == "for":
        principal = entry.get("for_party")
        if principal is None:
            return AMB, "no O-relevant party"
    else:  # actor fallback (acts with no defined O-relevant party)
        principal = entry["s"]
    return _side(principal, fx)


def derive_f(entry, fx):
    """F from the anchor-relation (primary); anchor kind / kind-table
    frame_domain as fallback. Returns (value, reason)."""
    rel = entry.get("anchor_relation")
    if rel in REL_TO_F:
        return REL_TO_F[rel], "anchor-relation %s" % rel
    anchor = entry.get("anchor", "")
    kind = anchor.split(":")[0] if ":" in anchor else ""
    if kind in fx["apparatus_kinds"]:
        return 0, "apparatus-kind anchor"
    if kind in fx["subject_kinds"]:
        return 1, "subject-kind anchor"
    if anchor == fx["log"]:
        return 0, "anchor is the log"
    dom = fx["kind_table"].get(entry["fact_kind"], {}).get("frame_domain")
    if dom == "frame":
        return 0, "kind frame_domain"
    if dom == "world":
        return 1, "kind frame_domain"
    return AMB, "no anchor-relation or domain"


def derive_s(entry, fx):
    """S from the fact-kind effect class ONLY. Never reads entry["k"]
    (the C2 falsifier)."""
    kd = fx["kind_table"].get(entry["fact_kind"])
    if kd is None:
        return AMB, "no kind definition for the act"
    if kd["effect_class"] == "conserved-effect":
        return 1, "conserved-effect act"
    return 0, "representation act"


def derive_context(entry, fx):
    """entry must NOT carry "expected" (the probe strips it first)."""
    assert "expected" not in entry, "derive_context must not see expected"
    f, _ = derive_f(entry, fx)
    s, _ = derive_s(entry, fx)
    o, _ = derive_o(entry, fx)
    return {"F": f, "S": s, "O": o}


def selftest(fx):
    """Hand-computed checks of the O rule (synthetic entries)."""
    base = {"fact_kind": "query-representation", "R": "may", "D": 0, "M": 0,
            "s": "actor:owner", "o": "task-83", "anchor": "task-83",
            "anchor_relation": "about", "rec": "actor:owner", "m": None,
            "k": None, "for_party": None}
    e = dict(base, for_party="actor:owner")
    assert derive_o(e, fx)[0] == 0, "QUERY for=self"
    e = dict(base, for_party="actor:alice")
    assert derive_o(e, fx)[0] == 1, "QUERY for=other"
    e = dict(base, for_party=None)
    assert derive_o(e, fx)[0] == AMB, "QUERY no respondent refuses"
    t = dict(base, fact_kind="transfer-conserved", R="to", m="10.00",
             s="book:ops", o="book:ops2", anchor="log:test",
             anchor_relation="uses")
    assert derive_o(t, fx)[0] == 0, "TO legs wholly inside"
    t = dict(t, o="book:acme")
    assert derive_o(t, fx)[0] == 1, "TO legs spanning"
    t = dict(t, o="widget-99")
    assert derive_o(t, fx)[0] == AMB, "TO unregistered leg refuses"
    n = dict(base, fact_kind="note-representation", R="is",
             o="host:build-01", anchor="host:build-01",
             for_party="actor:alice")
    assert derive_o(n, fx)[0] == 1, "NOTE owner outside"
    n = dict(n, for_party=None)
    assert derive_o(n, fx)[0] == AMB, "NOTE owner unnamed refuses (C1)"
    c = dict(base, fact_kind="create-entity", R="is", o="actor:mallory",
             s="log:test", anchor="log:test", anchor_relation="defines")
    assert derive_o(c, fx)[0] == AMB, "CREATE unregistered refuses"
    assert derive_f(dict(base, anchor_relation="defines"), fx)[0] == 0
    assert derive_f(dict(base, anchor_relation="about"), fx)[0] == 1
    assert derive_s(dict(base, fact_kind="transfer-conserved",
                         k="unit"), fx)[0] == 1, "C2: kind field ignored"
    assert derive_s(dict(base, fact_kind="query-representation"),
                    fx)[0] == 0
    return True


def position(expected, entry):
    """c = 64F+32S+16M+8O+2R+D from EXPECTED bits (coverage only). None if
    any expected bit is AMB."""
    e = expected
    if any(e[b] == AMB for b in ("F", "S", "O")):
        return None
    return 64 * e["F"] + 32 * e["S"] + 16 * entry["M"] + 8 * e["O"] \
        + 2 * R_CODE[entry["R"]] + entry["D"]


def main(argv):
    entries_path = Path(argv[1]) if len(argv) > 1 else DEFAULT_ENTRIES
    out_path = Path(argv[2]) if len(argv) > 2 else DEFAULT_OUT
    data = json.loads(entries_path.read_text())
    fx = data["fixture"]
    # Fixture as sets for membership tests (JSON holds lists).
    fx = dict(fx, owner_boundary=set(fx["owner_boundary"]),
              registered=set(fx["registered"]))
    assert selftest(fx), "self-tests failed"
    print("self-tests: pass")
    print("entries file sha256: %s"
          % hashlib.sha256(entries_path.read_bytes()).hexdigest())
    rows = []
    full = 0
    per_bit = {"F": [0, 0, 0], "S": [0, 0, 0], "O": [0, 0, 0]}  # corr/amb/wrong
    refusals = {}
    positions = {}  # c -> set of O values exhibited
    for raw in data["entries"]:
        exp = raw["expected"]
        clean = {k: v for k, v in raw.items() if k != "expected"}
        got = derive_context(clean, fx)
        ok_bits = []
        for b in ("F", "S", "O"):
            if got[b] == exp[b]:
                per_bit[b][0] += 1
                ok_bits.append(True)
            elif got[b] == AMB:
                per_bit[b][1] += 1
                refusals["%s-AMB" % b] = refusals.get("%s-AMB" % b, 0) + 1
                ok_bits.append(False)
            else:
                per_bit[b][2] += 1
                ok_bits.append(False)
        if all(ok_bits):
            full += 1
        c = position(exp, raw)
        if c is not None:
            positions.setdefault(c, set()).add(exp["O"])
        rows.append({"id": raw["id"], "fact_kind": raw["fact_kind"],
                     "R": raw["R"], "exp_F": exp["F"], "got_F": got["F"],
                     "exp_S": exp["S"], "got_S": got["S"],
                     "exp_O": exp["O"], "got_O": got["O"],
                     "fully_correct": all(ok_bits),
                     "position": c if c is not None else ""})
    pairs = sorted({min(c, c ^ 8) for c in positions if (c ^ 8) in positions})
    single = sorted(c for c in positions if (c ^ 8) not in positions)
    print("entries: %d  fully correct: %d" % (len(rows), full))
    for b in ("F", "S", "O"):
        print("  %s correct/ambiguous/wrong: %d/%d/%d" % (b, *per_bit[b]))
    print("refusals: %s" % (refusals or "none"))
    print("positions exhibited: %d %s" % (len(positions), sorted(positions)))
    print("self/other pairs (earn-its-bit coverage): %d/64 %s"
          % (len(pairs), pairs))
    print("positions with one O only: %d %s" % (len(single), single))
    with out_path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
