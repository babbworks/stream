#!/usr/bin/env python3
"""Small illustrative wire and selection model, not a STREAM codec."""
import json

MAX=(1 << 63)-1

def varint(n):
    if not 0 <= n <= MAX: raise ValueError('outside 63-bit unsigned range')
    out=[]
    while n >= 128:
        out.append((n & 127) | 128); n >>= 7
    out.append(n)
    return bytes(out)

def read_varint(data, index):
    start=index; result=0; shift=0
    while True:
        if index >= len(data) or shift > 63: raise ValueError('bad varint')
        b=data[index]; index+=1; result |= (b & 127) << shift
        if not b & 128: break
        shift+=7
    if result > MAX or data[start:index] != varint(result): raise ValueError('nonminimal/overflow')
    return result,index

def encode_cross(path, entry, fact, delta=None, recorder=None):
    # A proposed discriminated envelope; not accepted by v0.1c.
    if not path or entry < 1: raise ValueError('path and target required')
    out=bytearray((0x01,)) # hypothetical envelope kind, not v0.1c control 01
    out.extend(varint(len(path)))
    for pos, fact_no, child_no in path:
        if pos < 1: raise ValueError('birth entry must be positive')
        out.extend(varint(pos)); out.extend(varint(fact_no)); out.extend(varint(child_no))
    out.extend(varint(entry)); out.extend(varint(fact))
    lead=0x82 | (0x10 if delta is not None else 0) | (0x04 if recorder is not None else 0)
    out.extend((lead, 0x04))
    if delta is not None: out.extend(varint(delta))
    if recorder is not None:
        out.extend(varint(1)); out.extend(varint(recorder << 2))
    return bytes(out)

def decode_cross(data):
    if not data or data[0] != 1: raise ValueError('bad envelope')
    depth,i=read_varint(data,1)
    if depth == 0: raise ValueError('empty cross-board path')
    path=[]
    for _ in range(depth):
        pos,i=read_varint(data,i); fact,i=read_varint(data,i); ordinal,i=read_varint(data,i)
        if pos == 0: raise ValueError('zero birth position')
        path.append((pos,fact,ordinal))
    entry,i=read_varint(data,i); fact,i=read_varint(data,i)
    if entry == 0 or i+2 > len(data): raise ValueError('bad target')
    lead,move=data[i:i+2]; i+=2
    if lead not in (0x82,0x86,0x92,0x96) or move != 4: raise ValueError('bad illustrative move')
    delta=None
    if lead & 0x10: delta,i=read_varint(data,i)
    recorder=None
    if lead & 0x04:
        mask,i=read_varint(data,i); ref,i=read_varint(data,i)
        if mask != 1 or ref & 3: raise ValueError("bad recorder")
        recorder=ref >> 2
    if i != len(data): raise ValueError('trailing bytes')
    return path,entry,fact,delta,recorder

def recent(items):
    opened=[x for x in items if x['open']]
    return max(opened,key=lambda x:x['pos']) if opened else None

def sole(items):
    eligible=[x for x in items if x['open'] and x['legal']]
    return eligible[0] if len(eligible)==1 else None

def focus(items, pos):
    return next((x for x in items if x['pos']==pos and x['open'] and x['legal']),None)

def run():
    a={'pos':1,'open':True,'legal':True}; b={'pos':2,'open':True,'legal':True}
    assert recent([a,b])==b and sole([a,b]) is None and focus([a,b],1)==a
    b_denied={**b,'legal':False}
    assert recent([a,b_denied])==b_denied and sole([a,b_denied])==a
    assert focus([a,b],3) is None and sole([]) is None
    assert recent([a]) != recent([a,b]) # divergence can silently select a different live target
    result={}
    for d in range(1,5):
        path=[(j,0,0) for j in range(1,d+1)]
        wire=encode_cross(path,4,0,30)
        assert decode_cross(wire)==(path,4,0,30,None)
        rec_wire=encode_cross(path,4,0,30,14)
        assert decode_cross(rec_wire)==(path,4,0,30,14)
        result[str(d)]={'bare_bytes':len(wire),'recorder_bytes':len(rec_wire),'hex_with_recorder':rec_wire.hex()}
    assert [result[str(d)]['bare_bytes'] for d in range(1,5)]==[10,13,16,19]
    assert [result[str(d)]['recorder_bytes'] for d in range(1,5)]==[12,15,18,21]
    assert len(encode_cross([(128,0,0)],4,0,30))==11
    assert [len(varint(n)) for n in (127,128,16383,16384)]==[1,2,2,3]
    try: decode_cross(encode_cross([(1,0,0)],4,0,30)+b'\x00')
    except ValueError: pass
    else: raise AssertionError('trailing bytes accepted')
    print(json.dumps({'paths_with_time':result,'same_explicit_no_time_short_distance':3,'implicit_no_time':2,'focus_update_short_distance':2},indent=2))
if __name__=='__main__': run()
