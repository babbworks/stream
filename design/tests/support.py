"""A temporary repository with an origin, for tests of the record tool."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "design" / "tools"))
import record  # noqa: E402
from recordlib import elements, registers  # noqa: E402,F401
from recordlib.repo import Refused, Repo  # noqa: E402,F401

ALPHA = """---
---
Plain.
{: .plain}

### Ground

A log.
{: #log data-kind="definition" data-name="Log"}

### Open questions

#### Is it enough?
{: #is-it-enough data-state="open" data-from="log"}
"""

INDEX = {"current": "v0a", "versions": [], "sections": [
    {"id": "alpha", "title": "Alpha ground", "published": True, "sources": ["spec/kernel.descriptor", "crates/"]}]}


def git(directory, *args):
    return subprocess.run(["git", "-C", str(directory), "-c", "user.name=t", "-c", "user.email=t@invalid", *args],
                          check=True, capture_output=True, text=True).stdout.strip()


class RepoCase(unittest.TestCase):
    """`self.clone` is the working checkout; `origin/main` is its upstream main."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base_dir = Path(temp.name).resolve()
        self.upstream, self.clone = self.base_dir / "upstream.git", self.base_dir / "clone"
        saved = dict(os.environ)
        self.addCleanup(lambda: (os.environ.clear(), os.environ.update(saved)))
        os.environ["STREAM_LAB_WORK"] = str(self.base_dir / "work")
        os.environ["STREAM_CACHE"] = str(self.base_dir / "cache")
        git(self.base_dir, "init", "-q", "--bare", "-b", "main", str(self.upstream))
        git(self.base_dir, "clone", "-q", str(self.upstream), str(self.clone))
        self.write("design/stream.json", json.dumps(INDEX))
        self.write("design/stream/alpha.md", ALPHA)
        self.write("design/register/authors.csv",
                   "id,shown,url\npeers8862,,https://github.com/peers8862\nclaude,Claude,\nmuse,Muse,\n")
        self.write("spec/kernel.descriptor", "kernel\n")
        self.write("crates/a/lib.rs", "original\n")
        self.write(".gitignore", "/target\n")
        self.commit_upstream("first")
        self.repo = Repo(self.clone)

    def write(self, path, text):
        target = self.clone / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    def commit_upstream(self, message):
        git(self.clone, "add", "-A")
        git(self.clone, "commit", "-q", "--allow-empty", "-m", message)
        git(self.clone, "push", "-q", "origin", "HEAD:main")
        git(self.clone, "fetch", "-q", "origin")

    def head(self):
        return git(self.clone, "rev-parse", "HEAD")

    def run_tool(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = record.main(["--repo", str(self.clone), *args])
        return code, out.getvalue()
