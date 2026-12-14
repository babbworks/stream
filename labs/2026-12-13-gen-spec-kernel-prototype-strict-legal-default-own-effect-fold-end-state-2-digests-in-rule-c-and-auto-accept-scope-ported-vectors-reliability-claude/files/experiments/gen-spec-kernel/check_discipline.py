"""The check discipline (design/sessions/2026-12-13-check-discipline.md) applied to this lab's Legal patch, MEASURED.

Standard library only. Run from the repo root: python3 -I experiments/gen-spec-kernel/check_discipline.py [--json] [--md]

The rule: statement-first checks. A SHIPPED kernel check traces a pure statement (design/synthesis/statements.csv) and a decision id; no statement means lab only. A
shipped test traces a statement, names its counterexample and kills a mutation of the rule. A new check states its cost (checks per act, bytes, state) and what it removes.
Core Legal clauses are frozen: a change needs a declared break and a statement amendment. Lab probes never ship; conformance vectors ship frozen.

For each new or stricter check of the patch (INVENTORY below) this switches the check OFF (a named mutation) and measures:
  * which frozen vectors (the 52 ported and the new ones) FAIL: a check no vector kills has no named counterexample;
  * how many probe and corpus rows change verdict or bucket (the generated counterexamples);
  * the cost: the difference in authority-check calls, grants examined, effect operations, coordinate lookups and scope comparisons per act;
  * what it makes redundant (SUBSUME: three coordinate-only refusals of event_for replaced by one table keyed by the phase laws, equal verdicts and rules?).
Then each check is joined to its statement (id, marker, falsifier read from the tracker) and decision, and given a verdict: ship-candidate or LAB-ONLY with every reason.
A check is a ship-candidate only if ALL hold: a statement marked adopted or adopted-in-part whose falsifier names the case; a decision id; at least one frozen vector kills its
mutation; a generated counterexample or an exhaustive probe; cost stated. Nothing here ships: this is the audit, not an adoption.
"""
import collections
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import gen_legal as gl  # noqa: E402
import gen_kernel as gk  # noqa: E402
import run_vectors as rv  # noqa: E402
import strict_report as sr  # noqa: E402
import reliability as rel  # noqa: E402

STATEMENTS = ROOT / "design/synthesis/statements.csv"
VECTOR_FILES = rv.FILES


def statement(sid):
    with STATEMENTS.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["statement_id"] == sid:
                return {"id": sid, "marker": r["marker"], "statement": r["statement"], "falsifier": r["test_or_falsifier"], "group": r["group"]}
    raise KeyError(sid)


# name: (kind, what the mutation does, statements, decisions, counterexample tests named, needs, state/bytes)
INVENTORY = [
    {"check": "sample may cite a terminal item (relaxation of a core clause)", "mutation": "sample-terminal", "kind": "Legal clause 3 (relaxation)",
     "statements": ["STMT-041"], "decisions": ["d-097"], "named": ["new/S02"], "generated": "probes: terminal_candidate (sample on a closed item)",
     "needs": "declared row 8.3-r5b (proposed, PR 121) + statement amendment (STMT-041 falsifier already names terminal)",
     "state_bytes": "no state, no bytes; 64 probe rows flip from refused to legal"},
    {"check": "strict coordinates: a pending sample (M=1) is refused", "mutation": "strict:pending-sample", "kind": "Legal clause 3 (stricter)",
     "statements": ["STMT-041", "STMT-061"], "decisions": ["d-097"], "named": ["new/S04"], "generated": "probes: pending_sample / pending_same_candidate",
     "needs": "declared row LEGAL-GAP-1 (proposed) + amendment: STMT-041/061 say a sample changes nothing and creates no reserve; none says it is refused",
     "state_bytes": "none; one set lookup per act on an 11-row table derived from the phase laws"},
    {"check": "strict coordinates: a begin-phase settlement is refused", "mutation": "strict:begin-settle", "kind": "Legal clause 3 (stricter)",
     "statements": ["STMT-043"], "decisions": ["d-097"], "named": ["new/S06"], "generated": "probes: pending_settle in the begin phase",
     "needs": "declared row LEGAL-GAP-2 (proposed); alpha 8.3 r2 already declared",
     "state_bytes": "none; the same set lookup"},
    {"check": "strict coordinates: the end of a pending begin with M=1 and D=1 (a pending reversal) is refused", "mutation": "strict:pending-reversal", "kind": "Legal clause 3 (stricter)",
     "statements": ["STMT-045"], "decisions": ["d-097"], "named": ["new/S08"], "generated": "probes: pending_reverse end",
     "needs": "declared row LEGAL-GAP-3 (proposed); STMT-045's falsifier is 'M1D1 matrix never accepts'",
     "state_bytes": "none; the same set lookup"},
    {"check": "strict coordinates: a begin-phase undo (the reversal interval) is refused", "mutation": "strict:reversal-interval", "kind": "Legal clause 3 (stricter)",
     "statements": ["STMT-044"], "decisions": ["d-097"], "named": ["new/S07"], "generated": "probes: establishment_candidate begin undo",
     "conflict": "alpha 8.3 r3 ALLOWS undo as 'instant or a reversal interval'; the eight phase laws omit the interval only by stipulation P4, so this refuses a shape the text allows: an open design question, not a gap",
     "needs": "owner decision: model the reversal interval or refuse it (declared row LEGAL-GAP-3 would need alpha 8.3 r3 amended)",
     "state_bytes": "none; the same set lookup"},
    {"check": "auto-acceptance scope match (counterparty, kind, boundary)", "mutation": "scope-match", "kind": "Legal clause 4 (new)",
     "statements": ["STMT-241"], "decisions": ["d-112", "d-110"], "named": ["new/A02", "new/A03", "new/A04"], "generated": "vector A07: all 27 combinations of counterparty, kind and boundary, outcome derived from the rule",
     "needs": "a statement for scoped consent: STMT-241 says a grant carries scope, from an outside comparison, and does not name counterparty, kind or boundary",
     "state_bytes": "state: a scope of three register ids per scoped grant; bytes: wire form not designed"},
    {"check": "an auto-acceptance grant is bounded by uses or validity", "mutation": "auto-accept-bounded", "kind": "Legal clause 4 (new)",
     "statements": [], "decisions": ["d-112"], "named": ["new/A05"], "generated": "none (a scoped grant has two bounds, uses and validity; validity needs the clock)",
     "needs": "a statement: none says an auto-acceptance grant is never unbounded (STMT-051 bounds a child by its granter, not a root grant)",
     "state_bytes": "none"},
    {"check": "in-rule C: standing over BOTH boundary and member", "mutation": "in-rule-C", "new": False, "kind": "Legal clause 4 (adopted d-110; already in Legal since PR 107, not new in this patch)",
     "statements": [], "decisions": ["d-110"], "named": ["new/C01", "new/C02", "new/C03"], "generated": "the 36-situation matrix of the in-rule lab",
     "needs": "a statement: the tracker has none for admission standing (STMT-355 is a different, not-adopted admission-gate statement)",
     "state_bytes": "none; retargeted, one extra authority-check call on a committed in act"},
    {"check": "a grant's use is consumed by the completing act only", "mutation": "uses-at-completion", "kind": "effect fold rule",
     "statements": ["STMT-052"], "decisions": ["d-096"], "named": ["new/U01a", "new/U01b"], "generated": "the vectors are one per phase (the statement's own falsifier: exhaustion at each phase)",
     "needs": "declared row alpha 6.3 (FND-024) already in the register",
     "state_bytes": "none; removes a decrement at begin and sample"},
    {"check": "a sample citing a pending item changes nothing", "mutation": "sample-no-transition", "kind": "effect fold rule",
     "statements": ["STMT-041"], "decisions": ["d-097"], "named": ["new/S01"], "generated": "effect audit: 931 agree, 32 differ (v0.1c settles)",
     "needs": "declared row 8.3-r4b (proposed)",
     "state_bytes": "none"},
    {"check": "an entry commits atomically (copy then one assignment)", "mutation": "atomic-commit", "kind": "kernel structure",
     "statements": ["STMT-011", "STMT-287"], "decisions": ["d-094"], "named": [], "generated": "R1: a fault before every operation of every accepted entry (the count is in reliability.py R1)",
     "needs": "none (kernel structure; no clause changes)",
     "state_bytes": "state: a full copy of the derived state per act (O(state)); a journal of the operations would be O(operations)"},
    {"check": "a batch is all-or-nothing", "mutation": "batch-atomic", "new": False, "kind": "kernel structure (v0.1c already does it; not new in this patch)",
     "statements": ["STMT-271"], "decisions": ["d-094"], "named": ["ported/KB01"], "generated": "none",
     "needs": "none",
     "state_bytes": "state: a copy of the whole kernel per batch"},
]


# core clauses are FROZEN: these two mutations are used only to find new vectors that duplicate ported ones, never to add a check
CORE = [("f-check", "the stored F bit is compared with the derivation (STMT-014)"), ("uses-never", "a grant's use is never consumed (STMT-052)")]


# the word a statement's FALSIFIER must contain to count as naming the case (read from the tracker; a generic statement does not make a check traceable)
KEYWORD = {"sample-terminal": "terminal", "strict:pending-sample": "pending sample", "strict:begin-settle": "settlement", "strict:pending-reversal": "m1d1",
           "strict:reversal-interval": "begin/sample undo", "scope-match": "counterparty", "auto-accept-bounded": "unbounded", "in-rule-C": "admi",
           "uses-at-completion": "exhaustion", "sample-no-transition": "pending", "atomic-commit": "half-apply", "batch-atomic": "all-or-nothing"}


class Mutation:
    def __init__(self, name):
        self.name = name

    def __enter__(self):
        self.saved = (gl.SAMPLE_ON_TERMINAL, gl.IN_VARIANT, set(gl.DISABLED))
        if self.name == "sample-terminal":
            gl.SAMPLE_ON_TERMINAL = False
        elif self.name == "in-rule-C":
            gl.IN_VARIANT = "A"
        elif self.name:
            gl.DISABLED.add(self.name)

    def __exit__(self, *exc):
        gl.SAMPLE_ON_TERMINAL, gl.IN_VARIANT = self.saved[0], self.saved[1]
        gl.DISABLED.clear()
        gl.DISABLED.update(self.saved[2])


def load_vectors():
    out = []
    for f in VECTOR_FILES:
        for line in (HERE / f).read_text(encoding="utf-8").splitlines():
            out.append(json.loads(line))
    return out


GENERATED_VECTORS = {"new/A07", "new/U01a", "new/U01b"}      # vectors whose steps are generated from a rule or one per phase, not hand-picked cases


def vector_kills(vecs):
    return sorted(v["id"] for v in vecs if rv.check(v))


def vector_steps(vecs):
    """For each vector, the number of entries whose replay differs from the frozen verdict (a measure of how many generated cases a mutation breaks)."""
    out = {}
    for v in vecs:
        n = sum(1 for p in rv.check(v) if p.startswith("entry"))
        if n:
            out[v["id"]] = n
    return out


def totals(vecs):
    """Sum of the counters over a replay of every vector (the cost of the checks that ran)."""
    c = collections.Counter()
    acts = 0
    for v in vecs:
        k = gk.GenKernel()
        by_pos = {e["pos"]: e for e in v["entries"]}
        batch_of = {p: (m, ps) for m, ps in v.get("batches", []) for p in ps}
        done = set()
        for e in v["entries"]:
            if e["pos"] in done:
                continue
            if e["pos"] in batch_of:
                m, ps = batch_of[e["pos"]]
                k.submit_batch([by_pos[p] for p in ps], m)
                done.update(ps)
                continue
            vd = k.submit(e)
            done.add(e["pos"])
            if vd.modelled:
                acts += 1
                for name, n in k.checks.get(e["pos"], {}).items():
                    c[name] += n
    return c, acts


def row_signature(rows):
    return [(r["bucket"], r["legal"], r.get("clause"), r.get("declared_as")) for r in rows]


def corpus_rows():
    sets, log = sr.run_mode(True)
    rows = {n: row_signature(sets[n]) for n in ("vectors", "probes", "corpora")}
    rows["effect rows"] = sum(1 for x in log if x["effect_changed"])           # logged entries where the prototype's effect section differs from v0.1c's
    return rows


def diff_rows(base, mut):
    out = {}
    for n in ("vectors", "probes", "corpora"):
        changed = [i for i, (a, b) in enumerate(zip(base[n], mut[n])) if a != b]
        flips = [i for i in changed if base[n][i][1] != mut[n][i][1]]
        out[n] = {"rows changed": len(changed), "verdict flips (legal/illegal/unmodelled)": len(flips)}
    out["effect rows that change (against v0.1c)"] = abs(mut["effect rows"] - base["effect rows"])
    return out


def measure():
    vecs = load_vectors()
    base_rows = corpus_rows()
    base_cost, base_acts = totals(vecs)
    base_fail = vector_kills(vecs)
    results = {"baseline": {"vectors failing unmutated": base_fail, "acts costed": base_acts, "counters": dict(base_cost)}, "checks": []}
    for item in INVENTORY:
        name = item["mutation"]
        with Mutation(name):
            fails = vector_kills(vecs)
            step_counts = vector_steps(vecs)
            cost, acts = totals(vecs)
            if name in ("atomic-commit", "batch-atomic"):
                rows = None
                r1 = rel.r1_crash(vecs) if name == "atomic-commit" else None
            else:
                rows = diff_rows(base_rows, corpus_rows())
                r1 = None
        killed = sorted(set(fails) - set(base_fail))
        delta = {k: round((base_cost[k] - cost[k]) / max(base_acts, 1), 4) for k in ("g_holds_calls", "grants_examined", "ops", "coordinate_lookups", "scope_comparisons")}
        res = {**item, "generated-vector steps that change when it is off": sum(n for vid, n in step_counts.items() if vid in GENERATED_VECTORS),
               "vectors that fail when the check is off": killed, "probe and corpus rows that change when it is off": rows,
               "R1 fault points that leave a visible change when it is off": (r1["pairs where a fault left any visible change or did not raise"] if r1 else None),
               "cost per act (check on minus check off)": delta}
        results["checks"].append(res)
    results["core"] = []
    for name, what in CORE:
        with Mutation(name):
            results["core"].append({"mutation": name, "what": what, "vectors that fail when it is off": sorted(set(vector_kills(vecs)) - set(base_fail))})
    # redundancy: three coordinate-only refusals replaced by one table
    gl.SUBSUME_BRANCHES = True
    try:
        sub_rows = corpus_rows()
        sub_fails = vector_kills(vecs)
    finally:
        gl.SUBSUME_BRANCHES = False
    results["subsume"] = {"what": "event_for's refusals 8.3-r6 (retire outside instant), 8.3-r3 (sample D=1), 8.1 (undo cites nothing) replaced by coordinate_rule(): one table keyed by the phase laws",
                          "rows that change": diff_rows(base_rows, sub_rows), "vectors that fail": sorted(set(sub_fails) - set(base_fail))}
    return results


def verdict(res):
    why = []
    sts = [statement(s) for s in res["statements"]]
    if not sts:
        why.append("no pure statement")
    else:
        if not any(s["marker"] in ("adopted", "adopted-in-part") for s in sts):
            why.append("only candidate statements: " + ", ".join(f"{s['id']} ({s['marker']})" for s in sts))
        elif not any(s["marker"] in ("adopted", "adopted-in-part") and KEYWORD[res["mutation"]] in (s["falsifier"] + " " + s["statement"]).lower() for s in sts):
            why.append(f"no adopted statement's falsifier names the case (looked for '{KEYWORD[res['mutation']]}' in " + ", ".join(s["id"] for s in sts) + ")")
    if not res["decisions"]:
        why.append("no decision id")
    if not res["vectors that fail when the check is off"] and not res["R1 fault points that leave a visible change when it is off"]:
        why.append("no frozen vector (or fault test) kills its mutation")
    rows = res["probe and corpus rows that change when it is off"]
    generated = res["generated"] and not res["generated"].startswith("none")
    moved = 0 if rows is None else sum(v["rows changed"] for k, v in rows.items() if k in ("vectors", "probes", "corpora")) + rows.get("effect rows that change (against v0.1c)", 0)
    gsteps = res.get("generated-vector steps that change when it is off", 0)
    if not generated:
        why.append("no generated counterexample")
    elif rows is not None and not moved and not gsteps and not res["R1 fault points that leave a visible change when it is off"]:
        why.append("its mutation changes no probe, corpus row or generated-vector step")
    if res.get("conflict"):
        why.append("CONFLICT: " + res["conflict"])
    if res.get("new") is False:
        why.append("note: not new in this patch (" + res["kind"] + "); listed so the gap is visible")
    if res["mutation"] == "atomic-commit":
        why.append("note: ship the PROPERTY (atomic commit); this implementation copies the whole derived state per act, O(state): a patch, to be replaced by a journal of the operations")
    pass
    if res["needs"] and not res["needs"].startswith("none"):
        why.append("needs: " + res["needs"])
    blockers = [w for w in why if not w.startswith(("needs:", "note:"))]
    return ("SHIPPABLE AFTER THE GATE (declared break and statement amendment)" if not blockers else "LAB-ONLY"), why


REMOVED = {
    "strict:pending-sample": "the general rule 'no phase law admits this coordinate' (STMT-112, candidate) is kept as DENY BY DEFAULT (security review): it changes 0 measured rows, but absence of a row is no proof; strict_case() only names which mutation switches a case off",
    "strict:begin-settle": "with the table (subsume): event_for's 8.3-r6, 8.3-r3 and 8.1 coordinate refusals are redundant (0 rows change)",
    "strict:reversal-interval": "as above",
}


def table(results):
    rows = []
    for res in results["checks"]:
        v, why = verdict(res)
        rows.append({"check": res["check"], "kind": res["kind"], "mutation": res["mutation"],
                     "statement": "; ".join(f"{s['id']} ({s['marker']})" for s in map(statement, res["statements"])) or "NONE",
                     "decision": ", ".join(res["decisions"]) or "NONE",
                     "counterexample tests": ", ".join(res["vectors that fail when the check is off"]) or "NONE kills it",
                     "generated counterexamples (rows that change when off)": (res.get("R1 fault points that leave a visible change when it is off") if res["probe and corpus rows that change when it is off"] is None else
                                                                                 sum(v["rows changed"] for k, v in res["probe and corpus rows that change when it is off"].items() if k in ("vectors", "probes", "corpora"))
                                                                                 + res["probe and corpus rows that change when it is off"].get("effect rows that change (against v0.1c)", 0)
                                                                                 + res.get("generated-vector steps that change when it is off", 0)),
                     "cost per act": res["cost per act (check on minus check off)"], "state and bytes": res["state_bytes"],
                     "removed or redundant": REMOVED.get(res["mutation"], "nothing removed"),
                     "verdict": v, "reasons": why})
    return rows


def to_markdown(rows, results):
    """The table asked for in the PR: each new or stricter check, its statement, decision, counterexample test, cost and what it removes."""
    lines = ["| check | statement | decision | counterexample test (kills the mutation) | generated rows that change | cost per act (on minus off) | removed or redundant | verdict |", "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        cost = ", ".join(f"{k} {v}" for k, v in r["cost per act"].items() if v) or "0 on every counter"
        g = "not applicable" if r["generated counterexamples (rows that change when off)"] is None else r["generated counterexamples (rows that change when off)"]
        lines.append(f"| {r['check']} | {r['statement']} | {r['decision']} | {r['counterexample tests']} | {g} | {cost} | {r['removed or redundant']} | **{r['verdict']}** |")
    sub = results["subsume"]
    changed = sum(v["rows changed"] for k, v in sub["rows that change"].items() if k in ("vectors", "probes", "corpora")) + sub["rows that change"].get("effect rows that change (against v0.1c)", 0)
    lines += ["", f"Subsume test: {sub['what']}: rows that change {changed}, vectors that fail {sub['vectors that fail']}."]
    return "\n".join(lines)


if __name__ == "__main__":
    if "--render" in sys.argv:                    # re-format a saved measurement without the ten-minute run
        results = json.loads(Path(sys.argv[sys.argv.index("--render") + 1]).read_text(encoding="utf-8"))
        print(to_markdown(table(results), results)); raise SystemExit(0)
    results = measure()
    if "--save" in sys.argv:                      # checkpoint the raw measurements BEFORE any formatting: a late bug must not lose a ten-minute run
        Path(sys.argv[sys.argv.index("--save") + 1]).write_text(json.dumps(results, indent=1, default=str), encoding="utf-8")
    rows = table(results)
    out = {"measurements": results, "table": rows, "markdown": to_markdown(rows, results)}
    if "--json" in sys.argv:
        print(json.dumps(out, indent=1, default=str))
    else:
        for r in rows:
            print(f"\n{r['verdict']}: {r['check']}\n  statement {r['statement']} | decision {r['decision']}\n  kills: {r['counterexample tests']} | generated rows {r['generated counterexamples (rows that change when off)']}\n  cost {r['cost per act']}\n  reasons: {r['reasons']}")
        print("\nsubsume:", json.dumps(results["subsume"]))
