#!/usr/bin/env python3
"""Deterministic synthetic mixed workload, encoded by the v0.1b lab reader."""
import argparse
import collections
import hashlib
import heapq
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'reader/python'))
from stream01b import canon, writer  # noqa: E402
from stream01b.kernel import Reader  # noqa: E402
from stream01b.logfile import LogFile, STARTER, pack_hash  # noqa: E402


def generate(out, seed, jobs):
    rng = random.Random(seed)
    actors = [f'actor:{kind}-{n:02d}' for kind, count in [('human', 6), ('agent', 12), ('machine', 8)] for n in range(count)]
    policy = {'policy': 'stream/0.1b', 'values': dict(STARTER)}
    resolver = lambda h: policy['values'] if h == pack_hash(policy) else None
    reader = Reader(policy_resolver=resolver)
    genesis = {'genesis': {'clock': 'synthetic', 'log': 'log:workshop', 'policy': pack_hash(policy),
                           'roots': actors, 'seed': f'sha256:{reader.K}', 'time-unit': '1s', 'tz': 'UTC'}, 'rec': actors[0]}
    preamble = f'STREAM/1 kernel=sha256:{reader.K}'
    genesis_line = writer.line_of(genesis)
    results = reader.open([preamble, genesis_line, 'STREAM/1 time t=1767225600'])
    if not results[0].accepted: raise RuntimeError(results[0].reason)
    events=[]
    operations=['inspect', 'plan', 'machine', 'review', 'debug', 'test', 'deliver', 'reconcile']
    for i in range(jobs):
        actor=rng.choice(actors)
        day=i%7
        # Shift cycles and burst spacing deliberately create overlap and quiet periods.
        start=day*86400 + 8*3600 + rng.randrange(10*3600)
        duration=rng.choice([10, 30, 90, 300, 900, 1800, 3600, 7200]) + rng.randrange(0,31)
        kind=rng.choice(operations)
        task=f'thing:job-{i:05d}'
        queue= f'boundary:queue-{i%4}'
        def put(t, order, name, props): heapq.heappush(events,(t, order, i, name, props))
        put(start-120,0,'queue-in',{'R':'in','D':0,'M':0,'phase':'instant','rec':actor,'s':task,'o':queue})
        put(start,1,'begin',{'R':'is','D':0,'M':0,'phase':'begin','rec':actor,'s':task,'o':'activity','k':'text','m':kind})
        if i%13 != 0:
            put(start+duration,2,'end',{'R':'is','D':0,'M':0,'phase':'end','rec':actor,'s':task,'o':'activity','k':'text','m':kind, 'outcome':'failed' if i%17==0 else 'completed'})
        put(start+1,3,'tool',{'R':'is','D':0,'M':0,'phase':'instant','rec':actor,'s':task,'o':'tool','k':'text','m':rng.choice(['terminal','planner','sensor','editor','reviewer','controller'])})
        put(start+duration//2,3,'observation',{'R':'is','D':0,'M':0,'phase':'instant','rec':actor,'s':task,'o':'progress','k':'text','m':str(rng.randrange(1,100))})
        put(start+duration,3,'status',{'R':'is','D':0,'M':0,'phase':'instant','rec':actor,'s':task,'o':'status','k':'text','m':('active' if i%13==0 else ('failed' if i%17==0 else 'done'))})
        put(start,0,'queue-out',{'R':'in','D':1,'M':0,'phase':'instant','rec':actor,'s':task,'o':queue})
        if i%3==0 or i%5==0:
            put(start+duration+1,5,'resource-intake',{'R':'to','D':0,'M':0,'phase':'instant','rec':actor,'s':'outside:credit','o':f'book:usage-{i:05d}','k':'credit','m':str(1+i%7)})
        if i%5==0:
            put(start+duration+2,6,'resource-transfer',{'R':'to','D':0,'M':0,'phase':'instant','rec':actor,'s':f'book:usage-{i:05d}','o':f'book:spent-{i:05d}','k':'credit','m':'1'})
    lines=[preamble,genesis_line,'STREAM/1 time t=1767225600']; begins={}; queues={}; summary=collections.Counter(); last=0
    while events:
        t,_,i,name,fields=heapq.heappop(events)
        delta=t-last
        if delta>16383:
            # Applying a framing line updates the in-memory reader as well as the log.
            anchor=f'STREAM/1 time t={1767225600+t}'
            reader._framing(anchor,len(lines)+1); lines.append(anchor); delta=0
        last=t
        fields['delta']=delta
        # Fresh subjects/books are born under their actor; all actors are roots.
        # The sender for outside: resources belongs to roots, so O is determined by the kernel below.
        fields['stored']={'F':0,'S':0,'O':0}
        if name=='end': fields['cites']=begins[i]
        if name=='queue-out': fields['cites']=queues[i]
        line=writer.line_of(fields)
        # Fresh entities belong to their submitting root under this synthetic profile.
        # Reject any header or semantics the reader does not accept.
        result=reader.submit(line)
        if not result.accepted:
            raise RuntimeError(f'event {name} job {i} position {result.pos}: {result.code} {result.reason}')
        if name=='begin': begins[i]=result.pos
        if name=='queue-in': queues[i]=result.pos
        lines.append(line); summary[name]+=1
    out.mkdir(parents=True,exist_ok=True)
    log=out/'workshop.stream'; log.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    (out/'workshop.stream.policy.json').write_text(canon.dumps(policy),encoding='utf-8')
    # Fresh replay, not the generating reader, verifies the emitted log and policy.
    check, replay=LogFile(log).reader()
    rejected=[{'pos':r.pos,'code':r.code,'reason':r.reason} for r in replay if not r.accepted]
    if rejected: raise RuntimeError(f'replay refused {len(rejected)} records: {rejected[:3]}')
    manifest={'artifact':'synthetic mixed-workload candidate','synthetic':True,'seed':seed,'jobs':jobs,
              'records_including_genesis':len(replay),'event_counts':dict(sorted(summary.items())),
              'actors':len(actors),'actor_types':{'human':6,'agent':12,'machine':8},
              'duration_seconds':last,'open_begins_expected':sum(1 for i in range(jobs) if i%13==0),
              'replay_refusals':len(rejected),'log_sha256':hashlib.sha256(log.read_bytes()).hexdigest(),
              'reader_spec':'reader/python/spec/spec-v0.1b.md',
              'reader_spec_sha256':hashlib.sha256((ROOT/'reader/python/spec/spec-v0.1b.md').read_bytes()).hexdigest(),
              'generator_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), 'starting_epoch_utc':1767225600}
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    print(json.dumps(manifest,sort_keys=True))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);p.add_argument('--seed',type=int,default=20261201);p.add_argument('--jobs',type=int,default=1200)
    a=p.parse_args();generate(a.out,a.seed,a.jobs)
