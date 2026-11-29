"""Checks for creating labs. Run: python3 -m unittest design.tests.test_labs"""
import json
import unittest

from design.tests.support import RepoCase, git

NEW = ("lab", "new", "Move a Mark", "--question", "Can it move?", "--author", "claude", "--date", "2026-11-30")
LAB = "2026-11-30-move-a-mark-claude"


class NewLabTests(RepoCase):
    def lab(self):
        return self.clone / "labs" / LAB

    def assertRefused(self, args, reason):
        code, out = self.run_tool(*args)
        self.assertEqual(code, 1, out)
        self.assertIn(reason, out)

    def test_new_creates_the_whole_folder(self):
        code, out = self.run_tool(*NEW)
        self.assertEqual(code, 0, out)
        for name in ("AGENTS.md", "CLAUDE.md", "README.md", "lab.json", "files/.gitkeep",
                     "artifacts/.gitkeep", "evidence/.gitkeep", "notes/.gitkeep"):
            self.assertTrue((self.lab() / name).is_file(), name)
        data = json.loads((self.lab() / "lab.json").read_text())
        self.assertEqual(data["base"], {"commit": self.head(), "from": None})
        self.assertEqual((data["kind"], data["removed"], data["engages"]), ("changes", [], []))
        guide = (self.lab() / "AGENTS.md").read_text()
        for text in ("Question: Can it move?", f"lab save {LAB}", "Do not mark a lab accepted or rejected"):
            self.assertIn(text, guide)
        self.assertEqual((self.lab() / "CLAUDE.md").read_text(), "@AGENTS.md\n")

    def test_the_guidance_names_no_path_from_this_machine(self):
        self.run_tool(*NEW)
        guide = (self.lab() / "AGENTS.md").read_text()
        self.assertIn(f"stream-lab--{LAB}", guide)
        self.assertNotIn(str(self.base_dir), guide)

    def test_unknown_author_is_refused_and_nothing_is_created(self):
        self.assertRefused([a if a != "claude" else "nobody" for a in NEW], "unknown author")
        self.assertFalse((self.clone / "labs").exists())

    def test_the_same_id_twice_is_refused_and_the_first_is_untouched(self):
        self.run_tool(*NEW)
        (self.lab() / "README.md").write_text("mine\n")
        self.assertRefused(NEW, "already exists")
        self.assertEqual((self.lab() / "README.md").read_text(), "mine\n")

    def test_a_title_with_no_usable_letters_and_a_bad_date_are_refused(self):
        self.assertRefused(["lab", "new", "!!", "--question", "q", "--author", "claude"], "title")
        self.assertRefused([*NEW[:-1], "30 Nov"], "date")

    def test_a_base_not_on_main_is_refused(self):
        git(self.clone, "commit", "-q", "--allow-empty", "-m", "local only")
        self.assertRefused([*NEW, "--base", "HEAD"], "not on origin/main")
        self.assertFalse((self.clone / "labs").exists())

    def test_without_origin_main_the_refusal_says_so(self):
        git(self.clone, "update-ref", "-d", "refs/remotes/origin/main")
        self.assertRefused(NEW, "origin/main is not here")
        self.assertFalse((self.clone / "labs").exists())

    def test_in_place_lab_records_paths_and_has_no_files_folder(self):
        code, out = self.run_tool(*NEW, "--in-place", "crates/", "--in-place", "spec/kernel.descriptor")
        self.assertEqual(code, 0, out)
        data = json.loads((self.lab() / "lab.json").read_text())
        self.assertEqual((data["kind"], data["paths"]), ("in-place", ["crates/", "spec/kernel.descriptor"]))
        self.assertFalse((self.lab() / "files").exists())

    def test_an_in_place_path_missing_at_the_base_is_refused(self):
        self.assertRefused([*NEW, "--in-place", "nowhere/"], "nowhere/")
        self.assertFalse((self.clone / "labs").exists())


if __name__ == "__main__":
    unittest.main()
