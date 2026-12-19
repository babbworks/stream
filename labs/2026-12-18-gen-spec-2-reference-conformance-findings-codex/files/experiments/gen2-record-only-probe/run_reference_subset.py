"""Run compatible, unmodified packaged tests against the lab candidate.

The reference pack does not contain the category bridge implementation that
some packaged tests import; other older tests still assume 96 reachable
positions. Those tests are intentionally not counted by this subset.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[2]
pack = root / "design/gen-spec-2-reference-pack"
names = ["test_bfixes.py", "test_bugfixes.py", "test_defects_v2.py",
         "test_g1g3.py", "test_phase1.py", "test_secondary32.py"]
with tempfile.TemporaryDirectory(prefix="stream-record-only-") as folder:
    folder = Path(folder)
    package = folder / "stream_kernel"
    tests = folder / "tests"
    package.mkdir()
    tests.mkdir()
    (package / "__init__.py").write_text("from .kernel import *\n", encoding="utf-8")
    shutil.copy2(pack / "kernel/kernel.py", package / "kernel.py")
    for name in names:
        shutil.copy2(pack / "conformance/tests" / name, tests / name)
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(tests), "-v"],
                            cwd=str(folder), check=False)
    raise SystemExit(result.returncode)
