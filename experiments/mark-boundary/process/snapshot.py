"""Capture exact working source contents; retain snapshots across edits."""
import hashlib
import json
from pathlib import Path
import time
from record import ROOT, record

base = ROOT.parent
files = {}
for path in sorted(base.rglob("*")):
    if not path.is_file() or "__pycache__" in path.parts:
        continue
    relative = path.relative_to(base)
    if relative.parts[0] == "process" and path.suffix != ".py":
        continue
    if path.suffix not in (".py", ".json", ".md") and path.name != ".gitignore":
        continue
    data = path.read_bytes()
    files[str(relative)] = {"sha256": hashlib.sha256(data).hexdigest(),
                            "content": data.decode("utf-8")}
target = ROOT / (str(time.time_ns()) + "-source.json")
target.write_text(json.dumps(files, sort_keys=True, indent=2) + "\n")
record("source_snapshot", path=target.name, files=len(files),
       sha256=hashlib.sha256(target.read_bytes()).hexdigest())
print(target)
