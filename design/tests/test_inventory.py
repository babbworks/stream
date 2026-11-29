"""Checks for the source inventory. Run: python3 -m unittest design.tests.test_inventory"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOOL = ROOT / "design" / "tools" / "stream-inventory.py"


def git(directory, *args):
    subprocess.run(["git", "-C", str(directory), "-c", "user.name=t", "-c", "user.email=t@invalid", *args],
                   check=True, capture_output=True)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def inventory(repository, register, *args):
    out = subprocess.run([sys.executable, str(TOOL), str(repository), "--register", str(register), *args],
                         check=True, capture_output=True, text=True)
    return out.stdout


class InventoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.repo, self.register = base / "repo", base / "posts.json"
        write(self.register, "[]\n")
        for name in ("README.md", "docs/a.md", "packs/b.pack", "experiments/c/d.py", "design/stream.json"):
            write(self.repo / name, name + "\n")
        git(base, "init", "-q", "-b", "main", str(self.repo))
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "first")
        write(self.repo / "docs/__pycache__/a.pyc", "cache\n")
        write(self.repo / "docs/untracked.md", "draft\n")

    def rows(self):
        return json.loads(inventory(self.repo, self.register))

    def test_lists_every_tracked_file_outside_design(self):
        self.assertEqual([f["path"] for f in self.rows()["files"]],
                         ["README.md", "docs/a.md", "experiments/c/d.py", "packs/b.pack"])

    def test_repeat_runs_that_write_into_the_repository_match(self):
        target = self.repo / "design" / "inventory.json"
        inventory(self.repo, self.register, "--write", str(target))
        git(self.repo, "add", "design/inventory.json")
        git(self.repo, "commit", "-q", "-m", "inventory")
        first = target.read_text()
        inventory(self.repo, self.register, "--write", str(target))
        self.assertEqual(target.read_text(), first)

    def test_a_tracked_file_deleted_locally_is_left_out(self):
        (self.repo / "docs/a.md").unlink()
        self.assertNotIn("docs/a.md", [f["path"] for f in self.rows()["files"]])

    def test_labs_and_releases_are_left_to_their_own_indexes(self):
        for name in ("labs/x/README.md", "releases/r/intro.md"):
            write(self.repo / name, name + "\n")
        git(self.repo, "add", "labs", "releases")
        listed = [f["path"] for f in self.rows()["files"]]
        self.assertEqual([p for p in listed if p.startswith(("labs/", "releases/"))], [])

    def test_a_symbolic_link_is_not_followed(self):
        (self.repo / "docs/link.md").symlink_to(self.register)
        git(self.repo, "add", "docs/link.md")
        self.assertNotIn("docs/link.md", [f["path"] for f in self.rows()["files"]])

    def test_statuses_still_come_from_the_register_and_dispositions(self):
        write(self.register, json.dumps([{"id": "bn-1", "status": "live", "telegraph_url": "https://example.invalid/1",
                                          "source_path": "docs/a.md"}]))
        dispositions = self.register.parent / "dispositions.json"
        write(dispositions, json.dumps({"packs/b.pack": {"action": "source-data", "reason": "r"}}))
        rows = {f["path"]: f for f in json.loads(inventory(self.repo, self.register, "--dispositions", str(dispositions)))["files"]}
        self.assertEqual(rows["docs/a.md"]["status"], "published")
        self.assertEqual(rows["packs/b.pack"]["status"], "classified-not-published")
        self.assertEqual(rows["README.md"]["status"], "unreviewed")


class RepositoryTests(unittest.TestCase):
    def test_every_version_bundle_document_is_inventoried(self):
        with tempfile.TemporaryDirectory() as temp:
            register = Path(temp) / "posts.json"
            write(register, "[]\n")
            listed = [f["path"] for f in json.loads(inventory(ROOT, register))["files"]]
        index = json.loads((ROOT / "design" / "stream.json").read_text(encoding="utf-8"))
        for version in index["versions"]:
            for document in version["documents"]:
                path = document["path"]
                found = any(p.startswith(path) if path.endswith("/") else p == path for p in listed)
                self.assertTrue(found, path)

    def test_the_saved_inventory_covers_the_same_files(self):
        saved = json.loads((ROOT / "design" / "inventory.json").read_text(encoding="utf-8"))
        tracked = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z"], text=True).split("\0")
        self.assertEqual([f["path"] for f in saved["files"]],
                         sorted(p for p in tracked if p and not p.startswith(("design/", "labs/", "releases/"))))


if __name__ == "__main__":
    unittest.main()
