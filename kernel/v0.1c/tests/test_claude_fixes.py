"""Board-name validation, CAS HTTP shape, provisioning kinds.

Run with app modules importable (server test harness overlays stage).
"""
import pathlib
import sys
import tempfile
import unittest

APP = pathlib.Path(__file__).resolve().parents[1] / "app"
sys.path.insert(0, str(APP))

import writer_boundary as wb  # noqa: E402


class BoardName(unittest.TestCase):
    def test_rejects_traversal_and_separators(self):
        for bad in ("../../x", "../x", "a/b", "a\\b", "", ".", "..",
                    "a\x00b", "a\nb", None, 3):
            with self.assertRaises(wb.EnvelopeError, msg=repr(bad)):
                wb.validate_board_name(bad)

    def test_accepts_plain_names(self):
        # CASE-01: board names fold to the closed lowercase grammar;
        # "Board.2" (dot) now refuses instead of naming a directory.
        for given, folded in (("babb-work", "babb-work"),
                              ("board_1", "board_1"),
                              ("Babb-Work", "babb-work")):
            self.assertEqual(wb.validate_board_name(given), folded)
        with self.assertRaises(wb.EnvelopeError):
            wb.validate_board_name("Board.2")

    def test_writer_board_creates_nothing_outside(self):
        with tempfile.TemporaryDirectory() as td:
            ws = pathlib.Path(td) / "ws"
            ws.mkdir()
            writer = wb.Writer(ws, judge=lambda a, acts: None)
            with self.assertRaises(wb.EnvelopeError):
                writer.board("../../x")
            self.assertFalse((pathlib.Path(td) / "x").exists())
            self.assertEqual(list(ws.iterdir()),
                             [ws / "cas"] if (ws / "cas").exists() else [])


class CasStoreHttpShape(unittest.TestCase):
    def test_put_read_missing_corrupt(self):
        with tempfile.TemporaryDirectory() as td:
            cas = wb.CasStore(pathlib.Path(td) / "cas")
            digest = cas.put("long return text".encode())
            self.assertTrue(digest.startswith("sha256:"))
            self.assertEqual(cas.status(digest), "present-verified")
            self.assertEqual(cas.get(digest).decode(), "long return text")
            missing = "sha256:" + "0" * 64
            self.assertEqual(cas.status(missing), "missing")
            (pathlib.Path(td) / "cas" / digest[7:]).write_bytes(b"tamper")
            self.assertEqual(cas.status(digest), "corrupt")
            with self.assertRaises(wb.EnvelopeError):
                cas.get(digest)
            with self.assertRaises(wb.EnvelopeError):
                cas.status("sha256:not-hex")


if __name__ == "__main__":
    unittest.main()
