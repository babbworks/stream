#!/usr/bin/env python3
"""Descriptive comparison only; no original events are asserted to be STREAM records."""
import csv
import hashlib
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
p=Path(__file__).parent/'eventlog.csv'
rows=list(csv.reader(p.open(newline=''),delimiter=';'))
assert all(len(row)==4 for row in rows)
times=[datetime.strptime(r[3],'%Y-%m-%d %H:%M:%S') for r in rows]
assert times==sorted(times)
report={'upstream_revision':'318d605b971c5e016c69c57ef15445ad922c4f1f','sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'rows':len(rows),'cases':len(set(r[0] for r in rows)),'resource_labels':len(set(r[2] for r in rows)),'activity_counts':dict(sorted(Counter(r[1] for r in rows).items())),'observed_elapsed_seconds':int((times[-1]-times[0]).total_seconds()),'timezone':'not specified in file','meaning_of_timestamp':'not established by sample alone'}
print(json.dumps(report,sort_keys=True,indent=2))
