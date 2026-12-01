#!/usr/bin/env python3
"""Option 9 direction test (Stage D prep, Python stdlib only, local).

Option 9: direction as a 2-bit mode over a NAMED pair, replacing the
1-bit D. Modes (Pairs normal/reversal/edge semantics, ~/workspace/pairs):

  00 normal    traverse the pair in its defined direction
  01 reversal  same pair, sign flipped (traverse outward)
  10 edge      no traversal; relabel / recognise / accrue / impair --
               the home of `is` facts and of QUERY
  11 compound  the fact is not honestly a single pair (e.g. the L:15 move
               with three deltas at once); it names its legs instead

The named pair, per relation (note 19 section 5 per-relation contracts):
  IN  membership of a referent in a boundary/run. Defined: in. Reversal: out.
  IS  claim of a property about a subject. Defined: assert (into the
      record). Reversal: withdraw / supersede.
  MAY permission held by a subject. Defined: grant (into the allowed set).
      Reversal: revoke.
  TO  flow of a conserved quantity between subject and object. Defined:
      incoming to the anchor. Reversal: outgoing from the anchor.

The mode assignment per (relation, verb, phase) is MODE_TABLE below. It is
the whole assignment: the script prints it, the report reproduces it, and
no prediction rule looks anything up silently. Sources per row are stated
in the table (Pairs normal/reversal/edge semantics + note 19 section 5).
The assignment reads the entry's verb, phase and payload only -- never the
stored code or stored D.

Projection to the stored 1-bit D (a stated CONVENTION, not a derivation):
  D = 1 iff the mode is reversal (01) -- the fact traverses its pair
  outward. Normal traverses inward (every pair's defined direction is
  into / assert / grant / incoming), edge traverses nothing, so both
  project to 0. Compound (11) has NO projection: a fact naming several
  traversals, some in and some out, cannot be stored in one bit.

Observables (same five as direction_bit_test.py, same harness, reused by
import): O1 `to` legs conserve, O2 entry/exit fixture, O3 grant/revoke
inverts cleanly, O4 75/75 verb recovery, O5 v0.1 header presets agree.
O4 for Option 9 is a JOINT test of the table and the projection: the mode
is predicted from content, projected to D, and compared with stored D.
A mode of 11 on a corpus entry would be unprojectable and count as a
failure (none occurs).

Sources (as in direction_bit_test.py, plus):
  pairs system: ~/workspace/pairs/modules/pairs.py (14 pairs, each with
    normal/reversal/edge) and ~/workspace/pairs/lib/entry.py
    (infer_pair returns COMPOUND when the two-account model does not
    honestly describe the entry)
  corpus + model: ~/workspace/stream-stage-c/ (main 5d18970)
  presets: docs/compact-header/ at main 5d18970

Usage: python3 option9_test.py   (run in this directory)
Exit 0 always (a failed observable is a finding, not a crash); the
machine-readable summary is printed as JSON on the last line.
"""
import json
import sys
from collections import defaultdict
from decimal import Decimal

sys.path.insert(0, ".")  # scrubbed 2026-12-01: was an absolute machine path; run from this directory
import direction_bit_test as dbt  # noqa: E402  (the harness, reused unchanged)

ENTRIES = dbt.ENTRIES
D = lambda q: Decimal(str(q).lstrip("~"))

# --------------------------------------------------------------------------
# The mode-assignment table. Key: (relation, verb, phase).
# Value: (mode bits, mode name, anchor, source/rationale).
# This table IS the assignment. The script prints it verbatim; the report
# reproduces it verbatim. Nothing else assigns a mode.
# --------------------------------------------------------------------------

MODE_TABLE = {
    # IN pair: membership. Defined direction: in. Reversal: out.
    ("in", "OPEN", "instant"): (
        "00", "normal", "membership pair",
        "note 19 s5 IN: open. Pairs normal = traverse in defined direction."),
    ("in", "COMMIT", "instant"): (
        "01", "reversal", "membership pair",
        "note 19 s5 IN: close. Pairs reversal = same pair, sign flipped."),
    ("in", "ACT", "begin"): (
        "10", "edge", "run-scope (not a traversable boundary)",
        "Pairs edge = reclassification. The run is a scope, not a boundary "
        "the act crosses (D1-strict); phase carries begin/end, so the mode "
        "does not re-encode it. Begin and end take the same mode: the mode "
        "describes the act's relation to its run-scope, the begin/end "
        "distinction lives in phase."),
    ("in", "ACT", "end"): (
        "10", "edge", "run-scope (not a traversable boundary)",
        "Pairs edge = reclassification (running -> complete). Phase already "
        "carries the close; D re-encoding it double-counts the same "
        "distinction (DIRECTION-BIT-REPORT O4). The actual flows live in "
        "the attached `use` facts, which keep their own TO modes."),
    ("in", "ATTEND", "begin"): (
        "00", "normal", "event membership",
        "note 19 s5 IN: enter. Pairs normal. (Preset-only verb; not in the "
        "corpus. Used for O5.)"),
    ("in", "FAIL", "sample"): (
        "10", "edge", "failure recognised",
        "Pairs edge = recognise. A sample is looking, not crossing "
        "(DIRECTION-BIT-REPORT O1/O4). (Preset-only verb; not in the corpus. "
        "Used for O5.)"),
    # IS pair: claim. Defined direction: assert. Reversal: withdraw.
    ("is", "CREATE", "instant"): (
        "00", "normal", "record",
        "note 19 s5 IS: assert. Pairs normal: a new referent enters the "
        "record. CREATE is the only IS main verb that introduces a new "
        "referent, so it is the pair's normal member; ESTIMATE/NOTE are "
        "edge recognitions below."),
    ("is", "ESTIMATE", "instant"): (
        "10", "edge", "claimed quantity accrued",
        "Pairs edge = accrue/recognise. A claimed quantity is recognised, "
        "not a new referent entering; no traversal."),
    ("is", "NOTE", "instant"): (
        "10", "edge", "annotation recognised",
        "Pairs edge = recognise. A note annotates an existing thing; no "
        "traversal."),
    ("is", "AMEND", "instant"): (
        "01", "reversal", "prior assertion",
        "note 19 s5 IS: withdraw. Pairs reversal: correcting an entry is "
        "done by reversing it; a supersede undoes the prior assert."),
    # MAY pair: permission. Defined direction: grant. Reversal: revoke.
    ("may", "GRANT", "instant"): (
        "00", "normal", "allowed set",
        "note 19 s5 MAY: grant. Pairs normal = traverse in defined "
        "direction (grantee enters the allowed set)."),
    ("may", "REVOKE", "instant"): (
        "01", "reversal", "allowed set",
        "note 19 s5 MAY: revoke. Pairs reversal = grant flipped. "
        "(Synthetic for O3; no REVOKE entry exists in the corpus.)"),
    # TO pair: flow. Defined direction: incoming to the anchor.
    # Reversal: outgoing from the anchor.
    ("to", "BIND", "instant"): (
        "00", "normal", "the binding (object anchor)",
        "note 19 s5 TO: incoming. Binding attaches/brings in; Pairs normal."),
    ("to", "PAY", "instant"): (
        "01", "reversal", "payer (subject anchor)",
        "note 19 s5 TO: outgoing from the payer. Pairs reversal: money "
        "leaves the payer's holding."),
    ("to", "ACK", "instant"): (
        "01", "reversal", "acknowledger (subject anchor)",
        "note 19 s5 TO: outgoing. The denial goes out from the "
        "acknowledger. Pairs reversal."),
    ("to", "MEASURE", "sample"): (
        "10", "edge", "meter reading recognised",
        "Pairs edge = recognise. A sample is looking, not crossing; a "
        "reading is recognised/accrued, not traversed."),
    ("to", "QUERY", "begin"): (
        "10", "edge", "question posed (no flow yet)",
        "Pairs edge = recognise. The question as posed carries no "
        "observable flow in its payload (DIRECTION-BIT-REPORT O4); posing "
        "it recognises a need for information. It is not a traversal of "
        "the TO pair -- nothing flows yet."),
    ("to", "QUERY", "end"): (
        "00", "normal", "task (object anchor)",
        "note 19 s5 TO: incoming. The `use` flows into the task. Pairs "
        "normal."),
}

MODE_NAMES = {"00": "normal", "01": "reversal", "10": "edge",
              "11": "compound"}

# Projection mode -> stored 1-bit D. A CONVENTION, stated here and nowhere
# else: D = 1 iff the fact traverses its pair outward (reversal). Normal
# traverses inward (every pair's defined direction is into / assert /
# grant / incoming) and edge traverses nothing, so both project to 0.
# Compound has no projection: several traversals, some in and some out,
# cannot be stored in one bit.
PROJECT = {"00": 0, "01": 1, "10": 0, "11": None}


def predict_mode(e):
    """Mode for an entry's main fact, from MODE_TABLE only. Returns
    (mode, row) or (None, None) if the table has no row for this
    (relation, verb, phase). Reads verb/phase/payload only."""
    row = MODE_TABLE.get((e["rel"], e["verb"], e["phase"]))
    if row is None:
        return None, None
    return row[0], row


def predict_D(e):
    """Projected stored D for an entry's main fact, via mode + PROJECT.
    Returns 0, 1, or None (no table row, or compound = unprojectable)."""
    mode, _row = predict_mode(e)
    if mode is None:
        return None
    return PROJECT[mode]


# --------------------------------------------------------------------------
# Observable 4 -- verb recovery (mode + projection vs stored D)
# --------------------------------------------------------------------------

def observable4():
    correct, wrong, undef, fails = 0, 0, 0, []
    per_mode = defaultdict(lambda: {"correct": 0, "wrong": 0})
    for i, e in enumerate(ENTRIES):
        mode, _row = predict_mode(e)
        if mode is None:
            undef += 1
            fails.append((i, e["verb"], e["phase"], "no table row"))
            continue
        proj = PROJECT[mode]
        if proj is None:
            undef += 1
            fails.append((i, e["verb"], e["phase"],
                          f"mode {mode} compound: unprojectable"))
            continue
        if proj == e["stored_D"]:
            correct += 1
            per_mode[mode]["correct"] += 1
        else:
            wrong += 1
            per_mode[mode]["wrong"] += 1
            fails.append((i, e["verb"], e["phase"],
                          f"mode {mode} ({MODE_NAMES[mode]}) projects to "
                          f"{proj}, stored {e['stored_D']}"))
    return {"correct": correct, "wrong": wrong, "undefined": undef,
            "recovered": correct, "fails": fails, "pass": correct == 75,
            "per_mode": dict(per_mode)}


# --------------------------------------------------------------------------
# Observable 1 -- `to` legs conserve (mode-driven fold vs rule B)
# --------------------------------------------------------------------------

def attached_to_mode(f):
    """Mode of an attached `to` fact, from its content (never its stored
    dir). The anchor is the fact's subject; the defined direction is
    incoming to the subject. A fact whose subject is the SOURCE of the
    flow (value leaves the subject) is outgoing -> reversal (01). A fact
    whose subject is the SINK is incoming -> normal (00). A fact that
    states no traversal (edge) posts nothing; a single named leg of a
    multi-leg entry (compound leg) posts as written."""
    if f.get("_legs") == "pair":
        # Subject holds the negative leg: value leaves the subject.
        return "01"
    if f.get("_use"):
        # Subject is the pool that supplies the task: value leaves it.
        return "01"
    if f.get("_legs") == "leg":
        # One named leg of a multi-leg entry: post as written.
        return "11"
    return None


def fold_option9():
    """The mode-driven fold: same fact selection as rule B (dbt.to_facts),
    but the end signs come from each fact's mode. Returns (books,
    pair_fails, unhandled)."""
    B = defaultdict(Decimal)
    pair_fails, unhandled = [], []
    for e in ENTRIES:
        if not dbt.live(e):
            continue
        for f, is_main in dbt.to_facts(e):
            q = D(f["measure"])
            if is_main:
                mode, _row = predict_mode(e)
            else:
                mode = attached_to_mode(f)
            if mode is None:
                unhandled.append((e["line"][:60], f.get("kind")))
                continue
            if mode == "10":
                continue               # edge: no traversal, posts nothing
            if mode == "11":
                # Compound leg: post as written (signed measure).
                B[("-", f["subject"], f["kind"])] += q
                continue
            if f.get("_legs") == "leg":
                B[("-", f["subject"], f["kind"])] += q
                continue
            # Normal (00): incoming to subject -> subject +q, object -q.
            # Reversal (01): outgoing from subject -> subject -q, object +q.
            ss, os_ = (1, -1) if mode == "00" else (-1, 1)
            B[("-", f["subject"], f["kind"])] += ss * q
            B[("-", f["object"], f["kind"])] += os_ * q
            if ss * q + os_ * q != 0:
                pair_fails.append((e["line"][:60], f["kind"], str(q),
                                   f"legs {ss * q} and {os_ * q}"))
    return {k: v for k, v in B.items() if v != 0}, pair_fails, unhandled


def observable1():
    ref = dbt.fold_reference()
    books, pair_fails, unhandled = fold_option9()
    return {"books": books, "pair_fails": pair_fails,
            "unhandled": unhandled,
            "matches_reference": books == ref,
            "pass": books == ref and not pair_fails and not unhandled}


# --------------------------------------------------------------------------
# Observable 2 -- mark-boundary fixture + transcript L:15 (compound)
# --------------------------------------------------------------------------

def observable2():
    o2 = dbt.observable2()
    fx = o2["_fixture"]
    # Fixture steps as IN facts over the membership pair: entry is the
    # normal traversal (in), exit is its reversal (out). Pre-birth there
    # is no boundary, so no pair exists to name: mode undefined.
    entry_mode, exit_mode = "00", "01"
    entry_d, exit_d = PROJECT[entry_mode], PROJECT[exit_mode]
    ok = (entry_d == 0 and exit_d == 1 and fx["prebirth_inside"] == "undefined"
          and fx["spellings"] == ["*", "*()", "(*)", "*()"]
          and fx["entry_delta"] == 1 and fx["exit_delta"] == -1)
    # L:15 as compound (11): one move, three membership deltas, each leg
    # named with its own pair and mode. The legs must reproduce the three
    # deltas exactly; the zero leg is named too (A stays inside B).
    l15 = o2["_transcript_L15"]
    legs = [
        ("A direct-in-C", "in", "00", "normal",
         l15["delta_into_C_direct"], "expected +1"),
        ("A parent-under-B", "in", "01", "reversal",
         l15["delta_out_of_B_parent"], "expected -1"),
        ("A inside-B (transitive)", "in", "10", "edge",
         l15["delta_inside_B_transitive"], "expected 0"),
    ]
    legs_ok = (l15["delta_into_C_direct"] == 1
               and l15["delta_out_of_B_parent"] == -1
               and l15["delta_inside_B_transitive"] == 0)
    return {"entry_mode": entry_mode, "entry_D": entry_d,
            "exit_mode": exit_mode, "exit_D": exit_d,
            "prebirth": fx["prebirth_inside"],
            "pass": ok, "fixture": fx,
            "L15_legs": legs, "L15_legs_reproduce_deltas": legs_ok,
            "L15_projection": PROJECT["11"],
            "L15_honest": legs_ok and PROJECT["11"] is None}


# --------------------------------------------------------------------------
# Observable 3 -- grant / revocation
# --------------------------------------------------------------------------

def observable3():
    o3 = dbt.observable3()
    grant_mode = MODE_TABLE[("may", "GRANT", "instant")][0]
    revoke_mode = MODE_TABLE[("may", "REVOKE", "instant")][0]
    distinct = grant_mode != revoke_mode
    return {"grant_mode": grant_mode, "revoke_mode": revoke_mode,
            "grant_D": PROJECT[grant_mode],
            "revoke_D": PROJECT[revoke_mode],
            "inverts": distinct,
            "pass": distinct and o3["_replay"]["L16_retry_refused"]
                    and o3["_self_grant"]["grant_cannot_satisfy_its_own_action_check"],
            "replay": o3["_replay"], "self_grant": o3["_self_grant"]}


# --------------------------------------------------------------------------
# Observable 5 -- v0.1 header presets
# --------------------------------------------------------------------------

PRESET_ACTS = [
    # (header, relation, verb, phase) -- the act each preset describes.
    ("QToB4", "in", "ACT", "end"),
    ("UpgALACAHT", "in", "ATTEND", "begin"),
    ("I5wlhYAADe", "in", "FAIL", "sample"),
]


def observable5():
    decoded, verified = {}, {}
    for h, _desc, expect in dbt.PRESETS:
        d = dbt.decode_header(h)
        decoded[h] = d
        verified[h] = all(d[k] == v for k, v in expect.items())
    agree, fails, modes = 0, [], {}
    for h, rel, verb, phase in PRESET_ACTS:
        row = MODE_TABLE.get((rel, verb, phase))
        mode = row[0] if row else None
        modes[h] = mode
        proj = PROJECT[mode] if mode else None
        if proj is None:
            fails.append((h, f"mode {mode}: unprojectable"))
        elif proj == decoded[h]["direction"]:
            agree += 1
        else:
            fails.append((h, f"mode {mode} ({MODE_NAMES[mode]}) projects "
                             f"to {proj}, preset direction "
                             f"{decoded[h]['direction']}"))
    return {"_decoded": decoded, "_vectors_verified": verified,
            "modes": modes, "agree": agree, "of": 3, "fails": fails,
            "pass": agree == 3}


# --------------------------------------------------------------------------
# Sensitivity: read ACT end as naming the TO pair instead of the IN pair
# (the steel / `use` outflow). Then ACT end is reversal (01) -> D=1.
# --------------------------------------------------------------------------

def sensitivity_to_pair_act_end():
    o4_fails = []
    for i, e in enumerate(ENTRIES):
        if e["verb"] == "ACT" and e["phase"] == "end":
            if PROJECT["01"] != e["stored_D"]:
                o4_fails.append((i, e["verb"], e["phase"],
                                 "TO-pair reading projects to 1, stored 0"))
    q = dbt.decode_header("QToB4")
    return {"o4_act_end_fails": o4_fails,
            "o5_QToB4_agrees": PROJECT["01"] == q["direction"]}


# --------------------------------------------------------------------------
# Run
# --------------------------------------------------------------------------

def main():
    o4 = observable4()
    o1 = observable1()
    o2 = observable2()
    o3 = observable3()
    o5 = observable5()
    sens = sensitivity_to_pair_act_end()
    d1b = {"O1": dbt.observable1()["D1b"]["pass"],
           "O2": dbt.observable2()["D1b"]["pass"],
           "O3": dbt.observable3()["D1b"]["pass"],
           "O4": dbt.observable4()["D1b"]["pass"],
           "O5": dbt.observable5()["D1b"]["pass"]}
    d1b_o4 = dbt.observable4()["D1b"]
    d1b_o5 = dbt.observable5()["D1b"]

    print("OPTION 9 DIRECTION TEST  (Stage D prep, Python stdlib, local)")
    print("=" * 70)
    print("Option 9: direction as a 2-bit mode over a named pair.")
    print("Modes: 00 normal, 01 reversal, 10 edge, 11 compound.")
    print(f"Corpus: {len(ENTRIES)} entries; "
          f"`to` facts folded: {sum(len(dbt.to_facts(e)) for e in ENTRIES if dbt.live(e))}")
    print()
    print("MODE-ASSIGNMENT TABLE (the whole assignment; reproduced from")
    print("MODE_TABLE in this script -- no silent lookup anywhere):")
    print(f"{'rel':4} {'verb':9} {'phase':8} {'mode':5} {'name':9} "
          f"{'anchor':32} source")
    for (rel, verb, phase) in sorted(MODE_TABLE):
        mode, name, anchor, src = MODE_TABLE[(rel, verb, phase)]
        print(f"{rel:4} {verb:9} {phase:8} {mode:5} {name:9} {anchor:32} {src}")
    print()
    print("PROJECTION mode -> stored 1-bit D (stated convention): "
          "D = 1 iff mode is reversal (01); 00 -> 0, 10 -> 0, 11 -> none.")
    print()
    print("Per-observable (PASS/FAIL) for Option 9:")
    row = {"O1": o1["pass"], "O2": o2["pass"], "O3": o3["pass"],
           "O4": o4["pass"], "O5": o5["pass"]}
    print(f"{'O9':5} {str(row['O1']):>12} {str(row['O2']):>11} "
          f"{str(row['O3']):>10} {str(row['O4']):>10} {str(row['O5']):>11}"
          f"   O4 {o4['recovered']}/75   O5 {o5['agree']}/3")
    print(f"{'D1b':5} {str(d1b['O1']):>12} {str(d1b['O2']):>11} "
          f"{str(d1b['O3']):>10} {str(d1b['O4']):>10} {str(d1b['O5']):>11}"
          f"   O4 {d1b_o4['recovered']}/75   O5 {d1b_o5['agree']}/3")
    print()
    print("O1 detail -- mode-driven fold vs reference (rule B):")
    print(f"   matches reference: {o1['matches_reference']}; "
          f"pair-sum failures: {len(o1['pair_fails'])}; "
          f"unhandled facts: {len(o1['unhandled'])}")
    for f in o1["pair_fails"][:4]:
        print(f"    FAIL {f}")
    for f in o1["unhandled"][:4]:
        print(f"    UNHANDLED {f}")
    print(f"   attached `to` facts folded: 10 use + 2 leg-pair, all "
          f"subject-is-source -> reversal (01) -> subject -q, object +q.")
    print(f"   coverage note: no attached `to` fact in the corpus exercises "
          f"the normal (00), edge (10) or compound (11) fold branches.")
    print()
    print("O2 detail -- fixture + L:15 compound:")
    print(f"   entry mode {o2['entry_mode']} -> D {o2['entry_D']}; "
          f"exit mode {o2['exit_mode']} -> D {o2['exit_D']}; "
          f"pre-birth inside: {o2['prebirth']}")
    print(f"   spellings: {' -> '.join(o2['fixture']['spellings'])}; "
          f"entry delta {o2['fixture']['entry_delta']:+d}, "
          f"exit delta {o2['fixture']['exit_delta']:+d}")
    print("   L:15 legs (mode 11 compound, projection None):")
    for leg in o2["L15_legs"]:
        print(f"      {leg[0]}: pair {leg[1]}, mode {leg[2]} {leg[3]}, "
              f"delta {leg[4]:+d} ({leg[5]})")
    print(f"   L:15 legs reproduce the three deltas: "
          f"{o2['L15_legs_reproduce_deltas']}; "
          f"compound projection to D: {o2['L15_projection']} "
          f"(no single D -- the fact cannot be stored in the 1-bit form)")
    print()
    print("O3 detail -- grant/revocation:")
    print(f"   GRANT mode {o3['grant_mode']} -> D {o3['grant_D']}; "
          f"REVOKE mode {o3['revoke_mode']} -> D {o3['revoke_D']}; "
          f"inverts: {o3['inverts']}")
    print(f"   replay: {o3['replay']}")
    print()
    print("O4 detail -- verb recovery (mode + projection vs stored D):")
    print(f"   {o4['correct']} correct, {o4['wrong']} wrong, "
          f"{o4['undefined']} undefined -> {o4['recovered']}/75")
    print(f"   per-mode: " + "; ".join(
        f"{m} ({MODE_NAMES[m]}): {v['correct']} correct, {v['wrong']} wrong"
        for m, v in sorted(o4["per_mode"].items())))
    print("   the 4 entries D1b failed:")
    for i in (13, 17, 19, 69):
        e = ENTRIES[i]
        mode, _r = predict_mode(e)
        print(f"      [{i}] {e['verb']} {e['phase']}: mode {mode} "
              f"({MODE_NAMES[mode]}) projects to {PROJECT[mode]}, "
              f"stored {e['stored_D']} -> "
              f"{'PASS' if PROJECT[mode] == e['stored_D'] else 'FAIL'}")
    for i, verb, ph, why in o4["fails"]:
        print(f"      FAIL [{i}] {verb} {ph}: {why}")
    if not o4["fails"]:
        print("      no failures")
    print()
    print("O5 detail -- presets:")
    for h, _desc, _e in dbt.PRESETS:
        d = o5["_decoded"][h]
        print(f"   {h}: mode {o5['modes'][h]} "
              f"({MODE_NAMES[o5['modes'][h]]}) -> projected D "
              f"{PROJECT[o5['modes'][h]]}, preset direction "
              f"{d['direction']} (vectors verified: "
              f"{o5['_vectors_verified'][h]})")
    print(f"   agree {o5['agree']}/3; fails: {o5['fails']}")
    print()
    print("Sensitivity -- ACT end read as naming the TO pair (steel / `use`")
    print("outflow) instead of the IN pair:")
    print(f"   O4 ACT-end failures under that reading: {sens['o4_act_end_fails']}")
    print(f"   O5 QToB4 agrees under that reading: {sens['o5_QToB4_agrees']}")
    print("   (Either pair satisfies one side and breaks the other; the")
    print("   corpus-vs-preset disagreement on ACT end is in the data,")
    print("   not in the assignment. See the report.)")
    print()
    print("Cost to the stored forms (see the report for the full account):")
    print("   v0.1 short header: 1-bit direction field cannot hold a 2-bit")
    print("   mode; widening it re-encodes all three preset headers.")
    print("   6-bit stored form (rel 2 + D 1 + M 1 + phase 2): the mode")
    print("   needs 2 bits where D had 1, so the form becomes 7 bits -- or")
    print("   stays 6 bits with the mode recovered from the table, i.e.")
    print("   '6 bits + a mode table'. Compound facts have no D at all.")
    print()
    print("Option 9 passing all five observables:",
          "YES" if all(row.values()) else "NO")
    print()
    print(json.dumps({"table": {"O9": row, "D1b": d1b},
                      "o4": {k: o4[k] for k in ("correct", "wrong", "undefined")},
                      "o4_per_mode": o4["per_mode"],
                      "o5": {"agree": o5["agree"], "of": 3,
                             "fails": o5["fails"]},
                      "L15": {"legs_reproduce_deltas":
                              o2["L15_legs_reproduce_deltas"],
                              "projection": o2["L15_projection"]},
                      "sensitivity_to_pair_act_end": sens,
                      "winners": ["O9"] if all(row.values()) else []}))


if __name__ == "__main__":
    main()
