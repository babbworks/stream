"""Differential fuzz: second_kernel (statements-only) vs kernel-fixed CategoryKernel black box.
Kernel-fixed imported ONLY here. Adapter scaffolding declared in README.
Common act dict -> mine directly / translated; -> kernel Act."""
import sys, random, json, collections, copy
sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from stream_kernel import Act, Phase, Stratum, Scope, OPEN, act_digest
CITE_MAP={}
SECONDARY_COUNT=[0]
from stream_kernel.category_kernel import CategoryKernel
from second_kernel import K as Mine
ACTIONS=['genesis','initiate','grant','post','issue','define_kind','admit','suspend','resume','close_offer','close_accept','close_carry_out','close_force','sever','act','anchor','seal','auto_accept','revoke','delegate','contact','begin','end','declare','note','credit','open','reserve']
# F2 codes do not identify clauses; clause compared directly from kernel verdict.clause
CODE2CLAUSE={500:5,600:3,601:1,602:7,603:7,611:2,701:5,702:10,703:11,704:4,705:9,706:6,707:12,708:13,710:4,711:1,712:11}
def og(b): return {'holder':'alice','actions':[OPEN],'scope':Scope(OPEN,OPEN,b,OPEN,OPEN),'placement':OPEN}  # OPEN matches second genesis explicit_open
def to_kernel(a):
    k,actor,board=a['kind'],a['actor'],a.get('board','root'); d=a.get('data') or {}
    phase={'sample':Phase.SAMPLE,'begin':Phase.BEGIN,'end':Phase.END}.get(a.get('phase'),Phase.INSTANT)
    stratum={'reported':Stratum.REPORTED,'projected':Stratum.PROJECTED}.get(a.get('stratum'),Stratum.ENACTED)
    if k=='genesis':
        data={'horizon':d.get('horizon','standing-with-review'),'reason_relation':d.get('reason','serves'),'purpose':d.get('purpose','p'),'pace':d.get('pace','slow'),'owner':'alice','suspension_mode':'holding','horizon_deadline':OPEN,'owner_grant':og('root')}
        if d.get('omit_centre'): data.pop('horizon')
        return Act('genesis',actor,'root',data=data)
    if k=='initiate':
        nb=d.get('new_board','child')
        return Act('initiate',actor,nb,data={'parent':board,'horizon':d.get('horizon','bounded'),'reason_relation':d.get('reason','serves'),'purpose':d.get('purpose','p'),'pace':d.get('pace','slow'),'suspension_mode':'holding','owner':'alice','horizon_deadline':d.get('expires_tick',OPEN),'owner_grant':og(nb)})
    if k=='define_kind': return Act('define_kind',actor,board,data={'name':d.get('kind'),'unit':d.get('unit','coin'),'axes':d.get('axes')})
    if k=='post':
        legs=d['legs']; frm=[l for l in legs if l['dir']==-1]; to=[l for l in legs if l['dir']==1]
        if len(legs)==2 and frm and to:
            return Act('post',actor,board,phase=phase,stratum=stratum,data={'from_boundary':frm[0]['boundary'],'to_boundary':to[0]['boundary'],'kind':frm[0]['kind'],'quantity':frm[0]['qty'],'unit':'coin','note':a.get('cite')})
        return Act('post',actor,board,phase=phase,stratum=stratum,data={'from_boundary':legs[0]['boundary'],'to_boundary':legs[-1]['boundary'],'kind':legs[0]['kind'],'quantity':legs[0]['qty'],'unit':'coin','note':a.get('cite')})
    if k=='grant':
        sc=d.get('scope')
        if sc=='explicit_open': scope=Scope(OPEN,OPEN,OPEN,OPEN,OPEN)
        elif isinstance(sc,dict): scope=Scope(OPEN, sc['kinds'][0] if sc.get('kinds') else OPEN, sc['boundaries'][0] if sc.get('boundaries') else OPEN, sc.get('uses',OPEN), sc.get('expiry_tick',OPEN))
        else: scope=sc
        return Act('grant',actor,board,data={'holder':d.get('holder'),'actions':d.get('actions'),'scope':scope,'placement':OPEN})
    if k=='consent': return Act('auto_accept',actor,board,data={'holder':actor,'scope':Scope(OPEN,OPEN,OPEN,OPEN,OPEN),'placement':OPEN})
    if k=='admit': return Act('admit',actor,board,data={'member':d.get('member')})
    if k=='close':
        disp={f"{x['boundary']}|{x['kind']}":('typed-gap' if x['mode']=='gap' else x['mode']) for x in (d.get('disposition') or [])}
        kind='close_accept' if d.get('via')=='offer' else 'close_carry_out'
        return Act(kind,actor,board,data={'disposition':disp})
    if k=='tick': return Act('anchor',actor,board,data={'tick':d.get('tick_to',1),'note':a.get('cite')})
    if k=='act':
        roles={'s':d.get('s',actor),'o':d.get('o','root'),'k':d.get('k','note')}
        if 'm' in a: roles['m']=a['m']
        for f in ('for','owner','member','boundary_owner','destination_owner'):
            if f in d: roles[f]=d[f]
        if a.get('stratum')=='reported': roles['src']=actor
        data={}
        cites=()
        if d.get('secondary_cite'):
            dig=CITE_MAP.get(d['secondary_cite'],'0'*64)
            data={'secondary_cite':dig}; cites=(dig,)
        if d.get('action'): data['action']=d['action']
        data['note']=a.get('cite')  # distinct citation = distinct act identity
        return Act('act',actor,board,verb=d.get('verb','DECLARE'),phase=phase,stratum=stratum,roles=roles,declared_o=a.get('declared_o'),cites=cites,data=data)
    if k in ('suspend','resume','close_offer','sever'):
        data={'successor':'succ','genealogy':('root',),'disposition':{},'note':a.get('cite')} if k=='sever' else {'note':a.get('cite')}
        return Act(k,actor,board,data=data)
    if k=='revoke': return Act('revoke',actor,board,data={'target_grant':d.get('target_grant','g?'),'holder':d.get('holder')})
    return Act(k,actor,board,phase=phase,stratum=stratum,data=dict(d))
def to_mine(a):
    a=copy.deepcopy(a); d=a.get('data') or {}
    if a['kind']=='genesis': a['data']={'owner':'alice','horizon':'standing-with-review','reason':'serves','purpose':'p','pace':'slow','suspension_mode':'suspend-while-holding','grants':[{'holder':'alice','actions':['*'],'scope':'explicit_open','granter':'alice'}]}
    if a['kind']=='revoke': a['data']=dict(d,target_grant=d.get('target_grant','g?'))  # same addressing kernel adapter supplies
    return a
ACTORS=['alice','bob','mallory']
def gen_seq(rng,n):
    acts=[{'kind':'genesis','actor':'alice','cite':'g','data':{'owner':'alice'}},
          {'kind':'define_kind','actor':'alice','cite':'k-coin','data':{'kind':'coin','unit':'coin','axes':None}},
          {'kind':'post','actor':'alice','cite':'seed','data':{'legs':[{'boundary':'outside:bank','kind':'coin','qty':20,'dir':-1},{'boundary':'alice','kind':'coin','qty':20,'dir':1}]}}]
    boards=['root']; cite=0
    for i in range(n):
        cite+=1; c=f'c{cite}'; actor=rng.choice(ACTORS); board=rng.choice(boards+['root','nope'])
        r=rng.random()
        if r<.22:
            frm=rng.choice(['alice','bob','outside:bank','mallory']); to=rng.choice(['alice','bob','outside:bank'])
            qty=rng.choice([0,1,2,5,25,-1,True])
            acts.append({'kind':'post','actor':actor,'board':board,'cite':c,'phase':rng.choice(['instant','instant','sample']),'stratum':rng.choice(['enacted','enacted','projected','reported']),
              'data':{'legs':[{'boundary':frm,'kind':rng.choice(['coin','coin','gem']),'qty':qty,'dir':-1},{'boundary':to,'kind':'coin','qty':qty if isinstance(qty,int) else 1,'dir':1}]}})
        elif r<.32:
            scope=rng.choice(['explicit_open',{'kinds':['coin']},{'uses':1},{'uses':0},None,'omit'])
            d={'holder':rng.choice(ACTORS),'actions':[rng.choice(['post','act','declare','grant','admit'])]}
            if scope!='omit': d['scope']=scope
            acts.append({'kind':'grant','actor':actor,'board':board,'cite':c,'data':d})
        elif r<.40:
            if rng.random()<.45:
                # secondary pair: antecedent then cited secondary (holes-fix generator)
                ante_verb,sec_verb,m,extra=rng.choice([
                    ('DECLARE','RETRACT',{'type':'text','value':'hi'},{}),
                    ('RESERVE','BUDGET',{'type':'quantity','value':5},{}),
                    ('REQUEST','EXPIRE',5,{'for':'bob'}),
                    ('NEST','UNNEST',{'type':'void'},{}),
                    ('ALLEGE','DISAVOW',{'type':'text','value':'hi'}, {'owner':'bob'})])
                ac=f'ante{cite}'
                ad={'verb':ante_verb,'s':'alice','o':'root','k':'note','item':'it1'}; ad.update(extra)
                acts.append({'kind':'act','actor':'alice','board':'root','cite':ac,'phase':'instant','stratum':'enacted','data':ad,'m':copy.deepcopy(m)})
                sd={'verb':sec_verb,'s':'alice','o':'root','k':'note','item':'it1','secondary_cite':ac}; sd.update(extra)
                if rng.random()<.2: sd['action']='post'  # spoof probe, never authority
                acts.append({'kind':'act','actor':rng.choice(['alice','alice','bob','mallory']),'board':'root','cite':c,
                             'phase':rng.choice(['instant','instant','sample','begin','end']),
                             'stratum':rng.choice(['enacted','enacted','reported','projected']),'data':sd,'m':copy.deepcopy(m)})
            else:
                verb=rng.choice(['DECLARE','NOTE','CREDIT','GRANT','ADMIT','BOGUS','declare','RETRACT','BUDGET'])
                a={'kind':'act','actor':actor,'board':board,'cite':c,'phase':rng.choice(['instant','sample','begin','end']),
                   'stratum':rng.choice(['enacted','reported','projected']),'data':{'verb':verb,'o':rng.choice(['root','bob']),'k':'note','item':'it1'}}
                if rng.random()<.8: a['m']=rng.choice([{'type':'void'},{'type':'text','value':'hi'},1,0])
                if rng.random()<.15: a['declared_o']=rng.choice([0,1]); a['data']['principal']=rng.choice(['alice','bob'])
                acts.append(a)
        elif r<.46:
            nb=f'child{cite}'; boards.append(nb)
            acts.append({'kind':'initiate','actor':actor,'board':board,'cite':c,'data':{'new_board':nb,'horizon':rng.choice(['bounded','standing-with-review','standing-review','bogus','parked']),'reason':rng.choice(['serves','refines','bogus','opposes']),'purpose':'p','pace':'slow'}})
        elif r<.52: acts.append({'kind':rng.choice(['suspend','resume','close_offer']),'actor':actor,'board':board,'cite':c,'data':{}})
        elif r<.57: acts.append({'kind':'consent','actor':rng.choice(ACTORS),'board':board,'cite':c,'data':{'boundary':board,'member':actor}})
        elif r<.62: acts.append({'kind':'admit','actor':actor,'board':board,'cite':c,'data':{'member':rng.choice(ACTORS),'boundary':board}})
        elif r<.67: acts.append({'kind':'tick','actor':actor,'board':board,'cite':c,'data':{'tick_to':rng.choice([0,1,5,100])}})
        elif r<.72: acts.append({'kind':'define_kind','actor':actor,'board':board,'cite':c,'data':{'kind':rng.choice(['coin','gem']),'unit':'coin','axes':None}})
        elif r<.77:
            disp=[{'boundary':b,'kind':'coin','mode':rng.choice(['settle','gap','transfer']),'to':'alice'} for b in rng.choice([[],['alice'],['alice','bob','outside:bank']])]
            acts.append({'kind':'close','actor':actor,'board':board,'cite':c,'data':{'via':rng.choice(['offer','carry']),'disposition':disp}})
        elif r<.82: acts.append(copy.deepcopy(rng.choice(acts)))  # exact duplicate / retry
        elif r<.87: acts.append({'kind':rng.choice(['bogus_kind','sever','revoke']),'actor':actor,'board':board,'cite':c,'data':{'holder':'bob'}})
        elif r<.92: acts.append({'kind':'genesis','actor':actor,'cite':c,'data':{'owner':actor}})
        else: acts.append({'kind':'post','actor':'alice','board':'root','cite':c,'data':{'legs':[{'boundary':'alice','kind':'coin','qty':1,'dir':-1},{'boundary':'bob','kind':'coin','qty':1,'dir':1}]}})
    return acts
DECLARED={
 ('act','dup'): 'duplicate: spec 7.2 identical retry idempotent vs kernel 611 exact-duplicate refusal',
}
def classify(a,mine,kern,prev_same):
    if prev_same: return 'duplicate F3 (both should 611 unflagged)'
    if a['kind']=='tick': return 'anchor F6 / clock shrink'
    if a['kind']=='genesis': return 'genesis F5 field list / second genesis'
    if a['kind']=='initiate': return 'centre F5 vocab/deadline/genesis fields'
    if a['kind']=='consent': return 'self-consent F6 scope/bound/authority'
    if a['kind']=='revoke': return 'revoke F6 granter/root addressing'
    if a['kind']=='grant': return 'grant scope/born-empty/nesting'
    if a['kind']=='post': return 'post F4 boundary/grant/books/strata/sample'
    if a['kind']=='act' and (a.get('data') or {}).get('secondary_cite'): return 'secondary cite/liveness/authority/m-bound'
    if a['kind']=='act': return 'act AppendixB shape/F-O/strata/record-only'
    if a.get('phase')=='sample': return 'sample/record-only scope'
    if a.get('stratum') in ('reported','projected'): return 'strata crossing/record-only scope'
    return 'other/'+a['kind']
def main(seqs=500,per=120,seed=20261218):
    rng=random.Random(seed); total=agree=both_ref_clause_agree=both_ref=0
    div=collections.Counter(); examples={}; verdict_pairs=collections.Counter()
    for s in range(seqs):
        acts=gen_seq(rng,per); mine=Mine(); kern=CategoryKernel(); seen=[]; CITE_MAP.clear()
        for idx,a in enumerate(acts):
            total+=1
            if (a.get('data') or {}).get('secondary_cite'): SECONDARY_COUNT[0]+=1
            prev_same=any(a==x for x in seen); seen.append(copy.deepcopy(a))
            try: mv=mine.apply(to_mine(a))
            except Exception as e: mv=(False,None,None,f'mine-exc {e}')
            try:
                kv=kern.apply(to_kernel(a)); kacc,kcode=kv.accepted,kv.code; kclause=kv.clause
                if kacc and a.get('cite'): CITE_MAP[a['cite']]=act_digest(kern.history[-1])
            except Exception as e: kacc,kcode,kclause=False,None,f'kern-exc {e}'
            verdict_pairs[(mv[0],kacc)]+=1
            if mv[0]==kacc:
                agree+=1
                if not mv[0]:
                    both_ref+=1
                    if (kclause if isinstance(kclause,int) else CODE2CLAUSE.get(kcode))==mv[1]: both_ref_clause_agree+=1
                continue
            cls=classify(a,mv,kcode,prev_same)
            key=(cls,a['kind'],mv[0],mv[2],kacc,kcode)
            div[key]+=1
            if key not in examples:
                examples[key]={'seq':s,'idx':idx,'prefix_len':idx+1,'act':a,'mine':mv,'kernel':[kacc,kcode,kclause],'prefix':acts[:idx+1]}
    out={'seed':seed,'sequences':seqs,'entries':total,'verdict_agree':agree,'verdict_agree_pct':round(100*agree/total,2),
         'both_refused':both_ref,'both_refused_clause_mapped_agree':both_ref_clause_agree,
         'verdict_pairs':{str(k):v for k,v in verdict_pairs.items()},
         'divergences':[{'class':k[0],'kind':k[1],'mine_acc':k[2],'mine_code':k[3],'kern_acc':k[4],'kern_code':k[5],'n':v} for k,v in div.most_common()],
         'divergent_total':sum(div.values()),'secondary_emitted':SECONDARY_COUNT[0]}
    json.dump(out,open('phase3-fuzz-sequential-secondary.json','w'),indent=1,default=str)
    json.dump({str(k):v for k,v in examples.items()},open('phase3-fuzz-sequential-secondary-examples.json','w'),indent=1,default=str)
    print(json.dumps(out,indent=1))

def main_independent(n=55000,seed=20261218):
    rng=random.Random(seed+1); total=agree=both_ref=clause_agree=0
    div=collections.Counter(); examples={}; pairs=collections.Counter()
    # common legal prefix acts (genesis/define/seed post) + optional consent/admit/grant variants per entry bucket
    for i in range(n):
        acts=gen_seq(rng,1); a=acts[-1]  # generated act (secondary pairs carry antecedent in prefix)
        # fix generator artifact: post legs same kind both sides
        if a['kind']=='post':
            k=a['data']['legs'][0]['kind']; a['data']['legs'][1]['kind']=k
        mine=Mine(); kern=CategoryKernel()
        CITE_MAP.clear()
        for p in acts[:-1]:
            mine.apply(to_mine(p)); _kv=kern.apply(to_kernel(p))
            if _kv.accepted and p.get('cite'): CITE_MAP[p['cite']]=act_digest(kern.history[-1])
        total+=1
        if (a.get('data') or {}).get('secondary_cite'): SECONDARY_COUNT[0]+=1
        try: mv=mine.apply(to_mine(a))
        except Exception as e: mv=(False,None,None,f'mine-exc {e}')
        try:
            kv=kern.apply(to_kernel(a)); kacc,kcode,kclause=kv.accepted,kv.code,kv.clause
        except Exception as e: kacc,kcode,kclause=False,None,f'kern-exc {e}'
        pairs[(mv[0],kacc)]+=1
        if mv[0]==kacc:
            agree+=1
            if not mv[0]:
                both_ref+=1
                if (kclause if isinstance(kclause,int) else CODE2CLAUSE.get(kcode))==mv[1]: clause_agree+=1
            continue
        cls=classify(a,mv,kcode,False)
        key=(cls,a['kind'],mv[0],mv[2],mv[3],kacc,kcode,kclause)
        div[key]+=1
        if key not in examples: examples[key]={'act':a,'mine':mv,'kernel':[kacc,kcode,kclause]}
    out={'mode':'independent-entry fresh common prefix (genesis+define_kind coin+seed post 20 outside:bank->alice)','seed':seed+1,'entries':total,
      'verdict_agree':agree,'verdict_agree_pct':round(100*agree/total,2),'both_refused':both_ref,'both_refused_clause_mapped_agree':clause_agree,
      'verdict_pairs':{str(k):v for k,v in pairs.items()},'divergent_total':sum(div.values()),
      'secondary_emitted':SECONDARY_COUNT[0],'divergences':[{'class':k[0],'kind':k[1],'mine_acc':k[2],'mine_code':k[3],'mine_detail':k[4],'kern_acc':k[5],'kern_code':k[6],'kern_clause':k[7],'n':v} for k,v in div.most_common()]}
    json.dump(out,open('phase3-fuzz-independent-secondary.json','w'),indent=1,default=str)
    json.dump({str(k):v for k,v in examples.items()},open('phase3-fuzz-independent-secondary-examples.json','w'),indent=1,default=str)
    print(json.dumps(out,indent=1))

if __name__=='__main__':
    import sys as _s
    main_independent() if len(_s.argv)>1 and _s.argv[1]=='independent' else main()
