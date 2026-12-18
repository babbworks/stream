"""Exploratory O twins. Expectations follow proposed gen-spec-2, not the old kernels."""
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import vectors_new as vn
import gen_kernel as gk

def trial(owner,beneficiary,recipient,O):
    s=vn.Scn('O','beneficiary control',['d-113'])
    p=s.principal('P'); q=s.principal('Q'); root=s.root
    book,unit,_=s.fund()
    if owner=='other':
        pos=len(s.entries)+1
        src=s.new(pos,'s',vn.OUTSIDE); dest=s.new(pos,'o',vn.BOOK); u=s.new(pos,'k',vn.UNIT)
        s.add('ok','fund book owned by P',vn.cell(0,0,0,3,0,0),'sokm',{'s':src,'o':dest,'k':u,'m':{'steps':10}},rec=p,extras={'step':2})
        book=dest['reg']
    who={'self':root,'other':p}[beneficiary]
    holder={'self':root,'other':p}[recipient]
    s.add('ok','grant',vn.cell(0,0,0,2,0,O),'sok',{'s':{'reg':holder},'o':{'reg':book},'k':['pull']},extras={'for':{'reg':who}})
    k=gk.GenKernel(); vs=[k.submit(e) for e in s.entries]; old=vn.run_v01c(s.entries); v=vs[-1]
    return {'owner':owner,'beneficiary':beneficiary,'recipient':recipient,'stored_O':O,
            'expected_O':0 if beneficiary=='self' else 1,
            'setup': ['ok' if x.accepted else ('unmodelled' if x.accepted is None else f'refused:{x.clause}:{x.reason}') for x in vs[:-1]],
            'prototype':{'accepted':v.accepted,'clause':v.clause,'rule':v.rule,'reason':v.reason},
            'v01c':{'accepted':old[-1][0],'code':old[-1][1],'reason':old[-1][2]}}
def control(relation, target, O):
    s=vn.Scn('O-control',relation,['d-113'])
    p=s.principal('P'); q=s.principal('Q')
    book,unit,_=s.fund()
    pos=len(s.entries)+1
    dest=s.new(pos,'o',vn.BOOK); src=s.new(pos,'s',vn.OUTSIDE); u=s.new(pos,'k',vn.UNIT)
    s.add('ok','P-owned book',vn.cell(0,0,0,3,0,0),'sokm',{'s':src,'o':dest,'k':u,'m':{'steps':10}},rec=p,extras={'step':2})
    pbook=dest['reg']
    owned,boundary=s.place(p if target=='other' else s.root)
    expected=0 if target=='self' else 1
    if relation=='to':
        s.add('ok','transfer',vn.cell(0,0,0,3,0,O),'sokm',{'s':{'reg':book},'o':{'reg':book if target=='self' else pbook},'k':{'reg':unit},'m':{'steps':1}})
    elif relation=='is':
        pos=len(s.entries)+1
        s.add('ok','property',vn.cell(0,0,0,1,0,O),'som',{'s':{'reg':owned},'o':s.new(pos,'o',vn.THING),'m':{'str':'v'}})
    elif relation=='in':
        s.add('ok','in',vn.cell(0,0,0,0,0,O),'so',{'s':{'reg':owned},'o':{'reg':boundary}})
    elif relation=='note':
        pos=len(s.entries)+1
        s.add('ok','reported note',vn.cell(1,0,0,1,0,O),'som',{'s':{'reg':owned},'o':s.new(pos,'o',vn.THING),'m':{'str':'v'}},rec=q,extras={'src':{'reg':p}},phase='sample')
    k=gk.GenKernel(); vs=[k.submit(e) for e in s.entries]; old=vn.run_v01c(s.entries); v=vs[-1]
    return {'relation':relation,'target_owner':target,'stored_O':O,'expected_O':expected if relation!='in' else None,
            'expected_note':'in boundary/member composition not specified by the proposal' if relation=='in' else 'target owner vs genesis owner',
            'setup':['ok' if x.accepted else ('unmodelled' if x.accepted is None else f'refused:{x.clause}:{x.reason}') for x in vs[:-1]],
            'prototype':{'accepted':v.accepted,'clause':v.clause,'rule':v.rule,'reason':v.reason},
            'v01c':{'accepted':old[-1][0],'code':old[-1][1],'reason':old[-1][2]}}

def mixed_in(member_owner,boundary_owner,O):
    s=vn.Scn('O-in-mixed','mixed in control',['d-113'])
    p=s.principal('P')
    member,_=s.place(s.root if member_owner=='self' else p)
    _,boundary=s.place(s.root if boundary_owner=='self' else p)
    s.add('ok','mixed in',vn.cell(0,0,0,0,0,O),'so',{'s':{'reg':member},'o':{'reg':boundary}})
    k=gk.GenKernel(); vs=[k.submit(e) for e in s.entries]; old=vn.run_v01c(s.entries); v=vs[-1]
    return {'stored_O':O,'expected_O':None,'expected_note':'mixed boundary/member O composition unspecified','setup':['ok' if x.accepted else f'refused:{x.clause}:{x.reason}' for x in vs[:-1]],'prototype':{'accepted':v.accepted,'clause':v.clause,'rule':v.rule,'reason':v.reason},'v01c':{'accepted':old[-1][0],'code':old[-1][1],'reason':old[-1][2]}}

def unnamed(O):
    s=vn.Scn('O-unnamed','unknown beneficiary',['d-113'])
    p=s.principal('P'); book,unit,_=s.fund()
    s.add('refused','unknown for',vn.cell(0,0,0,2,0,O),'sok',{'s':{'reg':p},'o':{'reg':book},'k':['pull']},extras={'for':{'reg':999}})
    k=gk.GenKernel(); vs=[k.submit(e) for e in s.entries]; old=vn.run_v01c(s.entries); v=vs[-1]
    return {'stored_O':O,'expected_O':None,'expected':'refuse unresolved principal','prototype':{'accepted':v.accepted,'clause':v.clause,'rule':v.rule,'reason':v.reason},'v01c':{'accepted':old[-1][0],'code':old[-1][1],'reason':old[-1][2]}}

if __name__=='__main__':
    print(json.dumps({'grants':[trial(owner,beneficiary,recipient,O) for owner in ('self','other') for beneficiary in ('self','other') for recipient in ('self','other') for O in (0,1)],
                      'controls':[control(relation,target,O) for relation in ('to','is','in','note') for target in ('self','other') for O in (0,1)], 'mixed_in':[mixed_in(a,b,O) for a,b in (('self','other'),('other','self')) for O in (0,1)], 'unnamed':[unnamed(O) for O in (0,1)]},indent=2))
