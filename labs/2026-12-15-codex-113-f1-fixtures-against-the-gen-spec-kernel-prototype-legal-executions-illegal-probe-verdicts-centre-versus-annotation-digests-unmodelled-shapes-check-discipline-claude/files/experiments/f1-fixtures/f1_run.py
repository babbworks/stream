#!/usr/bin/env python3
"""Codex PR 113's F1 sector fixtures replayed on the PR 128 gen-spec prototype.

Standard library only. Run from the lab root:  python3 -I -B experiments/f1-fixtures/f1_run.py [--json]

WHAT THIS IS. Codex's fixtures are synthetic PRICING fixtures (its README: "not demonstrated legal Stream traces"). Their entries are proxy records
(op selector, board path, varint-tagged fields), not decoded gen-spec entries, so nothing here is a replay of a wire log. This script does the one honest
thing it can: it TRANSLATES each fixture entry to the closest decoded-entry shape the prototype models, or says why it cannot (unmodelled), runs the
translated entries on the prototype, and reports verdicts and the four end-state/2 digests. Every translation rule is written in TRANSLATION below; a
verdict is only as good as its rule. Registration is not adoption. Nothing here is adopted; the prototype's clause core is the Legal() lab's, not independent
evidence that the clauses are right.

Pinned input: PR 113 head commit CODEX_COMMIT (git archive of the f1f2-encoding experiment). Prototype: the PR 128 modules copied beside this file.
"""
import collections
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_kernel as gk  # noqa: E402
import gen_legal as gl  # noqa: E402
import vectors_new as vn  # noqa: E402
from vectors_new import cell  # noqa: E402

CODEX_COMMIT = "249f448c554fd0bebf003db7c03dd6a8a918d027"
CODEX_DIR = "labs/2026-12-13-f1f2-encoding-and-lifecycle-pricing-codex/files/experiments/f1f2-encoding"
FORMS = ("centre", "alpha-separate", "alpha-inline")
SCENARIOS = {"S1-manufacturing": ("manufacture", 4), "S2-research": ("research", 5), "S3-settlement": ("settlement", 4)}

# ---- how each fixture operation is read ------------------------------------------------------------------------------------------------------------------
# (a stipulation of THIS lab, not a Stream rule; the reason is what the report prints for an unmodelled shape)
TRANSLATION = {
    "initiate": ("unmodelled", "board opening with purpose, reason, horizon, pace and mode: the prototype has no board or F2 metadata fact"),
    "alpha": ("unmodelled", "bare alpha opening of a board: no board fact in the prototype"),
    "annotate": ("unmodelled", "separate F2 annotation of a board: no annotation fact in the prototype"),
    "grant": ("unmodelled", "a grant by scope ordinals (child, parent): the prototype's grants carry counterparty, kind and boundary scope, not ordinals"),
    "contact": ("unmodelled", "recorded counterparty contact: no contact fact"),
    "observe": ("unmodelled", "a reading or a reported observation (F=1 with a source): not built as a shape here; only the F stored-and-checked vectors exist"),
    "promote": ("unmodelled", "promotion of a reported item across strata: deferred in the prototype"),
    "hold": ("unmodelled", "quality hold: no hold fact"),
    "suspend": ("unmodelled", "suspension: the prototype has no clock, horizon or suspension"),
    "resume": ("unmodelled", "resume: no clock or horizon"),
    "close_offer": ("unmodelled", "closure offer: no closure semantics in gen-spec-1 or the prototype"),
    "act": ("unmodelled", "relationship-spawning act: no relationship fact"),
    "cite": ("unmodelled", "citation of a correction genealogy: no genealogy fact"),
    "balance": ("unmodelled", "a balance check is a read, not an entry"),
    "reserve": ("modelled", "a pending transfer (M=1) holding the amount as reserve"),
    "begin": ("modelled", "a begin-phase transfer act of one unit (the fixture carries no amount; one unit is invented)"),
    "sample": ("modelled", "a sample of one unit: citing the begin of the same batch if one is open, otherwise a bare sample"),
    "finish": ("modelled", "an end-phase act citing the open begin; with no open begin it is a bare end"),
    "transfer": ("modelled", "an instant transfer: into the source book when the event name says 'place', otherwise out of it"),
    "reverse": ("modelled", "an undo (D=1) of the latest outflow to the same board"),
}


def load_codex():
    """Extract the pinned PR 113 experiment into a temp dir (kept for the process) and import corpus and pricing from it."""
    tmp = Path(tempfile.mkdtemp(prefix="f1fixtures-"))
    root = subprocess.run(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
    tar = subprocess.run(["git", "-C", root, "archive", CODEX_COMMIT, CODEX_DIR], capture_output=True, check=True).stdout
    subprocess.run(["tar", "-x", "-C", str(tmp)], input=tar, check=True)
    d = tmp / CODEX_DIR
    sys.path.insert(0, str(d))
    import corpus  # noqa: E402
    import pricing  # noqa: E402
    sums = {n: hashlib.sha256((d / n).read_bytes()).hexdigest()[:16] for n in ("corpus.py", "pricing.py")}
    return corpus, pricing, sums


def fixture_entries(corpus, pricing, scen):
    """The decoded proxy entries of a scenario under each form, with the fixture's own event names."""
    fn, boards = SCENARIOS[scen]
    events = getattr(corpus, fn)()
    out = {}
    for form in FORMS:
        built = corpus.build(form, boards, events)
        recs = [pricing.decode(bytes.fromhex(h)) for h in built["hex"]]
        assert len(recs) == len(built["act_names"])
        out[form] = [(name, rec) for name, rec in zip(built["act_names"], recs)]
    return out


# ---- the translator ---------------------------------------------------------------------------------------------------------------------------------------
class Translator:
    """Turns proxy entries into decoded gen-spec entries one at a time, tracking the books it needs. Produces rows: fixture entry, shape, entry or None."""

    def __init__(self, stand_in_unmodelled=False, keep_positions=False):
        self.s = vn.Scn("F1", "f1", [])
        self.stand_in = stand_in_unmodelled      # submit a known-unmodelled shape at an unmodelled event's place, so the kernel shows its taint
        self.keep = keep_positions               # leave a position gap for each dropped entry, so positions equal the fixture's (annotation entries occupy positions)
        self.rows = []
        self.source = self.unit = None
        self.out_books = {}                       # board -> destination book register (born on first outflow)
        self.last_out = {}                        # board -> position of the latest outflow
        self.open_begin = None                    # (position, destination) of the open begin
        self.fixture_pos = 0

    def _fund(self, name, amount, invented=False):
        if self.source is None:
            book, unit, pos = self.s.fund("translator: fund the source book" if invented else name)
            self.source, self.unit = book, unit
            if amount > 1:
                pos = len(self.s.entries) + 1
                self._add_inflow(name, amount - 1)
            return pos
        return self._add_inflow(name, amount)

    def _add_inflow(self, name, amount):
        pos = len(self.s.entries) + 1
        slots = {"s": {"id": f"{pos}.0.s", "reg": self.s.reg(), "kind": vn.OUTSIDE}, "o": {"reg": self.source}, "k": {"reg": self.unit}, "m": {"steps": amount}}
        return self.s.add("ok", name, cell(0, 0, 0, 3, 0, 0), "sokm", slots, extras={"step": 2})

    def _ensure_source(self, quantity=1000):
        if self.source is None:
            book, unit, _ = self.s.fund("translator: initial funding the fixture does not contain (invented, 1000 units)")
            self.source, self.unit = book, unit
            self.rows[-1:] = self.rows[-1:]       # no fixture row: it is a translator addition, counted separately
            self.added = getattr(self, "added", 0) + 1

    def _outflow(self, name, board, q, M=0, phase="instant", links=None, o_reg=None):
        dest = self.out_books.get(board) if o_reg is None else o_reg
        pos, dreg = self.s.transfer(self.source, self.unit, "ok", name, M=M, phase=phase, links=links, q=q, o_reg=dest)
        self.out_books.setdefault(board, dreg)
        return pos

    def add(self, name, entry):
        self.fixture_pos += 1
        op = entry.op
        kind, why = TRANSLATION[op]
        board = tuple(entry.board)
        quantity = dict(entry.fields).get(22)
        pos_before = len(self.s.entries)
        row = {"fixture_pos": self.fixture_pos, "name": name, "op": op, "board": list(board), "kind": kind, "why": why, "gen_pos": None}
        if kind == "unmodelled":
            if self.keep:
                self.s.entries.append(None)
                self.s.intent.append(("gap", name))
            if self.stand_in:
                row["gen_pos"] = len(self.s.entries) + 1
                self._stand_in(name)
            self.rows.append(row)
            return
        self._ensure_source()
        pos_before = len(self.s.entries)
        if op == "transfer":
            if name.endswith("place escrow") or "place" in name:
                row["gen_pos"] = self._add_inflow(name, quantity or 1)
            else:
                row["gen_pos"] = self._outflow(name, board, quantity or 1)
                self.last_out[board] = row["gen_pos"]
        elif op == "reserve":
            row["gen_pos"] = self._outflow(name, ("reserve",), quantity or 1, M=1)
        elif op == "begin":
            pos = self._outflow(name, ("work",), 1, M=0, phase="begin")
            self.open_begin = (pos, self.out_books[("work",)])
            row["gen_pos"] = pos
        elif op == "sample":
            if self.open_begin:
                pos, dest = self.open_begin
                row["gen_pos"] = self._outflow(name, ("work",), 1, phase="sample", links=self.s.cites(pos), o_reg=dest)
            else:
                row["gen_pos"] = self._outflow(name, ("reading",), 1, phase="sample")
        elif op == "finish":
            if self.open_begin:
                pos, dest = self.open_begin
                row["gen_pos"] = self._outflow(name, ("work",), 1, phase="end", links=self.s.cites(pos), o_reg=dest)
                self.open_begin = None
            else:
                row["gen_pos"] = self._outflow(name, ("bare-end",), 1, phase="end")
        elif op == "reverse":
            target = self.last_out.get(board)
            if target is None:
                row["kind"], row["why"] = "unmodelled", "an undo whose target outflow was never translated"
            else:
                p = len(self.s.entries) + 1
                self.s.add("ok", name, cell(0, 0, 0, 3, 1, 0), "sokm", {"s": {"reg": self.source}, "o": {"reg": self.out_books[board]}, "k": {"reg": self.unit}, "m": {"steps": quantity or 1}}, links=self.s.cites(target))
                row["gen_pos"] = p
        self.rows.append(row)

    def _stand_in(self, name):
        """A shape the prototype is known not to model (a bare end with nothing to cite): used only to show how its taint spreads."""
        self._ensure_source()
        self.s.add("ok", f"stand-in for the unmodelled {name}", cell(0, 0, 0, 3, 0, 0), "sokm", {"s": {"reg": self.source}, "o": {"reg": self.source}, "k": {"reg": self.unit}, "m": {"steps": 1}}, phase="end")


def run_entries(entries):
    """Submit entries on a fresh kernel; None entries (position gaps) are skipped. Returns the kernel and verdicts by position."""
    k = gk.GenKernel()
    verdicts = {}
    for e in entries:
        if e is not None:
            verdicts[e["pos"]] = k.submit(e)
    return k, verdicts


def outcome(v):
    return "not modelled" if not v.modelled else ("ok" if v.accepted else f"refused:{v.clause}")


def run_fixture(scen, form, entries, stand_in=False, keep=False):
    t = Translator(stand_in_unmodelled=stand_in, keep_positions=keep)
    for name, e in entries:
        t.add(name, e)
    s = t.s
    if keep:
        # position gaps: renumber nothing; the kernel receives the entries with the positions they were authored at
        pass
    k, verdicts = run_entries(s.entries)
    modelled_rows = [r for r in t.rows if r["kind"] == "modelled" and r["gen_pos"] is not None]
    for r in modelled_rows:
        v = verdicts.get(r["gen_pos"])
        r["verdict"] = outcome(v) if v else "missing"
        r["clause"] = v.clause if v else None
        r["rule"] = v.rule if v else None
        r["reason"] = (v.reason or "")[:90] if v else ""
    for r in t.rows:
        if r["kind"] == "unmodelled" and r["gen_pos"] is not None:
            v = verdicts.get(r["gen_pos"])
            r["verdict"] = outcome(v) if v else "missing"
    return t, k, verdicts


def summarize(t, k, verdicts):
    c = collections.Counter(r.get("verdict", "unmodelled (dropped)") for r in t.rows)
    return {"fixture entries": len(t.rows), "kinds": dict(collections.Counter(r["kind"] for r in t.rows)), "verdicts": dict(c),
            "translator additions": getattr(t, "added", 0), "tainted_at": k.tainted, "digests": k.digests()}


# ---- illegal probes: the 17 PR 113 probes, each built as the nearest prototype scenario or marked why not ---------------------------------------------------
PROBE_LIST = [
    ("S1-manufacturing", "act after horizon expiry", "unmodelled", "no clock, horizon or expiry in the prototype"),
    ("S1-manufacturing", "resume after consuming expiry", "unmodelled", "no clock, horizon, suspension or pace"),
    ("S1-manufacturing", "sample takes reserve", "built", "P-sample-reserve"),
    ("S1-manufacturing", "reported defect moves stock without promotion", "built", "P-stratum"),
    ("S1-manufacturing", "child grant exceeds parent", "not built", "needs grant-chain authoring; the fixture's scope ordinals are not the prototype's counterparty/kind/boundary scope"),
    ("S1-manufacturing", "close parent forces child close", "unmodelled", "closure propagation is unspecified (gen-spec-1) and absent from the prototype"),
    ("S2-research", "identical retry counted twice", "unmodelled", "retry identity is an open decision (card 13); no shape"),
    ("S2-research", "rival findings merged without supremum", "unmodelled", "rivals and supremum are not modelled"),
    ("S2-research", "publish reported as enacted", "built", "P-stratum"),
    ("S2-research", "executor exceeds manifest grant", "not built", "needs grant-chain authoring, as above"),
    ("S2-research", "suspended-holding charged horizon", "unmodelled", "no clock, horizon or suspension"),
    ("S3-settlement", "transfer exceeds escrow", "built", "P-overspend"),
    ("S3-settlement", "release without condition grant", "not built", "needs grant authoring and a condition fact; conditions are unmodelled"),
    ("S3-settlement", "foreign member admitted boundary-only", "analogue", "frozen vector C01 (in-rule C, d-110)"),
    ("S3-settlement", "own member placed in foreign boundary", "analogue", "frozen vectors C01/C02 cover the foreign-owner pairing; this exact orientation is not a separate vector"),
    ("S3-settlement", "double settlement identical retry", "built", "P-double-settle (the settlement of a settled item; 'identical retry' identity is not modelled)"),
    ("S3-settlement", "negative book", "built", "P-negative"),
]


def probe_scenarios():
    """Each returns (scenario, [(label, position, expectation text)]) with the probe step LAST or labelled."""
    out = {}
    # P-overspend and P-negative: a book cannot be overdrawn, a quantity below one is refused
    s = vn.Scn("P1", "overspend", [])
    book, unit, _ = s.fund()
    p, dest = s.transfer(book, unit, "ok", "10 to a destination", q=10)
    over = len(s.entries) + 1
    s.transfer(book, unit, "refused", "an outflow of 5000 from a book holding about 990", q=5000, o_reg=dest)
    neg = len(s.entries) + 1
    s.transfer(book, unit, "refused", "an outflow of 0 (a quantity below one)", q=0, o_reg=dest)
    out["P-overspend"] = (s, {"probe": over})
    out["P-negative"] = (s, {"probe": neg})
    # P-double-settle: settle a pending item twice
    s = vn.Scn("P2", "double settlement", [])
    book, unit, _ = s.fund()
    pend, dest = s.transfer(book, unit, "ok", "a pending transfer", M=1)
    s.transfer(book, unit, "ok", "its settlement", M=0, links=s.cites(pend), o_reg=dest)
    second = len(s.entries) + 1
    s.transfer(book, unit, "refused", "a second settlement of the settled item", M=0, links=s.cites(pend), o_reg=dest)
    out["P-double-settle"] = (s, {"probe": second})
    # P-sample-reserve: a sample may not hold a reserve (M=1 sample refused); a legal sample leaves the reserve unchanged
    s = vn.Scn("P3", "sample takes reserve", [])
    book, unit, _ = s.fund()
    pend, dest = s.transfer(book, unit, "ok", "a pending transfer holds 10", M=1)
    reading = len(s.entries) + 1
    s.transfer(book, unit, "ok", "a legal sample (M=0) of it: a reading", phase="sample", links=s.cites(pend), o_reg=dest)
    take = len(s.entries) + 1
    s.transfer(book, unit, "refused", "a pending sample (M=1): a sample that would take a reserve", M=1, phase="sample", o_reg=dest)
    out["P-sample-reserve"] = (s, {"probe": take, "legal reading": reading})
    # P-stratum: a reported (F=1) act against an enacted (F=0) book
    s = vn.Scn("P4", "reported moves enacted", [])
    book, unit, _ = s.fund()
    pos = len(s.entries) + 1
    o = s.new(pos, "o", vn.BOOK)
    probe = s.add("refused", "a reported (F=1) transfer out of an enacted book", cell(1, 0, 0, 3, 0, 0), "sokm", {"s": {"reg": book}, "o": o, "k": {"reg": unit}, "m": {"steps": 1}})
    out["P-stratum"] = (s, {"probe": probe})
    # analogue: the frozen in-rule C vector C01
    for sc in vn.vectors():
        if sc.id == "C01":
            first_refused = next(i + 1 for i, (want, _) in enumerate(sc.intent) if want.startswith("refused"))
            out["C01"] = (sc, {"probe": first_refused})
    return out


def run_probes():
    res = {}
    for name, (s, marks) in probe_scenarios().items():
        k, v = run_entries(s.entries)
        res[name] = {label: {"pos": pos, "outcome": outcome(v[pos]), "clause": v[pos].clause, "rule": v[pos].rule, "reason": (v[pos].reason or "")[:80]}
                     for label, pos in marks.items()}
        res[name]["steps"] = [outcome(v[e["pos"]]) for e in s.entries]
    return res


class Mutation:
    """A named check switched off (the PR 128 check_discipline mutations)."""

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


MUTATIONS = ["sample-terminal", "strict:pending-sample", "strict:begin-settle", "strict:pending-reversal", "strict:reversal-interval", "scope-match", "auto-accept-bounded",
             "in-rule-C", "uses-at-completion", "uses-never", "sample-no-transition", "atomic-commit", "batch-atomic", "f-check"]


def signature(per_form):
    """What a mutation could change in the fixtures: every translated row's outcome and the four digests, per scenario."""
    sig = {}
    for scen, entries in per_form.items():
        t, k, v = run_fixture(scen, "centre", entries["centre"])
        sig[scen] = {"rows": [(r["fixture_pos"], r.get("verdict")) for r in t.rows], "digests": k.digests()}
    return sig


def sweep(per_form):
    base_sig, base_probe = signature(per_form), run_probes()
    out = {}
    for m in MUTATIONS:
        with Mutation(m):
            sig, probe = signature(per_form), run_probes()
        rows = sum(1 for s in sig for (a, b) in zip(sig[s]["rows"], base_sig[s]["rows"]) if a != b)
        dig = sum(1 for s in sig if sig[s]["digests"] != base_sig[s]["digests"])
        pr = [n for n in probe if probe[n] != base_probe[n]]
        out[m] = {"fixture rows whose outcome changes": rows, "scenarios whose digests change": dig, "probe scenarios whose verdict changes": pr}
    return out


def section_differences(per_form):
    """With fixture positions kept, which end-state/2 sections and keys differ between the three forms, and why."""
    import gen_digest as gd
    out = {}
    for scen, forms in per_form.items():
        sections = {f: gd.split(run_fixture(scen, f, forms[f], keep=True)[1]) for f in FORMS}
        d = {}
        for other in ("alpha-separate", "alpha-inline"):
            diff = []
            for i, name in enumerate(("history", "effect")):
                a, b = sections["centre"][i], sections[other][i]
                diff += [f"{name}.{k}" for k in a if a[k] != b[k]]
            d[f"centre vs {other}"] = diff
        out[scen] = d
    return out


def check_table(sweep_result, merged_results):
    """The PR 128 check-discipline rows, with what the F1 fixtures and probes add. This lab adds no kernel check."""
    rows = []
    by = {c["mutation"]: c for c in merged_results["checks"]}
    by.update({c["mutation"]: {"check": c["what"], "statements": [], "decisions": [], "named": c["vectors that fail when it is off"], "core": True} for c in merged_results["core"]})
    for m, w in sweep_result.items():
        c = by.get(m, {})
        rows.append({"check": c.get("check", m), "mutation": m, "statements": c.get("statements", []), "decisions": c.get("decisions", []),
                     "frozen counterexample vectors (PR 128)": c.get("named", c.get("vectors that fail when the check is off", [])),
                     "F1 fixture rows that discriminate it": w["fixture rows whose outcome changes"], "F1 probes that discriminate it": w["probe scenarios whose verdict changes"]})
    return rows


def main():
    corpus, pricing, sums = load_codex()
    report = {"codex_commit": CODEX_COMMIT, "codex_file_hashes": sums, "scenarios": {}}
    for scen in SCENARIOS:
        per_form = fixture_entries(corpus, pricing, scen)
        sc = {"entries by form": {f: len(per_form[f]) for f in FORMS}, "op counts (centre)": dict(collections.Counter(e.op for _, e in per_form["centre"]))}
        # 1. as written: stand-ins for unmodelled entries, so the kernel shows its taint
        sc["as written (stand-in at every unmodelled entry)"] = {f: summarize(*run_fixture(scen, f, per_form[f], stand_in=True)) for f in FORMS}
        # 2. projection: unmodelled entries dropped, modelled ones renumbered contiguously
        proj = {f: run_fixture(scen, f, per_form[f]) for f in FORMS}
        sc["projection (unmodelled entries dropped)"] = {f: summarize(*proj[f]) for f in FORMS}
        sc["projection rows (centre)"] = [{k: r.get(k) for k in ("fixture_pos", "name", "op", "kind", "verdict", "clause", "rule", "reason", "why")} for r in proj["centre"][0].rows]
        # 3. projection with positions kept (annotation entries occupy their positions)
        kept = {f: run_fixture(scen, f, per_form[f], keep=True) for f in FORMS}
        sc["projection, fixture positions kept (gaps)"] = {f: summarize(*kept[f]) for f in FORMS}
        report["scenarios"][scen] = sc
    per_form = {scen: fixture_entries(corpus, pricing, scen) for scen in SCENARIOS}
    report["probe list"] = [{"scenario": a, "probe": b, "kind": c, "how": d} for a, b, c, d in PROBE_LIST]
    report["probe verdicts"] = run_probes()
    report["mutation sweep"] = sweep(per_form)
    report["end-state/2 section differences (fixture positions kept)"] = section_differences(per_form)
    root = subprocess.run(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
    merged = json.loads((Path(root) / "labs/2026-12-13-gen-spec-kernel-prototype-strict-legal-default-own-effect-fold-end-state-2-digests-in-rule-c-and-auto-accept-scope-ported-vectors-reliability-claude/files/experiments/gen-spec-kernel/check-discipline-results.json").read_text(encoding="utf-8"))
    report["check table"] = check_table(report["mutation sweep"], merged)
    print(json.dumps(report, indent=1, sort_keys=True, default=str) if "--json" in sys.argv else json.dumps({k: v for k, v in report.items() if k != "scenarios"}, indent=1))
    return report


if __name__ == "__main__":
    main()
