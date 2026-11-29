"""Checks for working folders. Run: python3 -m unittest design.tests.test_working"""
import json
import os
import unittest
from pathlib import Path

from design.tests.support import RepoCase, git

LAB = "2026-11-30-move-a-mark-claude"


class WorkingCase(RepoCase):
    lab_id = LAB

    def setUp(self):
        super().setUp()
        self.base = self.head()
        self.ok("lab", "new", "Move a Mark", "--question", "q", "--author", "claude", "--date", "2026-11-30")
        self.lab = self.clone / "labs" / LAB
        self.work = Path(os.environ["STREAM_LAB_WORK"]) / f"stream-lab--{LAB}"

    def ok(self, *args):
        code, out = self.run_tool(*args)
        self.assertEqual(code, 0, out)
        return out

    def refused(self, reason, *args):
        code, out = self.run_tool(*args)
        self.assertEqual(code, 1, out)
        self.assertIn(reason, out)

    def open(self):
        self.ok("lab", "open", self.lab_id)
        return self.work

    def save(self):
        return self.ok("lab", "save", self.lab_id)

    def change(self, path, text="changed\n"):
        target = self.work / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def lab_files(self, lab=None):
        root = (lab or self.lab) / "files"
        return sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file() and p != root / ".gitkeep")

    def lab_json(self):
        return json.loads((self.lab / "lab.json").read_text())


class WorkingTests(WorkingCase):
    def test_open_gives_the_base_with_the_labs_files(self):
        self.open()
        self.change("crates/a/lib.rs")
        (self.work / "spec/kernel.descriptor").unlink()
        self.save()
        git(self.clone, "worktree", "remove", "--force", str(self.work))
        self.open()
        self.assertEqual((self.work / "crates/a/lib.rs").read_text(), "changed\n")
        self.assertFalse((self.work / "spec/kernel.descriptor").exists())
        self.assertEqual(git(self.work, "rev-parse", "HEAD"), self.base)

    def test_save_keeps_only_what_differs(self):
        self.open()
        self.change("crates/a/lib.rs")
        self.change("docs/new note é.md", "new\n")
        (self.work / "spec/kernel.descriptor").unlink()
        self.save()
        self.assertEqual(self.lab_files(), ["crates/a/lib.rs", "docs/new note é.md"])
        self.assertEqual(self.lab_json()["removed"], ["spec/kernel.descriptor"])

    def test_reverting_a_file_removes_it_from_the_lab(self):
        self.open()
        self.change("crates/a/lib.rs")
        self.save()
        self.change("crates/a/lib.rs", "original\n")
        self.save()
        self.assertEqual(self.lab_files(), [])
        self.assertTrue((self.lab / "files/.gitkeep").is_file())

    def test_work_committed_in_the_working_folder_is_still_captured(self):
        self.open()
        self.change("crates/a/lib.rs")
        git(self.work, "commit", "-q", "-am", "in the working folder")
        self.save()
        self.assertEqual(self.lab_files(), ["crates/a/lib.rs"])

    def test_ignored_files_are_not_captured(self):
        self.open()
        self.change("target/debug/out.bin")
        self.save()
        self.assertEqual(self.lab_files(), [])

    def test_a_symbolic_link_is_refused_and_files_are_unchanged(self):
        self.open()
        self.change("crates/a/lib.rs")
        self.save()
        (self.work / "docs").mkdir(exist_ok=True)
        (self.work / "docs/link.md").symlink_to(self.base_dir / "elsewhere")
        self.change("crates/a/lib.rs", "newer\n")
        self.refused("symbolic link", "lab", "save", LAB)
        self.assertEqual((self.lab / "files/crates/a/lib.rs").read_text(), "changed\n")

    def test_changes_under_labs_or_releases_are_refused(self):
        self.open()
        for path in ("labs/x/lab.json", "releases/alpha-1/intro.md"):
            self.change(path)
            self.refused(path, "lab", "save", LAB)
            (self.work / path).unlink()

    def test_save_before_open_is_refused(self):
        self.refused("lab open", "lab", "save", LAB)

    def test_save_refuses_when_files_were_edited_directly(self):
        self.open()
        self.save()
        (self.lab / "files/crates/a").mkdir(parents=True)
        (self.lab / "files/crates/a/lib.rs").write_text("hand edit\n")
        self.refused("outside the working folder", "lab", "save", LAB)
        self.assertEqual((self.lab / "files/crates/a/lib.rs").read_text(), "hand edit\n")

    def test_open_again_is_harmless_when_captured_and_refused_when_not(self):
        self.open()
        self.change("crates/a/lib.rs")
        self.save()
        self.open()
        self.change("crates/a/lib.rs", "uncaptured\n")
        self.refused("not captured", "lab", "open", LAB)
        self.assertEqual((self.work / "crates/a/lib.rs").read_text(), "uncaptured\n")

    def test_an_executable_bit_survives(self):
        self.open()
        self.change("run.sh")
        (self.work / "run.sh").chmod(0o755)
        self.save()
        self.assertTrue(os.access(self.lab / "files/run.sh", os.X_OK))
        self.open()

    def test_a_lab_based_on_a_published_lab_starts_from_its_files(self):
        self.open()
        self.change("crates/a/lib.rs", "from parent\n")
        self.change("parent only.txt", "parent\n")
        self.save()
        (self.lab / "published.json").write_text("{}")
        self.ok("lab", "new", "Child", "--question", "q", "--author", "claude", "--date", "2026-12-01", "--base", LAB)
        child = self.clone / "labs/2026-12-01-child-claude"
        self.assertEqual(json.loads((child / "lab.json").read_text())["base"], {"commit": self.base, "from": LAB})
        self.lab_id, self.work = child.name, self.work.parent / f"stream-lab--{child.name}"
        self.open()
        self.assertEqual((self.work / "crates/a/lib.rs").read_text(), "from parent\n")
        self.change("parent only.txt", "child\n")
        self.save()
        self.assertEqual(self.lab_files(child), ["parent only.txt"])

    def test_a_base_lab_that_is_not_published_is_refused(self):
        self.refused("not published", "lab", "new", "Child", "--question", "q", "--author", "claude",
                     "--date", "2026-12-01", "--base", LAB)
        self.assertFalse((self.clone / "labs/2026-12-01-child-claude").exists())

    def test_a_published_lab_cannot_be_saved(self):
        self.open()
        (self.lab / "published.json").write_text("{}")
        self.refused("published", "lab", "save", LAB)

    def test_an_in_place_lab_opens_its_base_and_cannot_be_saved(self):
        self.ok("lab", "new", "Old", "--question", "q", "--author", "claude", "--date", "2026-11-01", "--in-place", "crates/")
        self.lab_id, self.work = "2026-11-01-old-claude", self.work.parent / "stream-lab--2026-11-01-old-claude"
        self.open()
        self.assertEqual((self.work / "crates/a/lib.rs").read_text(), "original\n")
        self.refused("in place", "lab", "save", self.lab_id)

    def test_open_leaves_other_working_folders_alone(self):
        other, away = self.base_dir / "other", self.base_dir / "away"
        git(self.clone, "worktree", "add", "-q", "--detach", str(other), self.base)
        (other / "staged.txt").write_text("staged\n")
        git(other, "add", "staged.txt")
        other.rename(away)
        self.open()
        away.rename(other)
        self.assertIn("staged.txt", git(other, "status", "--porcelain"))

    def test_a_missing_working_folder_that_git_still_lists_is_not_discarded(self):
        self.open()
        self.change("staged.txt")
        git(self.work, "add", "staged.txt")
        away = self.base_dir / "away"
        self.work.rename(away)
        self.refused("git worktree", "lab", "open", LAB)
        away.rename(self.work)
        self.assertIn("staged.txt", git(self.work, "status", "--porcelain"))

    def test_a_folder_replaced_by_a_file_and_back_opens_again(self):
        self.open()
        (self.work / "crates/a/lib.rs").unlink()
        (self.work / "crates/a").rmdir()
        self.change("crates/a", "now a file\n")
        (self.work / "spec/kernel.descriptor").unlink()
        self.change("spec/kernel.descriptor/part", "now a folder\n")
        self.save()
        git(self.clone, "worktree", "remove", "--force", str(self.work))
        self.open()
        self.assertEqual((self.work / "crates/a").read_text(), "now a file\n")
        self.assertEqual((self.work / "spec/kernel.descriptor/part").read_text(), "now a folder\n")
        self.open()


if __name__ == "__main__":
    unittest.main()
