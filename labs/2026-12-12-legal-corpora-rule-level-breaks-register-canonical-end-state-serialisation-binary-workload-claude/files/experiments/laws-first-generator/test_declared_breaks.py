"""Tests for the declared-breaks register. Standard library only.
Run: python3 -I experiments/laws-first-generator/test_declared_breaks.py
"""
import csv
import io
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import declared_breaks as db  # noqa: E402


class Register(unittest.TestCase):
    def test_alpha_rows_are_parsed_from_the_spec_text(self):
        rows = db.parse_alpha_rows()
        self.assertEqual(len(rows), 17)
        self.assertEqual(rows[0][0], "Wire version")
        self.assertEqual(rows[-1][0], "Performance")

    def test_every_alpha_area_has_a_stance(self):
        rows = db.build()
        self.assertTrue(all(r["gen_spec_1_stance"] != "UNMAPPED" for r in rows))

    def test_stance_counts(self):
        self.assertEqual(db.summary(db.build()),
                         {"alpha_declared": 17, "stated": 4, "partial": 4, "silent": 9, "unmapped": 0, "gen_spec_1_own": 12, "alpha_rules": 24, "open_rules": 1})

    def test_stance_map_has_no_stale_keys(self):
        areas = {r[0] for r in db.parse_alpha_rows()}
        self.assertEqual(set(db.STANCE), areas)

    def test_csv_round_trip(self):
        rows = db.build()
        back = list(csv.DictReader(io.StringIO(db.to_csv(rows))))
        self.assertEqual(len(back), len(rows))
        self.assertEqual(back[0]["id"], "DB-A01")


if __name__ == "__main__":
    unittest.main()
