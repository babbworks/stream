#!/usr/bin/env python3
"""Test matrix relationships against Assemble's question/bundle review contract."""
import csv, hashlib, json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'preparation-matrix-001'
OUT.mkdir(exist_ok=False)
positions={int(r['coordinate']):r for r in csv.DictReader((ROOT/'positions-128.csv').open(encoding='utf-8'))}
events=[]

def event(step, c, subject, relation_target, evidence, phase='instant'):
    p=positions[c]
    events.append({'step':step,'coordinate':c,'header':{
        'F':p['frame_world'],'S':p['sign_substance'],'M':p['fact_possible'],
        'O':p['self_other'],'R':p['relation'],'D':p['direction']},
        'phase':phase,'subject':subject,'relation_target':relation_target,
        'evidence':evidence,'source_rule':'reference/make/docs/preparation-bundles.md'})

def h(text): return hashlib.sha256(text.encode()).hexdigest()
q1,q2='Q-EXAMPLE@1','Q-EXAMPLE@2'
q1_hash,q2_hash=h('question wording revision 1'),h('question wording revision 2')
b1_hash,b2_hash=h('bundle composition revision 1'),h('bundle composition revision 2')

# Controlled contrasts from the matrix, not synonyms: c=24↔8 changes only M;
# c=8↔10 changes only R. Names are deliberately absent from the records.
event('invite-question-to-bundle',24,q1,'PB-EXAMPLE',{'membership':'proposed','question_hash':q1_hash})
event('select-question-into-bundle',8,q1,'PB-EXAMPLE',{'membership':'selected','question_hash':q1_hash})
event('accept-exact-question-revision',10,'reviewer:operator',q1,{'decision':'accept','content_hash':q1_hash})
event('accept-exact-bundle-composition',10,'reviewer:operator','PB-EXAMPLE',{'decision':'accept','composition_hash':b1_hash})

# Assemble source rule: question and bundle reviews are independent; finalization
# needs both current reviews and unchanged question snapshots.
current_q_hash=q1_hash
current_bundle_hash=b1_hash
member_hash=q1_hash
question_review_hash=q1_hash
bundle_review_hash=b1_hash
def ready():
    return (member_hash==current_q_hash and question_review_hash==current_q_hash and
            bundle_review_hash==current_bundle_hash)
ready_before_change=ready()
event('question-content-revised',3,q1,q2,{'old_hash':q1_hash,'new_hash':q2_hash})
current_q_hash=q2_hash
membership_stale=(member_hash!=current_q_hash)
question_review_stale=(question_review_hash!=current_q_hash)
bundle_review_still_current=(bundle_review_hash==current_bundle_hash)
ready_after_question_change=ready()
assert ready_before_change and membership_stale and question_review_stale and bundle_review_still_current and not ready_after_question_change

# Explicit refresh and independent reviews permit a new frozen record. The
# finalize/freeze act itself remains unassigned to a matrix position here.
event('invite-revised-question',24,q2,'PB-EXAMPLE@2',{'membership':'proposed','question_hash':q2_hash})
event('select-revised-question',8,q2,'PB-EXAMPLE@2',{'membership':'selected','question_hash':q2_hash})
member_hash=q2_hash
event('revise-composition',3,'PB-EXAMPLE','PB-EXAMPLE@2',{'old_hash':b1_hash,'new_hash':b2_hash})
current_bundle_hash=b2_hash
bundle_review_stale=(bundle_review_hash!=current_bundle_hash)
event('accept-revised-question',10,'reviewer:operator',q2,{'decision':'accept','content_hash':q2_hash})
question_review_hash=q2_hash
event('accept-revised-composition',10,'reviewer:operator','PB-EXAMPLE@2',{'decision':'accept','composition_hash':b2_hash})
bundle_review_hash=b2_hash
ready_after_refresh=ready()
assert ready_after_refresh

results={'experiment':'preparation-matrix-001','status':'synthetic source-rule test; not a Stream reader or approved pack',
 'controlled_contrasts':{'c24_to_c8':'M only: possible invitation to actual membership',
                         'c8_to_c10':'R only: membership to property claim'},
 'checks':{'both_independent_reviews_allow_current_composition':ready_before_change,
           'changed_question_content_stales_membership':membership_stale,
           'changed_question_content_stales_question_review':question_review_stale,
           'question_edit_does_not_invalidate_unchanged_bundle_review':bundle_review_still_current,
           'refreshed_composition_stales_old_bundle_review':bundle_review_stale,
           'stale_question_snapshot_cannot_finalize':not ready_after_question_change,
           'refreshed_and_independently_rereviewed_composition_is_ready':ready_after_refresh,
           'freeze_position_left_unassigned':True},
 'limitations':'Example IDs and hashes; serial model of documented rules. No live Assemble command, authentication, concurrency, or execution authorization tested.'}
assert all(results['checks'].values())
with (OUT/'preparation-matrix-records.jsonl').open('w',encoding='utf-8') as f:
 for row in events: f.write(json.dumps(row,sort_keys=True)+'\n')
(OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results,indent=2))
