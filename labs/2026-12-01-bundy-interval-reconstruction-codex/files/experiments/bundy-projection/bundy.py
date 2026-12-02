#!/usr/bin/env python3
"""Experimental, narrowly scoped v0.1b Bundy projection; not a standard."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'reader/python'))
from stream01b.logfile import LogFile
from stream01b.kernel import Reader, _batch_id


def exact_second(value):
    if value is None or value != value.to_integral_value():
        raise ValueError('missing or non-integer time; this experiment supports integer-second clocks only')
    return int(value)


def union_length(intervals):
    ordered=sorted(intervals)
    if not ordered: return 0
    start,end=ordered[0]; total=0
    for a,b in ordered[1:]:
        if a<=end: end=max(end,b)
        else: total+=end-start; start,end=a,b
    return total+end-start


def replay_prefix(log, prefix):
    """Replay through a single-journal position, excluding subsequent framing.

    Experimental restriction: batch-bearing logs and refusal framing are refused;
    this avoids treating the middle of an atomic batch as an observable prefix.
    """
    lines=log.lines()
    if prefix is None:
        reader,results=log.reader()
        return reader,results,None
    if prefix<1:
        raise ValueError('prefix position must be at least 1')
    selected=[]; position=0
    for line in lines:
        if line.startswith('STREAM/1 refused '):
            raise ValueError('prefix replay does not support refusal framing')
        if not line.startswith('STREAM/1 '):
            if _batch_id(line) is not None:
                raise ValueError('prefix replay does not support atomic batches')
            position+=1
        selected.append(line)
        if position==prefix:
            break
    if position!=prefix:
        raise ValueError('prefix position exceeds the log')
    reader=Reader(policy_resolver=log._policy,pack_resolver=log._pack)
    results=reader.open(selected)
    digest=hashlib.sha256(('\n'.join(selected)+'\n').encode('utf-8')).hexdigest()
    return reader,results,digest


def project(path,window,evaluation,actors=None,prefix=None):
    """Replay a whole file or supported single-journal prefix; filter after pairing.

    Only `is` activity-property begin/end pairs are selected. A caller must supply
    an evaluation time and UTC integer-second half-open window explicitly.
    """
    lo,hi=window
    if hi<=lo: raise ValueError('window must have positive length')
    log=LogFile(path)
    reader,results,prefix_sha256=replay_prefix(log,prefix)
    refused=[{'position':x.pos,'code':x.code} for x in results if not x.accepted]
    if refused or reader.refusals:
        raise ValueError('log contains refused records; this experiment does not interpret refusal framing')
    items=reader.items
    timed=[exact_second(item.time) for item in items.values() if item.time is not None]
    if timed and evaluation<max(timed):
        raise ValueError('evaluation precedes accepted evidence; select an earlier prefix first')
    starts={pos:item for pos,item in items.items() if item.phase=='begin' and (item.c>>1)&3==1 and item.body.get('o')=='activity'}
    ends={}
    for pos,item in items.items():
        if item.phase=='end' and item.target in starts:
            if item.target in ends: raise ValueError('multiple ends for one begin')
            ends[item.target]=item
    closed=[];opens=[];excluded=[]
    for pos,begin in starts.items():
        if actors is not None and begin.actor not in actors: continue
        start=exact_second(begin.time)
        if pos in ends:
            end=ends[pos]; finish=exact_second(end.time)
            if begin.actor!=end.actor or begin.slots.get('s')!=end.slots.get('s'):
                excluded.append({'begin':pos,'end':end.pos,'reason':'boundary actor or subject mismatch'});continue
            if finish<start:
                excluded.append({'begin':pos,'end':end.pos,'reason':'negative duration'});continue
            a,b=max(lo,start),min(hi,finish)
            if a<b: closed.append({'actor':begin.actor,'subject':begin.slots['s'],'begin':pos,'end':end.pos,'start':a,'finish':b})
        elif begin.state=='live':
            if evaluation<start:
                excluded.append({'begin':pos,'reason':'evaluation before begin'});continue
            # Report open items that overlap the query window before evaluation.
            if start<hi and evaluation>=lo:
                opens.append({'actor':begin.actor,'subject':begin.slots['s'],'begin':pos,'start':start,'age':evaluation-start})
        else:
            excluded.append({'begin':pos,'reason':'not live and no matching accepted end','state':begin.state})
    groups={}
    for x in closed: groups.setdefault(x['actor'],[]).append((x['start'],x['finish']))
    points=[]
    for x in closed: points.extend([(x['start'],1),(x['finish'],-1)])
    active=peak=0
    for _,change in sorted(points):
        active+=change;peak=max(peak,active)
    return {'basis':{'log_sha256':hashlib.sha256(Path(path).read_bytes()).hexdigest(),
                     'last_position':reader.n,'prefix_sha256':prefix_sha256,'selection':'v0.1b is/activity boundaries','window':[lo,hi],
                     'evaluation':evaluation,'actors':sorted(actors) if actors is not None else None,
                     'method':'experimental-bundy-is-activity (unversioned)','time_unit':'seconds'},
            'run_time':sum(x['finish']-x['start'] for x in closed),
            'actor_time':sum(union_length(v) for v in groups.values()),
            'wall_coverage':union_length([(x['start'],x['finish']) for x in closed]),
            'peak_concurrency':peak,'intervals':closed,'open_spans':opens,'excluded':excluded}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log',type=Path);parser.add_argument('--from',dest='start',type=int,required=True)
    parser.add_argument('--until',type=int,required=True);parser.add_argument('--evaluation',type=int,required=True)
    parser.add_argument('--prefix',type=int,help='replay through this journal position')
    parser.add_argument('--actor',action='append',help='include actor; repeat to include more')
    args=parser.parse_args()
    try: print(json.dumps(project(args.log,(args.start,args.until),args.evaluation,set(args.actor) if args.actor else None,prefix=args.prefix),indent=2))
    except (ValueError,OSError) as e: parser.exit(2,f'error: {e}\n')
