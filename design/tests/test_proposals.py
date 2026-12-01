import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "design/tools"))
from recordlib import proposals  # noqa: E402
from recordlib.repo import Refused, Repo  # noqa: E402

LAB = "2026-12-01-v0-1b-reader-authority-fix-claude"
RUN = "20261201T191151533512Z"


class ProposalsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for name in ("design/register/authors.csv", "labs/labs.csv", f"labs/{LAB}/lab.json",
                     f"labs/{LAB}/evidence/runs.jsonl"):
            (self.tmp / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / name, self.tmp / name)
        self.repo = Repo(self.tmp)

    def promote(self, **over):
        args = dict(lab_id=LAB, ref="file:x", kind="rule", target="spec:v0.1b#5.6.1", summary="s", by="claude",
                    evidence=[RUN], date="2026-12-02")
        args.update(over)
        return proposals.promote(self.repo, **args)

    def test_the_real_queue_is_sound(self):
        self.assertEqual(proposals.check(Repo(ROOT)), [])

    def test_promote_appends_and_numbers(self):
        self.assertEqual(self.promote()["id"], "p-001")
        self.assertEqual(self.promote()["id"], "p-002")
        self.assertEqual(proposals.check(self.repo), [])

    def test_evidence_must_exist_in_the_lab(self):
        with self.assertRaises(Refused):
            self.promote(evidence=["20000101T000000000000Z"])

    def test_bad_target_and_kind_are_refused(self):
        with self.assertRaises(Refused):
            self.promote(target="somewhere")
        with self.assertRaises(Refused):
            self.promote(kind="idea")

    def test_only_the_owner_adopts_and_it_needs_a_revision(self):
        row = self.promote()
        with self.assertRaises(Refused):
            proposals.move(self.repo, row["id"], "adopted", "claude", "2026-12-03", "v0.1b@13")
        with self.assertRaises(Refused):
            proposals.move(self.repo, row["id"], "adopted", "peers8862", "2026-12-03", "")
        proposals.move(self.repo, row["id"], "adopted", "peers8862", "2026-12-03", "v0.1b@13")
        self.assertEqual(proposals.latest(self.repo)[row["id"]]["state"], "adopted")
        self.assertEqual(len(proposals.rows(self.repo)), 2)          # earlier row stays
        self.assertEqual(proposals.check(self.repo), [])

    def test_queueing_needs_evidence(self):
        row = self.promote(evidence=[])
        with self.assertRaises(Refused):
            proposals.move(self.repo, row["id"], "queued", "claude", "2026-12-03")


if __name__ == "__main__":
    unittest.main()
