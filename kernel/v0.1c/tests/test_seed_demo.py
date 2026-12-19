"""Demo seeder: rich counts, idempotent rerun, non-demo guard."""
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]
                       / "app"))
import seed_demo  # noqa: E402


class SeedDemoTest(unittest.TestCase):
    def test_seed_rerun_and_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            ws = pathlib.Path(tmp) / "ws"
            first = seed_demo.seed(ws)["boards"]
            self.assertEqual(first["babb-work"]["questions"], 8)
            self.assertEqual(first["babb-work"]["notes"], 8)
            self.assertGreater(first["babb-work"]["facet_assertions"],
                               50)
            self.assertEqual(first["babb-work"]["refusals"], 2)
            self.assertTrue(first["babb-work"]["chain"]["ok"])
            self.assertEqual(first["demo-books"]["acts"], 5)
            second = seed_demo.seed(ws)["boards"]
            self.assertEqual(first, second)  # idempotent, adds nothing
            (ws / ".writer" / seed_demo.MARKER_NAME).unlink()
            with self.assertRaises(seed_demo.SeedRefusal):
                seed_demo.seed(ws)  # non-demo board never overwritten


if __name__ == "__main__":
    unittest.main()
