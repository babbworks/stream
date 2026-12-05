#!/usr/bin/env python3
"""Compare one shared log with owner-scoped logs for the same synthetic seam events."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'log-topology-001'
OUT.mkdir(exist_ok=True)

# This is a deliberately small cross-boundary path drawn from the source-backed
# transfer probe: Preparation owns the frozen Dispatch; the worker owns arrival.
events = [
    {'owner': 'make-preparation', 'id': 'dispatch-1', 'coordinate': 8,
     'step': 'frozen-dispatch-membership', 'subject': 'DP-EXAMPLE-1',
     'evidence': {'dispatch_hash': 'sha256:dispatch-example', 'members': ['PB-EXAMPLE@2']}},
    {'owner': 'make-preparation', 'id': 'dispatch-2', 'coordinate': 10,
     'step': 'dispatch-envelope-claim', 'subject': 'DP-EXAMPLE-1',
     'evidence': {'dispatch_hash': 'sha256:dispatch-example', 'claim': 'hash-bound'}},
    {'owner': 'worker-researcher', 'id': 'arrival-1', 'coordinate': 64,
     'step': 'verified-arrival', 'subject': 'DP-EXAMPLE-1',
     'evidence': {'artifact_hash': 'sha256:dispatch-example',
                  'records_target_event_id': 'dispatch-1'}},
]

shared = []
for seq, event in enumerate(events, 1):
    references = []
    if event['id'] == 'arrival-1':
        references = [{'relation': 'records', 'log_id': 'assemble-shared', 'entry_id': 'e0001'}]
    shared.append({'log_id': 'assemble-shared', 'entry_id': f'e{seq:04d}',
                   'sequence': seq, 'owner': event['owner'], 'event': event,
                   'references': references})

scoped = []
local_seq = {}
for event in events:
    owner = event['owner']
    local_seq[owner] = local_seq.get(owner, 0) + 1
    references = []
    if event['id'] == 'arrival-1':
        references = [{'relation': 'records', 'log_id': 'make-preparation', 'entry_id': 'dispatch-1'}]
    scoped.append({'log_id': owner, 'entry_id': event['id'],
                   'sequence': local_seq[owner], 'owner': owner, 'event': event,
                   'references': references})

# Project both representations to the same semantic events, then verify the
# only layout difference is namespace and sequencing metadata.
assert [row['event'] for row in shared] == [row['event'] for row in scoped]
assert len(shared) == len(scoped) == 3
assert [row['sequence'] for row in shared] == [1, 2, 3]
assert [row['sequence'] for row in scoped] == [1, 2, 1]
shared_ref = shared[-1]['references'][0]
scoped_ref = scoped[-1]['references'][0]
assert shared_ref == {'relation': 'records', 'log_id': 'assemble-shared', 'entry_id': 'e0001'}
assert scoped_ref == {'relation': 'records', 'log_id': 'make-preparation', 'entry_id': 'dispatch-1'}

# Paired S1 promotion fault cut. This is a failure model, not a production
# crash: the reader validates c72+c3 together, while LogFile writes each line
# separately. The same committed Store result can leave a prefix in either
# topology; topology changes where recovery searches, not the effect key.
fault_pair = [
    {'topology': 'shared', 'fault_cut': 'after c72 line, before c3 line',
     'durable_members': ['c72'], 'missing_members': ['c3'],
     'recovery_lookup': 'one log by promotion_id',
     'recovery_action': 'verify c72 against Store history; append c3 once'},
    {'topology': 'owner-scoped', 'fault_cut': 'after Store log c72, before standing log c3',
     'durable_members': ['c72'], 'missing_members': ['c3'],
     'recovery_lookup': 'Store log and standing log by promotion_id',
     'recovery_action': 'verify c72 against Store history; append c3 to its owner log once'},
]
for case in fault_pair:
    assert case['durable_members'] == ['c72'] and case['missing_members'] == ['c3']
    assert 'promotion_id' in case['recovery_lookup']

shared_path = OUT / 'shared-log.jsonl'
scoped_path = OUT / 'owner-logs.jsonl'
shared_path.write_text(''.join(json.dumps(row, sort_keys=True) + '\n' for row in shared), encoding='utf-8')
scoped_path.write_text(''.join(json.dumps(row, sort_keys=True) + '\n' for row in scoped), encoding='utf-8')
summary = {
    'scope': 'synthetic projection of the frozen Dispatch to verified arrival seam',
    'same_semantic_events': True,
    'event_count_each_layout': 3,
    'shared_log': {'logs': 1, 'local_sequences': [1, 2, 3], 'global_order': 'explicit'},
    'owner_scoped': {'logs': 2, 'local_sequences': [1, 2, 1],
                     'global_order': 'not asserted; causal reference is explicit'},
    'references': {'shared': shared_ref, 'owner_scoped': scoped_ref},
    'paired_failure_cut': fault_pair,
    'recovery_invariant': 'promotion_id + member kind identify each expected report; verify present members against Store history and append missing members only',
    'read_index': 'would merge rows by explicit causal links; this sketch does not define conflict resolution or concurrent ordering',
    'limits': [
        'No production Stream log or Assemble service was run.',
        'Synthetic IDs and hashes; no real artifact was read.',
        'The paired S1 prefix is an injected failure model based on source inspection; no production crash was observed.',
        'This tests reference and recovery-key shape, not append concurrency, authorization, retention, or atomic effects.',
    ],
}
(OUT / 'results.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')

table = ''.join(
    '<tr><td>' + row['log_id'] + '</td><td>' + row['entry_id'] + '</td><td>' +
    str(row['sequence']) + '</td><td>' + row['owner'] + '</td><td>' +
    row['event']['step'] + '</td><td>' + str(row['event']['coordinate']) + '</td></tr>'
    for row in shared
)
scoped_table = ''.join(
    '<tr><td>' + row['log_id'] + '</td><td>' + row['entry_id'] + '</td><td>' +
    str(row['sequence']) + '</td><td>' + row['owner'] + '</td><td>' +
    row['event']['step'] + '</td><td>' + str(row['event']['coordinate']) + '</td></tr>'
    for row in scoped
)
html = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Paired log topology trace</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:20px max(20px,calc((100vw - 1200px)/2))}header a{color:#a7dec4}main{max-width:1200px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(420px,1fr));gap:16px}.card{background:white;border:1px solid #d8e0db;border-radius:8px;padding:14px;overflow:auto}table{border-collapse:collapse;width:100%;font-size:13px}th,td{border:1px solid #d8e0db;padding:8px;text-align:left;vertical-align:top}th{background:#eaf1ec}code{color:#12675f}aside{padding:14px;background:#e7efe9;border-left:4px solid #34866a}</style>
<header><a href="./">← Architecture map</a> · <a href="log-volume.html">Candidate log boundaries and volume</a> · <a href="compositions.html">Confirmed compositions</a></header><main><h1>Same seam, two log layouts</h1>
<aside>Three synthetic events from the frozen Dispatch → verified arrival seam are represented in both layouts. Event count and event meaning stay fixed. This does not establish a production topology.</aside>
<div class="cols"><section class="card"><h2>One shared log</h2><p>One namespace and an explicit global sequence.</p><table><thead><tr><th>Log</th><th>Entry</th><th>Seq</th><th>Writer</th><th>Event</th><th>Position</th></tr></thead><tbody>'''+table+'''</tbody></table></section>
<section class="card"><h2>Owner-scoped logs</h2><p>Local sequences reset by owner. Cross-log causal references use <code>(log_id, entry_id)</code>.</p><table><thead><tr><th>Log</th><th>Entry</th><th>Seq</th><th>Writer</th><th>Event</th><th>Position</th></tr></thead><tbody>'''+scoped_table+'''</tbody></table></section></div>
<h2>What changed</h2><p>The worker arrival points to <code>(assemble-shared, e0001)</code> in the shared layout and <code>(make-preparation, dispatch-1)</code> in the scoped layout. Both views contain exactly three semantic events. The shared layout supplies total order directly; owner-scoped logs supply only local order, with the Dispatch reference establishing the cross-boundary dependency. A read index may join those references without copying owner records, but this sketch leaves concurrent ordering, conflict resolution and access rules open.</p>
<h2>Paired Store promotion failure cut</h2><p>After a Store database commit, interrupting persistence after the c72 line leaves c3 absent in either arrangement. The shared layout searches one log by the promotion ID; the owner-scoped layout searches the Store and standing logs. Both verify any present member against Store history and append only the missing member. This recovery rule is a candidate and depends on each report carrying the same stable promotion ID.</p>
<p>IDs, hashes and events are synthetic. The paired trace tests reference and sequence shape only; it does not test the Stream kernel, live Assemble services, storage durability or provider effects.</p></main></html>'''
(ROOT.parent / 'view' / 'log-topology.html').write_text(html, encoding='utf-8')
print('Paired the same 3 semantic events across 1 shared log and 2 owner-scoped logs.')
