#!/usr/bin/env python3
"""Model S1 effect/log failure order with invented IDs and explicit recovery."""
import copy
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'store-promotion-lifecycle-001'
OUT.mkdir(exist_ok=True)

PROMOTION = 'promotion:demo-001'  # Synthetic Store-generated result ID; never a c12 grant operand.
PLAN = 'sha256:plan-demo-v2'
BASELINE = 'sha256:store-demo-v1'
RESULT = 'sha256:store-demo-v2'


def initial():
    grant = {'log': 'assemble-shared', 'entry': 'grant-1', 'coordinate': 12,
             'kind': 'permission', 'action': 'promote',
             'plan_hash': PLAN, 'baseline_hash': BASELINE}
    return {'db': 'store-v1', 'exports': 'store-v1', 'export_state': 'done',
            'store_history': {}, 'records': [grant], 'ack': False}


def append_result_records(state):
    expected = [
        {'log': 'assemble-shared', 'entry': 'join-1', 'coordinate': 72,
         'kind': 'result', 'promotion_id': PROMOTION,
         'plan_hash': PLAN, 'database_hash': RESULT, 'export_state_at_commit': 'pending'},
        {'log': 'assemble-shared', 'entry': 'supersede-1', 'coordinate': 3,
         'kind': 'supersede', 'promotion_id': PROMOTION,
         'old_standing': BASELINE, 'new_standing': RESULT},
    ]
    existing = [r for r in state['records'] if r.get('promotion_id') == PROMOTION
                and r.get('kind') in ('result', 'supersede')]
    for row in existing:
        match = next((candidate for candidate in expected if candidate['kind'] == row['kind']), None)
        if match != row:
            return 'conflict'
    missing = [row for row in expected if row not in existing]
    state['records'].extend(missing)
    return 'repaired-prefix' if existing and missing else ('appended' if missing else 'already-recorded')


def apply_effect(state, crash_at=None):
    """The non-Stream Store effect followed by Stream reporting and export sync."""
    if crash_at == 'before_database_commit':
        return state
    state['db'] = 'store-v2'
    state['export_state'] = 'pending'
    state['store_history'][PROMOTION] = {'result': RESULT, 'plan': PLAN, 'status': 'applied'}
    if crash_at == 'after_database_commit_before_log':
        return state

    # One Stream batch preserves the owner-confirmed c72 then c3 ordering.
    # These are reports about the completed database effect, not the effect.
    assert append_result_records(state) == 'appended'
    if crash_at == 'after_log_batch_before_exports':
        return state
    sync(state)
    return state


def sync(state):
    if state['export_state'] == 'pending':
        state['exports'] = state['db']
        state['export_state'] = 'done'


def reconcile(state, requested_plan=PLAN, requested_result=RESULT):
    """Use the Store's promotion history as authority after a lost log append."""
    applied = state['store_history'].get(PROMOTION)
    if not applied:
        return 'no-effect'
    if applied['plan'] != requested_plan or applied['result'] != requested_result:
        return 'conflict'
    record_status = append_result_records(state)
    if record_status == 'conflict':
        return 'conflict'
    if record_status == 'already-recorded':
        return 'replayed'
    sync(state)
    return 'reconciled'


pre = apply_effect(initial(), 'before_database_commit')
assert pre['db'] == pre['exports'] == 'store-v1'
assert [r['coordinate'] for r in pre['records']] == [12]

lost_report = apply_effect(initial(), 'after_database_commit_before_log')
assert lost_report['db'] == 'store-v2' and lost_report['exports'] == 'store-v1'
assert [r['coordinate'] for r in lost_report['records']] == [12]
lost_report_at_crash = copy.deepcopy(lost_report)
assert reconcile(lost_report) == 'reconciled'
assert [r['coordinate'] for r in lost_report['records']] == [12, 72, 3]
assert lost_report['export_state'] == 'done' and lost_report['exports'] == 'store-v2'
assert reconcile(lost_report) == 'replayed'
assert [r['coordinate'] for r in lost_report['records']] == [12, 72, 3]
assert reconcile(lost_report, requested_plan='sha256:changed-plan') == 'conflict'

# The Reader validates a submitted batch in memory, but LogFile persists its
# lines with separate writes. Model a crash after the first visible line: a
# shared log may therefore contain the c72-like first half without c3. Recovery
# consults Store's promotion history and appends only the missing member.
partial_batch = apply_effect(initial(), 'after_database_commit_before_log')
partial_batch['records'].append({
    'log': 'assemble-shared', 'entry': 'join-1', 'coordinate': 72,
    'kind': 'result', 'promotion_id': PROMOTION,
    'plan_hash': PLAN, 'database_hash': RESULT, 'export_state_at_commit': 'pending'})
assert reconcile(partial_batch) == 'reconciled'
assert [r['coordinate'] for r in partial_batch['records']] == [12, 72, 3]
assert reconcile(partial_batch) == 'replayed'

pending_exports = apply_effect(initial(), 'after_log_batch_before_exports')
assert [r['coordinate'] for r in pending_exports['records']] == [12, 72, 3]
assert pending_exports['export_state'] == 'pending'
pending_at_crash = copy.deepcopy(pending_exports)
sync(pending_exports)
sync(pending_exports)
assert pending_exports['export_state'] == 'done'
assert pending_exports['exports'] == pending_exports['db'] == 'store-v2'
assert [r['coordinate'] for r in pending_exports['records']] == [12, 72, 3]

scenarios = [
    {'scenario': 'failure before DB commit', 'store_effect': 'none',
     'stream_positions': 'c12 only', 'recovery': 'no report; no Store history entry'},
    {'scenario': 'DB commit then crash before Stream batch', 'store_effect': 'committed; exports pending',
     'stream_positions': 'c12 only until reconciliation',
     'recovery': 'query stable promotion ID, verify plan/result, append c72 then c3 once, run export sync'},
    {'scenario': 'first line of Stream batch persists, then crash', 'store_effect': 'committed; exports pending',
     'stream_positions': 'c12 → c72; c3 absent in the illustrative shared log',
     'recovery': 'reopen and inspect by promotion ID; verify the present c72, append only missing c3, then sync'},
    {'scenario': 'Stream batch then crash before export sync', 'store_effect': 'committed; exports pending',
     'stream_positions': 'c12 → c72 → c3',
     'recovery': 'idempotent store sync; no duplicate Stream records'},
    {'scenario': 'same promotion retried after reconciliation', 'store_effect': 'adapter returns the recorded outcome; no re-apply',
     'stream_positions': 'c12 → c72 → c3 once',
     'recovery': 'same promotion ID and plan replay; changed plan/result is conflict'},
]
for row in scenarios:
    row['promotion_id'] = PROMOTION

result = {
    'scope': 'synthetic S1 ordering model using invented identifiers; one illustrative log namespace shows order, not topology; no Assemble service or real data ran',
    'confirmed_position_order': ['c12', 'c72', 'c3'],
    'checks': {
        'pre_commit_failure_has_no_effect_or_result_records': True,
        'committed_unreported_effect_reconciles_by_promotion_id': True,
        'c72_reports_database_result_while_exports_are_pending': True,
        'c3_follows_c72_and_names_old_and_new_standing': True,
        'reconciliation_is_idempotent': True,
        'shared_log_prefix_after_interrupted_batch_is_repaired_without_duplicate': True,
        'store_export_sync_is_idempotent': True,
        'changed_plan_is_conflict': True,
    },
    'protocol_candidate': [
        'Bind c12 to the exact approved promotion plan, starting Store baseline, ordered Join IDs and proposal hashes; a stage receipt is optional context and is not consumed by MAKE store promote. Store creates its numeric promotion ID inside the transaction and returns it as result evidence.',
        'Treat the Store database commit as the effect boundary; c72 reports the committed membership result, while export synchronization remains separate service state.',
        'Append c72 then c3 as one log batch after the commit; Stream cannot make the external Store transaction atomic.',
        'On a missing report, reconcile against Store promotion history by the generated promotion ID or Join identity before retrying.',
        'Let store sync finish pending CSV/Git exports without emitting a second c72 for unchanged membership.',
    ],
    'open_questions': [
        'Which record or service projection should expose export-sync state without changing the immutable c72 membership report?',
        'Which service response/history query is the authoritative idempotency lookup after a lost result?',
        'Does a production append API provide durable atomic batch writes, or must each missing member be reconciled by promotion ID?',
    ],
    'scenarios': scenarios,
}
(OUT / 'results.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
with (OUT / 'records.jsonl').open('w', encoding='utf-8') as f:
    for row in [pre, lost_report_at_crash, pending_at_crash]:
        f.write(json.dumps(row, sort_keys=True) + '\n')

html_rows = ''.join('<tr><td>'+html.escape(r['scenario'])+'</td><td>'+html.escape(r['store_effect'])+
                    '</td><td>'+html.escape(r['stream_positions'])+'</td><td>'+html.escape(r['recovery'])+'</td></tr>'
                    for r in scenarios)
page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>S1 Store promotion failure order</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:20px max(20px,calc((100vw - 1200px)/2))}header a{color:#a7dec4}main{max-width:1200px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.note{padding:14px;background:#fff3dc;border-left:4px solid #c47f35}.pass{padding:14px;background:#e7efe9;border-left:4px solid #34866a}table{border-collapse:collapse;background:white;width:100%;font-size:14px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec}code{color:#12675f}.card{background:white;border:1px solid #d8e0db;border-radius:8px;padding:14px;margin:16px 0}</style>
<header><a href="./">← Architecture map</a> · <a href="contract-enforcement.html">Contract coverage</a> · <a href="log-topology.html">Log topology comparison</a> · <a href="compositions.html">Confirmed compositions</a></header><main><h1>S1 promotion: effect, report and recovery</h1>
<p class="note"><b>Protocol candidate, not an owner decision.</b> This state-machine probe uses invented IDs and models how the confirmed c12 → c72 → c3 records might relate to Store's independently committed database effect and later CSV/Git recovery.</p>
<p class="pass">The model recovers a committed promotion with no report and a second case where the first line of the c72+c3 batch persisted before interruption. It verifies the visible prefix, appends only the missing c3 by stable promotion ID, and then completes export sync.</p>
<section class="card"><h2>Failure-order cases</h2><table><thead><tr><th>Crash point</th><th>Store state/effect</th><th>Stream records</th><th>Recovery protocol</th></tr></thead><tbody>'''+html_rows+'''</tbody></table></section>
<section class="card"><h2>Candidate boundary</h2><ol><li>Owner grant c12 binds the exact approved plan and Store baseline (including ordered Join/proposal identities); a stage receipt may be retained as optional context but is not a MAKE store-promote input. Store generates its numeric promotion ID inside the database transaction.</li><li>Store commits database membership and records its own promotion history.</li><li>Append c72 then c3 in one Stream batch after the commit. c72 reports membership; export status stays in a separate service projection.</li><li>After restart, inspect Store history by generated promotion ID or Join identity. Validate any existing prefix and append only missing members; conflicting contents stop for review.</li><li>Run Store sync to finish derived CSV/Git exports. It does not create a second membership result.</li></ol></section>
<section class="card"><h2>Open contract questions</h2><ul><li>Which service projection exposes export-sync state without changing the c72 membership report?</li><li>Which Store history response resolves a lost result without reapplying the effect?</li><li>What stable key makes a retried Stream batch safe?</li></ul></section>
<p class="note">Reader source validates a batch on a working copy, then <code>LogFile._append</code> writes each line separately. No transaction or fsync guarantee appears in this path. The partial-line case here is an injected failure model, not an observed crash in production. This is not a distributed transaction, Store command test, authenticated approval or topology recommendation.</p></main></html>'''
(ROOT.parent / 'view' / 'store-promotion-lifecycle.html').write_text(page, encoding='utf-8')
print(json.dumps(result, indent=2))
