#!/usr/bin/env python3
"""Build hand-auditable and mixed human/agent/tool scenarios for a pinned reader."""
import hashlib
import json
import random
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'reader/python'))
from stream01b import writer,canon
from stream01b.kernel import Reader
from stream01b.logfile import LogFile, STARTER, pack_hash

ACTORS=['actor:human','actor:agent','actor:tool','actor:machine']
T0=1767225600

def event(t,key,actor,subject,kind,value,phase='instant',ref=None,rel='is',d=0,k='text'):
    fields={'R':rel,'D':d,'M':0,'phase':phase,'rec':actor,'s':subject,'o':kind,'k':k,'m':value} if rel=='is' else {'R':rel,'D':d,'M':0,'phase':phase,'rec':actor,'s':subject,'o':kind}
    return (t,key,fields,ref)

def timeline(case=0,offset=0,first=False,rng=None):
    rng=rng or random.Random(5)
    if first: offset=0
    else: offset+=case*180
    subject=lambda role:f'thing:c{case:04d}-{role}'
    h,a,t,m=(subject(x) for x in ('human','agent','tool','machine'))
    ev=[event(offset+0,'queue','actor:human',h,'boundary:ready',None,rel='in'),
        event(offset+10,'unqueue','actor:human',h,'boundary:ready',None,ref='queue',rel='in',d=1),
        event(offset+10,'human-begin','actor:human',h,'activity','assign','begin'),
        event(offset+20,'assignment','actor:human',h,'assignment',f'agent:c{case:04d}'),
        event(offset+40,'agent-begin','actor:agent',a,'activity','execute','begin'),
        event(offset+45,'parent','actor:agent',a,'parent',h),
        event(offset+50,'tool-begin','actor:tool',t,'activity','inspect','begin'),
        event(offset+55,'link','actor:tool',t,'parent',a),
        event(offset+60,'tool-end','actor:tool',t,'activity','inspect','end',ref='tool-begin'),
        event(offset+70,'human-end','actor:human',h,'activity','assign','end',ref='human-begin'),
        event(offset+80,'machine-begin','actor:machine',m,'activity','monitor','begin'),
        event(offset+100,'agent-end','actor:agent',a,'activity','execute','end',ref='agent-begin')]
    if not first:
        if case%7==0:
            next(fields for _,key,fields,_ in ev if key=='agent-end')['outcome']='failed'
        if case%4==0:
            ev += [event(offset+75,'pause','actor:agent',a,'status','paused'),
                   event(offset+85,'resume','actor:agent',a,'status','resumed')]
        ev += [event(offset+110,'machine-end','actor:machine',m,'activity','monitor','end',ref='machine-begin'),
               event(offset+111,'result','actor:agent',a,'status','failed' if case%7==0 else 'completed'),
               event(offset+112,'handoff','actor:human',h,'handoff','review' if case%3==0 else 'accept')]
    return ev

def build(name,events):
    out=Path(__file__).parent/'cases'/name;out.mkdir(parents=True,exist_ok=True)
    policy={'policy':'stream/0.1b','values':dict(STARTER)}
    r=Reader(policy_resolver=lambda h:policy['values'] if h==pack_hash(policy) else None)
    genesis={'genesis':{'clock':'synthetic','log':f'log:{name}','policy':pack_hash(policy),'roots':ACTORS,'seed':f'sha256:{r.K}','time-unit':'1s','tz':'UTC'},'rec':ACTORS[0]}
    lines=[f'STREAM/1 kernel=sha256:{r.K}',writer.line_of(genesis),f'STREAM/1 time t={T0}']
    rs=r.open(lines)
    if not rs[-1].accepted: raise ValueError(rs[-1].reason)
    positions={};last=0; counts={}
    for time,key,fields,ref in sorted(events,key=lambda row:row[0]):
        delta=time-last
        if delta>16383:
            anchor=f'STREAM/1 time t={T0+time}';r._framing(anchor,len(lines)+1);lines.append(anchor);delta=0
        fields['delta']=delta;fields['stored']={'F':0,'S':0,'O':0}
        if ref: fields['cites']=positions[(key.split(':')[0],ref)]
        line=writer.line_of(fields);result=r.submit(line)
        if not result.accepted: raise ValueError((name,key,result.pos,result.code,result.reason))
        positions[(key.split(':')[0],key.split(':')[-1])]=result.pos
        counts[key.split(':')[-1]]=counts.get(key.split(':')[-1],0)+1
        lines.append(line);last=time
    log=out/'case.stream';log.write_text('\n'.join(lines)+'\n');(out/'case.stream.policy.json').write_text(canon.dumps(policy))
    check,replay=LogFile(log).reader()
    if not all(x.accepted for x in replay): raise ValueError('independent replay refused entries')
    manifest={'synthetic':True,'scenario':name,'entries':len(replay),'event_counts':counts,'sha256':hashlib.sha256(log.read_bytes()).hexdigest(),'start_epoch':T0,'cutoff_offset':last}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    print(name,manifest['entries'],manifest['sha256'])
    return positions

small=timeline(first=True)
# Namespacing identifiers makes cites explicit across independent cases.
def namespace(events,n): return [(t,f'{n}:{key}',fields,ref) for t,key,fields,ref in events]
# Seed the hand case with an independent credit movement, after intervals.
small += [(115,'intake',{'R':'to','D':0,'M':0,'phase':'instant','rec':'actor:human','s':'outside:credit','o':'book:funds','k':'credit','m':'10'},None),
          (116,'spend',{'R':'to','D':0,'M':0,'phase':'instant','rec':'actor:human','s':'book:funds','o':'book:spent','k':'credit','m':'3'},None)]
build('answer-key',namespace(small,0))
rng=random.Random(20261202)
all_events=[]
for n in range(150):
    # Slots are deliberately jittered to overlap while preserving each case's order.
    all_events += namespace(timeline(case=n,offset=rng.randrange(0,180),rng=rng),n)
build('handoffs',all_events)
