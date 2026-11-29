"""Checks for what a lab engaged. Run: python3 -m unittest design.tests.test_engage"""
import unittest

from design.tests.support import elements, registers
from design.tests.test_working import LAB, WorkingCase


class EngageTests(WorkingCase):
    def setUp(self):
        super().setUp()
        elements.build(self.repo)
        registers.write(self.clone / "design/register/tools.csv",
                        ["id", "title", "kind", "path", "from_lab", "author", "date", "status"],
                        [{"id": "web", "title": "Browser interface", "kind": "interface", "path": "web/"}])
        (self.clone / "releases/alpha-1").mkdir(parents=True)

    def engage(self, ref, how="tests"):
        return self.run_tool("lab", "engage", LAB, ref, "--how", how)

    def refs(self):
        return [(e["ref"], e["how"]) for e in self.lab_json()["engages"]]

    def test_each_reference_kind_resolves(self):
        self.open()
        self.change("only in lab.txt")
        self.save()
        for ref in ("element:alpha-log", "section:alpha", "file:spec/kernel.descriptor", "file:only in lab.txt",
                    "tool:web", f"lab:{LAB}", "release:alpha-1"):
            self.assertEqual(self.engage(ref)[0], 0, ref)

    def test_unknown_references_are_refused_and_not_stored(self):
        for ref in ("element:alpha-nothing", "section:beta", "file:nowhere", "file:../x", "file:crates",
                    "tool:none", "lab:2026-01-01-none-claude", "release:alpha-9", "release:../labs",
                    "issue:3", "alpha-log"):
            code, out = self.engage(ref)
            self.assertEqual(code, 1, ref)
        self.assertEqual(self.refs(), [])

    def test_how_is_limited_to_the_four_words(self):
        self.assertEqual(self.engage("section:alpha", "likes")[0], 2)

    def test_adding_the_same_reference_twice_stores_it_once(self):
        self.engage("section:alpha")
        self.engage("section:alpha")
        self.engage("section:alpha", "demonstrates")
        self.assertEqual(self.refs(), [("section:alpha", "tests"), ("section:alpha", "demonstrates")])

    def test_save_records_changed_files_automatically(self):
        self.engage("section:alpha")
        self.open()
        self.change("crates/a/lib.rs")
        self.save()
        self.assertIn({"ref": "file:crates/a/lib.rs", "how": "changes", "auto": True}, self.lab_json()["engages"])
        self.change("crates/a/lib.rs", "original\n")
        self.save()
        self.assertEqual(self.refs(), [("section:alpha", "tests")])

    def test_a_reference_added_by_hand_is_not_duplicated_by_save(self):
        self.engage("file:crates/a/lib.rs", "changes")
        self.open()
        self.change("crates/a/lib.rs")
        self.save()
        self.assertEqual(self.refs(), [("file:crates/a/lib.rs", "changes")])

    def test_save_suggests_sections_without_adding_them(self):
        self.open()
        self.change("crates/a/lib.rs")
        self.assertIn("section:alpha", self.save())
        self.assertNotIn("section:alpha", [r for r, _ in self.refs()])

    def test_find_matches_names_ids_and_titles_case_insensitively(self):
        code, out = self.run_tool("lab", "find", "LOG")
        self.assertEqual(code, 0, out)
        self.assertIn("element:alpha-log", out)
        self.assertIn("section:alpha", self.run_tool("lab", "find", "alpha", "ground")[1])
        self.assertIn("tool:web", self.run_tool("lab", "find", "browser")[1])
        self.assertIn(f"lab:{LAB}", self.run_tool("lab", "find", "move", "mark")[1])


if __name__ == "__main__":
    unittest.main()
