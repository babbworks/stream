
"""Board lifecycle lab prototype. Lab only, nothing adopted.
No invented verbs: every act maps to Verb Table v1 coordinate + phase + roles + grant.
Mapping is a lab proposal, not kernel truth."""
import hashlib, json
from dataclasses import dataclass, field, asdict

# fixture shorthand -> (coordinate, v1 name, phase) phase: sample00 end01 begin10 instant11
MAP={
 'initiate':(0,'OPEN','10'),'spawn':(16,'NEST','10'),'grant':(12,'GRANT','11'),
 'reserve':(22,'RESERVE','10'),'begin':(98,'START','10'),'sample':(106,'INSPECT','00'),
 'complete':(99,'FINISH','01'),'hold':(37,'LOCK','10'),'promote':(10,'ATTEST','11'),
 'suspend':(33,'SUSPEND','10'),'resume':(32,'RESUME','01'),'transfer':(15,'DISBURSE','11'),
 'close':(1,'SEAL','01'),'close_offer':(60,'OFFER','10'),'close_accept':(6,'ACCEPT','01'),
 'observe':(74,'NOTE','00'),'contact':(79,'SEND','11'),'cite':(66,'JOURNAL','11'),
 'place':(30,'PLEDGE','10'),'reversal':(15,'DISBURSE','11'),'admit':(8,'ADMIT','11'),
 'act':(96,'ACT','11'),'retry':(96,'ACT','11'),'publish':(71,'GIVE','11'),
}
UNMAPPABLE={'balance_check':'derived Reader check, not an act','genealogy':'derived view over cite acts','books_zero':'derived fold predicate'}

@dataclass
class Board:
    path:str; parent:str|None; purpose:str; horizon:int|None; pace:str; reason:str
    owner:str; state:str='live'; stratum:str='enacted'; suspend_mode:str|None=None
    suspended_at:int|None=None; held:int=0; books:dict=field(default_factory=dict)
    pending:dict=field(default_factory=dict); forced:bool=False; close_path:str|None=None

@dataclass
class Grant:
    gid:str; granter:str; holder:str; board:str; scope:str; limit:int; expiry:int; uses:int=99
    counterparty:str|None=None; kind:str|None=None; boundary:str|None=None; revoked:bool=False

class Kernel:
    """Centre mode: lifecycle fields are legality inputs.
    Annotation mode: purpose/horizon/pace/reason stored, not checked (ablation switches)."""
    def __init__(self, centre=True, ablate=()):
        self.centre=centre; self.ablate=set(ablate)
        self.boards={}; self.grants={}; self.log=[]; self.seen=set(); self.clock=0; self.checks=0
    def check(self,cond,code):
        self.checks+=1
        if not cond: raise Refusal(code)
    def board(self,p):
        self.check(p in self.boards,'unknown-board'); return self.boards[p]
    def live(self,b,allow_suspended=False):
        self.check(b.state!='closed','closed-no-resurrection')
        self.check(b.state!='exhausted','exhausted')
        if not allow_suspended: self.check(b.state=='live','suspended')
        if self.centre and 'horizon' not in self.ablate and b.horizon is not None:
            eff=self.clock-b.held
            self.check(eff<=b.horizon,'horizon-expired')
    def grant_ok(self,gid,holder,board,scope,amount=0):
        self.check(gid in self.grants,'no-grant'); g=self.grants[gid]
        self.check(not g.revoked,'grant-revoked'); self.check(g.holder==holder,'grant-holder')
        self.check(board==g.board or board.startswith(g.board+'/'),'grant-board-scope')
        self.check(scope in g.scope.split(','),'grant-scope')
        self.check(amount<=g.limit,'grant-limit'); self.check(self.clock<=g.expiry,'grant-expired')
        self.check(g.uses>0,'grant-exhausted'); return g
    def record(self,act,board,actor,**kw):
        c,name,phase=MAP[act]
        e={'act':act,'c':c,'name':name,'phase':phase,'board':board,'actor':actor,**kw}
        self.log.append(e); return e
    def initiate(self,path,parent,purpose,horizon,pace,reason,owner,actor,grant=None,limit=10**9):
        if parent:
            p=self.board(parent); self.live(p)
            if grant: self.grant_ok(grant,actor,parent,'initiate',limit)
            if self.centre and 'horizon' not in self.ablate and p.horizon is not None and horizon is not None:
                self.check(horizon<=p.horizon or reason=='spin-out','horizon-nest')
            if self.centre and 'reason' not in self.ablate:
                self.check(reason in ('serves','refines','replaces','contests','watches','spin-out'),'reason-relation')
        self.check(path not in self.boards,'board-exists')
        b=Board(path,parent,purpose if 'purpose' not in self.ablate else '',horizon,pace,reason,owner)
        self.boards[path]=b; self.record('initiate' if not parent else 'spawn',path,actor,purpose=purpose,horizon=horizon,pace=pace,reason=reason)
        return b
    def make_grant(self,gid,granter,holder,board,scope,limit,expiry,parent_grant=None,**kw):
        b=self.board(board); self.live(b,allow_suspended=True)
        if parent_grant:
            pg=self.grant_ok(parent_grant,granter,board,'grant',limit)
            self.check(expiry<=pg.expiry,'grant-validity-nested')
        # d-112: open scope field must be explicit, never silent wildcard
        for k in ('counterparty','kind','boundary'):
            if k in kw: self.check(kw[k] is not None,'scope-silent-wildcard')
        self.grants[gid]=Grant(gid,granter,holder,board,scope,limit,expiry,**kw)
        self.record('grant',board,granter,holder=holder,scope=scope,limit=limit)
    def act(self,act,board,actor,grant=None,scope=None,amount=0,unit='unit',to=None,stratum='enacted',key=None,pending=None):
        b=self.board(board)
        if act=='sample' or act=='observe':
            self.live(b,allow_suspended=True)
            self.check(amount==0,'sample-effect-free')
            return self.record(act,board,actor)
        self.live(b)
        self.check(stratum=='enacted','reported-cannot-enact')
        if key:
            self.check(key not in self.seen,'identical-retry'); self.seen.add(key)
        if grant:
            g=self.grant_ok(grant,actor,board,scope or act,amount); g.uses-=1
        if act in ('transfer','place','reversal'):
            src=b.books.get(unit,0)
            if act=='place': b.pending[unit]=b.pending.get(unit,0)+amount
            elif act=='reversal': b.books[unit]=src+amount
            else:
                self.check(src>=amount,'negative-book'); b.books[unit]=src-amount
                if to: tb=self.board(to); tb.books[unit]=tb.books.get(unit,0)+amount
        if pending: b.pending[pending]=amount
        return self.record(act,board,actor,amount=amount,unit=unit,to=to)
    def promote(self,board,actor,grant):
        b=self.board(board); self.live(b); g=self.grant_ok(grant,actor,board,'promote'); g.uses-=1
        return self.record('promote',board,actor)
    def suspend(self,board,actor,mode):
        b=self.board(board); self.live(b)
        self.check(mode in ('consuming','holding'),'suspend-mode')
        b.state='suspended'; b.suspend_mode=mode; b.suspended_at=self.clock
        return self.record('suspend',board,actor,mode=mode)
    def resume(self,board,actor):
        b=self.board(board); self.check(b.state=='suspended','not-suspended')
        if b.suspend_mode=='holding': b.held+=self.clock-b.suspended_at
        b.state='live'; 
        try: self.live(b)
        except Refusal:
            b.state='suspended'; raise
        return self.record('resume',board,actor)
    def close(self,board,actor,path,grant=None,reason=None):
        b=self.board(board); self.live(b,allow_suspended=True)
        if path=='offer':
            self.record('close_offer',board,actor); return 'offered'  # child authority decides; not closed
        if path=='accept':
            self.check(actor==b.owner,'close-accept-owner')
        elif path=='carry-out':
            g=self.grant_ok(grant,actor,board,'close'); g.uses-=1
        elif path=='force':
            g=self.grant_ok(grant,actor,board,'force-close'); g.uses-=1
            self.check(bool(reason),'force-reason-typed'); b.forced=True
        else: raise Refusal('close-path')
        gaps={k:v for k,v in b.pending.items() if v}
        b.state='closed'; b.close_path=path
        return self.record('close_accept' if path=='accept' else 'close',board,actor,path=path,reason=reason,pending_gaps=gaps)
    def digest(self):
        hist=hashlib.sha256(json.dumps(self.log,sort_keys=True).encode()).hexdigest()
        eff=hashlib.sha256(json.dumps({p:asdict(b) for p,b in sorted(self.boards.items())},sort_keys=True).encode()).hexdigest()
        return {'history':hist,'effect':eff,'entries':len(self.log),'checks':self.checks}

class Refusal(Exception): pass

def run(fn):
    try: fn(); return 'accepted'
    except Refusal as e: return 'refused:'+str(e)

def scenario(name,centre=True,ablate=()):
    k=Kernel(centre,ablate); out=[]
    def step(label,fn): out.append((label,run(fn)))
    if name=='S1':
        step('initiate-root',lambda:k.initiate('root',None,'make brackets',30,'daily','serves','root-owner','root-owner'))
        k.boards['root'].books['stock']=100
        step('spawn-machining',lambda:k.initiate('root/machining','root','cut',20,'daily','serves','root-owner','root-owner'))
        step('spawn-inspection',lambda:k.initiate('root/inspection','root','inspect',20,'daily','serves','root-owner','root-owner'))
        step('spawn-rework',lambda:k.initiate('root/rework','root','rework',20,'daily','contests','rework-owner','root-owner'))
        step('grant-operator',lambda:k.make_grant('g-op','root-owner','operator','root','reserve,begin,complete,transfer,close',50,25))
        step('reserve',lambda:k.act('reserve','root/machining','operator','g-op','reserve',10,'stock'))
        step('begin',lambda:k.act('begin','root/machining','operator','g-op','begin'))
        step('sample',lambda:k.act('sample','root/machining','operator'))
        step('complete',lambda:k.act('complete','root/machining','operator','g-op','complete'))
        step('hold',lambda:k.act('hold','root/inspection','operator','g-op','begin'))
        step('promote',lambda:k.make_grant('g-prom','root-owner','qa','root','promote',0,25) or k.promote('root/inspection','qa','g-prom'))
        step('suspend-consuming',lambda:k.suspend('root/machining','operator','consuming'))
        k.clock=5
        step('resume',lambda:k.resume('root/machining','operator'))
        k.boards['root/machining'].books['brackets']=10
        step('transfer',lambda:k.act('transfer','root/machining','operator','g-op','transfer',10,'brackets','root'))
        step('close-inspection-carryout',lambda:k.close('root/inspection','operator','carry-out','g-op'))
        step('close-offer-rework',lambda:k.close('root/machining','root-owner','offer'))
        step('close-accept-rework',lambda:k.close('root/rework','rework-owner','accept'))
    elif name=='S2':
        step('initiate-root',lambda:k.initiate('scan',None,'weekly scan',100,'weekly','serves','editor','editor'))
        step('spawn-a',lambda:k.initiate('scan/a','scan','scan A',90,'weekly','serves','editor','editor'))
        step('spawn-b',lambda:k.initiate('scan/b','scan','scan B',90,'weekly','serves','editor','editor'))
        step('spawn-review',lambda:k.initiate('scan/review','scan','review',90,'weekly','watches','editor','editor'))
        step('grant-manifest',lambda:k.make_grant('g-man','editor','executor','scan','act,publish,promote,close',1,90))
        step('observe-reported',lambda:k.act('observe','scan/a','executor'))
        step('contact',lambda:k.act('contact','scan/review','executor','g-man','act'))
        step('promote',lambda:k.promote('scan/a','executor','g-man'))
        step('suspend-holding',lambda:k.suspend('scan/b','executor','holding'))
        k.clock=80
        step('resume-holding',lambda:k.resume('scan/b','executor'))
        step('spawn-correction',lambda:k.initiate('scan/correction','scan','correction',90,'weekly','replaces','editor','editor'))
        step('close-scan-a',lambda:k.close('scan/a','executor','carry-out','g-man'))
        step('cite',lambda:k.act('cite','scan/review','editor'))
    else:
        step('initiate-root',lambda:k.initiate('settle',None,'settle invoice',10,'instant','serves','bank','bank'))
        step('spawn-escrow',lambda:k.initiate('settle/escrow','settle','escrow',10,'instant','serves','bank','bank'))
        step('spawn-party-a',lambda:k.initiate('settle/a','settle','party A',10,'instant','serves','a-owner','bank'))
        step('spawn-party-b',lambda:k.initiate('settle/b','settle','party B',10,'instant','serves','b-owner','bank'))
        k.boards['settle/escrow'].books['money']=100
        step('grant-release',lambda:k.make_grant('g-rel','bank','bank','settle','transfer,close',100,10))
        step('place',lambda:k.act('place','settle/escrow','bank','g-rel','transfer',100,'money'))
        step('sample-balance',lambda:k.act('sample','settle/escrow','bank'))
        step('transfer',lambda:k.act('transfer','settle/escrow','bank','g-rel','transfer',60,'money','settle/b',key='settle-1'))
        step('partial-reversal',lambda:k.act('reversal','settle/escrow','bank','g-rel','transfer',10,'money'))
        step('transfer-rest',lambda:k.act('transfer','settle/escrow','bank','g-rel','transfer',50,'money','settle/b',key='settle-2'))
        step('close-escrow',lambda:k.close('settle/escrow','bank','carry-out','g-rel'))
    return k,out

def probes():
    results={}
    def fresh():
        k,_=scenario('S1'); return k
    k=fresh(); k.clock=31; results['act-after-horizon']=run(lambda:k.act('act','root/machining','operator'))
    k=fresh(); k.suspend('root/machining','operator','consuming'); k.clock=25; results['resume-after-consuming-expiry']=run(lambda:k.resume('root/machining','operator'))
    k=fresh(); results['sample-takes-reserve']=run(lambda:k.act('sample','root/machining','operator',amount=1))
    k=fresh(); results['reported-moves-stock']=run(lambda:k.act('transfer','root','operator',amount=1,unit='stock',stratum='reported'))
    k=fresh(); results['child-grant-exceeds-parent']=run(lambda:(k.make_grant('gp','root-owner','op2','root','grant',10,25),k.make_grant('gc','op2','op3','root','transfer',20,25,parent_grant='gp')))
    k=fresh(); results['force-close-no-scope']=run(lambda:k.close('root/machining','root-owner','force','g-op',reason='safety'))
    k=fresh(); k.make_grant('g-force','root-owner','safety','root','force-close',0,25); results['force-close-scoped']=run(lambda:k.close('root/machining','safety','force','g-force',reason='safety-stop'))
    k=fresh(); results['offer-does-not-close']=run(lambda:(k.close('root/machining','root-owner','offer'), (_ for _ in ()).throw(Refusal('closed')) if k.boards['root/machining'].state=='closed' else None))
    k=fresh(); results['close-no-authority']=run(lambda:k.close('root/machining','stranger','carry-out','g-op'))
    k,_=scenario('S2'); results['identical-retry']=run(lambda:(k.act('act','scan/review','editor',key='x'),k.act('act','scan/review','editor',key='x')))
    k,_=scenario('S2'); results['publish-reported']=run(lambda:k.act('publish','scan/review','executor',stratum='reported'))
    k,_=scenario('S2'); results['exceed-manifest']=run(lambda:k.act('act','scan/review','executor','g-man','act',amount=2))
    k,_=scenario('S3'); results['double-settlement']=run(lambda:k.act('transfer','settle/b','bank',amount=1,unit='money',key='settle-1'))
    k,_=scenario('S3'); results['negative-book']=run(lambda:k.act('transfer','settle/a','bank',amount=1,unit='money'))
    k=fresh(); results['act-while-suspended']=run(lambda:(k.suspend('root/machining','operator','consuming'),k.act('act','root/machining','operator')))
    k=fresh(); results['reopen-closed']=run(lambda:k.act('act','root/inspection','operator'))
    k=fresh(); results['silent-wildcard-scope']=run(lambda:k.make_grant('gw','root-owner','x','root','act',1,25,counterparty=None))
    k=fresh(); results['rival-merge-unmappable']='unmappable:no-supremum is Reader annotation, no act merges rivals'
    return results

def main():
    report={}
    for s in ('S1','S2','S3'):
        for mode,centre in (('centre',True),('annotation',False)):
            k,out=scenario(s,centre)
            report[f'{s}-{mode}']={'steps':out,'accepted':sum(v=='accepted' for _,v in out),'refused':sum(v.startswith('refused') for _,v in out),'digest':k.digest(),
              'bytes_proxy':sum(12+len(json.dumps(e))//4 for e in k.log)}
    report['probes']=probes()
    report['ablation']={}
    for field in ('purpose','horizon','pace','reason'):
        k,out=scenario('S1',True,(field,))
        # discriminator probe per field
        kk=Kernel(True,(field,)); kk.initiate('r',None,'p',10,'daily','serves','o','o')
        if field=='horizon': kk.clock=11; v=run(lambda:kk.act('act','r','o'))
        elif field=='reason': v=run(lambda:kk.initiate('r/x','r','p',5,'daily','bogus','o','o'))
        elif field=='purpose': v='accepted:purpose never checked in either mode'
        else: v='accepted:pace never checked in either mode'
        report['ablation'][field]={'s1_accepted':sum(x=='accepted' for _,x in out),'discriminator':v}
    report['mapping']={k:{'c':v[0],'name':v[1],'phase':v[2]} for k,v in MAP.items()}
    report['unmappable']=UNMAPPABLE
    print(json.dumps(report,indent=2,sort_keys=True))
if __name__=='__main__': main()
