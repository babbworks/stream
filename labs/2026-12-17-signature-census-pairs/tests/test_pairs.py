"""Legal + attack tests for pairs layer. Run: python3 -m unittest discover tests"""
import csv
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from stream_kernel.kernel import Phase
from stream_kernel.pairs import (ARCHETYPES, CATEGORIES, PAIRS14, WORKBOOK,
                                 check_to_pair, compute_pair,
                                 map_direction_status_completeness)

TO_C = 14  # CREDIT, to-relation


class TestCompute(unittest.TestCase):
    def test_all_28_rows_both_directions(self):
        for rid, (a, b, group, code, u) in WORKBOOK.items():
            r = compute_pair(u[0], u[1])
            self.assertEqual((r.workbook_row, r.code, r.phrase), (rid, code, "U"), rid)
            if a != b:
                r2 = compute_pair(u[1], u[0])
                self.assertEqual((r2.workbook_row, r2.phrase), (rid, "D"), rid)

    def test_14_codes_42_modes(self):
        self.assertEqual(len(PAIRS14), 14)
        self.assertEqual(sum(len(v) - 1 for v in PAIRS14.values()), 42)

    def test_mode_normal_reversal(self):
        self.assertEqual(compute_pair("asset", "op_expense").mode, "normal")
        self.assertEqual(compute_pair("op_expense", "asset").mode, "reversal")
        # 1010 app-normal is workbook D
        r = compute_pair("equity", "liability")
        self.assertEqual((r.phrase, r.mode), ("D", "normal"))

    def test_conflict_modes_unmapped(self):
        for src, dst in (("liability", "op_income"), ("op_income", "liability"),
                         ("liability", "nonop_income")):
            self.assertIsNone(compute_pair(src, dst).mode, (src, dst))

    def test_closing_no_code_barter_1110(self):
        self.assertIsNone(compute_pair("equity", "op_income").code)
        self.assertEqual(compute_pair("op_income", "op_expense").code, "1110")
        self.assertEqual(compute_pair("op_expense", "op_expense").code, "1110")

    def test_archetypes_separate_16(self):
        self.assertEqual(len(ARCHETYPES), 16)


class TestCheckLegal(unittest.TestCase):
    def test_legal_claims(self):
        self.assertIsNone(check_to_pair(TO_C, "asset", "op_expense", "0000", "normal"))
        self.assertIsNone(check_to_pair(TO_C, "op_expense", "asset", "0000", "reversal"))
        self.assertIsNone(check_to_pair(TO_C, "equity", "op_income"))  # closing, no claim
        self.assertIsNone(check_to_pair(TO_C, "a", "b", "1111", legs=3))


class TestCheckAttacks(unittest.TestCase):
    def refused(self, *a, **kw):
        v = check_to_pair(*a, **kw)
        self.assertIsNotNone(v)
        self.assertFalse(v.accepted)
        return v

    def test_illegal_unknown_category(self):
        self.assertEqual(self.refused(TO_C, "asset", "crypto").code, 600)

    def test_claimed_code_mismatch(self):
        self.refused(TO_C, "asset", "op_expense", "0001")

    def test_closing_claimed_as_exchange(self):
        self.refused(TO_C, "equity", "op_income", "0100")

    def test_barter_claimed_as_exchange(self):
        self.refused(TO_C, "op_income", "op_expense", "0100")

    def test_absent_endpoint_class(self):
        self.assertEqual(self.refused(TO_C, None, "asset").code, 704)

    def test_edge_never_derived(self):
        self.refused(TO_C, "asset", "op_expense", "0000", "edge")

    def test_mode_mismatch_and_conflict_claim(self):
        self.refused(TO_C, "asset", "op_expense", "0000", "reversal")
        self.refused(TO_C, "liability", "op_income", "0101", "normal")

    def test_non_to_relation(self):
        self.refused(0, "asset", "op_expense")  # OPEN, in-relation

    def test_compound_without_1111(self):
        self.refused(TO_C, "asset", "op_expense", "0000", legs=3)


class TestDirectionStatusCompleteness(unittest.TestCase):
    def test_legal(self):
        self.assertIsNone(map_direction_status_completeness(
            0, "paid", "full", Phase.INSTANT, 0, False))
        self.assertIsNone(map_direction_status_completeness(
            1, "accrued", "partial", Phase.BEGIN, 1, True))

    def test_attacks(self):
        bad = [
            (1, "paid", "full", Phase.INSTANT, 0, False),      # direction != D
            (0, "paid", "full", Phase.SAMPLE, 0, False),       # sample posts nothing
            (0, "accrued", "full", Phase.INSTANT, 0, False),   # accrued not held
            (0, "paid", "full", Phase.INSTANT, 0, True),       # paid still held
            (0, "paid", "partial", Phase.INSTANT, 0, False),   # partial != instant
            (0, "paid", "full", Phase.BEGIN, 0, False),        # full != begin
            (0, "pending", "full", Phase.INSTANT, 0, False),   # unknown status
        ]
        for args in bad:
            self.assertIsNotNone(map_direction_status_completeness(*args), args)


class TestCensusData(unittest.TestCase):
    def test_census_128(self):
        path = os.path.join(os.path.dirname(__file__), "..", "data",
                            "signature-census-128.csv")
        with open(path) as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 128)
        self.assertEqual(len({r["verb"] for r in rows}), 128)
        self.assertEqual(sum(r["reachable"] == "yes" for r in rows), 96)
        to_rows = [r for r in rows if r["R"] == "to"]
        self.assertEqual(len(to_rows), 32)
        self.assertTrue(all(r["endpoint_kind_class"] for r in to_rows))
        self.assertTrue(all(not r["endpoint_kind_class"]
                            for r in rows if r["R"] != "to"))


if __name__ == "__main__":
    unittest.main()
