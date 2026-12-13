"""Checks for lab status and the generated tables. Run: python3 -m unittest design.tests.test_status"""
import csv
import unittest

from design.tests.test_working import LAB, WorkingCase


class StatusTests(WorkingCase):
    def table(self, name):
        with (self.clone / "labs" / name).open(newline="", encoding="utf-8") as handle:
            return list(csv.DictReader(handle))

    def status(self, status, by, *extra):
        return self.run_tool("lab", "status", LAB, status, "--by", by, *extra)

    def test_a_new_lab_starts_open(self):
        row = self.table("status.csv")[0]
        self.assertEqual((row["date"], row["lab"], row["status"], row["by"]), ("2026-11-30", LAB, "open", "claude"))

    def test_a_later_row_revises_the_status_and_keeps_the_earlier_one(self):
        before = (self.clone / "labs/status.csv").read_text()
        self.assertEqual(self.status("rejected", "peers8862", "--learned", "Needs a third constructor.")[0], 0)
        self.assertTrue((self.clone / "labs/status.csv").read_text().startswith(before))
        self.ok("lab", "index")
        row = self.table("labs.csv")[0]
        self.assertEqual((row["status"], row["learned"]), ("rejected", "Needs a third constructor."))

    def test_rejected_needs_what_was_learned(self):
        code, out = self.status("rejected", "peers8862")
        self.assertEqual(code, 1)
        self.assertIn("learned", out)

    def test_only_the_owner_accepts_or_rejects(self):
        for word in ("accepted", "rejected"):
            self.assertEqual(self.status(word, "claude", "--learned", "x")[0], 1, word)
            self.assertEqual(self.status(word, "peers8862", "--learned", "x")[0], 0, word)

    def test_an_author_may_withdraw_their_own_lab_but_not_anothers(self):
        self.assertEqual(self.status("withdrawn", "claude")[0], 0)
        self.assertEqual(self.status("deferred", "muse")[0], 1)
        self.assertEqual(self.status("deferred", "peers8862")[0], 0)
        self.assertEqual(self.status("open", "claude")[0], 1, "reopening the owner's decision")

    def crlf(self, name):
        path = self.clone / "labs" / name
        raw = path.read_bytes()
        path.write_bytes(raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))
        return path.read_bytes()

    def test_a_crlf_register_stays_crlf_and_only_new_rows_change(self):
        """Regression: status and index rewrote every line of a CRLF table with LF endings (repeated in two labs)."""
        self.assertEqual(self.run_tool("lab", "index")[0], 0)      # the generated tables exist before they are converted
        before = {name: self.crlf(name) for name in ("status.csv", "labs.csv", "engagements.csv")}
        self.assertEqual(self.status("deferred", "peers8862", "--learned", "later")[0], 0)
        self.assertEqual(self.run_tool("lab", "index")[0], 0)
        for name, old in before.items():
            new = (self.clone / "labs" / name).read_bytes()
            self.assertEqual(new.count(b"\n"), new.count(b"\r\n"), f"{name} has a bare LF line")
        status = (self.clone / "labs/status.csv").read_bytes()
        self.assertTrue(status.startswith(before["status.csv"]), "earlier status rows must not change")
        self.assertEqual(status.count(b"\n") - before["status.csv"].count(b"\n"), 1)

    def test_an_lf_register_stays_lf(self):
        self.assertEqual(self.status("deferred", "peers8862")[0], 0)
        self.assertEqual(self.run_tool("lab", "index")[0], 0)
        for name in ("status.csv", "labs.csv", "engagements.csv"):
            self.assertNotIn(b"\r", (self.clone / "labs" / name).read_bytes(), name)

    def test_unknown_status_author_or_lab_is_refused(self):
        self.assertEqual(self.status("paused", "peers8862")[0], 2)
        self.assertEqual(self.status("open", "nobody")[0], 1)
        self.assertEqual(self.run_tool("lab", "status", "2026-01-01-none-claude", "open", "--by", "claude")[0], 1)

    def test_index_lists_latest_status_and_engagements(self):
        self.ok("lab", "engage", LAB, "section:alpha", "--how", "tests")
        self.ok("lab", "index")
        row = self.table("labs.csv")[0]
        self.assertEqual((row["id"], row["author"], row["kind"], row["base"], row["status"], row["published"], row["engagements"]),
                         (LAB, "claude", "changes", self.base, "open", "", "1"))
        self.assertEqual(self.table("engagements.csv"), [{"lab": LAB, "ref": "section:alpha", "how": "tests"}])

    def test_index_is_the_same_when_run_twice(self):
        self.ok("lab", "index")
        first = [(self.clone / "labs" / n).read_text() for n in ("labs.csv", "engagements.csv")]
        self.ok("lab", "index")
        self.assertEqual([(self.clone / "labs" / n).read_text() for n in ("labs.csv", "engagements.csv")], first)


if __name__ == "__main__":
    unittest.main()
