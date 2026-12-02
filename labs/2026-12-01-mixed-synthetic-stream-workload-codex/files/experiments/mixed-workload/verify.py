#!/usr/bin/env python3
"""Verify generated artifact against its manifest and structural expectations."""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'reader/python'))
from stream01b.logfile import LogFile  # noqa: E402

folder=Path(__file__).resolve().parent/'data'
manifest=json.loads((folder/'manifest.json').read_text())
path=folder/'workshop.stream'
assert hashlib.sha256(path.read_bytes()).hexdigest()==manifest['log_sha256']
r,results=LogFile(path).reader()
assert all(x.accepted for x in results)
assert len(results)==manifest['records_including_genesis']
items=list(r.items.values())
starts=[x for x in items if x.phase=='begin']
ends=[x for x in items if x.phase=='end']
assert len(starts)==manifest['jobs']
assert len(ends)==manifest['jobs']-manifest['open_begins_expected']
assert sum(x.kind=='inprogress' and x.state=='live' for x in items)==manifest['open_begins_expected']
for end in ends:
 begin=r.items[end.target]
 assert begin.phase=='begin' and end.actor==begin.actor and end.slots['s']==begin.slots['s']
 assert end.time>=begin.time
assert len({x.actor for x in items if x.kind != 'genesis'})==manifest['actors']
assert all(x.time is not None for x in items if x.kind != 'genesis')
assert Counter(x.phase for x in items)['begin']==manifest['event_counts']['begin']
print(f"PASS: {len(results)} accepted entries; {len(starts)} begins; {len(ends)} linked ends; {manifest['open_begins_expected']} open; {manifest['actors']} actors")
