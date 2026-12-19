#!/usr/bin/env python3
"""Tests for alternate views. Run: python3 -m unittest test_views -v"""
import unittest

import views
from tablet import EXAMPLES, PHASES


class TestViews(unittest.TestCase):
    def test_braille_round_trip(self):
        for act in EXAMPLES:
            v = views.braille_view(act)
            self.assertEqual(views.braille_decode(v["header_cells"]),
                             views.header9(act))
            self.assertEqual(len(v["header_cells"]), 2)

    def test_braille_dot_toggle_law(self):
        # Flipping D (bit 0 of c) toggles dot 1 of the first cell.
        act = EXAMPLES[0]
        flipped = views.braille_cell((views.header9(act) ^ 1) & 0xFF)
        self.assertEqual(ord(flipped) ^ ord(views.braille_view(act)["header_cells"][0]), 1)

    def test_bitpack_round_trip(self):
        for act in EXAMPLES:
            d = views.bitpack_decode(views.bitpack_header(act))
            self.assertEqual(d["position"], act.c)
            self.assertEqual(d["phase"], PHASES[act.phase])
            self.assertEqual(d["direction"], act.direction)
            self.assertEqual(d["presence"], 0b1111)
            self.assertEqual(d["extended_follows"], 0)

    def test_unicode_clay_relation_glyph(self):
        v = views.unicode_clay(EXAMPLES[0])  # DISBURSE, to, D=1
        self.assertEqual(v["relation_glyph"], "▶")
        self.assertIn("⟦", v["enclosure"])
        self.assertIn("to 1", v["coordinate_line"])

    def test_coordinate_neighbours(self):
        v = views.coordinate_view(EXAMPLES[0])  # c15
        self.assertEqual(v["neighbours"]["flip D"], 14)   # CREDIT
        self.assertEqual(v["neighbours"]["flip O"], 7)    # SPEND
        self.assertEqual(v["neighbours"]["flip M"], 31)   # ALLOT (secondary)

    def test_verb_row_reach(self):
        self.assertIn("live", views.verb_row(EXAMPLES[0])["reach"])

    def test_caps_round_trip_and_case_flags(self):
        for act in EXAMPLES:
            d = views.caps_decode(views.caps_header(act))
            self.assertEqual(d["position"], act.c)
            self.assertEqual(d["phase"], PHASES[act.phase])
            self.assertEqual(d["direction"], act.direction)
            self.assertEqual(d["presence"], 0b1111)
        # case bit is exactly ASCII bit 5 within each pair
        for upper, lower in views.CAPS_PAIRS:
            self.assertEqual(ord(upper) ^ ord(lower), 0x20)

    def test_grammar_header_forms(self):
        g = views.grammar_header(EXAMPLES[0], delta=86400)
        self.assertTrue(g["decimal"].endswith("86400"))
        self.assertIn("z", g["base36"])
        self.assertTrue(g["factored"].endswith("t1d"))

    def test_monoid_address_prefixes(self):
        v = views.monoid_view(EXAMPLES[0])
        self.assertEqual(v["ancestors"][0], "ε")
        self.assertTrue(v["address"].startswith(v["ancestors"][1]))
        self.assertEqual(len(v["letters"]), 2)

    def test_reader_fold_refuses_beyond_grant(self):
        fold = views.reader_fold(views.demo_log())
        self.assertEqual(fold["grant"], {"limit": 100, "used": 54, "remaining": 46})
        self.assertEqual(fold["books"][("ada-machining-cell", "steel-bar-4140")], 54)
        self.assertEqual(fold["books"][("north-workshop", "steel-bar-4140")], -54)
        self.assertTrue(any("REFUSED" in v for v in fold["verdicts"]))
        self.assertTrue(any("sample" in v for v in fold["verdicts"]))
        self.assertEqual(fold["strata"]["reported"], 1)

    def test_views_page_builds(self):
        page = views.build_views_page()
        for name, *_ in views.INVENTORY:
            self.assertIn(name.split(" —")[0].split(" (")[0], page)


if __name__ == "__main__":
    unittest.main()
