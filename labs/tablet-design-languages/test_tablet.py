#!/usr/bin/env python3
"""Tests for the Stream tablet generator. Run: python3 -m unittest -v"""
import random
import unittest
import xml.etree.ElementTree as ET

import tablet
from tablet import Act, EXAMPLES, encode_pits, decode_pits, render


def fields(act):
    return {"version": 1, "c": act.c, "phase": act.phase, "stratum": act.stratum,
            "s_id": act.s_id, "o_id": act.o_id, "k_id": act.k_id,
            "m": act.m, "grant_id": act.grant_id, "pit_corrections": 0}


class TestPayload(unittest.TestCase):
    def test_examples_round_trip(self):
        for act in EXAMPLES:
            self.assertEqual(decode_pits(encode_pits(act)), fields(act))

    def test_random_acts_round_trip(self):
        rng = random.Random(20261219)
        for _ in range(200):
            act = Act("X", rng.randrange(128), rng.choice(list(tablet.PHASES)),
                      rng.choice(list(tablet.STRATA)), "s", rng.randrange(65536),
                      "o", rng.randrange(65536), "k", rng.randrange(65536),
                      "u", rng.randrange(65536), "g", rng.randrange(4096))
            self.assertEqual(decode_pits(encode_pits(act)), fields(act))

    def test_every_single_pit_flip_is_corrected(self):
        act = EXAMPLES[0]
        pits = encode_pits(act)
        for i in range(189):  # data pits; sync pits are checked separately
            damaged = list(pits)
            damaged[i] ^= 1
            decoded = decode_pits(damaged)
            self.assertEqual(decoded["pit_corrections"], 1)
            decoded["pit_corrections"] = 0
            self.assertEqual(decoded, fields(act))

    def test_burst_damage_spread_by_interleaving(self):
        # 12 neighbouring pits flipped: interleaving puts each in its own
        # Hamming block (blocks are 27 pits apart in the field), so all correct.
        act = EXAMPLES[0]
        pits = encode_pits(act)
        for i in range(40, 52):
            pits[i] ^= 1
        decoded = decode_pits(pits)
        self.assertEqual(decoded["pit_corrections"], 12)
        decoded["pit_corrections"] = 0
        self.assertEqual(decoded, fields(act))

    def test_double_flip_in_one_block_refuses(self):
        # Two flips landing in the same Hamming block defeat correction;
        # CRC must catch it and refuse rather than return wrong fields.
        act = EXAMPLES[0]
        pits = encode_pits(act)
        pits[0] ^= 1
        pits[27] ^= 1  # same block (block 0), next interleaved position
        with self.assertRaises(ValueError):
            decode_pits(pits)

    def test_bad_sync_refuses(self):
        pits = encode_pits(EXAMPLES[0])
        pits[195] ^= 1
        with self.assertRaises(ValueError):
            decode_pits(pits)

    def test_validation(self):
        with self.assertRaises(ValueError):
            Act("X", 128).validate()
        with self.assertRaises(ValueError):
            Act("X", 15, m=65536).validate()
        with self.assertRaises(ValueError):
            Act("X", 15, grant_id=4096).validate()


class TestRender(unittest.TestCase):
    def test_deterministic(self):
        for act in EXAMPLES:
            for mode in ("clay", "hybrid", "scan"):
                self.assertEqual(render(act, mode), render(act, mode))

    def test_modes_differ_and_are_valid_svg(self):
        for act in EXAMPLES:
            svgs = {mode: render(act, mode) for mode in ("clay", "hybrid", "scan")}
            self.assertEqual(len(set(svgs.values())), 3)
            for svg in svgs.values():
                ET.fromstring(svg)  # parses as XML

    def test_hybrid_shows_skeleton_clay_does_not(self):
        act = EXAMPLES[0]
        self.assertIn("stroke-dasharray", render(act, "hybrid"))
        self.assertNotIn("stroke-dasharray", render(act, "clay"))
        self.assertIn("north-workshop", render(act, "hybrid"))
        self.assertNotIn("north-workshop #101", render(act, "clay").split("<desc>")[1])

    def test_act_is_a_fingerprint(self):
        a, b = EXAMPLES[0], Act(**{**EXAMPLES[0].__dict__, "m": 25})
        self.assertNotEqual(render(a, "clay"), render(b, "clay"))
        self.assertNotEqual(encode_pits(a), encode_pits(b))

    def test_zero_measure_is_typed_not_absent(self):
        svg = render(EXAMPLES[2], "hybrid")  # NOTE, m=0
        self.assertIn('data-field="m"', svg)
        self.assertIn("m · 0", svg)
        self.assertIn('data-glyph="zero-cup"', svg)


class TestGlyphVocabularyV2(unittest.TestCase):
    def test_registry_one_glyph_one_meaning(self):
        meanings = [m for _, m, _, _ in tablet.GLYPHS.values()]
        self.assertEqual(len(meanings), len(set(meanings)))

    def test_every_registered_glyph_draws(self):
        for kind in tablet.GLYPHS:
            if kind in ("axis-square", "fiducial", "pit"):
                continue  # machine marks drawn by render/specimen, not glyph()
            ET.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg">{tablet.glyph(kind, 45, 45)}</svg>')

    def test_phase_glyphs_are_distinct_and_not_quantity_tokens(self):
        self.assertEqual(len(set(tablet.PHASE_GLYPH.values())), 4)
        self.assertTrue(set(tablet.PHASE_GLYPH.values()).isdisjoint(
            {"cup", "crescent", "disk", "bowl", "ring"}))
        for phase, kind in tablet.PHASE_GLYPH.items():
            act = Act(**{**EXAMPLES[0].__dict__, "phase": phase})
            self.assertIn(f'data-glyph="{kind}"', render(act, "clay"))

    def test_relation_glyphs_distinct(self):
        self.assertEqual(len(set(tablet.RELATION_GLYPH.values())), 4)

    def test_no_v1_overloads_on_surface(self):
        # NOTE example: sample-adjacent checks — instant is diamond, not disk;
        # seal is sealstamp in clay; fiducials are square in hybrid.
        clay = render(EXAMPLES[0], "clay")
        self.assertIn('data-glyph="diamond"', clay)
        self.assertIn('data-glyph="sealstamp"', clay)
        self.assertIn('data-glyph="chevron"', clay)
        hybrid = render(EXAMPLES[0], "hybrid")
        self.assertIn('data-glyph="fiducial"', hybrid)
        self.assertIn('data-glyph="axis-square"', hybrid)
        self.assertIn('data-glyph="tag"', hybrid)

    def test_specimen_generated_from_registry(self):
        sheet = tablet.build_specimen()
        for kind in tablet.GLYPHS:
            self.assertIn(kind, sheet)


if __name__ == "__main__":
    unittest.main()
