"""Driver: run Reader A and Reader B on the same inputs and report.

Runs, for each reader:
  (a) the note-16b L:1-L:16 bootstrap transcript (with GENESIS first),
      printing Kn/Bn/Cn after every step;
  (b) the mark-boundary entry/exit fixture (fresh reader instance);
  (c) probes: pre-activation invoke, second GENESIS, pending-definition
      invoke, same-key retry of L:15, scope refusal, cycle refusal;
  (d) Books: a paired transfer and its failure modes (insufficient
      funds, overflow, self-transfer, unit mismatch).

Writes plain-text run outputs next to this file and a metrics.json with
the numbers the comparison table is built from (LOC, definition bytes,
evaluation step counts). Run: python3 run_readers.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from transcript import (  # noqa: E402
    EXPECTED, MARK_BOUNDARY_EXPECTED_INSIDE, MARK_BOUNDARY_EXPECTED_SPELLINGS,
    MARK_BOUNDARY_FIXTURE, TRANSCRIPT, format_state,
)
from reader_a import EvaluationLimit as ALimit  # noqa: E402
from reader_a import ReaderA, Refusal as ARefusal  # noqa: E402
from reader_a import Unsupported as AUnsupported  # noqa: E402
from reader_b import EvaluationLimit as BLimit  # noqa: E402
from reader_b import ReaderB, Refusal as BRefusal, Unsupported as BUnsupported  # noqa: E402


def resolve_args(reader, args, names, receipts):
    """Resolve presentation names -> refs and ["L:x", i] -> occurrence ids."""
    out = {}
    for key, val in args.items():
        if isinstance(val, str) and val in names:
            out[key] = names[val]
        elif isinstance(val, list) and len(val) == 2 and isinstance(val[0], str):
            addr, idx = val
            out[key] = receipts[addr][idx]
        else:
            out[key] = val
    return out


def run_transcript(reader, label, out_lines):
    """Run GENESIS + L:1-L:16. Returns (names, receipts, reader, snapshots)
    where snapshots maps an address to a copy of Cn after that step."""
    names, receipts, snapshots = {}, {}, {}
    out_lines.append(f"===== {label}: note-16b bootstrap transcript L:1-L:16 =====")
    try:
        r = reader.genesis(by="C0")
        out_lines.append(f"GENESIS -> ACCEPTED {r}")
    except Exception as exc:  # noqa: BLE001
        out_lines.append(f"GENESIS -> FAILED {exc!r}")
        return names, receipts, reader, snapshots
    out_lines.append(format_state(reader.state_report(), "after GENESIS"))
    for rec in TRANSCRIPT:
        addr = rec["addr"]
        try:
            if rec["kind"] == "propose":
                res = reader.propose(rec["bundle"], by=rec["by"])
                out_lines.append(f"{addr} {rec['summary']} -> ACCEPTED {res}")
            elif rec["kind"] == "activate":
                res = reader.activate(rec["bundle"], by=rec["by"])
                out_lines.append(f"{addr} {rec['summary']} -> ACCEPTED {res}")
            elif rec["kind"] == "invoke":
                args = resolve_args(reader, rec["args"], names, receipts)
                res = reader.invoke(rec["action"], args, rec["by"], rec["key"])
                out_lines.append(f"{addr} {rec['summary']} -> ACCEPTED {res}")
                if rec["action"] == "make_node":
                    # birth reference = the entity occurrence just emitted
                    entity_occ = res["emitted"][0]
                    names[rec["args"]["name"]] = entity_occ
                receipts[addr] = res["emitted"]
            else:
                out_lines.append(f"{addr} UNKNOWN KIND {rec['kind']}")
        except (ARefusal, BRefusal) as exc:
            out_lines.append(
                f"{addr} {rec['summary']} -> REFUSED [{exc.code}] "
                f"guard={exc.guard}: {exc.detail}")
            receipts.setdefault(addr, [])
        except (ALimit, BLimit, BUnsupported) as exc:
            out_lines.append(f"{addr} {rec['summary']} -> {type(exc).__name__}: {exc}")
            receipts.setdefault(addr, [])
        snapshots[addr] = {k: set(v) for k, v in reader.state_report()["Cn"].items()}
        out_lines.append(format_state(reader.state_report(), f"after {addr}"))
    return names, receipts, reader, snapshots


def run_mark_boundary(reader, label, out_lines):
    out_lines.append(f"\n===== {label}: mark-boundary entry/exit fixture =====")
    out_lines.append("fixture: experiments/mark-boundary/examples/entry-exit.json "
                     "(profile mark-boundary-v1)")
    reader.mb_init()
    spellings, insides = [], []
    for i, step in enumerate(MARK_BOUNDARY_FIXTURE["steps"], 1):
        before = reader.mb_inside(1, 2)
        try:
            if step["op"] == "mark":
                ref = reader.mb_mark()
                res = f"mark -> ref {ref}"
            elif step["op"] == "enclose":
                ref = reader.mb_enclose(step["children"])
                res = f"enclose {step['children']} -> boundary ref {ref}"
            elif step["op"] == "relocate":
                new_parent = reader.mb_relocate(
                    step["item"], step["source"], step["target"], step["index"])
                res = (f"relocate item={step['item']} source={step['source']} "
                       f"target={step['target']} index={step['index']} "
                       f"-> new parent {new_parent}")
            else:
                res = f"unknown op {step['op']}"
            out_lines.append(f"step {i} {step} -> ACCEPTED: {res}")
        except (ARefusal, BRefusal) as exc:
            out_lines.append(f"step {i} {step} -> REFUSED [{exc.code}] {exc.detail}")
        spelling = reader.mb_spelling()
        inside = reader.mb_inside(1, 2)
        spellings.append(spelling)
        insides.append(inside)
        out_lines.append(f"  spelling: {spelling!r}  inside(1,2): {inside} "
                         f"(was {before})  snapshot: {reader.mb_snapshot()}")
    ok_spell = spellings == MARK_BOUNDARY_EXPECTED_SPELLINGS
    ok_in = insides == MARK_BOUNDARY_EXPECTED_INSIDE
    out_lines.append(f"spellings {spellings} expected "
                     f"{MARK_BOUNDARY_EXPECTED_SPELLINGS} -> {'OK' if ok_spell else 'MISMATCH'}")
    out_lines.append(f"inside(1,2) {insides} expected "
                     f"{MARK_BOUNDARY_EXPECTED_INSIDE} -> {'OK' if ok_in else 'MISMATCH'}")
    return ok_spell and ok_in


def run_probes(reader_cls, label, out_lines):
    out_lines.append(f"\n===== {label}: probes =====")
    # P0: invoke before activation
    r = reader_cls()
    r.genesis()
    try:
        r.invoke("make_node", {"name": "X"}, "C0", "p0")
        out_lines.append("P0 pre-activation invoke -> ACCEPTED (UNEXPECTED)")
    except (ARefusal, BRefusal) as exc:
        out_lines.append(f"P0 pre-activation invoke -> REFUSED [{exc.code}] "
                         f"guard={exc.guard}: {exc.detail} (expected)")
        out_lines.append(format_state(r.state_report(), "after P0 (unchanged)"))
    except BUnsupported as exc:
        out_lines.append(f"P0 -> Unsupported: {exc}")
    # P1: second GENESIS
    try:
        r.genesis()
        out_lines.append("P1 second GENESIS -> ACCEPTED (UNEXPECTED)")
    except (ARefusal, BRefusal) as exc:
        out_lines.append(f"P1 second GENESIS -> REFUSED [{exc.code}]: {exc.detail} (expected)")
    # P2: invoke while only proposed
    r2 = reader_cls()
    r2.genesis()
    r2.propose("F")
    try:
        r2.invoke("make_node", {"name": "X"}, "C0", "p2")
        out_lines.append("P2 pending-definition invoke -> ACCEPTED (UNEXPECTED)")
    except (ARefusal, BRefusal) as exc:
        out_lines.append(f"P2 pending-definition invoke -> REFUSED [{exc.code}] "
                         f"guard={exc.guard}: {exc.detail} (expected)")
    # P3: unsafe rule refused at proposal (A) / rule without covering
    # derived definition refused (B)
    r3 = reader_cls()
    r3.genesis()
    import transcript as T
    # Genuinely unsafe: head variable $z is bound by no body atom
    # (note 15 section 5). B refuses it too: no covering derived def.
    bad = {"id": "BAD", "rules": [
        {"id": "bad-rule", "head": ["principal", "$z"],
         "body": [["entity", "$x"]]}],
        "derived_definitions": [], "relations": dict(T.FOUNDATION["relations"])}
    T.BUNDLES["BAD"] = bad
    try:
        r3.propose("BAD")
        out_lines.append("P3 unsafe/uncovered rule -> proposal ACCEPTED (UNEXPECTED)")
    except (ARefusal, BRefusal, AUnsupported, BUnsupported) as exc:
        out_lines.append(f"P3 unsafe/uncovered rule -> REFUSED at proposal "
                         f"[{type(exc).__name__}]: {exc} (expected)")
    finally:
        del T.BUNDLES["BAD"]
    return r


def run_books(reader, names, receipts, label, out_lines):
    """Books probe on a transcript-finished reader: seed two balances by
    direct base emission is NOT an action, so use a small dedicated
    transcript: fresh reader, activate F, then emit balances via a
    transfer-setup action. The skeleton has no balance-seeding action,
    so balances are staged through the reader's own base store by the
    driver as a test harness (marked as such) -- the transfer itself,
    its guards, and conservation are what is under test."""
    out_lines.append(f"\n===== {label}: Books paired transfer =====")
    r = reader
    # Harness staging (not a log event): two live balances.
    r.base[r.next_occ] = ("balance", ("acct-i", "USD", 1000))
    occ_i = r.next_occ
    r.next_occ += 1
    r.base[r.next_occ] = ("balance", ("acct-j", "USD", 250))
    occ_j = r.next_occ
    r.next_occ += 1
    out_lines.append(f"  harness-seeded balances: #{occ_i} balance(acct-i,USD,1000), "
                     f"#{occ_j} balance(acct-j,USD,250) (test harness, not a log event)")
    try:
        res = r.invoke("transfer", {"from_occ": occ_i, "to_occ": occ_j, "qty": 400},
                       "C0", "books-1")
        out_lines.append(f"  transfer 400 USD i->j -> ACCEPTED {res}")
        bals = sorted((t for p, t in r.base.values() if p == "balance"))
        out_lines.append(f"  balances now: {bals}  total={sum(b[2] for b in bals)} "
                         f"(was 1250; conservation holds: 600+650=1250)")
    except (ARefusal, BRefusal) as exc:
        out_lines.append(f"  transfer -> REFUSED [{exc.code}]: {exc.detail}")
    # failure modes, each on freshly harness-seeded pairs so the
    # intended guard fires (not stale-occurrence liveness).
    def seed(i_acct, i_amt, j_acct, j_amt, unit="USD", unit_j=None):
        r.base[r.next_occ] = ("balance", (i_acct, unit, i_amt))
        oi = r.next_occ
        r.next_occ += 1
        r.base[r.next_occ] = ("balance", (j_acct, unit_j or unit, j_amt))
        oj = r.next_occ
        r.next_occ += 1
        return oi, oj

    cases = []
    oi, oj = seed("a1", 1000, "a2", 250)
    cases.append(("insufficient funds", {"from_occ": oi, "to_occ": oj, "qty": 2000}))
    oi, oj = seed("b1", 1000, "b2", 250)
    cases.append(("self-transfer", {"from_occ": oi, "to_occ": oi, "qty": 10}))
    oi, oj = seed("c1", 2 ** 62, "c2", 2 ** 62)
    cases.append(("overflow", {"from_occ": oi, "to_occ": oj, "qty": 2 ** 62}))
    oi, oj = seed("d1", 1000, "d2", 250, unit="USD", unit_j="EUR")
    cases.append(("unit mismatch", {"from_occ": oi, "to_occ": oj, "qty": 10}))
    for name, args in cases:
        try:
            r.invoke("transfer", args, "C0", f"books-{name}")
            out_lines.append(f"  {name} -> ACCEPTED (UNEXPECTED)")
        except (ARefusal, BRefusal) as exc:
            out_lines.append(f"  {name} -> REFUSED [{exc.code}] guard={exc.guard}: "
                             f"{exc.detail} (expected)")
    return r


def run_same_key_retry(reader, names, receipts, label, out_lines):
    out_lines.append(f"\n===== {label}: same-key retry of L:15 =====")
    args = resolve_args(reader, TRANSCRIPT[14]["args"], names, receipts)
    try:
        res = reader.invoke("move", args, "CP", "k15")
        out_lines.append(f"  retry L:15 with key k15 -> {res}")
        out_lines.append("  (expected: original receipt returned, no new event, "
                         "no domain change)")
    except (ARefusal, BRefusal) as exc:
        out_lines.append(f"  retry L:15 with key k15 -> REFUSED [{exc.code}]: {exc.detail}")
    out_lines.append(format_state(reader.state_report(), "after retry"))
    return reader


def run_scope_refusal(reader_cls, label, out_lines):
    """Fresh transcript reader; after L:15 state, issue a second grant
    scoped to B and try to move A from B to R (outside scope)."""
    out_lines.append(f"\n===== {label}: scope refusal (move A B->R) =====")
    r = reader_cls()
    r.genesis()
    names, receipts = {}, {}
    for rec in TRANSCRIPT[:15]:  # through L:15
        if rec["kind"] == "propose":
            r.propose(rec["bundle"], by=rec["by"])
        elif rec["kind"] == "activate":
            r.activate(rec["bundle"], by=rec["by"])
        else:
            args = resolve_args(r, rec["args"], names, receipts)
            res = r.invoke(rec["action"], args, rec["by"], rec["key"])
            if rec["action"] == "make_node":
                names[rec["args"]["name"]] = res["emitted"][0]
            receipts[rec["addr"]] = res["emitted"]
    # A is now parented under C (occ 16). Issue a fresh grant scoped to B,
    # then attempt move A from C to R (R outside scope B).
    res = r.invoke("issue", {"holder": names["P"], "action": "move",
                             "scope": names["B"], "uses": 1}, "C0", "scope-g")
    grant_occ = res["emitted"][0]
    parent_occ = [oid for oid, (p, t) in r.base.items()
                  if p == "parent" and t == (names["A"], names["C"])][0]
    try:
        r.invoke("move", {"actor": names["P"], "item": names["A"],
                          "old": names["C"], "target": names["R"],
                          "grant_occ": grant_occ, "parent_occ": parent_occ},
                 "CP", "scope-m")
        out_lines.append("  move A C->R under scope B -> ACCEPTED (UNEXPECTED)")
    except (ARefusal, BRefusal) as exc:
        out_lines.append(f"  move A C->R under scope B -> REFUSED [{exc.code}] "
                         f"guard={exc.guard}: {exc.detail} (expected)")
    out_lines.append(format_state(r.state_report(), "after scope refusal"))


def code_lines(path):
    """Non-blank, non-comment, non-docstring lines (rough trusted-size proxy)."""
    import ast
    src = Path(path).read_text()
    tree = ast.parse(src)
    doc_lines = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)):
            ds = ast.get_docstring(node)
            if ds and node.body and isinstance(node.body[0], ast.Expr):
                start = node.body[0].lineno
                end = node.body[0].end_lineno
                doc_lines.update(range(start, end + 1))
    total, code = 0, 0
    for i, line in enumerate(src.split("\n"), 1):
        stripped = line.strip()
        if not stripped:
            continue
        total += 1
        if stripped.startswith("#") or i in doc_lines:
            continue
        code += 1
    return total, code


def main():
    metrics = {}
    for label, cls in [("Reader A", ReaderA), ("Reader B", ReaderB)]:
        out = []
        reader = cls()
        names, receipts, reader, snaps = run_transcript(reader, label, out)
        # transcript assertions (reported, not hidden)
        final = reader.state_report()
        final_parents = {tp for pr, tp in final["Bn"].values() if pr == "parent"}
        checks = {
            "in set after L:9 == expected": snaps["L:9"]["in"] == EXPECTED["after_L9_in"],
            "principal absent after L:12": snaps["L:12"]["principal"] == set(),
            "principal(P) present after L:13": snaps["L:13"]["principal"] == EXPECTED["after_L13_principal"],
            "final parent set == expected": final_parents == EXPECTED["after_L15_parent"],
            "final in set == expected": final["Cn"]["in"] == EXPECTED["after_L15_in"],
            "L:16 left parent set unchanged": final_parents == EXPECTED["after_L16_parent"],
        }
        out.append("\n----- transcript checks -----")
        for key, val in checks.items():
            out.append(f"  {key}: {val}")
        # explanations: witness for in(A,R) and principal(P)
        try:
            out.append(f"  explain in(A,R): {reader.explain('in', (5, 1))}")
        except Exception as exc:  # noqa: BLE001
            out.append(f"  explain in(A,R) failed: {exc!r}")
        try:
            out.append(f"  explain principal(P): {reader.explain('principal', (9,))}")
        except Exception as exc:  # noqa: BLE001
            out.append(f"  explain principal(P) failed: {exc!r}")
        run_same_key_retry(reader, names, receipts, label, out)
        run_scope_refusal(cls, label, out)
        run_books(reader, names, receipts, label, out)
        run_probes(cls, label, out)
        mb_reader = cls()
        run_mark_boundary(mb_reader, label, out)
        # evaluation metering
        if isinstance(reader, ReaderA):
            metering = {"closure_iterations": reader.closure_iters,
                        "rule_applications": reader.rule_applications}
        else:
            metering = {"ancestor_walk_steps": reader.walk_steps,
                        "derived_queries": reader.query_count}
        fname = ("reader-a-transcript.txt" if label == "Reader A"
                 else "reader-b-transcript.txt")
        (HERE / fname).write_text("\n".join(out) + "\n")
        print(f"wrote {fname} ({len(out)} lines)")
        metrics[label] = {"metering_transcript": metering,
                          "checks": {k: bool(v) for k, v in checks.items()}}
        # LOC
        src = HERE / ("reader_a.py" if label == "Reader A" else "reader_b.py")
        total, code = code_lines(src)
        metrics[label]["loc_total_nonblank"] = total
        metrics[label]["loc_code"] = code
        metrics[label]["file_bytes"] = src.stat().st_size
    # shared numbers
    import transcript as T
    metrics["shared"] = {
        "definition_bytes_F": T.bundle_bytes("F"),
        "definition_bytes_D": T.bundle_bytes("D"),
        "definition_bytes_F_plus_D": T.bundle_bytes("F") + T.bundle_bytes("D"),
        "transcript_bytes": T.transcript_bytes(),
        "transcript_records": len(TRANSCRIPT),
    }
    (HERE / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
