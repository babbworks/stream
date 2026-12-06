#!/usr/bin/env python3
"""Exploratory same-process query workload; not a general benchmark."""
import gc
import json
import time
import tracemalloc
from pathlib import Path
from bundy import project
from incremental import Incremental

T0=1767225600
path=Path(__file__).parent/'fixtures/handoffs/case.stream'
lines=path.read_text().splitlines()
positions={300,700,1200,1800,2327}
window=(T0,T0+86400);evaluation=T0+86400
fields=('run_time','actor_time','wall_coverage','peak_concurrency','intervals','open_spans','excluded')

def incremental():
 inc=Incremental(path);out={}
 for line in lines:
  pos=inc.feed(line)
  if pos in positions:out[pos]=inc.snapshot(window,evaluation)
 return out

def replay():
 return {pos:project(path,window,evaluation,prefix=pos) for pos in sorted(positions)}

def timed(fn):
 start=time.perf_counter();result=fn();return time.perf_counter()-start,result

it,incremental_result=timed(incremental)
ft,full_result=timed(replay)
for pos in positions:
 for field in fields:assert incremental_result[pos][field]==full_result[pos][field],(pos,field)
 assert incremental_result[pos]['prefix_sha256']==full_result[pos]['basis']['prefix_sha256']
peaks={}
for label,fn in [('incremental',incremental),('full_replay',replay)]:
 gc.collect();tracemalloc.start();fn();_,peak=tracemalloc.get_traced_memory();tracemalloc.stop();peaks[label]=peak
print(json.dumps({'dataset':'handoffs','entries':2327,'sampled_prefixes':sorted(positions),'queries':len(positions),
 'incremental_seconds':round(it,4),'full_replay_seconds':round(ft,4),
 'python_allocation_peak_bytes':peaks,
 'scope':'single warm same-process run per path; full replay reads file for each query, incremental reads lines once; tracemalloc is not RSS; snapshots recompute all aggregates; no concurrent clients, cold I/O or independent implementation',
 'equivalence':'each selected prefix: all intervals, open spans, excluded items, totals and prefix digest match'},indent=2))
