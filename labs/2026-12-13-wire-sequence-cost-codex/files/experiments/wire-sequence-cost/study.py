#!/usr/bin/env python3
"""Price transport wraps for recorded v0.1c workloads; not a gen-spec kernel."""
import collections
import json
import statistics
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
GEN = next((ROOT / 'labs').glob('2026-12-12-legal-corpora-*/files/experiments/laws-first-generator'))
for p in (GEN, ROOT/'kernel/v0.1c/cli', ROOT/'kernel/v0.1c/wire', ROOT/'kernel/v0.1c/kernel', ROOT/'kernel/v0.1c/bridge'):
    sys.path.insert(0, str(p))
import workload as w

def v(n):
    if not 0 <= n < (1<<63): raise ValueError('unsigned 63-bit only')
    a=[]
    while n >= 128: a.append((n & 127)|128); n >>= 7
    return bytes(a+[n])

def read_v(data, i):
    result=0; shift=0; start=i
    while True:
        if i>=len(data) or shift>63: raise ValueError('invalid varint')
        x=data[i]; i+=1; result |= (x&127)<<shift
        if not x&128: break
        shift+=7
    if data[start:i]!=v(result): raise ValueError('nonminimal')
    return result,i

def path_bytes(depth):
    # One shared hypothetical hierarchy, parent-relative birth positions 1..d.
    return v(depth)+b''.join(v(j)+v(0)+v(0) for j in range(1,depth+1))

def summary(lengths):
    ordered=sorted(lengths)
    return {'count':len(lengths),'total':sum(lengths),'mean':round(statistics.mean(lengths),3) if lengths else None,
            'min':min(lengths,default=None),'p50':statistics.median(ordered) if ordered else None,
            'max':max(lengths,default=None),'histogram':dict(sorted(collections.Counter(lengths).items()))}

def study(preset, depth):
    params=w.PRESETS[preset]; data,policy,ph,sizes,forms,moves=w.generate(**params)
    kernel=w.replay(data,policy,ph)
    assert all(x.accepted for x in kernel.verdicts.values())
    _,entries,_=w.w.read_log(data)
    # Workload emits one fact per entry; 38-byte preamble, 33-byte segment opener, 65-byte seal.
    assert len(entries)==len(sizes)+1 and data[0]==1 and data[38]==2 and data[-65]==3
    genesis_size=len(data)-71-65-sum(sizes)
    offset=71+genesis_size; chunks=[]
    for size in sizes: chunks.append(data[offset:offset+size]); offset+=size
    assert offset==len(data)-65 and sum(map(len,chunks))==sum(sizes)
    pending=set(); selector_hist=collections.Counter(); recent_hits=0
    base=[]; envelope=[]; focus=[]; sole_mode=[]; extra_focus=0; selected=0; focus_fallback=0
    decoded_envelope=[]; decoded_focus=[]; decoded_sole=[]
    path_frames=[]; focus_frames=[]; sole_frames=[]; act_indices=[]
    path=path_bytes(depth)
    for entry,form,chunk in zip(entries[1:],forms,chunks):
        f=entry['facts'][0]; pos=entry['pos']
        if form in ('context','setup'):
            decoded_envelope.append(chunk); decoded_focus.append(chunk); decoded_sole.append(chunk)
            path_frames.append((0,chunk)); focus_frames.append((0,chunk)); sole_frames.append((0,chunk)); continue
        act_indices.append(len(path_frames))
        base.append(len(chunk))
        if form!='move':
            envelope.append(len(chunk));focus.append(len(chunk));sole_mode.append(len(chunk))
            decoded_envelope.append(chunk); decoded_focus.append(chunk); decoded_sole.append(chunk)
            path_frames.append((0,chunk)); focus_frames.append((0,chunk)); sole_frames.append((0,chunk))
            if f['c'] & 16: pending.add(pos)
            continue
        target=int(f['cites'].split('.')[0]); assert target in pending
        n=len(pending);selector_hist[n]+=1; selected+=1
        if target==max(pending): recent_hits+=1
        assert len(chunk)>=5 and chunk[0]&2 and chunk[1]==4
        distance,i=read_v(chunk,2); assert pos-target==distance
        suffix=chunk[i:] # time and recorder mask/reference, byte-identical
        # Prefix selector+path+absolute target entry+fact, then move without distance.
        b=b'\x01'+path+v(target)+v(0)+chunk[:2]+suffix
        k=1+len(path); p,k=read_v(b,k); fact,k=read_v(b,k)
        assert p==target and fact==0 and b[k:k+2]==chunk[:2] and b[k+2:]==suffix
        envelope.append(len(b))
        path_frames.append((1,b))
        if n==1:
            sole_bytes=b"\x03"+path+chunk[:2]+suffix
            sole_mode.append(len(sole_bytes)); sole_frames.append((3,sole_bytes))
            decoded_sole.append(sole_bytes[1+len(path):1+len(path)+2]+v(pos-next(iter(pending)))+sole_bytes[1+len(path)+2:])
        else:
            sole_mode.append(len(b)); sole_frames.append((1,b))
            decoded_sole.append(b[k:k+2]+v(pos-p)+b[k+2:])
        decoded_envelope.append(b[k:k+2]+v(pos-p)+b[k+2:])
        # Declared focus costs 1 control + distance on every change; each settled item
        # is terminal, so a previous focus cannot select the next settlement.
        setup=b'\x02'+v(distance); implicit=b'\x03'+path+chunk[:2]+suffix
        focus.append(len(setup)+len(implicit));extra_focus+=len(setup);focus_fallback+=1
        focus_frames.append((2,setup+implicit))
        restored_distance, consumed=read_v(setup,1)
        assert consumed==len(setup) and pos-restored_distance==target
        decoded_focus.append(implicit[1+len(path):1+len(path)+2]+v(restored_distance)+implicit[1+len(path)+2:])
        pending.remove(target)
    assert len(base)==params['n']==len(envelope)==len(focus)==len(sole_mode)
    prefix=data[:71+genesis_size]; seal=data[-65:]
    for restored in (decoded_envelope,decoded_focus,decoded_sole):
        recovered=prefix+b''.join(restored)+seal
        assert recovered==data
        assert w.es.conformance_digest(w.replay(recovered,policy,ph))==w.es.conformance_digest(kernel)
    common=len(data)-sum(base) # genesis, controls, setup, contexts, seal
    def container(frames):
        head=b'SQC1'+v(len(prefix))+prefix+v(len(frames))
        encoded=[bytes([tag])+v(len(payload))+payload for tag,payload in frames]
        wire=head+b''.join(encoded)+v(len(seal))+seal
        # Decode every actual frame, verify complete frame boundaries and payloads.
        i=4; plen,i=read_v(wire,i); assert wire[i:i+plen]==prefix; i+=plen
        count,i=read_v(wire,i); assert count==len(frames)
        for tag,payload in frames:
            assert wire[i]==tag; size,i=read_v(wire,i+1)
            assert wire[i:i+size]==payload; i+=size
        slen,i=read_v(wire,i); assert wire[i:i+slen]==seal and i+slen==len(wire)
        return len(wire),[len(encoded[j]) for j in act_indices]
    env_total,env_acts=container(path_frames)
    focus_total,focus_acts=container(focus_frames)
    sole_total,sole_acts=container(sole_frames)
    return {'preset':preset,'depth':depth,'base_sha256':__import__('hashlib').sha256(data).hexdigest(),
            'all_accepted_v01c':True,'source_bytes_and_conformance_digest_recovered':True,'act_count':len(base),'common_bytes_unchanged':common,
            'v01c':{'whole_sequence_bytes':len(data),'act_distribution':summary(base)},
            'path_envelope':{'whole_sequence_bytes':env_total,'act_distribution':summary(env_acts)},
            'sole_pending_with_explicit_fallback':{'whole_sequence_bytes':sole_total,'act_distribution':summary(sole_acts)},
            'focus_rebind':{'whole_sequence_bytes':focus_total,'act_distribution':summary(focus_acts),'setup_bytes':extra_focus,
                            'rebinds':focus_fallback,'reuse_hits':selected-focus_fallback},
            'eligibility_proxy':{'settlements':selected,'sole_pending':selector_hist[1],
               'ambiguous_pending':sum(c for n,c in selector_hist.items() if n>1),
               'zero_pending':selector_hist[0], 'pending_count_histogram':dict(sorted(selector_hist.items())),
               'most_recent_hits':recent_hits,'most_recent_fallbacks':selected-recent_hits},
            'remaining_open':len(pending)}

def main():
    rows=[study(name,depth) for name in sorted(w.PRESETS) for depth in range(1,5)]
    assert all(r['v01c']['act_distribution']['count']==r['act_count'] for r in rows)
    for name in w.PRESETS:
        subset=[r for r in rows if r['preset']==name]
        assert len({r['base_sha256'] for r in subset})==1
        for a,b in zip(subset,subset[1:]):
            assert b['path_envelope']['whole_sequence_bytes']-a['path_envelope']['whole_sequence_bytes']==3*a['eligibility_proxy']['settlements']
    print(json.dumps(rows,indent=2,sort_keys=True))
if __name__=='__main__':main()
