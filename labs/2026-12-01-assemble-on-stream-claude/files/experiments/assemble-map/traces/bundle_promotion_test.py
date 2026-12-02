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
    return 'sha256:' + hashlib.sha256(json.dumps(value, sort_keys=True,
                       separators=(',', ':')).encode()).hexdigest()


def rec(step, c, subject, obj, evidence):
    return {'step':step,'coordinate':c,'header':header(c),
            'subject':subject,'object':obj,'evidence':evidence}


# B1 — test reproducibility and mutation sensitivity without choosing whether
# member order is semantically significant.
members = [('question:q1@1', 'sha256:q1-v1'), ('source:s1@2', 'sha256:s1-v2')]
order_sensitive = hash_json(members)
same_order = hash_json(list(members))
changed = hash_json(members + [('source:s2@1', 'sha256:s2-v1')])
reversed_order = hash_json(list(reversed(members)))
deduplicated = hash_json(members + [members[0]])
assert order_sensitive == same_order
assert order_sensitive != changed
assert order_sensitive != deduplicated
assert order_sensitive != reversed_order
unordered_hash = hash_json(sorted(members))
unordered_reversed_hash = hash_json(sorted(reversed(members)))
assert unordered_hash == unordered_reversed_hash

bundle_old, bundle_new = 'bundle:b1@1', 'bundle:b1@2'
bundle_records = [rec('create-bundle',2,bundle_new,bundle_new,
                      {'composition_hash':order_sensitive,'hash_policy':'ordered-probe'})]
for member, snapshot_hash in members:
    bundle_records.append(rec('admit-member',8,member,bundle_new,
                              {'membership':'selected','snapshot_hash':snapshot_hash}))
bundle_records.append(rec('supersede-composition',3,bundle_old,bundle_new,
                          {'old_hash':'sha256:bundle-v1','new_hash':order_sensitive}))

# S1 — an in-memory coordinator stages all participant writes, then commits
# only after every participant prepares. Failure during prepare leaves all
# stores unchanged. This does not prove atomicity under a crash during commit.
baseline = {'catalogue':'cat-v1','exports':'exp-v1'}
proposal = {'catalogue':'cat-v2','exports':'exp-v2'}
stage_receipt, promotion_id = 'receipt:stage-7', 'promotion:prod-3'
assert stage_receipt != promotion_id


def promote(stores, fail_prepare=None):
    before = deepcopy(stores)
    prepared = {}
    for store, value in proposal.items():
        if store == fail_prepare:
            return False, before, 'prepare failed: '+store
        prepared[store] = value
    committed = deepcopy(before)
    committed.update(prepared)
    return True, committed, 'all participants prepared'


before_stores = {'catalogue':'cat-v1','exports':'exp-v1'}
ok, unchanged, failure = promote(before_stores, fail_prepare='exports')
assert not ok and unchanged == before_stores
ok, promoted, success = promote(before_stores)
assert ok and promoted == proposal
assert before_stores == {'catalogue':'cat-v1','exports':'exp-v1'}

promotion_records = [
    rec('grant-promotion',12,'owner:root','bay:bay7',
        {'action':'promote','stage_receipt':stage_receipt,
         'promotion_id':promotion_id,'stores':sorted(proposal)}),
    rec('join-production',72,'bay:bay7','store:owning',
        {'stage_receipt':stage_receipt,'promotion_id':promotion_id,
         'proposal_hash':hash_json(proposal),'applied_stores':sorted(promoted)}),
    rec('supersede-old-standing',3,'store:owning','store:owning',
        {'old_hash':hash_json(baseline),'new_hash':hash_json(promoted),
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
        'duplicate_member_changes_hash':True,
        'order_policy':'unresolved: ordered and unordered policies produce different outcomes',
        'ordered_hash':order_sensitive,'unordered_hash':unordered_hash,
    },
    'S1':{
        'promotion_id_distinct_from_stage_receipt':True,
        'prepare_failure_refused_without_store_changes':True,
        'successful_promotion_updates_all_named_stores':True,
        'previous_production_standing_retained':True,
        'limit':'in-memory prepare/commit harness; crash during multi-store commit and rollback protocol not tested',
    },
}
(OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bundle hash and promotion probes</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1150px)/2))}header a{color:#a7dec4}main{max-width:1150px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.note{background:#fff3dc;padding:14px;border-left:4px solid #c47f35}section{background:white;border:1px solid #d8e0db;border-radius:8px;padding:16px;margin:18px 0}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec}.pass{color:#176b58;font-weight:700}.open{color:#9b3c27;font-weight:700}code{font:12px ui-monospace,monospace;overflow-wrap:anywhere}</style>
<header><a href="matrix.html">← 128-position matrix</a> · <a href="compositions.html">Confirmed compositions</a> · <a href="crosswalk.html">Event crosswalk</a></header><main><h1>Bundle hash and production promotion probes</h1>
<p class="note"><b>Synthetic record and service-harness test.</b> It does not run a Stream reader or prove distributed transaction guarantees.</p>
<section><h2>B1 · Bundle composition hash</h2><table><tr><th>Probe</th><th>Result</th><th>Interpretation</th></tr><tr><td>Same member sequence</td><td class="pass">Stable</td><td>Repeated hashing of identical members is reproducible.</td></tr><tr><td>Add or duplicate a member</td><td class="pass">Hash changes</td><td>Composition identity reflects membership.</td></tr><tr><td>Reverse member order</td><td class="open">Policy open</td><td>Ordered hashing changes; sorted-set hashing does not. Assemble must define whether member order matters.</td></tr></table></section>
<section><h2>S1 · Promotion across stores</h2><table><tr><th>Probe</th><th>Result</th><th>Limit</th></tr><tr><td>Fail during participant prepare</td><td class="pass">No store changes</td><td>In-memory coordinator only.</td></tr><tr><td>All participants prepare</td><td class="pass">Both stores update</td><td>One simulated commit, not production storage.</td></tr><tr><td>Previous standing</td><td class="pass">Retained</td><td>Rollback and crash recovery protocol remains undefined.</td></tr><tr><td>Crash during multi-store commit</td><td class="open">Not tested</td><td>Requires a durable coordinator or an equivalent recovery contract.</td></tr></table></section>
<p>Record forms use CREATE c2 + ADMIT c8 per member + SUPERSEDE c3 for B1, and GRANT c12 + JOIN c72 + SUPERSEDE c3 for S1. Phase is separate and unassigned here.</p></main></html>'''
(ROOT.parent/'view'/'bundle-promotion.html').write_text(page,encoding='utf-8')
print(json.dumps(results,indent=2))
