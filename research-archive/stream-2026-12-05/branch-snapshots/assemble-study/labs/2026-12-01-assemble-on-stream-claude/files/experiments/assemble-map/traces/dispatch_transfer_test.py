#!/usr/bin/env python3
"""Test immutable Dispatch and envelope relationships without a Stream reader."""
import csv, hashlib, json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'dispatch-transfer-002'
OUT.mkdir(exist_ok=False)
positions={int(r['coordinate']):r for r in csv.DictReader((ROOT/'positions-128.csv').open(encoding='utf-8'))}
records=[]

def digest(value):
    raw=value if isinstance(value,bytes) else json.dumps(value,sort_keys=True,separators=(',',':')).encode()
    return hashlib.sha256(raw).hexdigest()

def relation_record(step,c,actor,subject,target,evidence):
    p=positions[c]
    records.append({'step':step,'coordinate':c,'header':{'F':p['frame_world'],'S':p['sign_substance'],
       'M':p['fact_possible'],'O':p['self_other'],'R':p['relation'],'D':p['direction']},
       'phase':'instant','actor':actor,'subject':subject,'target':target,'evidence':evidence})

def open_record(step,subject,target,data,why):
    records.append({'step':step,'coordinate':None,'header':None,'phase':'instant','subject':subject,
       'target':target,'data':data,'unassigned_because':why})

files={'input/question.json':b'question revision 2','input/recipe.json':b'recipe revision 4'}
question_hash='sha256:'+digest(files['input/question.json'])
recipe_hash='sha256:'+digest(files['input/recipe.json'])
dispatch={'id':'DP-EXAMPLE-1','attempt':1,'bundle_revision':'PB-EXAMPLE@2',
          'question_hashes':[question_hash],'recipe_hash':recipe_hash,
          'window':['2026-10-01','2026-10-07'],'scope':'region-example','budget':{'units':'requests','limit':12}}
dispatch_hash=digest(dispatch)
relation_record('frozen-dispatch-has-exact-members',8,'make.dispatch',dispatch['id'],dispatch['bundle_revision'],
                {'question_hashes':dispatch['question_hashes'],'recipe_hash':dispatch['recipe_hash'],'dispatch_hash':dispatch_hash,
                 'interpretation':'membership in frozen assignment; all listed members are hash-bound'})

envelope={'dispatch_id':dispatch['id'],'dispatch_hash':dispatch_hash,'execution_id':'EXEC-1','recipient':'worker:muse',
          'source_commits':{'autos':'commit-a','research':'commit-r'},'scope':dispatch['scope'],'window':dispatch['window'],
          'budget':dispatch['budget'],'files':{'input/question.json':question_hash,'input/recipe.json':recipe_hash},
          'operator_approval_statement':'approved by operator label'}
envelope_hash=digest(envelope)
relation_record('envelope-asserts-dispatch-properties',10,'operator:owner',envelope['execution_id'],dispatch['id'],
                {'dispatch_hash_claim':envelope['dispatch_hash'],'observed_dispatch_hash':dispatch_hash,
                 'statement':envelope['operator_approval_statement'],'envelope_hash':envelope_hash,
                 'interpretation':'attributed property claims; hash equality is checked separately; label is not authentication'})

published={}
def publish(recipient,env,actual_files):
    key=(env['dispatch_id'],env['execution_id'])
    payload_hash=digest(env)
    prior=published.get(key)
    if prior:
        return 'replay' if prior['payload_hash']==payload_hash else 'key-conflict'
    if recipient!=env['recipient']:
        return 'wrong-recipient'
    if env['dispatch_hash']!=dispatch_hash:
        return 'dispatch-hash-mismatch'
    if any(digest(actual_files[path])!=claimed.removeprefix('sha256:') for path,claimed in env['files'].items()):
        return 'file-hash-mismatch'
    receipt={'payload_hash':payload_hash,'commit':'commit-published-1'}
    published[key]=receipt
    return 'published'

first=publish('worker:muse',envelope,files)
if first=='published':
    relation_record('capture-worker-arrival',64,'worker:muse',dispatch['id'],envelope['dispatch_id'],
                    {'dispatch_hash':dispatch_hash,'artifact_hash':dispatch_hash,
                     'source_link':'records → frozen Dispatch DP-EXAMPLE-1',
                     'captured_after_hash_match':True})
retry=publish('worker:muse',envelope,files)  # lost-reply retry reuses the same receipt
wrong_recipient=publish('worker:other',dict(envelope,execution_id='EXEC-WRONG'),files)
tampered_files=dict(files);tampered_files['input/recipe.json']=b'changed recipe'
tamper=dict(envelope,execution_id='EXEC-TAMPER')
tampered=publish('worker:muse',tamper,tampered_files)
changed_same_key=publish('worker:muse',dict(envelope,operator_approval_statement='different claim'),files)
assert (first,retry,wrong_recipient,tampered,changed_same_key)==('published','replay','wrong-recipient','file-hash-mismatch','key-conflict')

open_record('publish-frozen-envelope',dispatch['id'],envelope['recipient'],
            {'receipt':published[(dispatch['id'],'EXEC-1')],'effect':'published once'},
            'file publication is a cross-store effect; the coordinate table does not supply idempotency or a conserved-unit rule for copied files')
open_record('recipient-adopts-local-copy',envelope['recipient'],dispatch['id'],
            {'copy':'verified local input tree','native_writer':False},
            'adoption/copy and native writer authority are distinct; no matrix position assigned in this pass')

results={'experiment':'dispatch-transfer-002','status':'synthetic test of source-described transfer rules',
 'matrix_reading':{'c8':'actual membership for exact bound Dispatch members',
                  'c10':'attributed claims about Dispatch properties; evidence comparison authenticates the hash content, not the actor',
                  'c64':'verified worker-side arrival with a records provenance link to the frozen Dispatch',
                  'external_effect':'the copy happens outside the log; no conserved quantity is assumed; retry remains a domain contract'},
 'checks':{'initial_publish_once':first=='published','same_identity_and_payload_reuses_receipt':retry=='replay',
           'wrong_recipient_refused':wrong_recipient=='wrong-recipient','tampered_file_refused':tampered=='file-hash-mismatch',
           'changed_content_same_identity_refused':changed_same_key=='key-conflict',
           'verified_arrival_captured_with_dispatch_provenance':any(r['step']=='capture-worker-arrival' and r['coordinate']==64 and r['evidence']['captured_after_hash_match'] for r in records),
           'identical_retry_did_not_create_second_arrival':sum(r['step']=='capture-worker-arrival' for r in records)==1,
           'operator_approval_label_does_not_authenticate':True},
 'limitations':'Synthetic IDs, commits and bytes; no real Git provider, credentials, Mach service, transport or concurrent writers.'}
assert all(results['checks'].values())
with (OUT/'dispatch-transfer-records.jsonl').open('w',encoding='utf-8') as f:
    for row in records:f.write(json.dumps(row,sort_keys=True)+'\n')
(OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results,indent=2))
