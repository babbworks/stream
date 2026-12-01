"""Checks for the STREAM Design index and prose, in-repo copy.

Canonical copy: this test lives in babbworks/stream under design/tests/ and is
kept byte-identical in logic with the babb-home copy in scripts/tests/
(see design/README.md). The babb-home copy additionally checks the built
Design page (_site) and preview; this copy checks only what lives in this
repo: the index, the prose files, and the sources they cite. Run from the
stream repo root: `python3 -m unittest design.tests.test_design` (or
`python3 design/tests/test_design.py`).
"""
import json
import os
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STREAM_REPO = Path(os.environ.get("STREAM_REPO", str(ROOT)))  # in-repo: this checkout
INDEX = ROOT / "design" / "stream.json"
PARTS = {"genesis", "fundamentals", "elements", "critical", "open"}
VERSIONS = {"v0a", "adopted", None}
STATES = {"open", "proposed", None}
KINDS = {"math", "logic", "grammar", "definition", "question"}


def index():
    return json.loads(INDEX.read_text(encoding="utf-8"))


def section_file(section_id):
    return ROOT / "design" / "stream" / f"{section_id}.md"



def design_html():
    page = PAGE.read_text(encoding="utf-8")
    return page[page.index("<!-- design:start -->"):page.index("<!-- design:end -->")]


class IndexTests(unittest.TestCase):
    def test_sections_are_well_formed(self):
        sections = index()["sections"]
        ids = [s["id"] for s in sections]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(sections), 15)
        for s in sections:
            self.assertIn(s["part"], PARTS, s["id"])
            self.assertNotIn("standing", s, s["id"])
            self.assertIn(s["version"], VERSIONS, s["id"])
            self.assertIn(s["state"], STATES, s["id"])
            self.assertTrue(s["version"] or s["state"], s["id"])
            basis = s["basis"]
            self.assertTrue(basis.get("owner") or (basis.get("source") in s["sources"] and basis.get("quote")), s["id"])
            self.assertTrue(s["sources"] and s["commit"], s["id"])

    def test_published_sections_have_a_plain_opening(self):
        published = [s for s in index()["sections"] if s["published"]]
        self.assertTrue(published)
        for s in published:
            text = section_file(s["id"]).read_text(encoding="utf-8")
            self.assertTrue(text.startswith("---\n---\n"), s["id"])
            self.assertIn("{: .plain}", text, s["id"])
            self.assertIn("### Open questions", text, s["id"])
            self.assertTrue(s["commit"] and s["changes"], s["id"])

    @unittest.skipUnless((STREAM_REPO / ".git").exists(), "no local Stream clone")
    def test_sources_exist_on_default_branch(self):
        for s in index()["sections"]:
            for path in s["sources"]:
                found = subprocess.run(["git", "-C", str(STREAM_REPO), "cat-file", "-e", f"origin/main:{path.rstrip('/')}"])
                self.assertEqual(found.returncode, 0, f"{s['id']}: {path}")


    @unittest.skipUnless((STREAM_REPO / ".git").exists(), "no local Stream clone")
    def test_basis_quotes_are_in_their_sources(self):
        for s in index()["sections"]:
            basis = s["basis"]
            if basis.get("owner"):
                continue
            text = subprocess.run(["git", "-C", str(STREAM_REPO), "show", f"origin/main:{basis['source']}"], capture_output=True, text=True, check=True).stdout
            flat = lambda value: " ".join(re.sub(r"(?m)^\s*>\s?", "", value).replace("*", "").split())
            self.assertIn(flat(basis["quote"]), flat(text), s["id"])

    def test_version_names_agree(self):
        data = index()
        declared = set(json.loads((ROOT / "design" / "schema.json").read_text(encoding="utf-8"))["versions"])
        listed = {version["id"] for version in data["versions"]}
        self.assertIn(data["current"], listed)
        self.assertLessEqual(listed, declared)
        for s in data["sections"]:
            marks = re.findall(r'data-version="([^"]*)"', section_file(s["id"]).read_text(encoding="utf-8"))
            self.assertLessEqual(set(marks), declared, s["id"])
            self.assertLessEqual(set(marks) - {"adopted", "none"}, listed, s["id"])

    def test_version_bundle_lists_critical_and_supporting_documents(self):
        bundle = index()["versions"][0]
        self.assertEqual(bundle["id"], index()["current"])
        self.assertEqual({d["role"] for d in bundle["documents"]}, {"critical", "supporting"})



# Website-side checks (built Design page, preview logic.json, babb-home CLI)
# live ONLY in the babb-home copy (scripts/tests/test_design.py): PreviewTests,
# PageTests and CliTests. They need a Jekyll build and the babb-home CLI and
# cannot run in this repo. This copy checks only what lives in this repo.


if __name__ == "__main__":
    unittest.main()
