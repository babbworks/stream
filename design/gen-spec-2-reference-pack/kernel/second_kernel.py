"""Statements-only second implementation, updated 2026-12-18 from amended
spec candidate text only (F1-F6+G1-G3, 1339 lines): G1 strict phase
record-only end 603 clause7, G2 O role-source table 2.5 clause6,
G3 self-post net-zero gross recorded 8.1; plus Appendix B verbs/shapes,
refusal codes 10.4, clause order 1.6, duplicate F3, boundary F4,
centre F5, self-consent/anchor/uses0/revoke F6. Kernel code not read
for this update; changes documented in ../rerun/README-F1F6.md.
Original: gen-spec-2 adoption candidate.
Act = dict(kind, actor, board='root', cite, phase='instant', stratum='enacted',
  coord, s,o,k,m, data={...}) ; m may be int, {'explicit_open':True},
  {'typed':type,'value':v}, or ABSENT sentinel via missing key.
Returns (accepted:bool, clause:int|None, code:int|None, detail)
Clause order = spec 1.6 (1..13). Codes: spec-named 500/601/602/611 else 700+clause-ish
declared local mapping (see README): clause->code {2:611,5:500,6:706,9:705,10:702,11:703,12:712}
others 700+clause. Digest: sha256 chain H_i=hash(H_{i-1}||canonical act) 10.1a;
effect digest over sorted books/boards/grants state.
"""
import hashlib, json, copy
REASONS={'serves','refines','replaces','contests','watches'}
HORIZONS={'instant','bounded','standing-with-review','generational','parked'}
PHASES={'sample','end','begin','instant'}
STRATA={'enacted','reported','projected'}
CODE={2:611,5:500,6:706,9:705,10:702,11:703,12:712}
# Appendix B (F1) verb->(c,F,M,R,D), generated from amended spec text only
VERBS={'OPEN': [0, 0, 0, 'in', 0], 'SEAL': [1, 0, 0, 'in', 1], 'CREATE': [2, 0, 0, 'is', 0], 'SUPERSEDE': [3, 0, 0, 'is', 1], 'AUTHORISE': [4, 0, 0, 'may', 0], 'SURRENDER': [5, 0, 0, 'may', 1], 'ACCEPT': [6, 0, 0, 'to', 0], 'SPEND': [7, 0, 0, 'to', 1], 'ADMIT': [8, 0, 0, 'in', 0], 'RELEASE': [9, 0, 0, 'in', 1], 'ATTEST': [10, 0, 0, 'is', 0], 'DISPUTE': [11, 0, 0, 'is', 1], 'GRANT': [12, 0, 0, 'may', 0], 'REVOKE': [13, 0, 0, 'may', 1], 'CREDIT': [14, 0, 0, 'to', 0], 'DISBURSE': [15, 0, 0, 'to', 1], 'NEST': [16, 0, 1, 'in', 0], 'UNNEST': [17, 0, 1, 'in', 1], 'DECLARE': [18, 0, 1, 'is', 0], 'RETRACT': [19, 0, 1, 'is', 1], 'REQUEST': [20, 0, 1, 'may', 0], 'EXPIRE': [21, 0, 1, 'may', 1], 'RESERVE': [22, 0, 1, 'to', 0], 'BUDGET': [23, 0, 1, 'to', 1], 'INVITE': [24, 0, 1, 'in', 0], 'SPLIT': [25, 0, 1, 'in', 1], 'ALLEGE': [26, 0, 1, 'is', 0], 'DISAVOW': [27, 0, 1, 'is', 1], 'DELEGATE': [28, 0, 1, 'may', 0], 'RECALL': [29, 0, 1, 'may', 1], 'PLEDGE': [30, 0, 1, 'to', 0], 'ALLOT': [31, 0, 1, 'to', 1], 'RESUME': [32, 0, 0, 'in', 0], 'SUSPEND': [33, 0, 0, 'in', 1], 'CONFIGURE': [34, 0, 0, 'is', 0], 'UNSET': [35, 0, 0, 'is', 1], 'REINSTATE': [36, 0, 0, 'may', 0], 'LOCK': [37, 0, 0, 'may', 1], 'CHARGE': [38, 0, 0, 'to', 0], 'DISCHARGE': [39, 0, 0, 'to', 1], 'INTAKE': [40, 0, 0, 'in', 0], 'RETURN': [41, 0, 0, 'in', 1], 'GRADE': [42, 0, 0, 'is', 0], 'DEGRADE': [43, 0, 0, 'is', 1], 'LICENCE': [44, 0, 0, 'may', 0], 'FORBID': [45, 0, 0, 'may', 1], 'DRAW': [46, 0, 0, 'to', 0], 'TAP': [47, 0, 0, 'to', 1], 'REHEARSE': [48, 0, 1, 'in', 0], 'MOTHBALL': [49, 0, 1, 'in', 1], 'AUTOMATE': [50, 0, 1, 'is', 0], 'DEPRECATE': [51, 0, 1, 'is', 1], 'APPLY': [52, 0, 1, 'may', 0], 'LAPSE': [53, 0, 1, 'may', 1], 'ORDER': [54, 0, 1, 'to', 0], 'PROJECT': [55, 0, 1, 'to', 1], 'TRIAL': [56, 0, 1, 'in', 0], 'RECLAIM': [57, 0, 1, 'in', 1], 'SPECIFY': [58, 0, 1, 'is', 0], 'WAIVE': [59, 0, 1, 'is', 1], 'OFFER': [60, 0, 1, 'may', 0], 'WARN': [61, 0, 1, 'may', 1], 'TENDER': [62, 0, 1, 'to', 0], 'BILL': [63, 0, 1, 'to', 1], 'CAPTURE': [64, 1, 0, 'in', 0], 'DISCARD': [65, 1, 0, 'in', 1], 'JOURNAL': [66, 1, 0, 'is', 0], 'STRIKE': [67, 1, 0, 'is', 1], 'SHARE': [68, 1, 0, 'may', 0], 'RESTRICT': [69, 1, 0, 'may', 1], 'LEARN': [70, 1, 0, 'to', 0], 'GIVE': [71, 1, 0, 'to', 1], 'JOIN': [72, 1, 0, 'in', 0], 'LEAVE': [73, 1, 0, 'in', 1], 'NOTE': [74, 1, 0, 'is', 0], 'WITHDRAW': [75, 1, 0, 'is', 1], 'ALLOW': [76, 1, 0, 'may', 0], 'BAR': [77, 1, 0, 'may', 1], 'RECEIVE': [78, 1, 0, 'to', 0], 'SEND': [79, 1, 0, 'to', 1], 'STAGE': [80, 1, 1, 'in', 0], 'PACK': [81, 1, 1, 'in', 1], 'ESTIMATE': [82, 1, 1, 'is', 0], 'QUESTION': [83, 1, 1, 'is', 1], 'ASK': [84, 1, 1, 'may', 0], 'VOID': [85, 1, 1, 'may', 1], 'EARMARK': [86, 1, 1, 'to', 0], 'SAVE': [87, 1, 1, 'to', 1], 'SCHEDULE': [88, 1, 1, 'in', 0], 'CANCEL': [89, 1, 1, 'in', 1], 'RECOMMEND': [90, 1, 1, 'is', 0], 'RESCHEDULE': [91, 1, 1, 'is', 1], 'DEPUTISE': [92, 1, 1, 'may', 0], 'DEFER': [93, 1, 1, 'may', 1], 'QUERY': [94, 1, 1, 'to', 0], 'REMIND': [95, 1, 1, 'to', 1], 'ACT': [96, 1, 0, 'in', 0], 'PAUSE': [97, 1, 0, 'in', 1], 'START': [98, 1, 0, 'is', 0], 'FINISH': [99, 1, 0, 'is', 1], 'UNLOCK': [100, 1, 0, 'may', 0], 'TRIP': [101, 1, 0, 'may', 1], 'LOAD': [102, 1, 0, 'to', 0], 'EXPENSE': [103, 1, 0, 'to', 1], 'ATTEND': [104, 1, 0, 'in', 0], 'DEPART': [105, 1, 0, 'in', 1], 'INSPECT': [106, 1, 0, 'is', 0], 'REJECT': [107, 1, 0, 'is', 1], 'CLEAR': [108, 1, 0, 'may', 0], 'DENY': [109, 1, 0, 'may', 1], 'DELIVER': [110, 1, 0, 'to', 0], 'PAY': [111, 1, 0, 'to', 1], 'TRY': [112, 1, 1, 'in', 0], 'PARK': [113, 1, 1, 'in', 1], 'AIM': [114, 1, 1, 'is', 0], 'CONDEMN': [115, 1, 1, 'is', 1], 'PETITION': [116, 1, 1, 'may', 0], 'UNPETITION': [117, 1, 1, 'may', 1], 'FETCH': [118, 1, 1, 'to', 0], 'FORECAST': [119, 1, 1, 'to', 1], 'BOOK': [120, 1, 1, 'in', 0], 'RELINQUISH': [121, 1, 1, 'in', 1], 'AGREE': [122, 1, 1, 'is', 0], 'COMPLETE': [123, 1, 1, 'is', 1], 'ASSIGN': [124, 1, 1, 'may', 0], 'UNASSIGN': [125, 1, 1, 'may', 1], 'INVOICE': [126, 1, 1, 'to', 0], 'QUOTE': [127, 1, 1, 'to', 1]}
def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),default=str)
def H(x): return hashlib.sha256(canon(x).encode()).hexdigest()
class K:
    def __init__(self):
        self.genesis=None; self.owner=None; self.boards={}; self.grants=[]  # dict holder,actions,board,kinds,boundaries,uses_left,expiry_tick,revoked,scope_explicit
        self.books={}; self.kinds={}; self.boundaries=set(); self.cites={}; self.tick=0
        self.history='0'*64; self.count=0; self.offers=set(); self.begun=set(); self.reserves={}
        self.consent={}  # (boundary,member)->scope dict
        self.seen=set()  # canonical accepted acts, duplicate identity clause2 F3
        self.acts_by_cite={}; self.secondary_consumed=set()
    # helpers
    def ref(self,clause,detail,code=None): return (False,clause,code or CODE.get(clause,700+clause),detail)
    def ok(self,act):
        if act.get('cite'): self.acts_by_cite[act['cite']]=copy.deepcopy(act)
        _d=act.get('data') or {}
        if _d.get('secondary_cite') and act.get('phase','instant') in ('instant','end') and act.get('stratum','enacted')=='enacted':
            self.secondary_consumed.add(_d['secondary_cite'])
        self.seen.add(canon({k:v for k,v in act.items() if k!='idempotent_retry'}))
        self.history=hashlib.sha256((self.history+canon(act)).encode()).hexdigest(); self.count+=1
        return (True,None,None,'accepted')
    def effect_digest(self):
        return H({'books':sorted([list(k)+[v] for k,v in self.books.items()]),
                  'boards':{b:[v['state'],v['horizon'],v['reason']] for b,v in sorted(self.boards.items())},
                  'grants':[[g['holder'],sorted(g['actions']),g['uses_left'],g['revoked']] for g in self.grants],
                  'kinds':sorted(self.kinds),'boundaries':sorted(self.boundaries)})
    def grant_ok(self,actor,action,board,kind=None,boundary=None):
        for g in self.grants:
            if g['revoked'] or g['holder']!=actor: continue
            if action not in g['actions'] and '*' not in g['actions']: continue
            if g['board'] not in (board,'*'): continue
            if kind is not None and g['kinds'] is not None and kind not in g['kinds']: continue
            if boundary is not None and g['boundaries'] is not None and boundary not in g['boundaries']: continue
            if g['uses_left'] is not None and g['uses_left']<=0: continue
            if g['expiry_tick'] is not None and self.tick>g['expiry_tick']: continue
            return g
        return None
    def consume(self,g):
        if g and g['uses_left'] is not None: g['uses_left']-=1
    def apply(self,act):
        if not isinstance(act,dict) or 'kind' not in act or 'actor' not in act:
            return self.ref(1,'form: kind/actor required')
        kind,actor,board=act['kind'],act['actor'],act.get('board','root')
        phase,stratum=act.get('phase','instant'),act.get('stratum','enacted')
        data=act.get('data') or {}
        if phase not in PHASES or stratum not in STRATA: return self.ref(1,'form: phase/stratum enum')
        # 1 bridge identity: unknown verb/purpose kind 600
        if kind=='act':
            v=(data.get('verb') or '')
            if not isinstance(v,str) or v.upper() not in VERBS: return self.ref(1,'unknown verb Appendix B',600)
        # 2 duplicate F3: identity as submitted; flagged retry noop, else 611
        cite=act.get('cite')
        ident=canon({k:v for k,v in act.items() if k!='idempotent_retry'})
        if ident in self.seen:
            if act.get('idempotent_retry'): return (True,None,None,'idempotent-retry noop F3')
            return self.ref(2,'duplicate identical act without retry flag F3',611)
        if cite is not None and cite in self.cites and self.cites[cite]!=ident:
            return self.ref(2,'duplicate: spent citation reused by distinct act (611)',611)
        # 3 coordinate
        coord=act.get('coord')
        if coord is not None:
            if not isinstance(coord,int) or isinstance(coord,bool) or not 0<=coord<=127: return self.ref(3,'coordinate range')
            F,S,M,O,R,D=(coord>>6)&1,(coord>>5)&1,(coord>>4)&1,(coord>>3)&1,(coord>>1)&3,coord&1
            if M==1 and D==1 and not (act.get('data') or {}).get('secondary_cite'): return self.ref(3,'secondary direct initiation refuses 600',600)
            # F/stratum consistency checked clause5; relation from R
            rel=['in','is','may','to'][R]
        else:
            rel={'post':'to','grant':'may','define_kind':'is','admit':'in'}.get(kind)
            F=0
            if kind=='act':
                coord,F,M,rel,D=VERBS[data['verb'].upper()]
                if M==1 and D==1 and not data.get('secondary_cite'): return self.ref(3,'secondary direct initiation refuses; cite live c-1 antecedent',600)
        # 4 roles/typed shape/absence (never wildcard: missing != explicit_open)
        if kind=='post':
            legs=data.get('legs')
            if not legs or not isinstance(legs,list): return self.ref(4,'post legs required')
            for leg in legs:
                q=leg.get('qty')
                if not isinstance(q,int) or isinstance(q,bool) or q<1: return self.ref(4,'to: quantity int>=1, zero/bool refuses (8.6)')
                if 'boundary' not in leg or 'kind' not in leg: return self.ref(4,'leg boundary/kind required')
        if kind=='grant':
            if 'holder' not in data or 'actions' not in data: return self.ref(4,'grant holder/actions')
            if 'scope' not in data: return self.ref(4,'absence never wildcard: scope omission refuses (5.4)')
            sc=data['scope']
            if sc is None: return self.ref(4,'null scope refuses')
            if not (sc=='explicit_open' or isinstance(sc,dict)): return self.ref(4,'scope typed')
            uses=data.get('uses', sc.get('uses') if isinstance(sc,dict) else None)
            if uses is not None and (not isinstance(uses,int) or isinstance(uses,bool) or uses<1):
                return self.ref(4,'grant uses>=1 at creation F6',710)
        if kind=='consent':
            # F6 self/auto-consent: scoped, never unbounded, finite bound required
            sc=data.get('scope')
            if not isinstance(sc,dict) or not (sc.get('uses') or sc.get('expiry_tick') is not None):
                return self.ref(4,'self-consent scoped never unbounded, finite bound F6',704)
            if sc.get('uses') is not None and sc['uses']<1: return self.ref(4,'consent uses>=1 F6',710)
        if kind=='initiate':
            for f in ('horizon','reason','purpose','pace'):
                if f not in data: return self.ref(4,f'centre {f} never silently absent (3.2)')
            if data['reason'] not in REASONS: return self.ref(4,'reason closed vocab (declared in waiver README; spec 3.2 silent on vocab)')
            hz=data['horizon']
            if hz=='standing-review': hz='standing-with-review'; data=dict(data,horizon=hz); act=dict(act,data=data)
            if hz not in HORIZONS: return self.ref(4,'horizon closed vocab F5',704)
            if data.get('suspension_mode') not in (None,'suspend-while-consuming','suspend-while-holding','holding','consuming'):
                return self.ref(4,'suspension mode closed vocab F5',704)
            if hz in ('bounded','instant') and data.get('expires_tick') is None and data.get('deadline') is None:
                return self.ref(4,'bounded/instant horizon requires deadline F5',704)
        if kind=='act':
            m=act.get('m','__absent__')
            typed=isinstance(m,dict) and m.get('type') in ('text','digest','enum','ordinal','void','quantity')
            if rel=='to' and (not isinstance(m,int) or isinstance(m,bool) or m<1): return self.ref(4,'to quantity int>=1 Appendix B',710)
            if rel=='is' and not typed: return self.ref(4,'is typed value required, dummy quantity refuses',710)
            if rel=='may' and m=='__absent__': return self.ref(4,'may omission refuses, explicit_open typed only',704)
            if rel=='may' and not (m=='explicit_open' or (isinstance(m,int) and not isinstance(m,bool)) or (isinstance(m,dict) and m.get('type') in ('ordinal','quantity','void'))):
                return self.ref(4,'may limit ordinal/quantity/void Appendix B MAY-LIM',710)
            if rel=='in' and m!='__absent__' and not typed and m!='explicit_open': return self.ref(4,'in m typed if present Appendix B',710)
        # 5 stratum/derivation
        if coord is not None:
            # F=1 reported frame (stipulated mapping declared); mismatch refuses
            if (F==1) != (stratum=='reported'): return self.ref(5,'F/stratum mismatch (6.1, d-111)')
        if stratum=='projected' and kind in ('post','grant','initiate','close','sever'):
            return self.ref(5,'projected never crosses/produces enacted effect (6.2)',701)
        if stratum=='reported' and kind in ('post','grant','initiate') and not data.get('promote'):
            # reported material does not act as enacted authority/fact; recording allowed as act only
            return self.ref(5,'reported grant/balance/initiation not enacted (6.1)',701)
        # 6 board/state, genesis
        if kind=='genesis':
            if self.genesis is not None: return self.ref(6,'second GENESIS refuses (0.1)')
            self.genesis=act; self.owner=data.get('owner',actor)
            self.boards['root']={'state':'open','horizon':data.get('horizon','standing-with-review'),'reason':data.get('reason','serves'),'parent':None,'expires_tick':data.get('expires_tick')}
            self.boundaries.add(self.owner); self.boundaries.add('root')
            for g in data.get('grants',[{'holder':self.owner,'actions':['*'],'scope':'explicit_open'}]):
                self._add_grant(g,'root')
            if cite: self.cites[cite]=canon({k:v for k,v in act.items() if k!='idempotent_retry'})
            return self.ok(act)
        if self.genesis is None: return self.ref(6,'no genesis')
        if board not in self.boards: return self.ref(6,'board does not exist at address')
        b=self.boards[board]
        if kind=='initiate':
            parent=board
            if b['state'] in ('exhausted','severed'): return self.ref(6,'no resurrection / initiate from terminal')
            # closed parent continuation legal (new initiation citing closed); expired open parent checked clause9
        elif b['state'] in ('closed','exhausted','severed') and kind not in ('act',):
            return self.ref(6,f'board {b["state"]} admits no {kind} (no resurrection)')
        elif b['state']=='suspended' and kind in ('post','grant','initiate','suspend'):
            return self.ref(6,'suspended admits no post/grant/initiate/re-suspend')
        if kind=='resume' and b['state']!='suspended': return self.ref(6,'resume only from suspended')
        if kind=='suspend' and b['state']!='open': return self.ref(6,'suspend only from open')
        # 6 O derivation (G2, spec 2.5): principal from named role
        # source per relation only; generic principal/actor never
        # guessed; unresolvable or mismatch refuses 500 clause 6.
        if 'declared_o' in act:
            verb=(data.get('verb') or '').upper() if kind=='act' else None
            if verb=='NOTE': principal=data.get('noted_owner')
            elif rel=='to': principal=data.get('destination_owner') or data.get('to_owner')
            elif rel=='may': principal=data.get('for') or data.get('beneficiary') or data.get('holder')
            elif rel=='is': principal=data.get('owner')
            elif rel=='in': principal=data.get('member') or data.get('boundary_owner')
            else: principal=None
            if principal is None: return self.ref(6,'O unresolvable: named role source absent (d-113/G2)',500)
            derived=0 if principal==self.owner else 1
            if act['declared_o']!=derived: return self.ref(6,'O effect-location mismatch (d-113/G2)',500)
        # 7 phase (G1 strict every stratum, record-only included)
        item=data.get('item') or (actor,kind,data.get('verb'))
        if phase=='end' and (board,item) not in self.begun: return self.ref(7,'end without live begin, strict phase G1',603)
        # sample: posts nothing, consumes no grant (checked by early accept after authority? spec 2.2: consumes none)
        if kind=='post' and phase!='instant': return self.ref(7,'bridge phase mismatch: post compiles instant',600)
        # 7 secondary citation law (2026-12-18 amendment)
        if kind=='act' and coord is not None and ((coord>>4)&1)==1 and (coord&1)==1:
            sc=data.get('secondary_cite'); tgt=self.acts_by_cite.get(sc)
            if tgt is None: return self.ref(7,'secondary citation unresolved',603)
            td=tgt.get('data') or {}; tv=(td.get('verb') or '').upper()
            tc=VERBS[tv][0] if tv in VERBS else tgt.get('coord')
            if tc!=coord-1: return self.ref(7,'secondary identity mismatch: antecedent c-1',601)
            if tgt.get('board','root')!=board: return self.ref(7,'secondary antecedent another board',601)
            if tgt.get('phase','instant')=='sample': return self.ref(7,'sample antecedent no live situation',603)
            if tgt.get('stratum','enacted')!=stratum: return self.ref(7,'secondary stratum mismatch',701)
            if sc in self.secondary_consumed and phase!='sample' and stratum=='enacted':
                return self.ref(7,'secondary citation single-use',602)
            if stratum=='enacted' and phase=='end' and not any(a.get('phase')=='begin' and (a.get('data') or {}).get('secondary_cite')==sc for a in self.acts_by_cite.values()):
                return self.ref(7,'secondary end without live secondary begin',603)
            for role in ('s','o','k'):
                if tgt.get(role) is not None and act.get(role)!=tgt.get(role):
                    return self.ref(7,'secondary role identity mismatch',601)
        # 7 record-only exit: sample / non-enacted generic act passing 1-7
        if phase=='sample' or (kind=='act' and stratum!='enacted'):
            if cite: self.cites[cite]=ident
            return self.ok(act)
        # 8 bridge: purpose kinds census
        if kind not in ('genesis','initiate','grant','post','act','admit','define_kind','suspend','resume','close_offer','close','sever','exhaust','revoke','consent','tick','seal'):
            return self.ref(8,'purpose kind not in bridge census refuses (1.4)')
        # 9 time/horizon
        if b.get('expires_tick') is not None and self.tick>b['expires_tick'] and kind in ('initiate','post','grant','act'):
            return self.ref(9,'horizon expired (705)')
        # 10 authority (owner under grants, 5.7); sample consumes none but still needs? declared: sample needs grant if posting kind, not consumed
        action={'post':'post','grant':'grant','initiate':'initiate','define_kind':'define_kind','admit':'admit','close':'close','sever':'close','exhaust':'close','close_offer':'close','suspend':'suspend','resume':'suspend','revoke':'revoke','consent':'consent','act':'act','tick':'anchor','seal':'seal'}.get(kind,kind)
        g=None
        if True:
            # post: grant must cover every leg kind/boundary
            if kind=='post':
                for leg in data['legs']:
                    if not leg['boundary'].startswith('outside:') and leg['boundary'] not in self.boundaries:
                        return self.ref(10,'posting boundary not admitted F4',702)
                for leg in data['legs']:
                    g=self.grant_ok(actor,'post',board,leg['kind'],leg['boundary'])
                    if not g: return self.ref(10,'authority: no post grant covering leg (702)')
                    if leg['boundary'].startswith('outside:'):
                        if not self.grant_ok(actor,'issue',board,leg['kind'],leg['boundary']):
                            # issue may be same grant if actions include issue; '*' covers
                            return self.ref(10,'outside issuance grant-scoped (8.5)')
            elif kind=='admit':
                # in-rule C: both boundary and member authority
                if not self.grant_ok(actor,'admit',board,None,data.get('boundary')): return self.ref(10,'in-rule C boundary authority')
                member=data.get('member')
                consent=self.consent.get((data.get('boundary'),member))
                if actor!=member and not consent and not self.grant_ok(member,'admit',board,None,data.get('boundary')):
                    return self.ref(10,'in-rule C member authority / consent missing (5.3/5.5)')
                g=self.grant_ok(actor,'admit',board,None,data.get('boundary'))
            elif kind=='revoke':
                if data.get('target_grant') is not None and data['target_grant'] not in [gg.get('id') for gg in self.grants]:
                    return self.ref(10,'revoke unknown grant identity',702)
                targets=[gg for gg in self.grants if gg['holder']==data.get('holder')]
                if actor!=self.owner and not any(gg.get('granter')==actor for gg in targets):
                    return self.ref(10,'revoke granter/root only F6',702)
                g=self.grant_ok(actor,'revoke',board) or self.grant_ok(actor,'grant',board)
                if actor==self.owner and not g: g=self.grant_ok(actor,'*',board)
                if not g: return self.ref(10,'revoke grant required',702)
            elif kind=='tick':
                g=self.grant_ok(actor,'anchor',board) or self.grant_ok(actor,'tick',board) or self.grant_ok(actor,'*',board)
                if not g: return self.ref(10,'anchor grant-scoped F6',702)
            elif kind=='consent':
                g=self.grant_ok(actor,'consent',board) or self.grant_ok(actor,'admit',board) or self.grant_ok(actor,'*',board)
                if not g: return self.ref(10,'self-consent minted under covering grant F6',702)
            else:
                g=self.grant_ok(actor,action,board,data.get('kind') if kind=='define_kind' else None)
                if not g and kind=='act': g=self.grant_ok(actor,'*',board)
                if not g: return self.ref(10,f'authority: no {action} grant (702, owner no bypass)')
        # 11 books/conservation/closure disposition
        if kind=='post' and phase!='sample':
            # legs are signed deltas? Convention: legs qty positive, direction +1/-1 (default: first - , rest +?) Require explicit dir or pair from/to
            deltas=[]
            for leg in data['legs']:
                if leg['kind'] not in self.kinds: return self.ref(11,'kind not defined by prior is (8.7 book birth)')
                if leg['boundary'] not in self.boundaries and not leg['boundary'].startswith('outside:'):
                    return self.ref(11,'boundary not admitted by in (8.7)')
                d=leg.get('dir')
                if d not in (1,-1): return self.ref(4,'leg dir +-1 required (declared shape)')
                deltas.append((leg['boundary'],leg['kind'],d*leg['qty']))
            # conservation per kind: sum zero including outside
            from collections import defaultdict
            sums=defaultdict(int)
            for bd,kd,v in deltas: sums[kd]+=v
            if any(v!=0 for v in sums.values()): return self.ref(11,'conservation: legs per kind sum zero (8.1)')
            # no overdraw of non-outside boundary (declared: negative only via typed gap/closure; spec allows negative books at closure - ambiguity flagged)
            # G3: balance judged net per (boundary,kind) over whole
            # act; self-post gross legs recorded, net zero, balance
            # unchanged, no leg-order insufficient refusal.
            from collections import defaultdict as _dd
            net=_dd(int)
            for bd,kd,v in deltas: net[(bd,kd)]+=v
            for (bd,kd),v in net.items():
                if v<0 and self.books.get((bd,kd),0)+v<0 and not bd.startswith('outside:'):
                    return self.ref(11,'overdraw / negative balance net (703/G3)')
        if kind in ('close','sever','exhaust'):
            disp=data.get('disposition')
            born={k for k in self.books}  # all born books incl zero/negative (8.7/4.4)
            if disp is None: return self.ref(11,'closure disposition required (4.4)')
            keys={tuple(x) if isinstance(x,(list,tuple)) else (x.get('boundary'),x.get('kind')) for x in disp}
            if born!=keys: return self.ref(11,f'disposition must enumerate exactly born books, missing {sorted(born-keys)} extra {sorted(keys-born)} (4.4)',704)
            for x in disp:
                mode=x.get('mode') if isinstance(x,dict) else None
                if mode not in ('settle','transfer','gap'): return self.ref(11,'disposition mode settle/transfer/gap')
                if mode=='transfer' and not x.get('to'): return self.ref(11,'transfer needs receiving boundary')
        if kind=='close' and data.get('via')=='offer':
            if board not in self.offers: return self.ref(10,'acceptance without offer refuses (4.3)')
        # 12 profile/category placeholder: claimed code mismatch handled in harness category acts
        if data.get('claimed_code') is not None and data.get('computed_code') is not None and data['claimed_code']!=data['computed_code']:
            return self.ref(12,'claimed category code mismatch (8.8)')
        # commit
        if cite: self.cites[cite]=canon({k:v for k,v in act.items() if k!='idempotent_retry'})
        if phase=='sample':
            return self.ok(act)  # posts nothing, consumes no grant, births nothing
        if g: self.consume(g)
        if kind=='tick': self.tick=data.get('tick_to',self.tick+1)
        elif kind=='initiate':
            nid=data.get('new_board') or f"{board}/{cite or self.count}"
            if nid in self.boards: return self.ref(6,'board address exists')
            self.boards[nid]={'state':'open','horizon':data['horizon'],'reason':data['reason'],'parent':board,'expires_tick':data.get('expires_tick')}
        elif kind=='grant': self._add_grant(dict(data,granter=actor),board)
        elif kind=='revoke':
            for gg in self.grants:
                if gg['holder']==data.get('holder'): gg['revoked']=True
        elif kind=='define_kind':
            kd=data.get('kind')
            if kd in self.kinds: return self.ref(6,'kind redefinition refuses')
            self.kinds[kd]={'unit':data.get('unit','unit'),'axes':data.get('axes')}
        elif kind=='admit': self.boundaries.add(data.get('member'))
        elif kind=='consent': self.consent[(data.get('boundary'),data.get('member'))]=data.get('scope','explicit_open')
        elif kind=='post':
            for leg in data['legs']:
                key=(leg['boundary'],leg['kind']); self.books[key]=self.books.get(key,0)+leg['dir']*leg['qty']
        elif kind=='suspend': b['state']='suspended'
        elif kind=='resume': b['state']='open'
        elif kind=='close_offer':
            if board in self.offers: return self.ref(6,'duplicate live offer')
            self.offers.add(board)
        elif kind in ('close','sever','exhaust'):
            b['state']={'close':'closed','sever':'severed','exhaust':'exhausted'}[kind]; self.offers.discard(board)
        if phase=='begin' and item is not None: self.begun.add((board,item))
        if phase=='end' and item is not None: self.begun.discard((board,item))
        return self.ok(act)
    def _add_grant(self,data,board):
        sc=data.get('scope','explicit_open')
        kinds=boundaries=None; uses=data.get('uses'); expiry=data.get('expiry_tick')
        if isinstance(sc,dict):
            kinds=sc.get('kinds'); boundaries=sc.get('boundaries')
            if 'uses' in sc: uses=sc['uses']
            if 'expiry_tick' in sc: expiry=sc['expiry_tick']
        self.grants.append({'holder':data['holder'],'actions':list(data.get('actions',['*'])),
            'board':data.get('board',board),'kinds':kinds,'boundaries':boundaries,
            'uses_left':uses,'expiry_tick':expiry,'revoked':False,'granter':data.get('granter')})
