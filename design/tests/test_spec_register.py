import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("spec_register", ROOT / "design/tools/spec_register.py")
register = importlib.util.module_from_spec(spec)
spec.loader.exec_module(register)


class SpecRegisterTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        (self.tmp / "spec/versions").mkdir(parents=True)
        shutil.copy(ROOT / "spec/versions/index.json", self.tmp / "spec/versions")
        shutil.copy(ROOT / "spec/versions/v0.1b.md", self.tmp / "spec/versions")
        for name in ("spec/kernel.descriptor", "labs/labs.csv", "spec/loom/LOOM-PACK-FORMAT.md", "spec/loom/LOOM-RUN-FORM.md"):
            (self.tmp / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / name, self.tmp / name)
        (self.tmp / "spec/conformance").mkdir()
        self.data = json.loads((self.tmp / "spec/versions/index.json").read_text())

    def write(self):
        (self.tmp / "spec/versions/index.json").write_text(json.dumps(self.data))
        return register.problems(self.tmp)

    def test_the_real_register_is_sound(self):
        self.assertEqual(register.problems(ROOT), [])

    def test_every_listed_lab_exists(self):
        self.data["versions"][1]["labs"].append("2026-01-01-no-such-lab-x")
        self.assertTrue(any("no-such-lab" in p for p in self.write()))

    def test_released_needs_a_release(self):
        self.data["versions"][1]["status"] = "released"
        self.assertTrue(any("needs a release" in p for p in self.write()))

    def test_unknown_status_and_duplicate_ids_are_refused(self):
        self.data["versions"][1]["status"] = "final"
        self.data["versions"].append(dict(self.data["versions"][0]))
        found = self.write()
        self.assertTrue(any("status must be" in p for p in found))
        self.assertTrue(any("unique" in p for p in found))

    def test_issue_links_must_be_github_issues(self):
        self.data["versions"][1]["issues"] = [{"title": "x", "url": "https://example.com/1"}]
        self.assertTrue(any("issue" in p for p in self.write()))

    def test_missing_source_is_refused(self):
        self.data["versions"][1]["source"] = "spec/versions/none.md"
        self.assertTrue(any("not a file" in p for p in self.write()))


if __name__ == "__main__":
    unittest.main()
