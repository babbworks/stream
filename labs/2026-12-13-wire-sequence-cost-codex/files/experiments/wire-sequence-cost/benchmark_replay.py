#!/usr/bin/env python3
"""Measure in-process v0.1c replay of two existing workload presets.

Not a comparison against gen-spec or an estimate of transport performance.
Generate once outside timing; each timed call creates a fresh kernel and runs
one complete in-memory binary log. Validate acceptance and digest after timing.
"""
import hashlib
import json
import math
import os
import platform
import statistics
import sys
import time
from pathlib import Path

from study import w

WARMUPS = 3
SAMPLES = 20
PRESETS = ('mixed', 'long-lag')


def describe(values):
    ordered = sorted(values)
    return {'min': ordered[0], 'median': statistics.median(ordered),
            'p95_nearest_rank': ordered[math.ceil(.95 * len(ordered)) - 1],
            'max': ordered[-1], 'samples': values}


def processor():
    for line in Path('/proc/cpuinfo').read_text().splitlines():
        if line.startswith('model name'):
            return line.split(':', 1)[1].strip()
    return platform.processor()


def measure(name):
    params = w.PRESETS[name]
    data, policy, policy_hash, sizes, forms, _ = w.generate(**params)
    _, entries, _ = w.w.read_log(data)
    reference = w.replay(data, policy, policy_hash)
    assert all(v.accepted for v in reference.verdicts.values())
    digest = w.es.conformance_digest(reference)
    wall, cpu = [], []
    for i in range(WARMUPS + SAMPLES):
        cpu_start = time.process_time_ns()
        wall_start = time.perf_counter_ns()
        result = w.replay(data, policy, policy_hash)
        elapsed_wall = time.perf_counter_ns() - wall_start
        elapsed_cpu = time.process_time_ns() - cpu_start
        assert len(result.verdicts) == len(entries)
        assert all(v.accepted for v in result.verdicts.values())
        assert w.es.conformance_digest(result) == digest
        if i >= WARMUPS:
            wall.append(elapsed_wall)
            cpu.append(elapsed_cpu)
    return {'preset': name, 'parameters': params, 'log_sha256': hashlib.sha256(data).hexdigest(),
            'log_bytes': len(data), 'entries_including_setup_and_genesis': len(entries),
            'business_acts': params['n'], 'forms': {f: forms.count(f) for f in sorted(set(forms))},
            'all_accepted_each_replay': True, 'conformance_digest_each_replay': digest,
            'wall_ns': describe(wall), 'process_cpu_ns': describe(cpu)}


def main():
    out = {'hardware': {'machine': platform.machine(), 'cpu_model': processor(),
                        'logical_cpus': os.cpu_count(),
                        'affinity': sorted(os.sched_getaffinity(0)) if hasattr(os, 'sched_getaffinity') else None,
                        'system': platform.platform(), 'python': sys.version},
           'method': {'warmup_replays': WARMUPS, 'measured_replays': SAMPLES,
                      'clock': 'perf_counter_ns and process_time_ns',
                      'timed': 'in-memory fresh-kernel creation, wire parsing and kernel replay',
                      'excluded': 'workload generation, disk I/O, initial reference, digest and result assertions',
                      'execution': 'one process, sequential; no CPU isolation or frequency control'},
           'workloads': [measure(name) for name in PRESETS]}
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
