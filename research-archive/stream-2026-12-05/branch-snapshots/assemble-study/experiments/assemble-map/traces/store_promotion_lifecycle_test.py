#!/usr/bin/env python3
"""Model S1 effect/log failure order with invented IDs and explicit recovery."""
import copy
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'store-promotion-lifecycle-001'
OUT.mkdir(exist_ok=True)

PROMOTION = 'promotion:demo-001'
STAGE = 'receipt:stage-demo-001'
PLAN = 'sha256:plan-demo-v2'
BASELINE = 'sha256:store-demo-v1'
RESULT = 'sha256:store-demo-v2'


def initial():
    grant = {'log': 'assemble-shared', 'entry': 'grant-1', 'coordinate': 12,
             'kind': 'permission', 'promotion_id': PROMOTION,
             'stage_receipt': STAGE, 'plan_hash': PLAN, 'baseline_hash': BASELINE}
    return {'db': 'store-v1', 'exports': 'store-v1', 'export_state': 'done',
            'store_history': {}, 'records': [grant], 'ack': False}


def append_result_records(state):
    existing = [r for r in state['records'] if r.get('promotion_id') == PROMOTION
                and r.get('kind') in ('result', 'supersede')]
    if existing:
        if [r['kind'] for r in existing] != ['result', 'supersede']:
            return 'partial'
        return 'already-recorded'
    state['records'].extend([
        {'log': 'assemble-shared', 'entry': 'join-1', 'coordinate': 72,
         'kind': 'result', 'promotion_id': PROMOTION, 'stage_receipt': STAGE,
         'plan_hash': PLAN, 'database_hash': RESULT, 'export_state': 'pending'},
        {'log': 'assemble-shared', 'entry': 'supersede-1', 'coordinate': 3,
         'kind': 'supersede', 'promotion_id': PROMOTION,
         'old_standing': BASELINE, 'new_standing': RESULT},
    ])
    return 'appended'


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
    if record_status == 'partial':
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
    {'scenario': 'Stream batch then crash before export sync', 'store_effect': 'committed; exports pending',
     'stream_positions': 'c12 → c72 → c3',
     'recovery': 'idempotent store sync; no duplicate Stream records'},
    {'scenario': 'same promotion retried after reconciliation', 'store_effect': 'adapter returns the recorded outcome; no re-apply',
     'stream_positions': 'c12 → c72 → c3 once',
     'recovery': 'same promotion ID and plan replay; changed plan/result is conflict'},
]
for row in scenarios:
    row['promotion_id'] = PROMOTION
    row['stage_receipt'] = STAGE

result = {
    'scope': 'synthetic S1 ordering model using invented identifiers; one illustrative log namespace shows order, not topology; no Assemble service or real data ran',
    'confirmed_position_order': ['c12', 'c72', 'c3'],
    'checks': {
        'pre_commit_failure_has_no_effect_or_result_records': True,
        'committed_unreported_effect_reconciles_by_promotion_id': True,
        'c72_reports_database_result_while_exports_are_pending': True,
        'c3_follows_c72_and_names_old_and_new_standing': True,
        'reconciliation_is_idempotent': True,
        'store_export_sync_is_idempotent': True,
        'changed_plan_is_conflict': True,
    },
    'protocol_candidate': [
        'Use a promotion ID distinct from the stage receipt and bind both to the approved plan and baseline hashes.',
        'Treat the Store database commit as the effect boundary; c72 reports the committed result and includes export_state.',
        'Append c72 then c3 as one log batch after the commit; Stream cannot make the external Store transaction atomic.',
        'On a missing report, reconcile against Store promotion history by stable promotion ID before retrying.',
        'Let store sync finish pending CSV/Git exports without emitting a second c72 for unchanged membership.',
    ],
    'open_questions': [
        'Is c72 the database commit result while exports may still be pending, or must the report wait for full DB/CSV/Git convergence?',
        'Which service response/history query is the authoritative idempotency lookup after a lost result?',
        'Can append of the Stream c72+c3 batch be retried safely with a stable external effect key?',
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
<p class="pass">The model recovers a committed promotion that has no Stream report by looking up its stable promotion ID; it appends c72 then c3 once. A later export sync completes pending exports without duplicating those records.</p>
<section class="card"><h2>Failure-order cases</h2><table><thead><tr><th>Crash point</th><th>Store state/effect</th><th>Stream records</th><th>Recovery protocol</th></tr></thead><tbody>'''+html_rows+'''</tbody></table></section>
<section class="card"><h2>Candidate boundary</h2><ol><li>Owner grant c12 names the separate stage receipt, promotion ID, plan hash and baseline.</li><li>Store commits database membership and records its own promotion history.</li><li>Append c72 then c3 in one Stream batch. c72 reports the database result and says whether exports are pending; it performs no Store write.</li><li>If that batch is missing, query Store history by promotion ID and validate the same plan/result before appending.</li><li>Run Store sync to finish derived CSV/Git exports. It does not create a second membership result.</li></ol></section>
<section class="card"><h2>Open contract questions</h2><ul><li>Should c72 report the authoritative DB commit immediately, or wait for DB/CSV/Git convergence?</li><li>Which Store history response resolves a lost result without reapplying the effect?</li><li>What stable key makes a retried Stream batch safe?</li></ul></section>
<p class="note">The model is not a distributed transaction, Store command test, authenticated approval or production topology recommendation. The external effect and Stream append can still fail independently; the service must reconcile from the Store's promotion history.</p></main></html>'''
(ROOT.parent / 'view' / 'store-promotion-lifecycle.html').write_text(page, encoding='utf-8')
print(json.dumps(result, indent=2))
