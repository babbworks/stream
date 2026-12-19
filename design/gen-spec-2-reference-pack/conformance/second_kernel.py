"""Statements-only second implementation, holes-fix + boundary-pin aligned 2026-12-18: data.action never authority, secondary verb/OPEN, liveness/roles/m bounds, coordinate O, record-only clause7. Updated from amended
spec candidate text only (F1-F6+G1-G3, 1339 lines): G1 strict phase
record-only end 603 clause7, G2 O role-source table 2.5 clause6,
G3 self-post net-zero gross recorded 8.1; plus Appendix B verbs/shapes,
refusal codes 10.4, clause order 1.6, duplicate F3, boundary F4,
centre F5, self-consent/anchor/revoke F6, born-empty bottom 2026-12-18. Kernel code not read
for this update; changes documented in ../rerun/README-F1F6.md.
Original: gen-spec-2 adoption candidate.
Act = dict(kind, actor, board='root', cite, phase='instant', stratum='enacted',
  coord, s,o,k,m, data={...}) ; m may be int, {'explicit_open':True},
  {'typed':type,'value':v}, or ABSENT sentinel via missing key.
Returns (accepted:bool, clause:int|None, code:int|None, detail)
Clause order = spec 1.6 (1..13). Codes: spec-named 500/601/602/611 else 700+clause-ish
declared local mapping (see README): clause->code {2:611,5:500,6:706,9:705,10:702,11:703,12:712}
others 700+clause. Digest: canonical-order hash chain (10.1a amendment 2026-12-18 card 2, CANON-01);
effect digest over sorted books/boards/grants state.
"""
import hashlib, re, json, copy
REASONS={'serves','refines','replaces','contests','watches'}
HORIZONS={'instant','bounded','standing-with-review','generational','parked'}
PHASES={'sample','end','begin','instant'}
STRATA={'enacted','reported','projected'}
CODE={2:611,5:500,6:706,9:705,10:702,11:703,12:712}

BUILTIN_KINDS=("grant","admit","category-pair","close","clock")  # KIND-02 auto-declared genesis
# Appendix B (F1) verb->(c,F,M,R,D), generated from amended spec text only
VERBS={'OPEN': [0, 0, 0, 'in', 0], 'SEAL': [1, 0, 0, 'in', 1], 'CREATE': [2, 0, 0, 'is', 0], 'SUPERSEDE': [3, 0, 0, 'is', 1], 'AUTHORISE': [4, 0, 0, 'may', 0], 'SURRENDER': [5, 0, 0, 'may', 1], 'ACCEPT': [6, 0, 0, 'to', 0], 'SPEND': [7, 0, 0, 'to', 1], 'ADMIT': [8, 0, 0, 'in', 0], 'RELEASE': [9, 0, 0, 'in', 1], 'ATTEST': [10, 0, 0, 'is', 0], 'DISPUTE': [11, 0, 0, 'is', 1], 'GRANT': [12, 0, 0, 'may', 0], 'REVOKE': [13, 0, 0, 'may', 1], 'CREDIT': [14, 0, 0, 'to', 0], 'DISBURSE': [15, 0, 0, 'to', 1], 'NEST': [16, 0, 1, 'in', 0], 'UNNEST': [17, 0, 1, 'in', 1], 'DECLARE': [18, 0, 1, 'is', 0], 'RETRACT': [19, 0, 1, 'is', 1], 'REQUEST': [20, 0, 1, 'may', 0], 'EXPIRE': [21, 0, 1, 'may', 1], 'RESERVE': [22, 0, 1, 'to', 0], 'BUDGET': [23, 0, 1, 'to', 1], 'INVITE': [24, 0, 1, 'in', 0], 'SPLIT': [25, 0, 1, 'in', 1], 'ALLEGE': [26, 0, 1, 'is', 0], 'DISAVOW': [27, 0, 1, 'is', 1], 'DELEGATE': [28, 0, 1, 'may', 0], 'RECALL': [29, 0, 1, 'may', 1], 'PLEDGE': [30, 0, 1, 'to', 0], 'ALLOT': [31, 0, 1, 'to', 1], 'RESUME': [32, 0, 0, 'in', 0], 'SUSPEND': [33, 0, 0, 'in', 1], 'CONFIGURE': [34, 0, 0, 'is', 0], 'UNSET': [35, 0, 0, 'is', 1], 'REINSTATE': [36, 0, 0, 'may', 0], 'LOCK': [37, 0, 0, 'may', 1], 'CHARGE': [38, 0, 0, 'to', 0], 'DISCHARGE': [39, 0, 0, 'to', 1], 'INTAKE': [40, 0, 0, 'in', 0], 'RETURN': [41, 0, 0, 'in', 1], 'GRADE': [42, 0, 0, 'is', 0], 'DEGRADE': [43, 0, 0, 'is', 1], 'LICENCE': [44, 0, 0, 'may', 0], 'FORBID': [45, 0, 0, 'may', 1], 'DRAW': [46, 0, 0, 'to', 0], 'TAP': [47, 0, 0, 'to', 1], 'REHEARSE': [48, 0, 1, 'in', 0], 'MOTHBALL': [49, 0, 1, 'in', 1], 'AUTOMATE': [50, 0, 1, 'is', 0], 'DEPRECATE': [51, 0, 1, 'is', 1], 'APPLY': [52, 0, 1, 'may', 0], 'LAPSE': [53, 0, 1, 'may', 1], 'ORDER': [54, 0, 1, 'to', 0], 'PROJECT': [55, 0, 1, 'to', 1], 'TRIAL': [56, 0, 1, 'in', 0], 'RECLAIM': [57, 0, 1, 'in', 1], 'SPECIFY': [58, 0, 1, 'is', 0], 'WAIVE': [59, 0, 1, 'is', 1], 'OFFER': [60, 0, 1, 'may', 0], 'WARN': [61, 0, 1, 'may', 1], 'TENDER': [62, 0, 1, 'to', 0], 'BILL': [63, 0, 1, 'to', 1], 'CAPTURE': [64, 1, 0, 'in', 0], 'DISCARD': [65, 1, 0, 'in', 1], 'JOURNAL': [66, 1, 0, 'is', 0], 'STRIKE': [67, 1, 0, 'is', 1], 'SHARE': [68, 1, 0, 'may', 0], 'RESTRICT': [69, 1, 0, 'may', 1], 'LEARN': [70, 1, 0, 'to', 0], 'GIVE': [71, 1, 0, 'to', 1], 'JOIN': [72, 1, 0, 'in', 0], 'LEAVE': [73, 1, 0, 'in', 1], 'NOTE': [74, 1, 0, 'is', 0], 'WITHDRAW': [75, 1, 0, 'is', 1], 'ALLOW': [76, 1, 0, 'may', 0], 'BAR': [77, 1, 0, 'may', 1], 'RECEIVE': [78, 1, 0, 'to', 0], 'SEND': [79, 1, 0, 'to', 1], 'STAGE': [80, 1, 1, 'in', 0], 'PACK': [81, 1, 1, 'in', 1], 'ESTIMATE': [82, 1, 1, 'is', 0], 'QUESTION': [83, 1, 1, 'is', 1], 'ASK': [84, 1, 1, 'may', 0], 'VOID': [85, 1, 1, 'may', 1], 'EARMARK': [86, 1, 1, 'to', 0], 'SAVE': [87, 1, 1, 'to', 1], 'SCHEDULE': [88, 1, 1, 'in', 0], 'CANCEL': [89, 1, 1, 'in', 1], 'RECOMMEND': [90, 1, 1, 'is', 0], 'RESCHEDULE': [91, 1, 1, 'is', 1], 'DEPUTISE': [92, 1, 1, 'may', 0], 'DEFER': [93, 1, 1, 'may', 1], 'QUERY': [94, 1, 1, 'to', 0], 'REMIND': [95, 1, 1, 'to', 1], 'ACT': [96, 1, 0, 'in', 0], 'PAUSE': [97, 1, 0, 'in', 1], 'START': [98, 1, 0, 'is', 0], 'FINISH': [99, 1, 0, 'is', 1], 'UNLOCK': [100, 1, 0, 'may', 0], 'TRIP': [101, 1, 0, 'may', 1], 'LOAD': [102, 1, 0, 'to', 0], 'EXPENSE': [103, 1, 0, 'to', 1], 'ATTEND': [104, 1, 0, 'in', 0], 'DEPART': [105, 1, 0, 'in', 1], 'INSPECT': [106, 1, 0, 'is', 0], 'REJECT': [107, 1, 0, 'is', 1], 'CLEAR': [108, 1, 0, 'may', 0], 'DENY': [109, 1, 0, 'may', 1], 'DELIVER': [110, 1, 0, 'to', 0], 'PAY': [111, 1, 0, 'to', 1], 'TRY': [112, 1, 1, 'in', 0], 'PARK': [113, 1, 1, 'in', 1], 'AIM': [114, 1, 1, 'is', 0], 'CONDEMN': [115, 1, 1, 'is', 1], 'PETITION': [116, 1, 1, 'may', 0], 'UNPETITION': [117, 1, 1, 'may', 1], 'FETCH': [118, 1, 1, 'to', 0], 'FORECAST': [119, 1, 1, 'to', 1], 'BOOK': [120, 1, 1, 'in', 0], 'RELINQUISH': [121, 1, 1, 'in', 1], 'AGREE': [122, 1, 1, 'is', 0], 'COMPLETE': [123, 1, 1, 'is', 1], 'ASSIGN': [124, 1, 1, 'may', 0], 'UNASSIGN': [125, 1, 1, 'may', 1], 'INVOICE': [126, 1, 1, 'to', 0], 'QUOTE': [127, 1, 1, 'to', 1]}

# Case-folding law (owner cards, 2026-12-19; issue #185): names fold
# A-Z before canonicalisation/digest (case twins same act, 611 /
# flagged-retry no-op; declared break mixed-case logs); closed
# lowercase ASCII core [a-z][a-z0-9]*([-_][a-z0-9]+)* 1-32, colon/
# slash composition only (outside:<name>, path-ids); non-ASCII /
# outside-grammar / reserved "open" / wildcard "*" grant action
# refuse 711 canonical form clause 1. Units, cites/digests, grant
# ids and text exact. This kernel's typed-open spelling is
# "explicit_open" (scope/actions), replacing the old "*" wildcard.
_CORE_RE=re.compile(r"^[a-z][a-z0-9]*([-_][a-z0-9]+)*$")
_VER_RE=re.compile(r"^v?[0-9]+$")
def _fa(v):
    return v.translate(str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ","abcdefghijklmnopqrstuvwxyz")) \
        if isinstance(v,str) else v
class _NameRefusal(Exception): pass
def _fold_name(v,form="core"):
    if not isinstance(v,str) or not v:
        raise _NameRefusal(f"name outside grammar: {v!r}")
    f=_fa(v)
    if f=="open" and form in ("core","boundary"):
        raise _NameRefusal(f"name outside grammar: {v!r}")
    if form=="vocab": return f
    if form=="boundary" and f.startswith("outside:"):
        rest=f[8:]
        if len(rest)<=32 and _CORE_RE.match(rest): return f
        raise _NameRefusal(f"boundary outside grammar: {v!r}")
    if form=="path":
        parts=f.split("/")
        if len(f)<=64 and parts and all(
                len(x)<=32 and (_CORE_RE.match(x) or _VER_RE.match(x))
                for x in parts): return f
        raise _NameRefusal(f"path-id outside grammar: {v!r}")
    if len(f)>32 or not _CORE_RE.match(f):
        raise _NameRefusal(f"name outside grammar: {v!r}")
    return f
def _fv(v,form="core",validate=True):
    if not isinstance(v,str) or not v: return v
    if not validate: return v if v=="OPEN" else _fa(v)
    return _fold_name(v,form)
def _fold_actions2(actions,validate=True):
    if isinstance(actions,(list,tuple,set,frozenset)):
        out=[a if a=="explicit_open" or _fa(a)=="explicit_open"
             and isinstance(a,str) else _fv(a,"core",validate)
             for a in actions]
        # normalise the typed-open spelling itself
        out=["explicit_open" if isinstance(a,str)
             and _fa(a)=="explicit_open" else a for a in out]
        return type(actions)(out)
    return actions
def _fold_scope2(sc,validate=True):
    if isinstance(sc,str): return _fv(sc,"vocab",validate)
    if isinstance(sc,dict):
        sc=dict(sc)
        for f,form in (("counterparty","boundary"),("kind","core"),
                       ("boundary","boundary"),("amount_kind","core")):
            if f in sc: sc[f]=_fv(sc[f],form,validate)
        if isinstance(sc.get("kinds"),(list,tuple,set)):
            sc["kinds"]=type(sc["kinds"])(
                _fv(x,"core",validate) for x in sc["kinds"])
        if isinstance(sc.get("boundaries"),(list,tuple,set)):
            sc["boundaries"]=type(sc["boundaries"])(
                _fv(x,"boundary",validate) for x in sc["boundaries"])
        # amount_unit exact: units exception
    return sc
def _fold_grant2(g,validate=True):
    if isinstance(g,dict):
        g=dict(g)
        for f in ("holder","granter","board"):
            if f in g: g[f]=_fv(g[f],"core",validate)
        if "actions" in g: g["actions"]=_fold_actions2(g["actions"],validate)
        if "scope" in g: g["scope"]=_fold_scope2(g["scope"],validate)
    return g
def _fold_profile2(pr,validate=True):
    if isinstance(pr,dict):
        pr=dict(pr)
        if "name" in pr: pr["name"]=_fv(pr["name"],"path",validate)
        if "author" in pr: pr["author"]=_fv(pr["author"],"core",validate)
        if isinstance(pr.get("schema"),dict):
            schema={}
            for k,spec in pr["schema"].items():
                fk=_fv(k,"core",validate)
                if validate and fk in schema:
                    raise _NameRefusal(f"duplicate schema name after fold: {k!r}")
                if isinstance(spec,dict) and "type" in spec:
                    spec=dict(spec); spec["type"]=_fv(spec["type"],"vocab",validate)
                schema[fk]=spec
            pr["schema"]=schema
        if "added_refusals" in pr:
            pr["added_refusals"]=type(pr["added_refusals"])(
                _fv(x,"core",validate) for x in pr["added_refusals"])
        if isinstance(pr.get("promotions"),(list,tuple)):
            promos=[]
            for promo in pr["promotions"]:
                if isinstance(promo,dict) and "field" in promo:
                    promo=dict(promo)
                    promo["field"]=_fv(promo["field"],"core",validate)
                promos.append(promo)
            pr["promotions"]=type(pr["promotions"])(promos)
    return pr
_DATA_CORE2=frozenset({"holder","member","owner","granter","kind","name",
    "action","key","item","offer_id","parent","successor","sender_board",
    "new_board","amount_kind","category","pace","facet","topic",
    "sensitivity","sector","profile_name","src","destination_owner",
    "to_owner","noted_owner","beneficiary","for","boundary_owner"})
_DATA_BOUNDARY2=frozenset({"boundary","from_boundary","to_boundary",
    "counterparty"})
_DATA_VOCAB2=frozenset({"horizon","reason","reason_relation",
    "suspension_mode","mode"})
def _fold_data2(data,validate=True):
    if not isinstance(data,dict): return data
    data=dict(data)
    for f in list(data):
        v=data[f]
        if f in _DATA_CORE2: data[f]=_fv(v,"core",validate)
        elif f in _DATA_BOUNDARY2: data[f]=_fv(v,"boundary",validate)
        elif f in _DATA_VOCAB2: data[f]=_fv(v,"vocab",validate)
        elif f=="service": data[f]=_fv(v,"path",validate)
        elif f=="verb" and isinstance(v,str): data[f]=_fa(v).upper()
        elif f=="actions": data[f]=_fold_actions2(v,validate)
        elif f=="scope": data[f]=_fold_scope2(v,validate)
        elif f=="grants" and isinstance(v,(list,tuple)):
            data[f]=[_fold_grant2(g,validate) for g in v]
        elif f=="profile": data[f]=_fold_profile2(v,validate)
        elif f in ("units","params") and isinstance(v,dict):
            out={}
            for k,val in v.items():
                fk=_fv(k,"core",validate)
                if validate and fk in out:
                    raise _NameRefusal(f"duplicate name after fold: {k!r}")
                out[fk]=val  # unit values / param values exact
            data[f]=out
        elif f=="placement":
            if isinstance(v,dict):
                data[f]={_fv(k,"core",validate):_fv(val,"vocab",validate)
                         for k,val in v.items()}
            elif isinstance(v,(list,tuple,set,frozenset)):
                data[f]=type(v)(_fv(x,"vocab",validate) for x in v)
        elif f=="genealogy":
            if isinstance(v,str): data[f]=_fv(v,"core",validate)
            elif isinstance(v,(list,tuple)):
                data[f]=type(v)(_fv(x,"core",validate) for x in v)
        elif f=="legs" and isinstance(v,(list,tuple)):
            legs=[]
            for leg in v:
                if isinstance(leg,dict):
                    leg=dict(leg)
                    if "boundary" in leg:
                        leg["boundary"]=_fv(leg["boundary"],"boundary",validate)
                    if "kind" in leg: leg["kind"]=_fv(leg["kind"],"core",validate)
                    # leg unit exact
                elif isinstance(leg,(list,tuple)) and leg:
                    leg=[_fv(leg[0],"core",validate)]+list(leg[1:])
                legs.append(leg)
            data[f]=legs
        elif f=="disposition" and isinstance(v,(list,tuple)):
            disp=[]
            for x in v:
                if isinstance(x,dict):
                    x=dict(x)
                    if "boundary" in x:
                        b=x["boundary"]; reserve=isinstance(b,str) and _fa(b).endswith(":reserve")
                        if reserve: b=b[:-len(":reserve")]
                        x["boundary"]=_fv(b,"boundary",validate)+(":reserve" if reserve else "")
                    if "kind" in x: x["kind"]=_fv(x["kind"],"core",validate)
                    if "mode" in x: x["mode"]=_fv(x["mode"],"vocab",validate)
                    if "to" in x: x["to"]=_fv(x["to"],"boundary",validate)
                disp.append(x)
            data[f]=disp
        elif f=="axes" and isinstance(v,dict):
            data[f]={k:_fv(val,"vocab",validate)
                     if k in ("persistence","sign","claim") else val
                     for k,val in v.items()}
        elif f=="facets" and isinstance(v,dict):
            data[f]={_fv(k,"core",validate):_fv(val,"core",validate)
                     for k,val in v.items()}
    return data
def _fold_act2(act,validate=True):
    act=copy.deepcopy(act)
    for f in ("kind","actor","board","k","destination_owner","for",
              "owner","member","boundary_owner","noted_owner",
              "beneficiary","to_owner"):
        if f in act: act[f]=_fv(act[f],"core",validate)
    for f in ("s","o"):
        # Digest subject (facet-assertion) is exact tier, not a name.
        if f in act and not (isinstance(act[f],str) and re.fullmatch(r"(sha256:)?[0-9a-f]{64}",act[f])):
            act[f]=_fv(act[f],"boundary",validate)
    for f in ("phase","stratum"):
        if f in act: act[f]=_fv(act[f],"vocab",validate)
    if isinstance(act.get("m"),dict) and "type" in act["m"]:
        act["m"]=dict(act["m"])
        act["m"]["type"]=_fv(act["m"]["type"],"vocab",validate)
    if "data" in act: act["data"]=_fold_data2(act["data"],validate)
    # cite / coord / declared_o exact ids and coordinates
    return act

def canon(x): return json.dumps(x,sort_keys=True,separators=(',',':'),default=str)
def H(x): return hashlib.sha256(canon(x).encode()).hexdigest()
def narrower_than(child,parent):
    """Q37 sound narrowing for dict profiles (holes fix): exact schema
    keys, type/unit same, open_ok only if parent, parent bounds never
    omitted/widened, added refusals superset, promotions retained."""
    if parent.get('hash') not in child.get('parents',()): return False
    if not {_fa(x) for x in parent.get('added_refusals',())}<={_fa(x) for x in child.get('added_refusals',())}: return False
    cs={_fa(k):v for k,v in child.get('schema',{}).items()}; ps={_fa(k):v for k,v in parent.get('schema',{}).items()}
    if set(cs)!=set(ps): return False
    for name,p in ps.items():
        c=cs[name]
        if _fa(c.get('type','int'))!=_fa(p.get('type','int')) or c.get('unit')!=p.get('unit'): return False
        if c.get('open_ok') and not p.get('open_ok'): return False
        if 'min' in p and ('min' not in c or c['min']<p['min']): return False
        if 'max' in p and ('max' not in c or c['max']>p['max']): return False
        for k in set(p)|set(c):
            if k not in ('type','unit','open_ok','min','max') and c.get(k)!=p.get(k): return False
    for pp in parent.get('promotions',()):
        m=[cp for cp in child.get('promotions',()) if _fa(cp.get('field'))==_fa(pp.get('field'))]
        if not m: return False
        pb,cb=pp.get('bound'),m[0].get('bound')
        if isinstance(pb,(int,float)) and not isinstance(pb,bool):
            if not isinstance(cb,(int,float)) or isinstance(cb,bool) or cb>pb: return False
        elif cb!=pb: return False
    return True
# Canonical reorder / history digest (amendment 2026-12-18 card 2,
# CANON-01), statements-only restatement of spec 10.1a for dict acts:
# footprint read/write resources from the recorded act + opening/mint
# acts in the same history; conflict = write vs read/write ("*"
# wildcard), write/write on append/set-add resources excepted;
# dependency DAG edges earlier->later for conflicting pairs;
# canonical order = lexicographically smallest topological order,
# tie-break (act hash, canonical form); digest = hash chain over
# canonical order from H0=sha256(b"stream:canonical-history:v1:empty").
# Independent permutations digest-equal; dependent order preserved.
_CANON_APPEND2=frozenset({'history-all','bookkeys','member'})
def _ctx2(history):
    boards={}; grants=[]
    for a in [_fold_act2(x,validate=False) for x in history]:
        d=a.get('data') or {}; k=a.get('kind'); b=a.get('board','root')
        if k in ('genesis','initiate'):
            boards[b]=d.get('expires_tick')
            for g in d.get('grants',[{'holder':d.get('owner',a.get('actor')),'scope':'explicit_open'}]) if k=='genesis' else []:
                sc=g.get('scope'); grants.append((g.get('holder'),b,g.get('uses',sc.get('uses') if isinstance(sc,dict) else None),g.get('expiry_tick',sc.get('expiry_tick') if isinstance(sc,dict) else None)))
        elif k=='grant':
            sc=d.get('scope'); grants.append((d.get('holder'),b,d.get('uses',sc.get('uses') if isinstance(sc,dict) else None),d.get('expiry_tick',sc.get('expiry_tick') if isinstance(sc,dict) else None)))
    return boards,grants
def act_footprint2(act,ctx=None):
    boards,grants=ctx if ctx else ({},[])
    act=_fold_act2(act,validate=False)
    R=set(); W=set(); k=act.get('kind'); actor=act.get('actor'); b=act.get('board','root')
    d=act.get('data') or {}; phase=act.get('phase','instant'); stratum=act.get('stratum','enacted')
    dig=hashlib.sha256(canon(act).encode()).hexdigest()
    R.add(('seen',dig)); W.add(('seen',dig)); W.add(('history',dig)); W.add(('history-all',))
    if act.get('cite'): R.add(('history',act['cite']))
    for key in ('secondary_cite','settles','records','projection_cite'):
        t=d.get(key)
        if isinstance(t,str):
            R.add(('history',t))
            if key!='projection_cite' and phase!='sample' and stratum=='enacted': W.add(('claim',t))
            if key=='secondary_cite':
                R.add(('pending',b,t))
                if phase!='sample' and stratum=='enacted': W.add(('pending',b,t))
    record_only=(k=='act' and (phase=='sample' or stratum!='enacted'))
    for _ref in [act.get('k'), d.get('kind')]:
        if _ref and not (k=='define_kind' and _ref in (d.get('kind'),d.get('name'))): R.add(('kind',_ref))
    if k in ('genesis','initiate'):
        if k=='initiate': R.add(('board-state',b)); R.add(('profile',b))
        nb=d.get('board',b) if k=='initiate' else 'root'
        W|={('board-state',nb),('profile',nb),('clock',),('registry',nb,d.get('owner',actor)),('member',nb,d.get('owner',actor)),('gid-counter',)}
        if k=='genesis':
            for g in d.get('grants',[]) or []:
                W.add(('registry','root',g.get('holder'))); W.add(('member','root',g.get('holder')))
    else:
        R.add(('board-state',b)); R.add(('profile',b))
    if record_only: return R,W
    if k!='genesis':
        R.add(('registry',b,actor))
        mine=[g for g in grants if g[0]==actor and g[1]==b]
        if boards.get(b,'unknown')=='unknown' or boards.get(b) is not None or any(g[3] is not None for g in mine) or not mine:
            R.add(('clock',))
        if not mine or any(g[2] is not None for g in mine):
            W.add(('uses-by',b,actor))
    if k=='grant':
        W|={('registry',b,d.get('holder')),('gid-counter',)}
    elif k=='consent':
        W.add(('consent',d.get('boundary'),d.get('member'))); W.add(('registry',b,d.get('member')))
    elif k=='admit':
        W.add(('member',b,d.get('member'))); R.add(('registry',b,d.get('member')))
        R.add(('consent',d.get('boundary',b),d.get('member')))
    elif k=='post':
        for leg in d.get('legs',[]) or []:
            if isinstance(leg,dict):
                W.add(('book',leg.get('boundary'),leg.get('kind'))); R.add(('kind',leg.get('kind')))
                if isinstance(leg.get('boundary'),str) and not leg['boundary'].startswith('outside:'):
                    R.add(('member',b,leg['boundary']))
        W.add(('bookkeys',b))
    elif k=='define_kind': W.add(('kind',d.get('kind')))
    elif k=='tick': W.add(('clock',))
    elif k=='seal': R.add(('history-all',))
    elif k=='revoke': R.add(('grant-target',d.get('target_grant'))); W.add(('grant-target',d.get('target_grant'))); W.add(('registry',b,'*'))
    elif k=='close_offer': W.add(('offer',b))
    elif k in ('suspend','resume'): W.add(('board-state',b))
    elif k in ('close','sever','exhaust'):
        W.add(('board-state',b)); R.add(('bookkeys',b)); R.add(('book','*','*')); W.add(('offer',b)); W.add(('pending',b,'*'))
    elif k=='act':
        coord=act.get('coord'); verb=(d.get('verb') or '').upper()
        if coord is None and verb in VERBS:
            vv=VERBS[verb]; coord=None; M=vv[2]; D=vv[4]; rel=vv[3]
        elif isinstance(coord,int):
            M=(coord>>4)&1; D=coord&1; rel=['in','is','may','to'][(coord>>1)&3]
        else:
            M=D=None; rel=None
        if M==1 and D==1:
            if phase=='begin': W.add(('interval',b,d.get('secondary_cite')))
            else: W.add(('pending',b,'*'))
            if rel=='may' and d.get('target_grant'): W.add(('grant-target',d['target_grant']))
        else:
            if M==1 and D==0 and phase in ('instant','begin'):
                W.add(('pending',b,dig))
                if rel=='is': W.add(('assertion',b,act.get('s'),act.get('k')))
            if rel=='in' and act.get('k') is not None:
                R.add(('placement',b,act.get('s'))); W.add(('placement',b,act.get('s')))
            if phase in ('begin','end'):
                key=d.get('key') or (actor,verb,coord)
                R.add(('interval',b,str(key))); W.add(('interval',b,str(key)))
                if phase=='end': W.add(('pending',b,'*'))
    return R,W
def _match2(x,y): return len(x)==len(y) and all(a==b or a=='*' or b=='*' for a,b in zip(x,y))
def _conflict2(fa,fb):
    ra,wa=fa; rb,wb=fb
    if any(_match2(w,r) for w in wa for r in rb): return True
    if any(_match2(w,r) for w in wb for r in ra): return True
    return any(w[0] not in _CANON_APPEND2 and w2[0] not in _CANON_APPEND2 and _match2(w,w2) for w in wa for w2 in wb)
def canonical_order2(history):
    import heapq
    acts=list(history); ctx=_ctx2(acts); fps=[act_footprint2(a,ctx) for a in acts]; n=len(acts)
    succ=[[] for _ in range(n)]; indeg=[0]*n
    for i in range(n):
        for j in range(i+1,n):
            if _conflict2(fps[i],fps[j]): succ[i].append(j); indeg[j]+=1
    keys=[(hashlib.sha256(canon(a).encode()).hexdigest(),canon(a)) for a in acts]
    heap=[(keys[i],i) for i in range(n) if indeg[i]==0]; heapq.heapify(heap); out=[]
    while heap:
        _,i=heapq.heappop(heap); out.append(acts[i])
        for j in succ[i]:
            indeg[j]-=1
            if indeg[j]==0: heapq.heappush(heap,(keys[j],j))
    return out
def canonical_history_digest2(history):
    h=hashlib.sha256(b'stream:canonical-history:v1:empty').hexdigest()
    for a in canonical_order2(history):
        h=hashlib.sha256(bytes.fromhex(h)+canon(a).encode()).hexdigest()
    return h
class K:
    def __init__(self):
        self.genesis=None; self.owner=None; self.boards={}; self.grants=[]  # dict holder,actions,board,kinds,boundaries,uses_left,expiry_tick,revoked,scope_explicit
        self.books={}; self.kinds={}; self.boundaries=set(); self.cites={}; self.tick=0
        self.acts=[]; self._hist_cache=None; self.count=0; self.offers=set(); self.begun=set(); self.reserves={}
        self.consent={}  # (boundary,member)->scope dict
        self.seen=set()  # canonical accepted acts, duplicate identity clause2 F3
        self.acts_by_cite={}; self.secondary_consumed=set(); self.declared_kinds=set()  # (board,kind) KIND-01
    # helpers
    def ref(self,clause,detail,code=None): return (False,clause,code or CODE.get(clause,700+clause),detail)
    def ok(self,act):
        if act.get('cite'): self.acts_by_cite[act['cite']]=copy.deepcopy(act)
        _d=act.get('data') or {}
        if _d.get('secondary_cite') and act.get('phase','instant') in ('instant','end') and act.get('stratum','enacted')=='enacted':
            self.secondary_consumed.add(_d['secondary_cite'])
        self.seen.add(canon({k:v for k,v in act.items() if k!='idempotent_retry'}))
        self.acts.append(copy.deepcopy(act)); self._hist_cache=None; self.count+=1
        return (True,None,None,'accepted')
    def history_digest(self):
        if self._hist_cache is None: self._hist_cache=canonical_history_digest2(self.acts)
        return self._hist_cache
    @property
    def history(self): return self.history_digest()
    def effect_digest(self):
        return H({'books':sorted([list(k)+[v] for k,v in self.books.items()]),
                  'boards':{b:[v['state'],v['horizon'],v['reason']] for b,v in sorted(self.boards.items())},
                  'grants':[[g['holder'],sorted(g['actions']),g['uses_left'],g['revoked']] for g in self.grants],
                  'kinds':sorted(self.kinds),'boundaries':sorted(self.boundaries)})
    def grant_ok(self,actor,action,board,kind=None,boundary=None):
        for g in self.grants:
            if g['revoked'] or g['holder']!=actor: continue
            if action not in g['actions'] and 'explicit_open' not in g['actions']: continue
            if g['board']!=board: continue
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
        try:
            act=_fold_act2(act,validate=True)
        except _NameRefusal as e:
            return self.ref(1,f'canonical form: name grammar (case-folding law): {e}',711)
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
            if uses is not None and (not isinstance(uses,int) or isinstance(uses,bool) or uses<0):
                return self.ref(4,'grant uses>=0; zero born-empty bottom 5.2',710)
        if kind=='consent':
            # F6 self/auto-consent: scoped, never unbounded, finite bound required
            sc=data.get('scope')
            if not isinstance(sc,dict) or not (sc.get('uses') is not None or sc.get('expiry_tick') is not None):
                return self.ref(4,'self-consent scoped never unbounded, finite bound F6',704)
            if sc.get('uses') is not None and (not isinstance(sc['uses'],int) or isinstance(sc['uses'],bool) or sc['uses']<0): return self.ref(4,'consent uses>=0; zero authorises no admission',710)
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
            # DIGEST-01 (Card 1): tagged sha256: only, bare refuses 710
            if isinstance(m,dict) and m.get('type')=='digest' and not (isinstance(m.get('value'),str) and re.fullmatch(r'sha256:[0-9a-f]{64}',m['value'])): return self.ref(4,'DIGEST-01 digest sha256:<64hex>',710)
            if rel=='to' and not ((isinstance(m,int) and not isinstance(m,bool) and m>=1) or (isinstance(m,dict) and m.get('type')=='quantity' and isinstance(m.get('value'),int) and m['value']>=1)): return self.ref(4,'to quantity int>=1 Appendix B',710)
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
            _u=data.get('units') or {}
            for _kn in (_u.keys() if isinstance(_u,dict) else _u): self.declared_kinds.add(('root',_kn))
            for _kn in BUILTIN_KINDS: self.declared_kinds.add(('root',_kn))
            for _g in data.get('grants',[]):
                _sc=_g.get('scope') if isinstance(_g,dict) else None
                if isinstance(_sc,dict):
                    for _ref in list(_sc.get('kinds') or [])+([_sc['kind']] if isinstance(_sc.get('kind'),str) else []):
                        if ('root',_ref) not in self.declared_kinds: return self.ref(11,'kind/undeclared grant scope kind (8.5a KIND-02)',712)
            for g in data.get('grants',[{'holder':self.owner,'actions':['explicit_open'],'scope':'explicit_open'}]):
                self._add_grant(g,'root')
            if cite: self.cites[cite]=canon({k:v for k,v in act.items() if k!='idempotent_retry'})
            return self.ok(act)
        if self.genesis is None: return self.ref(6,'no genesis')
        if board not in self.boards: return self.ref(6,'board does not exist at address')
        b=self.boards[board]
        if kind=='initiate':
            parent=board
            if b['state'] in ('exhausted','severed','suspended'): return self.ref(6,'no resurrection / initiate from terminal or suspended')
            # closed parent continuation legal (new initiation citing closed); expired open parent checked clause9
        elif b['state'] in ('closed','exhausted','severed'):
            return self.ref(6,f'board {b["state"]} admits no {kind} (no resurrection)')
        elif b['state']=='suspended' and kind not in ('resume','tick','close_offer','close','sever'):
            return self.ref(6,'board suspended admits resume/anchor/closure only')
        if kind=='resume' and b['state']!='suspended': return self.ref(6,'resume only from suspended')
        if kind=='suspend' and b['state']!='open': return self.ref(6,'suspend only from open')
        # 6 O derivation (G2, spec 2.5): principal from named role
        # source per relation only; generic principal/actor never
        # guessed; unresolvable or mismatch refuses 500 clause 6.
        if kind=='act' or 'declared_o' in act:
            verb=(data.get('verb') or '').upper() if kind=='act' else None
            if verb=='NOTE': principal=data.get('noted_owner')
            elif rel=='to': principal=data.get('destination_owner') or act.get('destination_owner') or data.get('to_owner')
            elif rel=='may': principal=data.get('for') or act.get('for') or data.get('beneficiary') or data.get('holder')
            elif rel=='is': principal=data.get('owner') or act.get('owner')
            elif rel=='in': principal=data.get('member') or act.get('member') or data.get('boundary_owner') or act.get('boundary_owner')
            else: principal=None
            if principal is None:
                if 'declared_o' in act: return self.ref(6,'O unresolvable: named role source absent (d-113/G2)',500)
            else:
                derived=0 if principal==self.owner else 1
                if 'declared_o' in act and act['declared_o']!=derived: return self.ref(6,'O effect-location mismatch (d-113/G2)',500)
                if kind=='act' and coord is not None and derived!=((coord>>3)&1):
                    return self.ref(6,'coordinate O contradicts derived O (2.5)',500)
        # 7 phase (G1 strict every stratum, record-only included)
        item=(actor,kind,(data.get('verb') or '').upper(),data.get('item'))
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
            if tgt.get('phase','instant') in ('sample','end'): return self.ref(7,'antecedent not live pending (2.8)',601)
            if tgt.get('stratum','enacted')!=stratum: return self.ref(7,'secondary stratum mismatch wrong pair',601)
            claimed=any(a.get('phase')=='begin' and (a.get('data') or {}).get('secondary_cite')==sc and a.get('stratum','enacted')=='enacted' for a in self.acts_by_cite.values()) and sc not in self.secondary_consumed
            if sc in self.secondary_consumed:
                if stratum=='enacted' and phase!='sample': return self.ref(7,'secondary citation single-use',602)
                return self.ref(7,'antecedent not live: consumed, record-only cites live only',601)
            if claimed and stratum=='enacted' and phase!='end':
                return self.ref(7,'secondary claimed by live begin',602)
            if phase=='end' and not any(a.get('phase')=='begin' and a.get('stratum','enacted')==stratum and (a.get('data') or {}).get('secondary_cite')==sc for a in self.acts_by_cite.values()):
                return self.ref(7,'secondary end without live secondary begin',603)
            for role in ('s','o','k'):
                if act.get(role)!=tgt.get(role):
                    return self.ref(7,'secondary role identity exact mismatch',601)
            # m bounds per relation (2.8)
            tm,am=tgt.get('m'),act.get('m')
            def _v(x): return x.get('value') if isinstance(x,dict) and 'value' in x else x
            if rel=='in' and am is not None and am!=tm: return self.ref(7,'secondary in m equal antecedent',601)
            if rel=='is' and am!=tm: return self.ref(7,'secondary is m equal antecedent',601)
            if rel=='may':
                if isinstance(_v(tm),int) and am=='explicit_open': return self.ref(7,'secondary may open widens finite',601)
                if isinstance(_v(tm),int) and isinstance(_v(am),int) and _v(am)>_v(tm): return self.ref(7,'secondary may limit widens',601)
            if rel=='to':
                if not isinstance(_v(am),int) or _v(am)<1: return self.ref(7,'secondary to quantity>=1',601)
                if isinstance(_v(tm),int) and _v(am)>_v(tm): return self.ref(7,'secondary to exceeds pending',601)
        # KIND-01/KIND-02 (8.5a): undeclared kind reference refuses
        # 712 clause 11 every phase/stratum, before record-only
        # exit. define_kind exempt only for the kind it declares.
        # Grant scope kinds must be declared; synthesized const
        # labels are kernel built-ins auto-declared at genesis.
        if kind not in ('genesis','initiate'):
            _refs=[]
            if act.get('k'): _refs.append(act['k'])
            if data.get('kind'): _refs.append(data['kind'])
            for _leg in data.get('legs') or []:
                if isinstance(_leg,dict) and _leg.get('kind'): _refs.append(_leg['kind'])
            _sc=data.get('scope')
            if isinstance(_sc,dict):
                _refs+=list(_sc.get('kinds') or [])
                if isinstance(_sc.get('kind'),str): _refs.append(_sc['kind'])
                if isinstance(_sc.get('amount_kind'),str): _refs.append(_sc['amount_kind'])
            _synth={'revoke':'grant','auto_accept':'admit','post_pair':'category-pair','close_offer':'close','close':'close','tick':'clock'}
            if kind in _synth: _refs.append(_synth[kind])
            for _ref in _refs:
                if kind=='define_kind' and _ref in (data.get('kind'),data.get('name')): continue
                if isinstance(_ref,str) and (board,_ref) not in self.declared_kinds:
                    return self.ref(11,'kind/undeclared unknown-kind: declare via opening units or define_kind (spec 8.5a)',712)
            # facet binding
            if act.get('k')=='facet-assertion' or data.get('kind')=='facet-assertion':
                _subj=act.get('s'); _norm=_subj[7:] if isinstance(_subj,str) and _subj.startswith('sha256:') else _subj
                _cites=set()
                for _c in ([act.get('cite')] if act.get('cite') else [])+(act.get('cites') or []):
                    _cites.add(_c[7:] if isinstance(_c,str) and _c.startswith('sha256:') else _c)
                _hist={hashlib.sha256(canon(a).encode()).hexdigest() for a in self.acts}
                if not isinstance(_subj,str) or (_norm not in _hist and _norm not in self.acts_by_cite) or _norm not in _cites:
                    return self.ref(11,'facet/subject-citation binding: s must be recorded capture digest cited by this act',712)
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
                            # issue may be same grant if actions include issue; explicit_open covers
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
                if actor==self.owner and not g: g=self.grant_ok(actor,'explicit_open',board)
                if not g: return self.ref(10,'revoke grant required',702)
            elif kind=='tick':
                g=self.grant_ok(actor,'anchor',board) or self.grant_ok(actor,'tick',board) or self.grant_ok(actor,'explicit_open',board)
                if not g: return self.ref(10,'anchor grant-scoped F6',702)
            elif kind=='consent':
                g=self.grant_ok(actor,'consent',board) or self.grant_ok(actor,'admit',board) or self.grant_ok(actor,'explicit_open',board)
                if not g: return self.ref(10,'self-consent minted under covering grant F6',702)
            elif kind=='act':
                verb=(data.get('verb') or '').lower()
                secondary=coord is not None and ((coord>>4)&1)==1 and (coord&1)==1
                # data.action never authority; secondary verb/OPEN only,
                # generic verb or bridge 'act' or explicit_open
                g=self.grant_ok(actor,verb,board) or self.grant_ok(actor,'explicit_open',board)
                if not g and not secondary: g=self.grant_ok(actor,'act',board)
                if not g: return self.ref(10,f'authority: no {verb}/explicit_open grant (702, data.action never authority)')
                if any(k in data for k in ('claimed_pair','pair','category')) and secondary:
                    return self.ref(11,'secondary derives no pair/category, claimed refuses',712)
            else:
                g=self.grant_ok(actor,action,board,data.get('kind') if kind=='define_kind' else None)
                if not g: return self.ref(10,f'authority: no {action} grant (702, owner no bypass)')
                _sc=data.get('scope') if isinstance(data.get('scope'),dict) else {}
                _bottom=not (data.get('actions') or []) or _sc.get('uses')==0 or data.get('uses')==0
                if kind=='grant' and 'explicit_open' not in g['actions'] and not _bottom:  # born-empty bottom narrows inside every parent
                    # 5.2 nesting, boundary pinned to board (2026-12-18):
                    # new actions/kinds subset of covering grant; boundary
                    # not compared; no syntactic join of grants.
                    na=set(data.get('actions') or [])
                    if 'explicit_open' in na or not na<=set(g['actions']): return self.ref(10,'authority only narrows: minted actions widen covering grant')
                    sc=data.get('scope') if isinstance(data.get('scope'),dict) else {}
                    nk=sc.get('kinds')
                    if g['kinds'] is not None and (nk is None or not set(nk)<=set(g['kinds'])):
                        return self.ref(10,'authority only narrows: minted kind scope widens covering grant')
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
            kd=data.get('kind') or data.get('name')
            if kd in self.kinds or (board,kd) in self.declared_kinds: return self.ref(11,'kind redefinition refuses (8.5a)',712)
            self.kinds[kd]={'unit':data.get('unit','unit'),'axes':data.get('axes')}; self.declared_kinds.add((board,kd))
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
        self.grants.append({'holder':data['holder'],'actions':list(data.get('actions',['explicit_open'])),
            'board':data.get('board',board),'kinds':kinds,'boundaries':boundaries,
            'uses_left':uses,'expiry_tick':expiry,'revoked':False,'granter':data.get('granter')})
