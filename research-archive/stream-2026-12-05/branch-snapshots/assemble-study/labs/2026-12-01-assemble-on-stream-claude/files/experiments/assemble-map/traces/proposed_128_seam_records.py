#!/usr/bin/env python3
"""Record-level thought experiment using proposed 128 semantics, not a Stream reader."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'proposed-128-002'
OUT.mkdir(exist_ok=False)
positions = {int(r['coordinate']): r for r in csv.DictReader((ROOT / 'positions-128.csv').open(encoding='utf-8'))}
records = []

def record(step, coordinate, subject, object_, phase='instant', evidence=None, domain_rule=None):
    p = positions[coordinate]
    facets = (int(coordinate)//64, (int(coordinate)//32)%2, (int(coordinate)//16)%2,
              (int(coordinate)//8)%2, (int(coordinate)//2)%4, int(coordinate)%2)
    assert int(coordinate) == 64*facets[0]+32*facets[1]+16*facets[2]+8*facets[3]+2*facets[4]+facets[5]
    records.append({'step':step,'position':int(coordinate),'name':p['proposed_name'],
        'header':{'F':p['frame_world'],'S':p['sign_substance'],'M':p['fact_possible'],
                  'O':p['self_other'],'R':p['relation'],'D':p['direction']},
        'phase':phase,'subject':subject,'object':object_,'evidence':evidence or {},
        'domain_rule':domain_rule})

q1 = 'question:regional-water:revision-1'
q1_hash = hashlib.sha256(b'question text revision one').hexdigest()
q2 = 'question:regional-water:revision-2'
q2_hash = hashlib.sha256(b'question text revision two').hexdigest()
record('capture-source',64,'source:owner-request','artifact:original-question',evidence={'source':'owner request'})
record('register-question-r1',2,q1,'question:regional-water',evidence={'content_hash':q1_hash})
record('attest-question-r1',10,'reviewer:editor',q1,evidence={'content_hash':q1_hash,'claim':'wording reviewed'})
record('supersede-question',3,q1,q2,evidence={'old_hash':q1_hash,'new_hash':q2_hash})
record('register-question-r2',2,q2,'question:regional-water',evidence={'content_hash':q2_hash})

# Domain-level hash binding is deliberately explicit; it is not implied by ATTEST.
review = next(r for r in records if r['step']=='attest-question-r1')
review_applies_to_r2 = review['evidence']['content_hash'] == q2_hash
assert not review_applies_to_r2

dispatch = 'dispatch:water-study:attempt-1'
record('assign-dispatch',124,'actor:owner',dispatch,evidence={'assignee':'worker:researcher','scope':'collect-source-material'})
record('grant-worker-scope',12,'actor:owner','worker:researcher',evidence={'dispatch':dispatch,'scope':'collect-source-material'})
record('stage-join-proposal',80,'join-proposal:water-study','store:water-study',evidence={'membership_before':'baseline-7','membership_after':'baseline-7'})
stage = records[-1]
assert stage['header']['M']=='possible' and stage['evidence']['membership_before']==stage['evidence']['membership_after']
promotion_authorized = False

results = {'experiment':'proposed-128-001','model':'proposed position meanings plus explicit Assemble domain guards; not a Stream reader or approved pack',
 'checks':{'review_for_revision_1_does_not_authorize_revision_2':not review_applies_to_r2,
           'stage_position_is_possible':stage['header']['M']=='possible',
           'staging_did_not_change_membership':stage['evidence']['membership_before']==stage['evidence']['membership_after'],
           'promotion_remains_a_separate_unmodeled_gap':not promotion_authorized},
 'limitations':'Synthetic identities and hashes; one sequential author; no authentication, storage, concurrency or real Assemble action.'}
assert all(results['checks'].values())
with (OUT/'assemble-proposed-128.jsonl').open('w',encoding='utf-8') as f:
    for row in records: f.write(json.dumps(row,ensure_ascii=False,sort_keys=True)+'\n')
(OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results,indent=2))
