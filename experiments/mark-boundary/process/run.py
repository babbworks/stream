"""Record a command and its complete raw stdout/stderr without a shell."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
from record import ROOT, record

args = sys.argv[1:]
if args[:1] == ["--"]:
    args = args[1:]
run_id = str(time.time_ns())
record("command_started", run_id=run_id, argv=args, cwd=str(Path.cwd()))
started = time.monotonic()
result = subprocess.run(args, capture_output=True)
files = {}
for name, data in [("stdout", result.stdout), ("stderr", result.stderr)]:
    path = ROOT / (run_id + "." + name)
    path.write_bytes(data)
    files[name] = {"path": path.name, "bytes": len(data),
                   "sha256": hashlib.sha256(data).hexdigest()}
record("command_finished", run_id=run_id, exit_code=result.returncode,
       elapsed_seconds=time.monotonic() - started, outputs=files)
sys.stdout.buffer.write(result.stdout)
sys.stderr.buffer.write(result.stderr)
raise SystemExit(result.returncode)
