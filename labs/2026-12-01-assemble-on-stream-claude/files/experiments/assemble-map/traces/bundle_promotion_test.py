#!/usr/bin/env python3
"""Probe B1 composition hashing and S1 promotion boundaries.

Synthetic records plus a small domain harness; this is not a Stream reader,
distributed transaction implementation, or adopted Pack.
"""
import csv
import hashlib
import json
from copy import deepcopy
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'bundle-promotion-001'
OUT.mkdir(exist_ok=True)
positions = {int(r['coordinate']): r for r in
             csv.DictReader((ROOT / 'positions-128.csv').open(encoding='utf-8'))}


def header(c):
    p = positions[c]
    return {'F':p['frame_world'],'S':p['sign_substance'],'M':p['fact_possible'],
            'O':p['self_other'],'R':p['relation'],'D':p['direction']}


def hash_json(value):
    encoded = (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode('utf-8')
    return 'sha256:' + hashlib.sha256(encoded).hexdigest()


def rec(step, c, subject, obj, evidence):
    return {'step':step,'coordinate':c,'header':header(c),
            'subject':subject,'object':obj,'evidence':evidence}


# B1 — hash the complete revisioned document. Source code retains the submitted
# members list; its canonical JSON fingerprint therefore preserves that order.
members = [{'question_id':'question:q2@2','content_sha256':'sha256:q2-v2'},
           {'question_id':'question:q1@1','content_sha256':'sha256:q1-v1'}]
bundle_doc = {'schema':1,'request_id':'request:prep-1','title':'Regional inquiry',
              'framing':'Current regional coverage','outcomes':'Reviewed facts',
              'members':members,'references':[],'comments':[]}
order_sensitive = hash_json(bundle_doc)
same_order = hash_json(dict(bundle_doc))
changed_doc = dict(bundle_doc, members=members +
                   [{'question_id':'question:q3@1','content_sha256':'sha256:q3-v1'}])
changed = hash_json(changed_doc)
reversed_doc = dict(bundle_doc, members=list(reversed(members)))
reversed_order = hash_json(reversed_doc)
duplicate_refused = False
try:
    ids = [m['question_id'] for m in members + [members[0]]]
    if len(set(ids)) != len(ids):
        raise ValueError('A question may appear only once in a bundle')
except ValueError:
    duplicate_refused = True
assert order_sensitive == same_order
assert order_sensitive != changed
assert order_sensitive != reversed_order
assert duplicate_refused
review_hash = order_sensitive
review_stale_after_reorder = review_hash != reversed_order
assert review_stale_after_reorder
unordered_hash = hash_json(dict(bundle_doc, members=sorted(members,key=lambda m:m['question_id'])))
unordered_reversed_hash = hash_json(dict(bundle_doc, members=sorted(reversed(members),key=lambda m:m['question_id'])))
assert unordered_hash == unordered_reversed_hash
assert order_sensitive != unordered_hash

bundle_old, bundle_new = 'bundle:b1@1', 'bundle:b1@2'
bundle_records = [rec('create-bundle',2,bundle_new,bundle_new,
                      {'composition_hash':order_sensitive,'hash_policy':'canonical full document',
                       'request_id':bundle_doc['request_id']})]
for member in members:
    bundle_records.append(rec('admit-member',8,member['question_id'],bundle_new,
                              {'membership':'selected','snapshot_hash':member['content_sha256']}))
bundle_records.append(rec('supersede-composition',3,bundle_old,bundle_new,
                          {'old_hash':'sha256:bundle-v1','new_hash':order_sensitive}))

# S1 — mirror the documented storage boundary: database commit is atomic and
# authoritative; CSV/git exports follow and can be left pending for `sync`.
baseline = {'database':'db-v1','csv':'csv-v1','git':'git-v1'}
proposal = {'database':'db-v2','csv':'csv-v2','git':'git-v2'}
promotion_id = 'promotion:prod-3'  # generated after commit; never a grant operand
promotion_plan_hash = hash_json({'proposal': hash_json(proposal), 'baseline': hash_json(baseline),
                                'ordered_joins': ['JN-EXAMPLE']})


def sync(stores, state):
    if state != 'pending':
        return deepcopy(stores), state
    synced = deepcopy(stores)
    synced['csv'], synced['git'] = proposal['csv'], proposal['git']
    return synced, 'done'


def promote(stores, crash=None):
    before = deepcopy(stores)
    if crash == 'before_commit':
        return before, 'none', 'aborted before database commit'
    committed = deepcopy(before)
    committed['database'] = proposal['database']
    if crash == 'after_commit':
        return committed, 'pending', 'database committed; exports pending'
    final, state = sync(committed, 'pending')
    return final, state, 'exports and git synchronized'


before_stores = {'database':'db-v1','csv':'csv-v1','git':'git-v1'}
unchanged, state_before, failure = promote(before_stores, crash='before_commit')
assert unchanged == before_stores and state_before == 'none'
pending, state_pending, after_commit = promote(before_stores, crash='after_commit')
assert state_pending == 'pending' and pending == {'database':'db-v2','csv':'csv-v1','git':'git-v1'}
synced_once, sync_state = sync(pending, state_pending)
synced_twice, sync_state_again = sync(synced_once, sync_state)
assert sync_state == sync_state_again == 'done' and synced_once == synced_twice == proposal
synced, state_done, success = promote(before_stores)
assert state_done == 'done' and synced == proposal
assert before_stores == {'database':'db-v1','csv':'csv-v1','git':'git-v1'}

promotion_records = [
    rec('grant-promotion',12,'owner:root','promotion-plan:'+promotion_plan_hash,
        {'action':'promote','plan_sha256':promotion_plan_hash,
         'baseline_sha256':hash_json(baseline),'ordered_joins':['JN-EXAMPLE'],
         'reviewer':'owner:typed-name-unverified','stores':['database','csv','git']}),
    rec('join-production',72,'JN-EXAMPLE','store:owning',
        {'promotion_id':promotion_id,'plan_sha256':promotion_plan_hash,
         'proposal_hash':hash_json(proposal),'database_state':'db-v2',
         'export_state':'done'}),
    rec('supersede-old-standing',3,'store:owning','store:owning',
        {'old_hash':hash_json(baseline),'new_hash':hash_json(proposal),
         'promotion_id':promotion_id}),
]

records = bundle_records + promotion_records
with (OUT/'records.jsonl').open('w',encoding='utf-8') as f:
    for row in records:
        f.write(json.dumps(row,sort_keys=True)+'\n')
results = {
    'scope':'synthetic record and domain-harness probes',
    'B1':{
        'same_order_reproducible':True,'member_change_changes_hash':True,
        'duplicate_member_refused':duplicate_refused,
        'reorder_changes_hash_and_stales_review':review_stale_after_reorder,
        'order_policy':'source-backed: the submitted members list order is retained and changes the canonical full-document hash; the planner separately sorts its generated proposal list',
        'whole_document_hash':order_sensitive,'counterfactual_sorted_members_hash':unordered_hash,
    },
    'S1':{
        'grant_binds_plan_baseline_and_ordered_join':promotion_records[0]['evidence']['plan_sha256']==promotion_plan_hash,
        'stage_receipt_not_required_by_current_make_path':True,
        'promotion_id_is_result_only':'promotion_id' not in promotion_records[0]['evidence'],
        'failure_before_database_commit_leaves_no_changes':True,
        'crash_after_database_commit_leaves_recoverable_pending_exports':True,
        'sync_completes_exports_and_git_idempotently':True,
        'previous_production_standing_retained':True,
        'source_context':'Plan 29 documents database transaction, pending export recovery, and latest-only rollback; built and rehearsed on a clone, not run on the live store.',
        'limit':'this in-memory harness does not execute store promote, store sync, or store rollback.',
    },
}
(OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bundle hash and promotion probes</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1150px)/2))}header a{color:#a7dec4}main{max-width:1150px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.note{background:#fff3dc;padding:14px;border-left:4px solid #c47f35}section{background:white;border:1px solid #d8e0db;border-radius:8px;padding:16px;margin:18px 0}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec}.pass{color:#176b58;font-weight:700}.open{color:#9b3c27;font-weight:700}code{font:12px ui-monospace,monospace;overflow-wrap:anywhere}</style>
<header><a href="matrix.html">← 128-position matrix</a> · <a href="compositions.html">Confirmed compositions</a> · <a href="crosswalk.html">Event crosswalk</a></header><main><h1>Bundle hash and production promotion probes</h1>
<p class="note"><b>Synthetic record and service-harness test.</b> It does not run a Stream reader or prove distributed transaction guarantees.</p>
<section><h2>B1 · Bundle composition hash</h2><table><tr><th>Probe</th><th>Result</th><th>Interpretation</th></tr><tr><td>Same full document</td><td class="pass">Stable</td><td>The source canonical JSON hash covers the whole composition document, including ordered member snapshots, references and framing fields.</td></tr><tr><td>Add a member</td><td class="pass">Hash changes</td><td>Membership is part of the composed document hash.</td></tr><tr><td>Duplicate a member</td><td class="pass">Refused</td><td>Preparation rejects repeated question IDs.</td></tr><tr><td>Reverse member order</td><td class="pass">Hash changes; review stale</td><td>Composition preserves submitted order. The suggestion planner sorts its proposed list before composition; it is a separate stage.</td></tr></table></section>
<section><h2>S1 · Promotion and recoverable exports</h2><table><tr><th>Probe</th><th>Result</th><th>Limit</th></tr><tr><td>Failure before database commit</td><td class="pass">No changes</td><td>Model of the documented SQLite transaction boundary.</td></tr><tr><td>Crash after database commit</td><td class="pass">Export state pending</td><td>Plan 29 specifies status and idempotent store sync to complete CSV and git.</td></tr><tr><td>Successful sync</td><td class="pass">Database, CSV and git align</td><td>In-memory model only; it does not run store sync.</td></tr><tr><td>Rollback</td><td class="open">Not run here</td><td>Plan 29 specifies latest-only rollback and records AT9 pass on a rehearsal clone.</td></tr></table></section>
<p>Record forms use CREATE c2 + ADMIT c8 per member + SUPERSEDE c3 for B1, and GRANT c12 scoped to the exact promotion plan/baseline/order + JOIN c72 + SUPERSEDE c3 for S1. MAKE promotion does not require a c80 stage receipt; phase is separate and unassigned here.</p></main></html>'''
(ROOT.parent/'view'/'bundle-promotion.html').write_text(page,encoding='utf-8')
print(json.dumps(results,indent=2))
