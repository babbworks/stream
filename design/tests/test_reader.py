import importlib.util
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "design/tools"))
from recordlib import reader  # noqa: E402
from recordlib.repo import Repo  # noqa: E402


class ReaderTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        for name in ("reader/index.json", "reader/evidence", "reader/python", "spec/versions/index.json",
                     "spec/versions/v0.1b.md", "labs/labs.csv"):
            source = ROOT / name
            target = self.tmp / name
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.is_dir():
                shutil.copytree(source, target, ignore=shutil.ignore_patterns('__pycache__'))
            else:
                shutil.copy(source, target)
        self.repo = Repo(self.tmp)
        self.data = json.loads((self.tmp / "reader/index.json").read_text())

    def write(self):
        (self.tmp / "reader/index.json").write_text(json.dumps(self.data))
        return reader.check(self.repo)

    def revision(self):
        return self.data["variants"][0]["revisions"][-1]      # the current revision

    def test_the_real_register_is_sound(self):
        self.assertEqual(reader.check(Repo(ROOT)), ([], []))

    def test_a_missing_run_is_refused(self):
        self.revision()["conformance"][0]["run"] = "20000101T000000000000Z"
        failures, _ = self.write()
        self.assertTrue(any("not in" in f for f in failures))

    def test_a_changed_spec_copy_is_refused(self):
        self.revision()["targets"][0]["spec_sha256"] = "0" * 64
        failures, _ = self.write()
        self.assertTrue(any("does not match the target hash" in f for f in failures))

    def test_changed_reader_files_stale_the_run(self):
        (self.tmp / "reader/python/extra.py").write_text("x = 1\n")
        failures, _ = self.write()
        self.assertTrue(any("has changed since run" in f for f in failures))

    def test_a_moved_spec_is_a_warning_not_a_failure(self):
        (self.tmp / "spec/versions/v0.1b.md").write_text("changed\n")
        failures, warnings = reader.check(self.repo)
        self.assertEqual(failures, [])
        self.assertTrue(any("has changed since" in w for w in warnings))

    def test_unknown_lab_and_status_are_refused(self):
        self.revision()["labs"].append("2026-01-01-nope-x")
        self.revision()["status"] = "final"
        failures, _ = self.write()
        self.assertTrue(any("not in labs" in f for f in failures))
        self.assertTrue(any("status must be" in f for f in failures))


if __name__ == "__main__":
    unittest.main()
