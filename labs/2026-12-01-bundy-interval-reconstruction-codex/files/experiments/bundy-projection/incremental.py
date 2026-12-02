"""Candidate incremental adapter, intentionally restricted and not a public API.

The v0.1b reader still stores its full state. The adapter updates interval pairs
as entries are accepted, but recomputes union and concurrency for each snapshot.
"""
import hashlib
from bundy import exact_second, union_length
from stream01b import canon, header
from stream01b.kernel import Reader, _batch_id
from stream01b.logfile import LogFile

class Unsupported(ValueError):
    pass

class Incremental:
    def __init__(self,path):
        self.log=LogFile(path)
        self.reader=Reader(policy_resolver=self.log._policy,pack_resolver=self.log._pack)
        self.digest=hashlib.sha256()
        self.started=False
        self.blocked=False
        self.starts={}
        self.ends={}
        self.last_entry_time=None
        self.snapshot_ready=False

    def stop(self,reason):
        self.blocked=True
        raise Unsupported(reason)

    def feed(self,line):
        if self.blocked: raise Unsupported('adapter is blocked; rebuild from trusted evidence')
        if not self.started:
            try:self.reader.open([line])
            except Exception:
                self.blocked=True
                raise
            self.started=True
            self.digest.update((line+'\n').encode())
            return None
        if line.startswith('STREAM/1 '):
            if not line.startswith('STREAM/1 time '):
                self.stop('unsupported framing (including refusal, seal, segment or bind)')
            try:self.reader._framing(line,0)
            except Exception:
                self.blocked=True
                raise
            self.digest.update((line+'\n').encode())
            self.snapshot_ready=False
            return None
        try:
            if _batch_id(line) is not None:self.stop('atomic batches are unsupported')
            n=header.header_length(line)
            h=header.decode(line[:n]); body=canon.loads_canonical(line[n+1:])
            if 'retire' in body or 'ev' in body or 'src' in body:
                self.stop('retire, evidence corrections and reported events are unsupported')
            if h.D and h.R!=0:
                self.stop('reversals outside the explicitly scoped membership case are unsupported')
            if 'cites' in body and h.phase!='end' and not (h.R==0 and h.D==1):
                self.stop('unsupported continuation or correction')
            result=self.reader.submit(line)
        except Unsupported:raise
        except Exception:
            self.blocked=True
            raise
        if not result.accepted:self.stop(f'entry refused: {result.code}')
        item=self.reader.items[result.pos]
        if item.time is not None:self.last_entry_time=exact_second(item.time)
        if item.phase=='begin' and (item.c>>1)&3==1 and item.body.get('o')=='activity':
            self.starts[result.pos]=item
        if item.phase=='end' and item.target in self.starts:
            start=self.starts[item.target]
            if item.actor!=start.actor or item.slots.get('s')!=start.slots.get('s'):
                self.stop('actor or subject mismatch')
            if item.target in self.ends:self.stop('multiple ends for one begin')
            if exact_second(item.time)<exact_second(start.time):self.stop('negative duration')
            self.ends[item.target]=item
        self.digest.update((line+'\n').encode())
        self.snapshot_ready=True
        return result.pos

    def snapshot(self,window,evaluation,actors=None):
        if self.blocked:raise Unsupported('adapter is blocked; no result available')
        if not self.snapshot_ready:raise Unsupported('snapshot only immediately after an accepted entry')
        lo,hi=window
        if hi<=lo:raise ValueError('window must have positive length')
        if self.last_entry_time is not None and evaluation<self.last_entry_time:
            raise ValueError('evaluation precedes accepted evidence')
        closed=[];opens=[];excluded=[]
        for pos,begin in self.starts.items():
            if actors is not None and begin.actor not in actors:continue
            start=exact_second(begin.time)
            if pos in self.ends:
                end=self.ends[pos];a=max(lo,start);b=min(hi,exact_second(end.time))
                if a<b:closed.append({'actor':begin.actor,'subject':begin.slots['s'],'begin':pos,'end':end.pos,'start':a,'finish':b})
            elif begin.state=='live':
                if evaluation<start:excluded.append({'begin':pos,'reason':'evaluation before begin'})
                elif start<hi and evaluation>=lo:opens.append({'actor':begin.actor,'subject':begin.slots['s'],'begin':pos,'start':start,'age':evaluation-start})
            else:
                self.stop('previous begin changed state unexpectedly')
        groups={};points=[]
        for x in closed:
            groups.setdefault(x['actor'],[]).append((x['start'],x['finish']))
            points.extend([(x['start'],1),(x['finish'],-1)])
        active=peak=0
        for _,change in sorted(points):active+=change;peak=max(peak,active)
        return {'prefix':self.reader.n,'prefix_sha256':self.digest.hexdigest(),
                'run_time':sum(x['finish']-x['start'] for x in closed),
                'actor_time':sum(union_length(v) for v in groups.values()),
                'wall_coverage':union_length([(x['start'],x['finish']) for x in closed]),
                'peak_concurrency':peak,'intervals':closed,'open_spans':opens,'excluded':excluded}
