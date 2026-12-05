#!/usr/bin/env python3
"""Probe the owner-confirmed Publish composition as a record contract.

This checks the proposed guard conditions and serializes the record form. It
does not execute the r3 reader's `acknowledges` semantics or a real delivery.
"""
import csv
import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'publish-delivery-001'
OUT.mkdir(exist_ok=True)
positions = {int(r['coordinate']): r for r in
             csv.DictReader((ROOT / 'positions-128.csv').open(encoding='utf-8'))}


def header(coordinate):
    p = positions[coordinate]
    return {'F': p['frame_world'], 'S': p['sign_substance'],
            'M': p['fact_possible'], 'O': p['self_other'],
            'R': p['relation'], 'D': p['direction']}


def digest(text):
    return 'sha256:' + hashlib.sha256(text.encode()).hexdigest()


def record(step, coordinate, actor, subject, object_id, evidence, ev=None):
    row = {'step': step, 'coordinate': coordinate, 'header': header(coordinate),
           'actor': actor, 'subject': subject, 'object': object_id,
           'evidence': evidence}
    if ev is not None:
        row['ev'] = ev
    return row


artifact, destination, request = 'edition:e1@1', 'site:docs', 'publish:req-001'
artifact_hash = digest('edition bytes v1')
grant = record('grant-release', 12, 'owner:release-owner', artifact,
               destination,
               {'action': 'release', 'artifact_hash': artifact_hash,
                'destination': destination, 'request_id': request})
arrival = record('capture-arrival', 64, 'destination:site-owner', artifact,
                 destination,
                 {'artifact_hash': artifact_hash, 'request_id': request,
                  'receipt_id': 'receipt:site-001', 'source': 'edition:e1@1'},
                 ev={'records': [1]})
ack = record('acknowledge-arrival', 10, 'destination:site-owner', artifact,
             destination,
             {'artifact_hash': artifact_hash, 'request_id': request,
              'receipt_id': 'receipt:site-001', 'outcome': 'delivered'},
             ev={'acknowledges': [2]})


def apply_contract(g, a, k):
    if g['coordinate'] != 12 or g['evidence']['action'] != 'release':
        raise ValueError('release grant required')
    if g['subject'] != a['subject'] or g['object'] != a['object']:
        raise ValueError('destination or artifact differs from grant')
    if g['evidence']['request_id'] != a['evidence']['request_id']:
        raise ValueError('arrival request id differs from grant')
    if g['evidence']['artifact_hash'] != a['evidence']['artifact_hash']:
        raise ValueError('arrival hash differs from authorized artifact')
    if a['coordinate'] != 64 or a['ev'] != {'records': [1]}:
        raise ValueError('CAPTURE arrival must cite its release record')
    if k['coordinate'] != 10 or k['ev'] != {'acknowledges': [2]}:
        raise ValueError('acknowledgement must cite the arrival record')
    for field in ('artifact_hash', 'request_id', 'receipt_id'):
        if k['evidence'].get(field) != a['evidence'].get(field):
            raise ValueError(f'acknowledgement {field} differs from arrival')
    return True


assert header(12) == {'F':'frame','S':'sign','M':'fact','O':'other','R':'may','D':'into'}
assert header(64) == {'F':'world','S':'sign','M':'fact','O':'self','R':'in','D':'into'}
assert header(10)['R'] == 'is' and header(10)['M'] == 'fact'
assert apply_contract(grant, arrival, ack)

cases = [
    ('wrong destination', lambda: apply_contract(grant, arrival | {'object':'site:other'}, ack), 'destination or artifact'),
    ('tampered artifact hash', lambda: apply_contract(grant, arrival | {'evidence':arrival['evidence'] | {'artifact_hash':digest('tampered bytes')}}, ack), 'arrival hash'),
    ('wrong request id', lambda: apply_contract(grant, arrival | {'evidence':arrival['evidence'] | {'request_id':'publish:req-other'}}, ack), 'request id'),
    ('acknowledges wrong record', lambda: apply_contract(grant, arrival, ack | {'ev':{'acknowledges':[1]}}), 'acknowledgement must cite'),
]
refusals = []
for name, attempt, expected in cases:
    try:
        attempt()
    except ValueError as exc:
        assert expected in str(exc), (name, str(exc))
        refusals.append({'case': name, 'refused': True, 'reason': str(exc)})
    else:
        raise AssertionError(f'{name}: invalid delivery was accepted')

records = [grant, arrival, ack]
with (OUT / 'records.jsonl').open('w', encoding='utf-8') as f:
    for row in records:
        f.write(json.dumps(row, sort_keys=True) + '\n')
results = {'scope': 'synthetic record-form and domain-guard test',
           'reader_execution': 'not run; r3 acknowledges reader is not present in this lab base',
           'external_effect': 'not performed', 'accepted_path': True,
           'refusals': refusals,
           'limits': ['The harness asserts domain guards; it does not prove kernel enforcement.',
                      'The r3 reader must validate acknowledges=[2] against the accepted log.',
                      'A-089 still needs a domain definition for what counts as delivery and a valid receipt.']}
(OUT / 'results.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')

rows = ''.join('<tr><td>'+html.escape(r['step'])+'</td><td>c='+str(r['coordinate'])+
               '</td><td>'+html.escape(' · '.join(r['header'].values()))+
               '</td><td><code>'+html.escape(json.dumps(r.get('ev', {}), sort_keys=True))+
               '</code></td><td>'+html.escape(json.dumps(r['evidence'], sort_keys=True))+'</td></tr>'
               for r in records)
refusal_rows = ''.join('<tr><td>'+html.escape(r['case'])+'</td><td>refused</td><td>'+html.escape(r['reason'])+'</td></tr>' for r in refusals)
page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Publish delivery test</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1200px)/2))}header a{color:#a7dec4}main{max-width:1200px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.note{background:#fff3dc;padding:14px;border-left:4px solid #c47f35}table{border-collapse:collapse;background:white;width:100%;font-size:13px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec}code{font:12px ui-monospace,monospace;overflow-wrap:anywhere}.ok{color:#176b58}.no{color:#9b3c27}</style>
<header><a href="matrix.html">← 128-position matrix</a> · <a href="compositions.html#C-P1">C-P1 composition</a> · <a href="crosswalk.html">Event crosswalk</a></header><main><h1>Publish release and destination acknowledgement</h1>
<p class="note"><b>Record-form test only.</b> This synthetic harness checks the C-P1 contract guards and emits GRANT c12, CAPTURE c64, and an acknowledgement entry with <code>acknowledges</code>. It does not run the r3 reader or perform an external delivery.</p>
<h2>Accepted shape</h2><table><thead><tr><th>Step</th><th>Coordinate</th><th>F · S · M · O · R · D</th><th>Evidence link</th><th>Evidence payload</th></tr></thead><tbody>'''+rows+'''</tbody></table>
<h2>Refusal probes</h2><table><thead><tr><th>Mutation</th><th>Result</th><th>Guard</th></tr></thead><tbody>'''+refusal_rows+'''</tbody></table>
<h2>Still open in the domain contract</h2><ul><li>Define which destination-side effect counts as delivery.</li><li>Define required receipt fields and destination identity.</li><li>Run the acknowledgement entry through an r3 reader and record its conformance evidence.</li></ul></main></html>'''
(ROOT.parent / 'view' / 'publish-delivery.html').write_text(page, encoding='utf-8')
print(json.dumps({'accepted_path': True, 'refusals': refusals,
                  'reader_execution': results['reader_execution'],
                  'records': len(records)}, indent=2))
