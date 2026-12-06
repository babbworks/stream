#!/usr/bin/env python3
"""Repeatability and verification of the hand and handoff scenarios."""
import hashlib
import subprocess
import sys
from pathlib import Path
here=Path(__file__).resolve().parent
files=[here/'cases/answer-key/case.stream',here/'cases/handoffs/case.stream']
def hashes(): return [hashlib.sha256(f.read_bytes()).hexdigest() for f in files]
before=hashes()
subprocess.run([sys.executable,str(here/'build_cases.py')],check=True)
assert hashes()==before, 'fixture logs changed on regeneration'
for script in ('verify_cases.py','verify_edges.py','public-sample/compare.py'):
 subprocess.run([sys.executable,str(here/script)],check=True)
print('PASS: both scenario logs regenerate identically')
