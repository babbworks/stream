#!/usr/bin/env python3
"""Experimental, narrowly scoped v0.1b Bundy projection; not a standard."""
import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
READER_PYTHON=Path(os.environ.get('STREAM_READER_PYTHON', ROOT/'reader/python'))
sys.path.insert(0,str(READER_PYTHON))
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

    Experimental restriction: batch-bearing logs are refused; this avoids
    treating the middle of an atomic batch as an observable prefix.
    Refusal framing is accepted: a refused entry takes a position, and
    the refusal is reported per position by project().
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
            # A refused entry takes a position: the refusal line stands in
            # for it, so it advances the prefix counter to its recorded
            # position. Refusals are reported per position (see project),
            # not treated as a failure of the whole replay.
            fields=dict(p.split('=',1) for p in line.split(' ')[2:] if '=' in p)
            try: position=max(position,int(fields.get('pos',0)))
            except ValueError: pass
            selected.append(line)
            if position==prefix:
                break
            continue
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
    # Per-position refusal handling (BQ-03): a refused entry is reported
    # with its position, code, reason and digest, and the rest of the log
    # still projects. Journaled refusals carry code and digest only — the
    # reason is empty because the refusal line does not record it. A
    # refused begin is not a selected begin, so it appears here, not in
    # `excluded`; a refused end leaves its begin open, as it should.
    refused=[{'position':pos,'code':r['code'],'reason':r.get('reason',''),'digest':r.get('digest')}
             for pos,r in sorted(reader.refusals.items())]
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
            if a>b:
                excluded.append({'begin':pos,'end':end.pos,'reason':'closed interval outside window'});continue
            # A zero-length interval (a == b) is a completed interval of
            # length 0: it is reported, contributes 0 to every total, and
            # cannot raise the peak (half-open, empty). It used to vanish.
            closed.append({'actor':begin.actor,'subject':begin.slots['s'],'begin':pos,'end':end.pos,'start':a,'finish':b})
        elif begin.state=='live':
            if evaluation<start:
                excluded.append({'begin':pos,'reason':'evaluation before begin'});continue
            # Report an open span only when [start, evaluation) overlaps the
            # window; otherwise record why it is not reported instead of
            # dropping it silently.
            if start<hi and evaluation>lo:
                opens.append({'actor':begin.actor,'subject':begin.slots['s'],'begin':pos,'start':start,'age':evaluation-start})
            else:
                excluded.append({'begin':pos,'reason':'open span does not overlap window at evaluation'})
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
                     'method':'experimental-bundy-is-activity (unversioned)',
                     'reader':os.environ.get('STREAM_READER_ID','reader/python bundled at lab base'),
                     'spec':os.environ.get('STREAM_SPEC_ID','v0.1b at lab base'),
                     'time_unit':'seconds'},
            'run_time':sum(x['finish']-x['start'] for x in closed),
            'actor_time':sum(union_length(v) for v in groups.values()),
            'wall_coverage':union_length([(x['start'],x['finish']) for x in closed]),
            'peak_concurrency':peak,'intervals':closed,'open_spans':opens,'excluded':excluded,
            'refused':refused,
            'summary':{'closed':len(closed),'open':len(opens),'excluded':len(excluded),'refused':len(refused)}}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('log',type=Path);parser.add_argument('--from',dest='start',type=int,required=True)
    parser.add_argument('--until',type=int,required=True);parser.add_argument('--evaluation',type=int,required=True)
    parser.add_argument('--prefix',type=int,help='replay through this journal position')
    parser.add_argument('--actor',action='append',help='include actor; repeat to include more')
    args=parser.parse_args()
    try: print(json.dumps(project(args.log,(args.start,args.until),args.evaluation,set(args.actor) if args.actor else None,prefix=args.prefix),indent=2))
    except (ValueError,OSError) as e: parser.exit(2,f'error: {e}\n')
