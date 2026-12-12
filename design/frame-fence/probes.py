#!/usr/bin/env python3
"""Frame fence isolation probes (FND-051 extension).

Replays constructed logs through native kernel. Standing: analysis map,
not spec. Writes probes.csv beside this script.
"""
import argparse, csv, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'design/verb-table'))
from signatures_batch1 import Log as TwoRootLog, fact, setup, stream

class Log(TwoRootLog):
    """One root owner; alice is born as src principal, not root."""
    def __init__(self):
        args=argparse.Namespace(log='frame-fence',root='owner',clock='ntp',time_unit='1s',tz='UTC',time=None,policy_document=None)
        p=stream.prepare_genesis(args); self.data,self.policy=p['data'],p['policy']
        self.owner=self.reg('1.0.rec'); self.log=self.reg('1.0.s'); self.alice=None
    def birth_alice(self):
        pos,out=self.add(fact(66,'som',{'s':{'new':True,'kind':5},'o':{'new':True,'kind':5},'m':{'str':'x'}},{'reg':self.owner},extras={'src':{'new':True,'kind':0}}))
        assert out=='accepted',out; self.alice=self.reg(f'{pos}.0.src'); return pos
    def kern(self): return stream.replay_kernel(self.data,self.policy)[1]

rows=[]
def rec(name,area,result,leak,note): rows.append(dict(probe=name,area=area,result=result,leak=leak,note=note)); print(name,result,leak,note)
def src(L): return {'src':{'reg':L.alice}}
def link(kind,L,target): return [{'kind':kind,'path':f'{target}.0','back':L.cur()+1-target}]

# 1 reported grant usable by non-root recorder/actor
for reported in (True,False):
    L=Log(); L.birth_alice()
    c=76 if reported else 12  # may O1 holder alice over log, actions record
    carry={'s':{'reg':L.alice},'o':{'reg':L.log},'k':['record']}
    pg,og=L.add(fact(c,'sok',carry,{'reg':L.owner},extras=src(L) if reported else None))
    # alice records own enacted is c10? subject alice O1, recorder alice
    pa,oa=L.add(fact(2,'som',{'s':{'reg':L.alice},'o':{'new':True,'kind':5},'m':{'str':'y'}},{'reg':L.alice}))
    rec('reported-grant-usable' if reported else 'enacted-grant-control','grants',f'grant {og}; alice enacted {oa}','yes' if reported and oa=='accepted' else 'control','reported may creates live authority usable enacted' if reported else 'enacted grant same')
# no grant control
L=Log(); L.birth_alice(); pa,oa=L.add(fact(2,'som',{'s':{'reg':L.alice},'o':{'new':True,'kind':5},'m':{'str':'y'}},{'reg':L.alice})); rec('no-grant-control','grants',oa,'control','alice alone refused recorder right')

# 2 under reported grant + amend cross-frame both ways + revoke cross
L=Log(); L.birth_alice(); carry={'s':{'reg':L.alice},'o':{'reg':L.log},'k':['record']}
pg,og=L.add(fact(76,'sok',carry,{'reg':L.owner},extras=src(L)))
pa,oa=L.add(fact(2,'som',{'s':{'reg':L.alice},'o':{'new':True,'kind':5},'m':{'str':'y'}},{'reg':L.alice},links=link('under',L,pg)))
rec('under-reported-grant','grants',oa,'yes','under checks live/holder only, no frame')
# enacted amend reported grant: may adjust cites, holder same, narrow actions record->[]? k empty
pm,om=L.add(fact(12,'sk',{'s':{'reg':L.alice},'k':[]},{'reg':L.owner},extras={'adjust':True},links=L.cites(pg)))
rec('enacted-amend-reported-grant','grants',f'{om}; actions={L.kern().grants[0]["actions"]}','yes','amend path ignores F/src')
# reported amend enacted grant
L=Log(); L.birth_alice(); pg,og=L.add(fact(12,'sok',{'s':{'reg':L.alice},'o':{'reg':L.log},'k':['record']},{'reg':L.owner}))
pm,om=L.add(fact(76,'sk',{'s':{'reg':L.alice},'k':[]},{'reg':L.owner},extras={'adjust':True,**src(L)},links=L.cites(pg)))
rec('reported-amend-enacted-grant','grants',f'{om}; actions={L.kern().grants[0]["actions"]}','yes','reported amend modifies enacted grant')
# revoke cross frame
for base,undo in ((76,13),(12,77)):
    L=Log(); L.birth_alice(); pg,og=L.add(fact(base,'sok',{'s':{'reg':L.alice},'o':{'reg':L.log},'k':['record']},{'reg':L.owner},extras=src(L) if base>63 else None))
    pu,ou=L.add(fact(undo,'sok',{'s':{'reg':L.alice},'o':{'reg':L.log},'k':['record']},{'reg':L.owner},extras=src(L) if undo>63 else None,links=L.cites(pg)))
    rec(f'revoke-cross-{base}-{undo}','grants',ou,'no','continuation F bit blocks cross-frame revoke')

# 3 reserve: reported blocks, enacted settle/retire cannot release, reported retire releases
L=Log(); L.birth_alice(); carry,roles,_=setup(L,'to',0); carry=dict(carry); carry['m']={'steps':995}
pp,op=L.add(fact(86,roles,carry,{'reg':L.owner},extras=src(L))); carry['m']={'steps':10}
pa,oa=L.add(fact(6,roles,carry,{'reg':L.owner})); rec('reported-reserve-blocks-enacted','reserves',f'pending {op}; enacted {oa}; reserved={list(L.kern().reserved.values())}','yes','global reserved key book/unit no partition')
# enacted settle c22? to M0 O0 D0 =6 actually settle pending c86 diff F+M; try c6 cites
ps,os_=L.add(fact(6,roles,{**carry,'m':{'steps':995}},{'reg':L.owner},links=L.cites(pp))); rec('enacted-settle-reported-pending','reserves',os_,'no','continuation blocks, reserve stranded for auth')
# reported retire releases
pr,orr=L.add(fact(86,roles,{**carry,'m':{'steps':995}},{'reg':L.owner},extras=src(L),links=link('retire',L,pp)))
pa2,oa2=L.add(fact(6,roles,carry,{'reg':L.owner})); rec('reported-retire-releases','reserves',f'retire {orr}; enacted after {oa2}; reserved={list(L.kern().reserved.values())}','partial','only reported continuation releases auth-blocking reserve')

# 4 records promotion: duplicate, altered may, pending double count
L=Log(); L.birth_alice(); carry,roles,_=setup(L,'to',0)
pt,ot=L.add(fact(70,roles,carry,{'reg':L.owner},extras=src(L)))
p1,o1=L.add(fact(6,roles,carry,{'reg':L.owner},links=link('records',L,pt)))
carry_same=dict(carry); carry_same['o']={'reg':L.reg(f'{p1}.0.o')}; p2,o2=L.add(fact(6,roles,carry_same,{'reg':L.owner},links=link('records',L,pt)))
carry2=dict(carry); carry2['o']={'new':True,'kind':4}; p3,o3=L.add(fact(6,roles,carry2,{'reg':L.owner},links=link('records',L,pt)))
rec('records-duplicate-same-book','promotion',o2,'no','used key records/pos/destination')
rec('records-duplicate-other-book','promotion',o3,'yes','same reported posting promoted again to another destination')
# altered may promotion
L=Log(); L.birth_alice(); pg,og=L.add(fact(76,'sok',{'s':{'reg':L.alice},'o':{'reg':L.log},'k':['record']},{'reg':L.owner},extras=src(L)))
# enacted may holder owner over new boundary actions grant, records reported grant
pm,om=L.add(fact(4,'sok',{'s':{'reg':L.owner},'o':{'new':True,'kind':1},'k':['grant']},{'reg':L.owner},links=link('records',L,pg)))
rec('records-altered-may','promotion',f'{om}; grants={len(L.kern().grants)}','yes','records checks relation/class only for may, holder/scope/actions can differ')
# pending reported + records enacted: reserve remains
L=Log(); L.birth_alice(); carry,roles,_=setup(L,'to',0); carry=dict(carry); carry['m']={'steps':995}
pp,op=L.add(fact(86,roles,carry,{'reg':L.owner},extras=src(L))); carry['m']={'steps':10}
pr,orr=L.add(fact(6,roles,carry,{'reg':L.owner},extras={'adjust':True,'reason':'promote partial'},links=link('records',L,pp)))
rec('records-pending-reported','promotion',f'{orr}; reserved={list(L.kern().reserved.values())}','yes','promotion posts auth but reported reserve remains global')

# 5 partitioned controls books/members/reg/one-place
L=Log(); L.birth_alice(); carry,roles,_=setup(L,'to',0); carry=dict(carry); carry['m']={'steps':500}
# unfunded new books reported
pu,ou=L.add(fact(70,'sokm',{'s':{'new':True,'kind':4},'o':{'new':True,'kind':4},'k':{'new':True,'kind':6},'m':{'steps':500}},{'reg':L.owner},extras={**src(L),'step':2}))
k=L.kern(); rec('obs-books-partitioned','partitions',f'{ou}; obs={sorted(k.books["obs"].values())} authbooks={len(k.books["auth"])}','no','books split, no obs balance guard agreed')

# 6 births/steps/kind class global
L=Log(); L.birth_alice()
# reported to births books/unit step 2; enacted posting same books/unit amount 10 (steps interpretation global)
pb,ob=L.add(fact(70,'sokm',{'s':{'new':True,'kind':11},'o':{'new':True,'kind':4},'k':{'new':True,'kind':6},'m':{'steps':1000}},{'reg':L.owner},extras={**src(L),'step':2}))
s,o,u=L.reg(f'{pb}.0.s'),L.reg(f'{pb}.0.o'),L.reg(f'{pb}.0.k'); k=L.kern()
pa,oa=L.add(fact(6,'sokm',{'s':{'reg':s},'o':{'reg':o},'k':{'reg':u},'m':{'steps':10}},{'reg':L.owner}))
rec('reported-births-steps-global','identities',f'reported {ob}; enacted {oa}; step={k.steps.get(u)} owner_s={k.sym[s].owner}','partial','register identity necessarily global; ownership/step born reported govern enacted')

# 7 bookkeeping src/F bypass: anchor c98 is reported sample shape k=time reg8
for c,extras,label in ((34,None,'enacted-anchor'),(98,src(Log()),'reported-anchor-shape')):
    L=Log(); L.birth_alice(); ex=src(L) if c==98 else None
    pa,oa=L.add(fact(c,'skm',{'s':{'reg':L.log},'k':{'reg':8},'m':{'int':1000}},{'reg':L.owner},extras=ex))
    rec(label,'bookkeeping',f'{oa}; time={L.kern().time}','yes' if c==98 else 'control','bookkeeping path ignores F/src/phase')

# 8 used acknowledges cross-frame duplicate
L=Log(); L.birth_alice(); pt,ot=L.add(fact(2,'som',{'s':{'new':True,'kind':5},'o':{'new':True,'kind':5},'m':{'str':'x'}},{'reg':L.owner}))
# owner acknowledges enacted is own subject new thing c2 links acknowledges
carry={'s':{'new':True,'kind':5},'o':{'new':True,'kind':5},'m':{'str':'a'}}
p1,o1=L.add(fact(2,'som',carry,{'reg':L.owner},links=link('acknowledges',L,pt)))
p2,o2=L.add(fact(74,'som',{'s':{'reg':L.alice},'o':{'new':True,'kind':5},'m':{'str':'b'}},{'reg':L.owner},extras=src(L),links=link('acknowledges',L,pt)))
rec('acknowledges-used-global','used',f'enacted {o1}; reported second {o2}','partial','evidence used set global across frames')

with open(Path(__file__).parent/'probes.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n'); w.writeheader(); w.writerows(rows)
print('rows',len(rows))
