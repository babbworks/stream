#!/usr/bin/env python3
"""Synthetic interpreter experiment: replayed receipt and baseline guards."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'reader' / 'python'))
from stream01b.logfile import LogFile

parser = argparse.ArgumentParser()
parser.add_argument('--out', type=Path, required=True)
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=False)
log = LogFile(args.out / 'assemble-gateway.log')
log.init('actor:owner', log_name='log:assemble-gateway-001', t0=1000000)

def write(subject, predicate, value):
    result = log.append([dict(R='is', D=0, M=0, phase='instant', rec='actor:owner', s=subject, o=predicate, m=value)])[0]
    if not result.accepted:
        raise RuntimeError(f'reader refused {subject}: {result.code}')

def run(request):
    reader, _ = log.reader()
    key = ('receipt:' + request['key'], 'thing:result')
    canonical = json.dumps(request, sort_keys=True, separators=(',', ':')).encode()
    digest = hashlib.sha256(canonical).hexdigest()
    previous = reader.reg['auth'].get(key)
    if previous:
        return 'replay' if previous['request_hash'] == digest else 'key-conflict'
    current = reader.reg['auth'][('store:baseline', 'thing:hash')]
    if request['baseline'] != current:
        return 'stale-baseline'
    # The receipt models one accepted internal effect, not a remote side effect.
    write(*key, {'request_hash': digest, 'effect': request['effect'], 'baseline': current})
    return 'applied'

write('store:baseline', 'thing:hash', 'baseline-b')
stale = run({'key': 'request-1', 'baseline': 'baseline-a', 'effect': 'approve-join'})
request = {'key': 'request-2', 'baseline': 'baseline-b', 'effect': 'approve-join'}
first = run(request)
replayed = run(request)
conflict = run({'key': 'request-2', 'baseline': 'baseline-b', 'effect': 'different'})
assert (stale, first, replayed, conflict) == ('stale-baseline', 'applied', 'replay', 'key-conflict')
result = {'stale': stale, 'first': first, 'retry_after_replay': replayed, 'changed_request_same_key': conflict,
          'limitations': 'Sequential prototype; check and append are not atomic across concurrent writers. No authentication, remote provider, receipt-loss simulation or actual Join effect.'}
(args.out / 'results.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
