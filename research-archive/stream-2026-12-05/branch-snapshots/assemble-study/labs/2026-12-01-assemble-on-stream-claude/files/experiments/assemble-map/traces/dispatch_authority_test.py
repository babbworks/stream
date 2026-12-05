#!/usr/bin/env python3
"""Test assignment membership separately from the native execution permission."""
import csv, json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'dispatch-authority-001'
OUT.mkdir(exist_ok=False)
positions={int(r['coordinate']):r for r in csv.DictReader((ROOT/'positions-128.csv').open(encoding='utf-8'))}
records=[]

def add(step, coordinate, actor, subject, target, data, source):
    p=positions[coordinate]
    records.append({'step':step,'coordinate':coordinate,'header':{
        'F':p['frame_world'],'S':p['sign_substance'],'M':p['fact_possible'],
        'O':p['self_other'],'R':p['relation'],'D':p['direction']},
        'phase':'instant','actor':actor,'subject':subject,'target':target,
        'data':data,'source':source})

# Same F/S/M/O/D combination; R alone differs: assigned membership vs permission.
dispatch='DP-EXAMPLE'; run='MACH-RUN-EXAMPLE'; worker='worker:researcher'
scope='execute frozen regional assignment; reserve; research; report'
add('assignment-records-recipient',8,'operator:owner',dispatch,worker,
    {'scope':scope,'dispatch_hash':'sha256:dispatch-hash','meaning':'recipient is a member of this assignment'},
    'reference/make/docs/regional-routing.md#Dispatch-and-execution')

# Starting creates a native run but it is explicitly waiting at a separate gate.
records.append({'step':'native-run-created-waiting-approval','coordinate':None,'header':None,
    'phase':'instant','actor':'Mach','subject':run,'target':dispatch,
    'data':{'state':'waiting-approval','execution_authorized':False},
    'source':'reference/make/docs/regional-routing.md#Dispatch-and-execution'})
assignment_authorizes=(records[-1]['data']['execution_authorized'] is True)
assert not assignment_authorizes

# A c=12 candidate expresses a scoped permission to another party. It attaches
# to the actual run identity; it grants no question, digest, Join or release power.
add('mach-before-run-approval',12,'operator:owner',run,worker,
    {'permission':'execute','actions':['execute'],'scope':scope,'dispatch_hash':'sha256:dispatch-hash',
     'mach_run_id':run,'status':'approved','validity':'this run only'},
    'reference/make/docs/regional-routing.md#Current-native-execution-approval')

def check(actual_run, status, approved, bound_dispatch, expected_dispatch):
    return (actual_run==run and status=='running' and approved and
            bound_dispatch==expected_dispatch)

active_check=check(run,'running',True,'sha256:dispatch-hash','sha256:dispatch-hash')
wrong_run_check=check('MACH-OTHER','running',True,'sha256:dispatch-hash','sha256:dispatch-hash')
waiting_check=check(run,'waiting-approval',False,'sha256:dispatch-hash','sha256:dispatch-hash')
terminal_check=check(run,'completed',True,'sha256:dispatch-hash','sha256:dispatch-hash')
assert active_check and not wrong_run_check and not waiting_check and not terminal_check

# The approval check is execution-scoped. It does not create reviewer/Join power.
join_authorized='join' in records[-1]['data']['actions']
results={'experiment':'dispatch-authority-001','status':'synthetic relationship test from source-described contracts',
 'controlled_contrast':{'c8_vs_c12':'same F/S/M/O/D; R alone changes from membership (in) to permission (may)'},
 'checks':{'assignment_alone_does_not_authorize_execution':not assignment_authorizes,
           'exact_active_run_with_approval_and_binding_passes':active_check,
           'mismatched_run_refused':not wrong_run_check,
           'waiting_approval_refused':not waiting_check,
           'terminal_run_refused':not terminal_check,
           'execution_approval_does_not_grant_join_authority':not join_authorized},
 'limitations':'Synthetic run IDs and status responses; no live Mach API, identity authentication, distributed lease, concurrency or real worker actions tested.'}
assert all(results['checks'].values())
with (OUT/'dispatch-authority-records.jsonl').open('w',encoding='utf-8') as f:
    for row in records: f.write(json.dumps(row,sort_keys=True)+'\n')
(OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
print(json.dumps(results,indent=2))
