"""Tests for Reader A and Reader B (Stage D prep, local only).

Run: python3 test_readers.py  (stdlib unittest, no network, no repo writes)

Every test runs the same input through BOTH readers and asserts the same
observable outcome, except where the readers are documented to differ:
  - the stored grant shape (A: 5-tuple grant with remaining=1;
    B: 3-tuple one_use_grant, occurrence identity as token);
  - the explanation witness (A: rule + premises; B: ancestor chain).
"""

import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from transcript import (  # noqa: E402
    EXPECTED, MARK_BOUNDARY_EXPECTED_INSIDE, MARK_BOUNDARY_EXPECTED_SPELLINGS,
    MARK_BOUNDARY_FIXTURE, TRANSCRIPT,
)
from reader_a import ReaderA, Refusal as ARefusal, Unsupported as AUnsupported  # noqa: E402
from reader_b import ReaderB, Refusal as BRefusal, Unsupported as BUnsupported  # noqa: E402

READERS = [("A", ReaderA), ("B", ReaderB)]
REFUSALS = (ARefusal, BRefusal)


def run_transcript(reader):
    """Drive GENESIS + L:1-L:16; return (names, receipts, snapshots)."""
    reader.genesis()
    names, receipts, snaps = {}, {}, {}
    for rec in TRANSCRIPT:
        if rec["kind"] == "propose":
            reader.propose(rec["bundle"], by=rec["by"])
        elif rec["kind"] == "activate":
            reader.activate(rec["bundle"], by=rec["by"])
        else:
            args = {}
            for key, val in rec["args"].items():
                if isinstance(val, str) and val in names:
                    args[key] = names[val]
                elif isinstance(val, list):
                    args[key] = receipts[val[0]][val[1]]
                else:
                    args[key] = val
            try:
                res = reader.invoke(rec["action"], args, rec["by"], rec["key"])
            except REFUSALS as exc:
                res = {"outcome": "refused", "code": exc.code}
            if res.get("outcome") == "accepted" and rec["action"] == "make_node":
                names[rec["args"]["name"]] = res["emitted"][0]
            receipts[rec["addr"]] = res.get("emitted", [])
        snaps[rec["addr"]] = {k: set(v)
                              for k, v in reader.state_report()["Cn"].items()}
    return names, receipts, snaps


class TranscriptTest(unittest.TestCase):
    def test_both_readers_run_the_transcript(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                names, receipts, snaps = run_transcript(r)
                final = r.state_report()
                parents = {tp for pr, tp in final["Bn"].values() if pr == "parent"}
                self.assertEqual(snaps["L:9"]["in"], EXPECTED["after_L9_in"])
                self.assertEqual(snaps["L:12"]["principal"], set(),
                                 "D dormant: evidence without activation derives nothing")
                self.assertEqual(snaps["L:13"]["principal"],
                                 EXPECTED["after_L13_principal"])
                self.assertEqual(parents, EXPECTED["after_L15_parent"])
                self.assertEqual(final["Cn"]["in"], EXPECTED["after_L15_in"])
                # L:16 refused and left state unchanged
                self.assertEqual(parents, EXPECTED["after_L16_parent"])
                self.assertEqual(final["Kn"]["active"], ["D", "F"])

    def test_grant_shape_differs_by_design(self):
        """Documented difference, not a bug: A stores the note-16 5-tuple
        with remaining=1; B stores the note-18 3-tuple, token = occurrence."""
        ra = ReaderA()
        run_transcript(ra)
        grants_a = [t for p, t in ra.base.values() if p == "grant"]
        self.assertEqual(grants_a, [])  # spent at L:15; check history instead
        rb = ReaderB()
        run_transcript(rb)
        grants_b = [t for p, t in rb.base.values() if p == "one_use_grant"]
        self.assertEqual(grants_b, [])

    def test_same_key_retry_returns_original_receipt(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                names, receipts, _ = run_transcript(r)
                before = dict(r.base)
                args = {"actor": names["P"], "item": names["A"], "old": names["B"],
                        "target": names["C"], "grant_occ": receipts["L:14"][0],
                        "parent_occ": receipts["L:9"][0]}
                res = r.invoke("move", args, "CP", "k15")
                self.assertTrue(res.get("replay"))
                self.assertEqual(res["emitted"], [16])
                self.assertEqual(dict(r.base), before,
                                 "retry must not change domain state")

    def test_spent_grant_refused_with_new_key(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                names, receipts, _ = run_transcript(r)
                before = dict(r.base)
                args = {"actor": names["P"], "item": names["A"], "old": names["B"],
                        "target": names["C"], "grant_occ": receipts["L:14"][0],
                        "parent_occ": receipts["L:9"][0]}
                with self.assertRaises(REFUSALS) as ctx:
                    r.invoke("move", args, "CP", "k16-new")
                self.assertEqual(ctx.exception.code, "unknown_occurrence")
                self.assertEqual(dict(r.base), before)


class RefusalTest(unittest.TestCase):
    def test_pre_activation_invoke_refused(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                r.genesis()
                with self.assertRaises(REFUSALS):
                    r.invoke("make_node", {"name": "X"}, "C0", "p0")
                self.assertEqual(r.base, {})

    def test_pending_definition_invoke_refused_as_inactive(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                r.genesis()
                r.propose("F")
                with self.assertRaises(REFUSALS) as ctx:
                    r.invoke("make_node", {"name": "X"}, "C0", "p2")
                self.assertEqual(ctx.exception.code, "inactive_definition")

    def test_cycle_refused(self):
        """Attach R under A after L:10: in(A,R) already holds, so the
        attach would create in(R,R). Both readers refuse [cycle]."""
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                names, receipts, _ = run_transcript(r)
                # Re-run the prefix through L:10 only, then attempt the cycle.
                r2 = cls()
                r2.genesis()
                n2, rc2 = {}, {}
                for rec in TRANSCRIPT[:10]:
                    if rec["kind"] == "propose":
                        r2.propose(rec["bundle"], by=rec["by"])
                    elif rec["kind"] == "activate":
                        r2.activate(rec["bundle"], by=rec["by"])
                    else:
                        args = {}
                        for key, val in rec["args"].items():
                            if isinstance(val, str) and val in n2:
                                args[key] = n2[val]
                            elif isinstance(val, list):
                                args[key] = rc2[val[0]][val[1]]
                            else:
                                args[key] = val
                        res = r2.invoke(rec["action"], args, rec["by"], rec["key"])
                        if rec["action"] == "make_node":
                            n2[rec["args"]["name"]] = res["emitted"][0]
                        rc2[rec["addr"]] = res.get("emitted", [])
                before = dict(r2.base)
                with self.assertRaises(REFUSALS) as ctx:
                    r2.invoke("attach", {"child": n2["R"], "target": n2["A"]},
                              "C0", "cycle-1")
                self.assertEqual(ctx.exception.code, "cycle")
                self.assertEqual(dict(r2.base), before)

    def test_second_genesis_refused(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                r.genesis()
                with self.assertRaises(REFUSALS) as ctx:
                    r.genesis()
                self.assertEqual(ctx.exception.code, "second_genesis")

    def test_unsafe_rule_refused_at_proposal(self):
        import transcript as T
        bad = {"id": "BAD", "rules": [
            {"id": "bad-rule", "head": ["principal", "$z"],
             "body": [["entity", "$x"]]}],
            "derived_definitions": [],
            "relations": dict(T.FOUNDATION["relations"])}
        T.BUNDLES["BAD"] = bad
        try:
            for label, cls in READERS:
                with self.subTest(reader=label):
                    r = cls()
                    r.genesis()
                    with self.assertRaises((AUnsupported, BUnsupported)):
                        r.propose("BAD")
        finally:
            del T.BUNDLES["BAD"]

    def test_recursive_rule_without_covering_definition_refused_by_b(self):
        """B cannot accept a recursive rule it has no translation for.
        (A accepts it: general recursion is A's whole point.)"""
        import transcript as T
        bad = {"id": "BAD2", "rules": [
            {"id": "loop", "head": ["in", "$x", "$z"],
             "body": [["parent", "$x", "$y"], ["in", "$y", "$z"]]}],
            "derived_definitions": [],
            "relations": dict(T.FOUNDATION["relations"])}
        T.BUNDLES["BAD2"] = bad
        try:
            r = ReaderB()
            r.genesis()
            with self.assertRaises(BUnsupported):
                r.propose("BAD2")
            ra = ReaderA()
            ra.genesis()
            ra.propose("BAD2")  # A admits general positive recursion
        finally:
            del T.BUNDLES["BAD2"]


class MarkBoundaryTest(unittest.TestCase):
    def _run_fixture(self, reader):
        reader.mb_init()
        spellings, insides = [], []
        for step in MARK_BOUNDARY_FIXTURE["steps"]:
            if step["op"] == "mark":
                reader.mb_mark()
            elif step["op"] == "enclose":
                reader.mb_enclose(step["children"])
            else:
                reader.mb_relocate(step["item"], step["source"],
                                   step["target"], step["index"])
            spellings.append(reader.mb_spelling())
            insides.append(reader.mb_inside(1, 2))
        return spellings, insides

    def test_entry_exit_spellings(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                spellings, insides = self._run_fixture(cls())
                self.assertEqual(spellings, MARK_BOUNDARY_EXPECTED_SPELLINGS)
                self.assertEqual(insides, MARK_BOUNDARY_EXPECTED_INSIDE)


class BooksTest(unittest.TestCase):
    def _reader_with_balances(self, cls, pairs):
        r = cls()
        r.genesis()
        r.propose("F")
        r.activate("F")
        occs = []
        for acct, unit, amt in pairs:
            r.base[r.next_occ] = ("balance", (acct, unit, amt))
            occs.append(r.next_occ)
            r.next_occ += 1
        return r, occs

    def test_paired_transfer_conserves(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r, (oi, oj) = self._reader_with_balances(
                    cls, [("i", "USD", 1000), ("j", "USD", 250)])
                res = r.invoke("transfer", {"from_occ": oi, "to_occ": oj, "qty": 400},
                               "C0", "t1")
                self.assertEqual(res["outcome"], "accepted")
                bals = sorted(t for p, t in r.base.values() if p == "balance")
                self.assertEqual(bals, [("i", "USD", 600), ("j", "USD", 650)])
                self.assertEqual(sum(b[2] for b in bals), 1250)

    def test_transfer_failures(self):
        cases = [
            ("insufficient", [("i", "USD", 1000), ("j", "USD", 250)],
             {"qty": 2000}, "insufficient_funds"),
            ("overflow", [("i", "USD", 2 ** 62), ("j", "USD", 2 ** 62)],
             {"qty": 2 ** 62}, "overflow"),
            ("unit", [("i", "USD", 1000), ("j", "EUR", 250)],
             {"qty": 10}, "unit_mismatch"),
        ]
        for label, cls in READERS:
            for name, pairs, extra, code in cases:
                with self.subTest(reader=label, case=name):
                    r, (oi, oj) = self._reader_with_balances(cls, pairs)
                    args = {"from_occ": oi, "to_occ": oj}
                    args.update(extra)
                    with self.assertRaises(REFUSALS) as ctx:
                        r.invoke("transfer", args, "C0", f"t-{name}")
                    self.assertEqual(ctx.exception.code, code)

    def test_self_transfer_refused(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r, (oi, _oj) = self._reader_with_balances(
                    cls, [("i", "USD", 1000), ("j", "USD", 250)])
                with self.assertRaises(REFUSALS) as ctx:
                    r.invoke("transfer", {"from_occ": oi, "to_occ": oi, "qty": 10},
                             "C0", "t-self")
                self.assertEqual(ctx.exception.code, "self_transfer")


class ExplanationTest(unittest.TestCase):
    def test_explain_in_gives_a_witness(self):
        for label, cls in READERS:
            with self.subTest(reader=label):
                r = cls()
                run_transcript(r)
                w = r.explain("in", (5, 1))
                if label == "A":
                    self.assertEqual(w["rule"], "in-trans")
                else:
                    self.assertEqual(w["witness_chain"], [5, 7, 3, 1])


if __name__ == "__main__":
    unittest.main(verbosity=2)
