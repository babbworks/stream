"""Checks for recorded evidence. Run: python3 -m unittest design.tests.test_evidence"""
import json
import os
import sys
import unittest

from design.tests.test_working import LAB, WorkingCase  # puts the tool on the path
from recordlib import evidence, labs

PY = sys.executable


class EvidenceTests(WorkingCase):
    def setUp(self):
        super().setUp()
        self.open()

    def run_command(self, command, by="claude"):
        self.ok("lab", "test", LAB, "--by", by, "--", *command)
        return self.runs()[-1]

    def runs(self):
        return evidence.runs(labs.load(self.repo, LAB))

    def output(self, run, stream="stdout"):
        return (self.lab / "evidence" / run[stream]["file"]).read_bytes()

    def python(self, code):
        return self.run_command([PY, "-c", code])

    def test_a_run_records_command_exit_output_and_state(self):
        self.change("crates/a/lib.rs")
        run = self.python("print('hello')")
        self.assertEqual((run["by"], run["exit"], run["base"], run["command"][0]), ("claude", 0, self.base, PY))
        self.assertEqual(self.output(run), b"hello\n")
        self.assertEqual(len(run["state"]), 64)
        self.assertFalse(run["changed_files"])
        self.assertEqual(self.lab_files(), ["crates/a/lib.rs"])
        self.assertEqual(sorted(run), sorted(["id", "time", "by", "command", "base", "state", "exit", "seconds",
                                              "stdout", "stderr", "redactions", "changed_files"]))

    def test_the_command_runs_in_the_working_folder(self):
        run = self.python("print(open('crates/a/lib.rs').read(), end='')")
        self.assertEqual(self.output(run), b"original\n")

    def test_a_failing_run_is_recorded(self):
        run = self.python("import sys; sys.stderr.write('no'); sys.exit(3)")
        self.assertEqual((run["exit"], self.output(run, "stderr")), (3, b"no"))

    def test_a_missing_command_is_recorded_as_exit_127(self):
        run = self.run_command(["no-such-command-anywhere"])
        self.assertEqual(run["exit"], 127)
        self.assertIn(b"no-such-command-anywhere", self.output(run, "stderr"))

    def test_machine_paths_are_replaced_and_counted(self):
        run = self.python("import os; print(os.getcwd()); print(os.path.expanduser('~'))")
        self.assertEqual(self.output(run), b"<work>\n~\n")
        self.assertEqual(run["redactions"], 2)

    def test_paths_in_the_command_itself_are_replaced(self):
        run = self.run_command([PY, "-c", "pass", str(self.work / "x")])
        self.assertEqual(run["command"][-1], "<work>/x")

    def test_binary_output_is_kept_byte_for_byte(self):
        run = self.python("import sys; sys.stdout.buffer.write(bytes([255, 0, 13, 10]))")
        self.assertEqual(self.output(run), bytes([255, 0, 13, 10]))

    def test_runs_are_only_appended(self):
        self.python("print(1)")
        first = (self.lab / "evidence/runs.jsonl").read_text()
        self.python("print(2)")
        self.assertTrue((self.lab / "evidence/runs.jsonl").read_text().startswith(first))
        self.assertEqual(len(self.runs()), 2)
        self.assertNotEqual(self.runs()[0]["id"], self.runs()[1]["id"])

    def test_a_run_that_changes_lab_files_is_flagged(self):
        before = self.python("pass")
        run = self.python("open('made by the run.txt', 'w').write('x')")
        self.assertTrue(run["changed_files"])
        self.assertEqual(run["state"], before["state"])
        self.assertEqual(self.lab_files(), ["made by the run.txt"])

    def test_build_output_goes_to_the_cache(self):
        wanted = os.path.join(os.environ["STREAM_CACHE"], "stream-lab", LAB)
        run = self.python("import os, sys; v = os.environ['CARGO_TARGET_DIR']; print(v); "
                          "sys.exit(v.split(os.sep)[-3:] != " + repr(wanted.split(os.sep)[-3:]) + ")")
        self.assertEqual((run["exit"], self.output(run)), (0, b"<cache>\n"))

    def test_an_unknown_author_cannot_record_a_run(self):
        self.refused("unknown author", "lab", "test", LAB, "--by", "nobody", "--", PY, "-c", "pass")
        self.assertEqual(self.runs(), [])

    def test_a_note_is_dated_and_kept(self):
        self.ok("lab", "note", LAB, "Saw it happen.", "--by", "muse")
        line = json.loads((self.lab / "evidence/notes.jsonl").read_text())
        self.assertEqual((line["by"], line["text"]), ("muse", "Saw it happen."))

    def test_a_note_on_a_published_lab_goes_to_notes(self):
        (self.lab / "published.json").write_text("{}")
        self.ok("lab", "note", LAB, "Later.", "--by", "muse")
        added = [p for p in (self.lab / "notes").iterdir() if p.suffix == ".md"]
        self.assertEqual(len(added), 1)
        self.assertIn("Later.", added[0].read_text())

    def test_attach_copies_a_file_in(self):
        source = self.base_dir / "picture.svg"
        source.write_text("<svg/>")
        self.ok("lab", "attach", LAB, str(source), "--as", "artifact")
        self.assertEqual((self.lab / "artifacts/picture.svg").read_text(), "<svg/>")

    def test_attach_refuses_links_and_existing_names(self):
        source = self.base_dir / "picture.svg"
        source.write_text("<svg/>")
        link = self.base_dir / "link.svg"
        link.symlink_to(source)
        self.refused("symbolic link", "lab", "attach", LAB, str(link), "--as", "artifact")
        self.ok("lab", "attach", LAB, str(source), "--as", "evidence")
        self.refused("already", "lab", "attach", LAB, str(source), "--as", "evidence")
        (self.base_dir / "runs.jsonl").write_text("forged\n")
        self.refused("already", "lab", "attach", LAB, str(self.base_dir / "runs.jsonl"), "--as", "evidence")

    def test_published_labs_take_no_runs_or_attachments(self):
        (self.lab / "published.json").write_text("{}")
        self.refused("published", "lab", "test", LAB, "--by", "claude", "--", PY, "-c", "pass")
        self.refused("published", "lab", "attach", LAB, str(self.lab / "README.md"), "--as", "artifact")


class InPlaceEvidenceTests(WorkingCase):
    lab_id = "2026-11-01-old-claude"

    def setUp(self):
        super().setUp()
        self.ok("lab", "new", "Old", "--question", "q", "--author", "claude", "--date", "2026-11-01", "--in-place", "crates/")
        self.old = self.clone / "labs" / self.lab_id
        self.work = self.work.parent / f"stream-lab--{self.lab_id}"
        self.open()

    def command(self, code):
        return ("lab", "test", self.lab_id, "--by", "claude", "--", PY, "-c", code)

    def test_a_run_on_work_in_place_is_recorded(self):
        self.ok(*self.command("print(open('crates/a/lib.rs').read(), end='')"))
        run = evidence.runs(labs.load(self.repo, self.lab_id))[-1]
        self.assertEqual((run["exit"], run["changed_files"], run["base"]), (0, False, self.base))
        self.assertEqual((self.old / "evidence" / run["stdout"]["file"]).read_bytes(), b"original\n")
        self.assertFalse((self.old / "files").exists())

    def test_a_run_that_alters_the_base_checkout_is_flagged(self):
        self.ok(*self.command("open('new.txt', 'w').write('x')"))
        self.assertTrue(evidence.runs(labs.load(self.repo, self.lab_id))[-1]["changed_files"])

    def test_a_checkout_that_differs_from_the_base_is_not_tested(self):
        self.change("crates/a/lib.rs")
        self.refused("differs from the base", *self.command("pass"))


if __name__ == "__main__":
    unittest.main()
