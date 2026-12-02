#!/usr/bin/env python3
"""Local exploratory baseline, not a benchmark or performance guarantee."""
import json
import platform
import statistics
import time
import tracemalloc
from pathlib import Path
from bundy import project

root=Path(__file__).resolve().parent
T0=1767225600
for name,rel,window in [('hand','answer-key/case.stream',120),('handoffs','handoffs/case.stream',86400),('mixed','mixed/workshop.stream',604800)]:
 path=root/'fixtures'/rel
 def run(): return project(path,(T0,T0+window),T0+window)
 times=[]
 for _ in range(3):
  start=time.perf_counter(); result=run(); times.append(time.perf_counter()-start)
 tracemalloc.start()
 run()
 _,peak=tracemalloc.get_traced_memory()
 tracemalloc.stop()
 print(json.dumps({'dataset':name,'reader_positions':result['basis']['last_position'],
   'completed':len(result['intervals']),'open':len(result['open_spans']),
   'input_bytes':path.stat().st_size,'wall_seconds_runs':[round(t,4) for t in times],
   'wall_seconds_median':round(statistics.median(times),4),
   'python_tracemalloc_peak_bytes':peak,'python_version':platform.python_version(),
   'limitations':'three warm same-process runs; tracemalloc peak is Python allocations, not RSS; no concurrency or cold-cache test'},sort_keys=True))
