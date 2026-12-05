#!/usr/bin/env python3
"""Create an immutable synthetic r2 seam experiment; refuses existing output."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'reader' / 'python'))
from stream01b.logfile import LogFile

parser = argparse.ArgumentParser()
parser.add_argument('--out', type=Path, required=True)
args = parser.parse_args()
args.out.mkdir(parents=True, exist_ok=False)
log = LogFile(args.out / 'assemble-seams.log')
log.init('actor:owner', log_name='log:assemble-seams-001', t0=1_000_000)
results = []

def submit(case, relation, subject, obj, value=None, **kwargs):
    fields = dict(R=relation, D=0, M=0, phase='instant', rec='actor:owner', s=subject, o=obj)
    if value is not None:
        fields['k' if relation == 'may' else 'm'] = value
    fields.update(kwargs)
    result = log.append([fields])[0]
    results.append({'case': case, 'accepted': result.accepted, 'code': result.code, 'position': result.pos, 'coordinate': result.c})
    return result

submit('baseline-current', 'is', 'store:baseline', 'thing:hash', 'baseline-b')
stale = submit('stale-join-review', 'is', 'join:j1', 'thing:review', {'decision': 'accept', 'baseline': 'baseline-a'})
submit('owner-created-decision', 'is', 'join:j2', 'thing:decision', 'proposed')
submit('worker-record-grant', 'may', 'actor:worker', 'log:assemble-seams-001', ['record'])
denied = submit('worker-enacted-review', 'is', 'join:j2', 'thing:decision', 'accepted', rec='actor:worker')
reported = submit('worker-reported-review', 'is', 'join:j2', 'thing:decision', 'accepted', rec='actor:worker', src='principal:worker-source')
submit('budget-funding', 'to', 'outside:budget', 'book:available', '100', k='unit:credit')
submit('request-effect-first', 'to', 'book:available', 'book:spent', '10', k='unit:credit', reason='same-request')
submit('request-effect-retry', 'to', 'book:available', 'book:spent', '10', k='unit:credit', reason='same-request')
reader, _ = log.reader()
remaining = reader.balances()['book:available/credit']
assert stale.accepted and not denied.accepted and reported.accepted and remaining == 80
assert reader.reg['obs'][('join:j2', 'thing:decision')] == 'accepted'
assert reader.reg['auth'][('join:j2', 'thing:decision')] == 'proposed'
result = {'synthetic': True, 'reader': 'python/r2', 'log_id': 'log:assemble-seams-001', 'records': results,
          'findings': {'stale_baseline_accepted': stale.accepted, 'unauthorized_enacted_refusal': denied.code,
                       'reported_claim_accepted': reported.accepted, 'retry_applied_twice_balance': str(remaining)},
          'limitations': 'Placeholder data; asserted identities; no domain gateway or external provider.'}
(args.out / 'results.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))
