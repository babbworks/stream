#!/usr/bin/env python3
"""Exercise the owner-confirmed Join claim+grant composition at its baseline guard."""
import csv, hashlib, json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'join-commit-001'
OUT.mkdir(exist_ok=False)
positions={int(r['coordinate']):r for r in csv.DictReader((ROOT/'positions-128.csv').open(encoding='utf-8'))}
records=[]

def h(text):return hashlib.sha256(text.encode()).hexdigest()
def add(step,c,actor,subject,target,evidence):
    p=positions[c]
    records.append({'step':step,'coordinate':c,'header':{'F':p['frame_world'],'S':p['sign_substance'],
       'M':p['fact_possible'],'O':p['self_other'],'R':p['relation'],'D':p['direction']},
       'phase':'instant','actor':actor,'subject':subject,'target':target,'evidence':evidence})

proposal='JN-EXAMPLE'; proposal_hash=h('exact proposal bytes v1')
baseline='BASELINE-A'; baseline_hash=h('store baseline A')
claim={'subject':proposal,'claim':'review accepted','proposal_hash':proposal_hash}
grant={'subject':proposal,'permission':'stage','proposal_hash':proposal_hash,
       'baseline_hash':baseline_hash,'scope':'this proposal against this baseline'}
add('attest-exact-proposal',10,'reviewer:owner',proposal,'review-status',claim)
add('grant-scoped-stage',12,'reviewer:owner',proposal,'isolated-bay',grant)

def try_stage(current_baseline, current_proposal_hash, have_claim=True, have_grant=True):
    before=len(records)
    if not have_claim:return 'missing-attestation'
    if not have_grant:return 'missing-grant'
    if claim['proposal_hash']!=current_proposal_hash or grant['proposal_hash']!=current_proposal_hash:
        return 'proposal-hash-mismatch'
    if grant['baseline_hash']!=current_baseline:
        return 'stale-baseline'
    receipt='STAGE-'+h(current_baseline+current_proposal_hash)[:12]
    add('stage-accepted-proposal',80,proposal,'isolated-bay',receipt,
        {'proposal_hash':current_proposal_hash,'baseline_hash':current_baseline,
         'production_membership_changed':False,'stage_receipt':receipt})
    assert len(records)==before+1
    return 'staged'

accepted=try_stage(baseline_hash,proposal_hash)
stale=try_stage(h('store baseline B'),proposal_hash)
changed=try_stage(baseline_hash,h('exact proposal bytes v2'))
unreviewed=try_stage(baseline_hash,proposal_hash,have_claim=False)
unauthorized=try_stage(baseline_hash,proposal_hash,have_grant=False)
assert (accepted,stale,changed,unreviewed,unauthorized)==(
    'staged','stale-baseline','proposal-hash-mismatch','missing-attestation','missing-grant')
assert sum(r['step']=='stage-accepted-proposal' for r in records)==1
assert records[-1]['coordinate']==80 and records[-1]['evidence']['production_membership_changed'] is False

# The proposal and grant form a one-axis relation contrast; the service commit
# guard is extra domain logic and not a coordinate property.
p10,p12=positions[10],positions[12]
same_except_R=all(p10[k]==p12[k] for k in ('frame_world','sign_substance','fact_possible','self_other','direction')) and p10['relation']!=p12['relation']
assert same_except_R
results={'experiment':'join-commit-001','status':'synthetic test of owner-confirmed composition',
 'composition':'ATTEST c10 + GRANT c12 scoped to exact proposal and baseline + Join-service baseline check; accepted stage is STAGE c80',
 'checks':{'attestation_and_scoped_grant_allow_matching_stage':accepted=='staged',
           'stale_baseline_refused':stale=='stale-baseline',
           'changed_proposal_hash_refused':changed=='proposal-hash-mismatch',
           'no_attestation_refused':unreviewed=='missing-attestation',
           'no_grant_refused':unauthorized=='missing-grant',
           'only_accepted_case_creates_stage_record':sum(r['step']=='stage-accepted-proposal' for r in records)==1,
           'stage_does_not_change_production_membership':records[-1]['evidence']['production_membership_changed'] is False,
           'c10_c12_differ_only_in_relation':same_except_R},
 'outside_scope':'Production promotion remains separate: owner-confirmed GRANT c12 + JOIN c72 + SUPERSEDE c3, with cross-store atomicity as a domain protocol.',
 'limitations':'Synthetic hashes and service state; no live Join command, concurrent store, cross-store transaction or production promotion.'}
assert all(results['checks'].values())
with (OUT/'join-records.jsonl').open('w',encoding='utf-8') as f:
    for r in records:f.write(json.dumps(r,sort_keys=True)+'\n')
(OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results,indent=2))
