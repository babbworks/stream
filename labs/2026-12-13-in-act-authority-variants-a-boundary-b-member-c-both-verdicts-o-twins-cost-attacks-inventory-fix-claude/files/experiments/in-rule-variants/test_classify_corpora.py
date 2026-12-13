"""Corpus classification: counts, no undeclared divergence, no observer errors."""
import collections, subprocess, sys, json, unittest, os
HERE = os.path.dirname(os.path.abspath(__file__))

class Corpora(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "classify_corpora.py"), "--json"],
                             capture_output=True, text=True, check=True).stdout
        cls.d = json.loads(out)

    def test_no_observer_errors(self):
        self.assertFalse(self.d["errors"])

    def test_no_undeclared_divergence(self):
        self.assertEqual([r for r in self.d["rows"] if r["bucket"] == "undeclared divergence"], [])

    def test_total_and_not_modelled_never_agreement(self):
        c = collections.Counter(r["bucket"] for r in self.d["rows"])
        self.assertEqual(sum(c.values()), 1043)
        self.assertEqual(c["not modelled"], 7 + 1 + 2 + 3 + 26 + 1)
        self.assertGreater(c["same"], 0)

    def test_every_divergence_names_a_rule(self):
        for r in self.d["rows"]:
            if r["bucket"].startswith("declared"):
                self.assertTrue(r["rule"], r)

if __name__ == "__main__":
    unittest.main()
