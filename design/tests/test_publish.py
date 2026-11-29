"""Checks for checking and publishing labs. Run: python3 -m unittest design.tests.test_publish"""
import hashlib
import json
import os
import subprocess
import sys
import unittest

from design.tests.support import elements, git
from design.tests.test_working import LAB, WorkingCase

TOKEN = "ghp_" + "a1" * 18  # shaped like a token; not one


class PublishCase(WorkingCase):
    def setUp(self):
        super().setUp()
        elements.build(self.repo)
        self.open()
        self.change("crates/a/lib.rs")
        self.change("docs/new note é.md", "new\n")
        (self.work / "spec/kernel.descriptor").unlink()
        self.save()
        self.account()

    def account(self):
        readme = self.lab / "README.md"
        readme.write_text(readme.read_text() + "\nIt moved.\n")

    def publish(self):
        self.ok("lab", "index")
        return self.ok("lab", "publish", LAB, "--date", "2026-12-01")

    def check(self, *args):
        return self.run_tool("lab", "check", *args)

    def assertNotPublished(self, reason):
        code, out = self.run_tool("lab", "publish", LAB)
        self.assertEqual(code, 1, out)
        self.assertIn(reason, out)
        self.assertFalse((self.lab / "published.json").exists())

    def assertCheckFails(self, reason):
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertIn(reason, out)


class PublishTests(PublishCase):
    def test_publish_writes_the_list_patch_and_hashes(self):
        self.publish()
        listed = (self.lab / "files.csv").read_text().splitlines()
        self.assertEqual(listed[0], "path,change,sha256,base_sha256")
        self.assertEqual([line.split(",")[:2] for line in listed[1:]],
                         [["crates/a/lib.rs", "changed"], ["docs/new note é.md", "new"], ["spec/kernel.descriptor", "removed"]])
        record = json.loads((self.lab / "published.json").read_text())
        self.assertEqual(record["date"], "2026-12-01")
        self.assertNotIn("published.json", record["files"])
        for name in ("lab.json", "README.md", "changes.patch", "files.csv", "files/docs/new note é.md"):
            self.assertEqual(record["files"][name], hashlib.sha256((self.lab / name).read_bytes()).hexdigest(), name)
        self.assertEqual(self.check()[0], 0, self.check()[1])

    def test_the_patch_rebuilds_the_lab_on_its_base(self):
        self.publish()
        fresh = self.base_dir / "fresh"
        git(self.clone, "worktree", "add", "-q", "--detach", str(fresh), self.base)
        git(fresh, "apply", "--binary", str(self.lab / "changes.patch"))
        self.assertEqual((fresh / "docs/new note é.md").read_text(), "new\n")
        self.assertEqual((fresh / "crates/a/lib.rs").read_text(), "changed\n")
        self.assertFalse((fresh / "spec/kernel.descriptor").exists())

    def test_the_patch_ignores_personal_diff_settings(self):
        git(self.clone, "config", "diff.noprefix", "true")
        self.publish()
        self.assertIn("diff --git a/crates/a/lib.rs b/crates/a/lib.rs", (self.lab / "changes.patch").read_text())

    def test_a_base_not_on_main_is_refused(self):
        git(self.clone, "commit", "-q", "--allow-empty", "-m", "local only")
        data = self.lab_json()
        data["base"]["commit"] = self.head()
        (self.lab / "lab.json").write_text(json.dumps(data))
        self.assertNotPublished("not on origin/main")

    def test_files_that_differ_from_the_working_folder_are_refused(self):
        self.change("crates/a/lib.rs", "later\n")
        self.assertNotPublished("working folder")

    def test_publishing_without_a_working_folder_is_allowed(self):
        git(self.clone, "worktree", "remove", "--force", str(self.work))
        self.publish()

    def test_an_unknown_reference_is_refused(self):
        data = self.lab_json()
        data["engages"].append({"ref": "element:alpha-gone", "how": "tests"})
        (self.lab / "lab.json").write_text(json.dumps(data))
        self.assertNotPublished("element:alpha-gone")

    def test_nothing_recorded_or_written_is_refused(self):
        readme = self.lab / "README.md"
        readme.write_text(readme.read_text().replace("\nIt moved.\n", ""))
        self.assertNotPublished("nothing recorded")

    def test_an_altered_evidence_output_is_refused(self):
        self.ok("lab", "test", LAB, "--by", "claude", "--", sys.executable, "-c", "print(1)")
        next((self.lab / "evidence").glob("*.stdout")).write_bytes(b"2\n")
        self.assertNotPublished("does not match")

    def test_a_symbolic_link_is_refused(self):
        (self.lab / "artifacts/link").symlink_to(self.base_dir)
        self.assertNotPublished("symbolic link")

    def test_a_token_is_refused_and_not_repeated_in_the_message(self):
        (self.lab / "artifacts/notes.txt").write_text(f"key {TOKEN}\n")
        self.assertNotPublished("artifacts/notes.txt")
        self.assertNotIn(TOKEN, self.run_tool("lab", "publish", LAB)[1])
        self.assertCheckFails("looks like a secret")

    def test_an_env_file_is_refused(self):
        (self.lab / "artifacts/.env").write_text("A=1\n")
        self.assertNotPublished(".env")

    def test_a_machine_path_added_to_a_file_is_refused(self):
        self.change("crates/a/lib.rs", "original\nsee /home/someone/notes\n")
        self.save()
        self.assertNotPublished("machine path")

    def test_an_existing_path_in_an_unchanged_line_is_allowed(self):
        git(self.clone, "worktree", "remove", "--force", str(self.work))
        self.write("docs/old.md", "kept at /home/someone/x\n")
        git(self.clone, "add", "docs/old.md")
        git(self.clone, "commit", "-q", "-m", "old")
        git(self.clone, "push", "-q", "origin", "HEAD:main")
        data = self.lab_json()
        data["base"]["commit"] = self.head()
        (self.lab / "lab.json").write_text(json.dumps(data))
        self.open()
        self.change("docs/old.md", "kept at /home/someone/x\nmore\n")
        self.save()
        self.publish()

    def test_a_web_address_with_home_in_it_is_not_a_machine_path(self):
        (self.lab / "artifacts/a.md").write_text("see https://example.com/home/page\n")
        self.publish()

    def test_over_five_megabytes_is_refused(self):
        (self.lab / "artifacts/big.bin").write_bytes(b"\0" * (5 * 1024 * 1024))
        self.assertNotPublished("5 MB")

    def test_a_file_git_would_ignore_is_refused(self):
        (self.lab / "artifacts/__pycache__").mkdir()
        (self.lab / "artifacts/__pycache__/x.pyc").write_bytes(b"x")
        self.write(".gitignore", "/target\n__pycache__/\n")
        self.assertNotPublished("Git ignores")

    def test_publish_twice_is_refused(self):
        self.publish()
        code, out = self.run_tool("lab", "publish", LAB)
        self.assertEqual(code, 1)
        self.assertIn("already published", out)

    def test_a_changed_published_file_fails_check(self):
        self.publish()
        (self.lab / "files/crates/a/lib.rs").write_text("rewritten\n")
        self.assertCheckFails("files/crates/a/lib.rs changed")

    def test_a_deleted_published_file_fails_check(self):
        self.publish()
        (self.lab / "README.md").unlink()
        self.assertCheckFails("README.md is missing")

    def test_a_new_note_is_allowed_and_any_other_new_file_is_not(self):
        self.publish()
        self.ok("lab", "note", LAB, "Later.", "--by", "claude")
        self.assertEqual(self.check()[0], 0, self.check()[1])
        (self.lab / "artifacts/late.txt").write_text("late\n")
        self.assertCheckFails("artifacts/late.txt was added")

    def test_a_note_on_main_cannot_be_rewritten(self):
        self.publish()
        self.ok("lab", "note", LAB, "Later.", "--by", "claude")
        self.commit_upstream("published with a note")
        next((self.lab / "notes").glob("*.md")).write_text("different\n")
        self.assertCheckFails("notes/")

    def test_rewriting_published_json_fails_once_it_is_on_main(self):
        self.publish()
        self.commit_upstream("publish")
        (self.lab / "README.md").write_text("rewritten\n")
        record = json.loads((self.lab / "published.json").read_text())
        record["files"]["README.md"] = hashlib.sha256(b"rewritten\n").hexdigest()
        (self.lab / "published.json").write_text(json.dumps(record))
        self.assertCheckFails("published.json differs from main")

    def test_removing_a_published_lab_that_is_on_main_fails_check(self):
        self.publish()
        self.commit_upstream("publish")
        (self.lab / "published.json").unlink()
        self.assertCheckFails("published.json differs from main")

    def test_status_rows_on_main_must_be_unchanged(self):
        self.publish()
        self.commit_upstream("publish")
        path = self.clone / "labs/status.csv"
        path.write_text(path.read_text().replace(",open,", ",accepted,"))
        self.ok("lab", "index")
        self.assertCheckFails("status.csv")

    def test_a_branch_behind_main_is_not_failed_for_what_it_lacks(self):
        self.publish()
        self.commit_upstream("publish")
        git(self.clone, "checkout", "-q", "-b", "older", self.base)
        self.assertEqual(self.check()[0], 0, self.check()[1])

    def test_check_fails_when_generated_tables_are_stale(self):
        self.publish()
        (self.clone / "labs/labs.csv").write_text("stale\n")
        self.assertCheckFails("labs.csv is stale")

    def test_check_fails_when_a_published_base_leaves_main(self):
        self.publish()
        empty = git(self.clone, "hash-object", "-t", "tree", os.devnull)
        other = git(self.clone, "commit-tree", empty, "-m", "rewritten history")
        git(self.clone, "update-ref", "refs/remotes/origin/main", other)
        self.assertCheckFails("not on origin/main")

    def test_a_run_of_an_earlier_state_is_reported_as_a_warning(self):
        self.ok("lab", "test", LAB, "--by", "claude", "--", sys.executable, "-c", "pass")
        self.change("crates/a/lib.rs", "after the run\n")
        self.save()
        self.ok("lab", "index")
        code, out = self.check(LAB)
        self.assertEqual(code, 0, out)
        self.assertIn("earlier state", out)

    def test_checking_all_labs_does_not_fail_on_unfinished_work(self):
        self.ok("lab", "new", "Unfinished", "--question", "q", "--author", "claude", "--date", "2026-12-02")
        self.ok("lab", "index")
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("not ready to publish", out)

    def test_check_writes_nothing(self):
        self.ok("lab", "index")
        before = git(self.clone, "status", "--porcelain", "--untracked-files=all")
        self.check()
        self.assertEqual(git(self.clone, "status", "--porcelain", "--untracked-files=all"), before)

    def test_in_place_lab_reports_machine_paths_as_warnings(self):
        self.write("experiments/x/log.txt", "ran in /home/someone/x\n")
        self.commit_upstream("old experiment")
        self.ok("lab", "new", "Old", "--question", "q", "--author", "claude", "--date", "2026-11-01", "--in-place", "experiments/x/")
        old = "2026-11-01-old-claude"
        readme = self.clone / "labs" / old / "README.md"
        readme.write_text(readme.read_text() + "\nAn account.\n")
        self.ok("lab", "index")
        code, out = self.run_tool("lab", "publish", old)
        self.assertEqual(code, 0, out)
        self.assertIn("experiments/x/log.txt", out)
        code, out = self.check()
        self.assertEqual(code, 0, out)
        self.assertIn("experiments/x/log.txt contains a machine path", out)


class UnpublishedOnMainTests(PublishCase):
    """A lab frozen on a branch is checked as strictly as one being published."""

    def rehash(self, *names):
        record = json.loads((self.lab / "published.json").read_text())
        for name in names:
            record["files"][name] = hashlib.sha256((self.lab / name).read_bytes()).hexdigest()
        (self.lab / "published.json").write_text(json.dumps(record))

    def forge(self):
        record = {"date": "2026-12-01", "files": {p.relative_to(self.lab).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                                                  for p in self.lab.rglob("*") if p.is_file()}}
        (self.lab / "published.json").write_text(json.dumps(record))
        self.ok("lab", "index")

    def test_a_hand_written_published_json_does_not_skip_the_rules(self):
        data = self.lab_json()
        data["engages"].append({"ref": "element:alpha-gone", "how": "tests"})
        (self.lab / "lab.json").write_text(json.dumps(data))
        self.forge()
        self.assertCheckFails("element:alpha-gone")
        self.assertCheckFails("changes.patch does not match")

    def test_a_patch_that_does_not_match_the_files_fails(self):
        self.publish()
        (self.lab / "changes.patch").write_text("key " + TOKEN + "\n")
        self.rehash("changes.patch")
        self.assertCheckFails("changes.patch does not match")

    def test_a_file_list_that_does_not_match_the_files_fails(self):
        self.publish()
        (self.lab / "files.csv").write_text("path,change,sha256,base_sha256\n")
        self.rehash("files.csv")
        self.assertCheckFails("files.csv does not match")

    def test_publication_files_in_an_unpublished_lab_fail_check_and_are_replaced_by_publish(self):
        (self.lab / "changes.patch").write_text("key " + TOKEN + "\n")
        self.ok("lab", "index")
        self.assertCheckFails("changes.patch was not made by publishing")
        self.publish()
        self.assertNotIn(TOKEN, (self.lab / "changes.patch").read_text())

    def test_a_lab_already_on_main_is_not_judged_again_by_todays_indexes(self):
        self.ok("lab", "engage", LAB, "element:alpha-log", "--how", "tests")
        self.publish()
        self.commit_upstream("publish")
        (self.clone / "design/register/elements.csv").write_text("id,section,kind,name\n")
        self.assertEqual(self.check()[0], 0, self.check()[1])


class MalformedLabTests(PublishCase):
    def second(self):
        self.ok("lab", "new", "Second", "--question", "q", "--author", "claude", "--date", "2026-12-02")
        (self.clone / "labs/2026-12-02-second-claude/artifacts/t.txt").write_text(TOKEN)

    def assertReported(self, *reasons):
        code, out = self.check()
        self.assertEqual(code, 1, out)
        self.assertNotIn("Traceback", out)
        for reason in reasons:
            self.assertIn(reason, out)

    def test_a_base_that_is_not_a_full_commit_id_is_refused(self):
        for value in ("origin/main", "HEAD", "--all", self.base[:12]):
            data = self.lab_json()
            data["base"]["commit"] = value
            (self.lab / "lab.json").write_text(json.dumps(data))
            self.assertNotPublished("full commit id")
            self.assertReported("full commit id")

    def test_unreadable_lab_files_are_failures_and_other_labs_are_still_checked(self):
        self.ok("lab", "index")
        self.second()
        good = (self.lab / "lab.json").read_text()
        missing = json.loads(good)
        del missing["base"]
        for broken in (good[:40], json.dumps(missing), "[]", json.dumps({**json.loads(good), "engages": ["x"]})):
            (self.lab / "lab.json").write_text(broken)
            self.assertReported(f"{LAB}", "looks like a secret")

    def test_unreadable_evidence_and_records_are_failures(self):
        (self.lab / "evidence/runs.jsonl").write_text("3\n")
        self.ok("lab", "index")
        self.assertEqual(self.run_tool("lab", "check", LAB)[0], 1)
        for record in ('{"files": []}', "[]", "nonsense"):
            (self.lab / "published.json").write_text(record)
            self.assertReported("cannot be read")

    def test_index_names_a_malformed_record_without_a_traceback(self):
        (self.lab / "published.json").write_text("nonsense")
        code, out = self.run_tool("lab", "index")
        self.assertEqual(code, 1, out)
        self.assertIn(f"{LAB}/published.json cannot be read", out)

    def test_a_folder_that_is_not_a_lab_id_is_one_failure_among_others(self):
        self.ok("lab", "index")
        self.second()
        (self.clone / "labs/Notes").mkdir()
        (self.clone / "labs/Notes/lab.json").write_text("{}")
        self.assertReported("Notes", "looks like a secret")


if __name__ == "__main__":
    unittest.main()
