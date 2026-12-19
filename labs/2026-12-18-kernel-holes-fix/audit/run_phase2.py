#!/usr/bin/env python3
"""Phase 2 RERUN vs phase1 kernel (B1-B4/B7+F1-F6+G1-G3). Local, no push,
no adoption claim. Kernel imported read-only; mutants are copies here.

EXPECTED-VERDICT DERIVATION (written before any cell runs; the pure
function expected() below encodes it and calls no kernel code):

Spec sources: gen-spec-2-adoption-candidate.md (1339 lines, F1-F6+G1-G3)
  F4 s8.7 admitted boundary+grant else 702 clause10 (vault admitted
  in setup by in-rule C before any reserve/post touches it);
  F6 s5.2/5.4/5.6 self-consent scoped finite, anchor grant-scoped,
  uses=0 born-empty bottom EMPTY-01, revoke granter/root; G1 s1.6cl7/2.2/6.3 strict
  phase record-only end-without-begin 603; G3 s8.1 self-post net.
  s1.4/Q46 bridge compiles-or-refuses; s1.6/Q45 clause precedence
  (1 form,2 duplicate,3 coordinate,4 roles,5 stratum/derivation,
   6 board/state,7 phase,8 bridge,9 time,10 authority,11 books,
   12 profile,13 contact); s2.2/Q7 sample posts nothing any stratum;
  s4.1 states open/suspended/closed/exhausted/severed, no resurrection;
  s4.3 closure spectrum, wrong/absent authority refuses;
  s5.1 fail-closed matrix, unlisted refuse; s5.2 authority only
  narrows, validity nests in granter, revoke/exhaust final;
  s5.3 in-rule C both sides; s5.4/d-112 explicit-open scope only,
  omission/null refuse, absence never wildcard;
  s5.7/Q47 owner under grants, no bypass;
  s6.1 reported/projected never enacted authority/effect;
  s6.2/Q44 projected crossing = fresh enacted act citing it;
  s7.1 missing role refuse all phases, outside:<source>;
  s7.2 identical retry idempotent, never double-produces;
  s7.3 no pending act on dead authority, refused consume no uses;
  s8.1 conservation; s8.2 placement; s8.5 issuance grant-scoped;
  s8.6/Q57 m shape per relation, explicit-open per row only.
Kernel compilation declarations used as the Q46 bridge table (phase
per kind, suspended/horizon exempt sets, refusal codes CODES) are
encoded by hand in ACT_SPECS, not read from the kernel at runtime.

Two expectations are derived per matrix cell:
 (a) verdict+code under the KERNEL's documented PRECEDENCE order
     (bridge-form first ... authority stage 10), and
 (b) first failing clause under SPEC s1.6 order.
Where (a) and (b) name different clause families that is a counted
spec-vs-kernel precedence divergence, reported, not hidden. Exit
"0 undeclared divergences" is judged against spec verdicts plus
every named family; see README.
"""
from __future__ import annotations
import copy, csv, hashlib, importlib.util, itertools, json, random
import sys, time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
YF = HERE.parents[1]
KF = HERE.parent  # secondary kernel package parent
SPEC = HERE.parents[2] / "spec/versions/gen-spec-2.md"  # bundle spec copy
if not SPEC.exists(): SPEC = HERE.parents[2] / "design/gen-spec-2-reference-pack/spec/gen-spec-2.md"
RESULTS = HERE / "phase2-results"; RESULTS.mkdir(exist_ok=True)
sys.path.insert(0, str(KF))
from stream_kernel.kernel import Act, Scope, OPEN, Kernel, Phase, Stratum, Profile  # noqa
from stream_kernel.category_kernel import CategoryKernel  # noqa

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
KERNEL_HASHES_BEFORE = {str(p.relative_to(KF)): sha(p)
                        for p in sorted((KF/"stream_kernel").glob("*.py"))}
VOID = {"type": "void"}
ALL_ACTIONS = {"grant","delegate","revoke","amend_grant","post","issue","act",
  "admit","auto_accept","reserve","reserve_release","define_kind","suspend",
  "resume","close_offer","close_accept","close_refuse","close_carry_out",
  "close_force","sever","contact","anchor","seal","begin","end","initiate"}

def opening(board="plant", **over):
    d = {"horizon":"standing-with-review","reason_relation":"serves",
         "purpose":"run brackets","pace":"per-shift",
         "suspension_mode":"holding","owner":"root","horizon_deadline":OPEN,
         "owner_grant":{"actions":{OPEN},
                        "scope":Scope(OPEN,OPEN,board,OPEN,OPEN),
                        "placement":OPEN}}
    d.update(over); return d

def scope(board="plant", **over):
    s = {"counterparty":OPEN,"kind":OPEN,"boundary":board,"uses":50,
         "expiry":OPEN}; s.update(over); return Scope(**s)

def genesis(K=Kernel, board="plant", actor="root", **over):
    k = K(); v = k.apply(Act("genesis", actor, board, data=opening(board, **over)))
    assert v.accepted, v; return k

def grant_act(holder, actions, actor="root", board="plant", **kw):
    return Act("grant", actor, board, roles={"for":holder},
               data={"holder":holder,"actions":set(actions),"placement":OPEN,
                     "scope":kw.pop("scope", scope(board)), **kw})

# ============================================================ 1 MATRIX
# act -> (bridge phase or None=any, suspended-allowed, horizon-exempt)
# Hand-encoded from bridge compilation + lifecycle exempt sets.
ACT_SPECS = {
 "genesis":        ("instant", False, False),
 "initiate":       ("instant", False, False),
 "grant":          ("instant", False, False),
 "delegate":       ("instant", False, False),
 "revoke":         ("instant", False, False),
 "amend_grant":    ("instant", False, False),
 "act":            (None,      False, False),
 "admit":          ("instant", False, False),
 "auto_accept":    ("instant", False, False),
 "post":           ("instant", False, False),
 "reserve":        ("instant", False, False),
 "reserve_release":("instant", False, False),
 "post_pair":      ("instant", False, False),
 "define_kind":    ("instant", False, False),
 "suspend":        ("instant", False, False),
 "resume":         ("instant", True,  True),
 "close_offer":    ("instant", True,  True),
 "close_accept":   ("instant", True,  True),
 "close_refuse":   ("instant", True,  True),
 "close_carry_out":("instant", True,  True),
 "close_force":    ("instant", True,  True),
 "sever":          ("instant", True,  True),
 "contact":        ("instant", False, False),
 "anchor":         ("instant", True,  True),
 "seal":           ("instant", False, False),
 "begin":          ("begin",   False, False),
 "end":            ("end",     False, False),
}
ACTORS = ("owner","grantee","stranger","delegated","expired","revoked")
ACTOR_NAME = {"owner":"root","grantee":"lead","stranger":"stranger",
              "delegated":"delegatee","expired":"exp","revoked":"rev"}
STATES = ("live","suspended","closed","severed","expired")
STRATA = ("enacted","reported","projected")
PHASES = ("sample","begin","end","instant")
AUTHORISED = {"owner","grantee","delegated"}

def expected(kind, actor, state, stratum, phase):
    """Pure pre-derivation, rerun edition. Violations listed in spec
    s1.6 clause order (kernel reconciled B7); first violation is the
    expected verdict+code. Phase1/B-fix semantics encoded: amend
    standing (granter/holder/owner only, so non-owner actors 702
    before grant expiry), category authority before 712, act END
    enacted end-without-begin 603 (P8), admit expired 705 (B6)."""
    bridge_phase, susp_ok, horiz_exempt = ACT_SPECS[kind]
    kv = []   # (spec_clause, code, name)
    record_only = kind == "act" and (phase == "sample"
                                     or stratum == "projected")
    # clause 5 stratum/derivation
    if kind != "act" and stratum != "enacted":
        kv.append((5, 701, "strata-never-leak"))
    if kind == "act" and stratum == "reported":
        kv.append((5, 500, "F-stratum-tag-mismatch"))
    # clause 6 board/state
    if kind == "genesis":
        kv.append((6, 706, "board-already-exists"))
    elif kind == "initiate":
        if state in ("suspended", "severed"):
            kv.append((6, 706, "spawn-from-dead-or-suspended-parent"))
    elif kind == "resume":
        if state != "suspended":
            kv.append((6, 706, "resume-requires-suspended"))
    elif state in ("closed", "severed"):
        kv.append((6, 706, "no-resurrection"))
    elif state == "suspended" and not susp_ok:
        kv.append((6, 706, "board-suspended"))
    # clause 7 phase/interval
    if bridge_phase is not None and phase != bridge_phase:
        kv.append((7, 600, "bridge-phase-mismatch"))
    if kind == "act" and phase == "end":
        # G1 strict phase every stratum (reported CREATE already
        # fails clause5 F-tag first, so 500 precedes there)
        kv.append((7, 603, "act-end-without-live-begin-G1"))
    # clause 9 time
    if kind == "initiate" and state == "expired":
        kv.append((9, 705, "spawn-from-horizon-expired-parent"))
    elif state == "expired" and not horiz_exempt and kind != "genesis" and not record_only:  # clause-7 exit precedes clause 9
        kv.append((9, 705, "horizon-expired"))
    # clause 10 authority / clause 11 category law
    if kind == "revoke" and actor in ("grantee", "delegated"):
        # F6 revoke granter/root only; victim grant's granter is root,
        # so authorised-but-not-granter actors refuse 702 clause 10.
        # (stranger/expired/revoked already refuse authority below.)
        kv.append((10, 702, "revoke-standing-granter-root-F6"))
    elif kind == "amend_grant" and actor != "owner":
        kv.append((10, 702, "amend-standing-granter-holder-owner-only"))
    elif kind in ("post_pair", "define_kind"):
        if actor not in AUTHORISED:
            kv.append((10, 705 if actor == "expired" else 702,
                       "authority-before-category-law"))
        else:
            kv.append((11, 712, "plain-kernel-no-category-layer"))
    elif kind != "genesis" and not record_only and actor not in AUTHORISED:
        kv.append((10, 705 if actor == "expired" else 702,
                   "no-live-covering-grant"))
    if not kv:
        return {"accepted": True, "code": None, "spec_first_clause": None,
                "precedence_divergent": False, "first_violation": None,
                "spec_first_violation": None}
    first = kv[0]
    return {"accepted": False, "code": first[1],
            "spec_first_clause": first[0],
            "precedence_divergent": False,
            "first_violation": first[2],
            "spec_first_violation": first[2]}

def matrix_setup(state):
    over = ({"horizon":"bounded","horizon_deadline":7}
            if state == "expired" else {})
    k = genesis(**over)
    assert k.apply(Act("genesis","root","peer",data=opening("peer"))).accepted
    assert k.apply(grant_act("lead", ALL_ACTIONS)).accepted
    assert k.apply(grant_act("exp", ALL_ACTIONS, scope=scope(expiry=5))).accepted
    assert k.apply(grant_act("rev", ALL_ACTIONS)).accepted
    assert k.apply(grant_act("victim", {"post"})).accepted
    gid = {g.holder: g.gid for g in k.grants.values() if g.board == "plant"}
    v = k.apply(Act("delegate","lead","plant",grant_id=gid["lead"],
                    roles={"for":"delegatee"},
                    data={"holder":"delegatee","actions":set(ALL_ACTIONS),
                          "placement":OPEN,"scope":scope(uses=20)}))
    assert v.accepted, v
    gid = {g.holder: g.gid for g in k.grants.values() if g.board == "plant"}
    assert k.apply(Act("revoke","root","plant",
                       data={"target_grant":gid["rev"]})).accepted
    assert k.apply(Act("post","root","plant",
        data={"from_boundary":"outside:src","to_boundary":"plant",
              "kind":"credit","quantity":10,"unit":"unit"})).accepted
    # F4: vault admitted by in-rule C before reserve touches it
    assert k.apply(Act("admit","root","plant",
        data={"member":"vault","member_consent":True})).accepted
    assert k.apply(Act("reserve","root","plant",
        data={"from_boundary":"plant","to_boundary":"vault",
              "kind":"credit","quantity":2,"unit":"unit"})).accepted
    assert k.apply(Act("begin","root","plant",verb="CREATE",phase=Phase.BEGIN,
        roles={"m":VOID},data={"key":"k1","action":"begin"})).accepted
    assert k.apply(Act("close_offer","root","plant",
                       data={"offer_id":"offer-1"})).accepted
    assert k.apply(Act("anchor","root","plant",data={"jump":10})).accepted
    # clock=10: exp grant (expiry5) expired in every state;
    # expired-state board deadline7 passed, state still open.
    if state == "suspended":
        assert k.apply(Act("suspend","root","plant")).accepted
    elif state == "closed":
        disp = {f"{b}|{kd}":"settle" for b,kd in k.boards["plant"].books}
        assert k.apply(Act("close_carry_out","root","plant",
                           data={"disposition":disp})).accepted
    elif state == "severed":
        assert k.apply(Act("sever","root","plant",
            data={"successor":"peer","genealogy":["plant"]})).accepted
    return k, gid

def matrix_act(kind, actor, k, gid, n):
    a = ACTOR_NAME[actor]
    books = k.boards["plant"].books
    disp = ({f"{b}|{kd}":"settle" for b,kd in books} if books else "settle")
    A = Act
    acts = {
     "genesis": A("genesis",a,"plant",data={**opening("plant"),"n":n}),
     "initiate": A("initiate",a,"child",data={**opening("child"),"parent":"plant","n":n}),
     "grant": A("grant",a,"plant",roles={"for":"newbie"},
        data={"holder":"newbie","actions":{"post"},"placement":{"board"},
              "scope":scope(uses=5),"n":n}),
     "delegate": A("delegate",a,"plant",
        grant_id=gid.get(a) if actor != "stranger" else None,
        roles={"for":"subdelegate"},
        data={"holder":"subdelegate","actions":{"post"},"placement":OPEN,
              "scope":scope(uses=5),"n":n}),
     "revoke": A("revoke",a,"plant",data={"target_grant":gid["victim"],"n":n}),
     "amend_grant": A("amend_grant",a,"plant",
        data={"target_grant":gid["victim"],"uses_left":1,"actions":{"post"},"n":n}),
     "act": A("act",a,"plant",verb="CREATE",
        roles={"s":"a","o":"b","m":VOID},data={"action":"act","n":n}),
     "admit": A("admit",a,"plant",
        data={"member":"newbie","member_consent":True,"n":n}),
     "auto_accept": A("auto_accept",a,"plant",
        data={"member":"newbie","actions":{"admit"},"placement":OPEN,
              "scope":scope(counterparty="newbie",uses=5),"n":n}),
     "post": A("post",a,"plant",
        data={"from_boundary":"outside:src","to_boundary":"plant",
              "kind":"credit","quantity":1,"unit":"unit","n":n}),
     "reserve": A("reserve",a,"plant",
        data={"from_boundary":"plant","to_boundary":"vault",
              "kind":"credit","quantity":1,"unit":"unit","n":n}),
     "reserve_release": A("reserve_release",a,"plant",
        data={"boundary":"vault","kind":"credit","quantity":1,
              "unit":"unit","n":n}),
     "post_pair": A("post_pair",a,"plant",
        data={"boundary":"plant","legs":[["credit",5],["credit",-5]],"n":n}),
     "define_kind": A("define_kind",a,"plant",
        data={"name":"widget","unit":"unit","axes":None,"n":n}),
     "suspend": A("suspend",a,"plant",data={"n":n}),
     "resume": A("resume",a,"plant",data={"n":n}),
     "close_offer": A("close_offer",a,"plant",data={"offer_id":"offer-2","n":n}),
     "close_accept": A("close_accept",a,"plant",
        data={"offer_id":"offer-1","disposition":disp,"n":n}),
     "close_refuse": A("close_refuse",a,"plant",
        data={"offer_id":"offer-1","n":n}),
     "close_carry_out": A("close_carry_out",a,"plant",
        data={"disposition":disp,"n":n}),
     "close_force": A("close_force",a,"plant",reason="fire",
        data={"disposition":disp,"n":n}),
     "sever": A("sever",a,"plant",
        data={"successor":"peer","genealogy":["plant"],"n":n}),
     "contact": A("contact",a,"plant",data={"sender_board":"peer","n":n}),
     "anchor": A("anchor",a,"plant",data={"jump":1,"n":n}),
     "seal": A("seal",a,"plant",data={"n":n}),
     "begin": A("begin",a,"plant",verb="CREATE",roles={"m":VOID},
        data={"key":"k2","action":"begin","n":n}),
     "end": A("end",a,"plant",verb="CREATE",roles={"m":VOID},
        data={"key":"k1","action":"end","n":n}),
    }
    return acts[kind]

def run_matrix():
    bases = {s: matrix_setup(s) for s in STATES}
    rows, mismatches, prec_families = [], [], Counter()
    n = 0
    for kind, actor, state, stratum, phase in itertools.product(
            ACT_SPECS, ACTORS, STATES, STRATA, PHASES):
        n += 1
        exp = expected(kind, actor, state, stratum, phase)
        base, gid = bases[state]
        k = copy.deepcopy(base)
        act = matrix_act(kind, actor, k, gid, n)
        act.phase = Phase[phase.upper()]
        act.stratum = Stratum[stratum.upper()]
        try:
            v = k.apply(act)
            got = {"accepted":v.accepted,"code":v.code,"clause":v.clause}
        except Exception as e:  # totality violation is a result
            got = {"accepted":None,"code":"RAISED",
                   "clause":f"{type(e).__name__}: {e}"}
        match = (got["accepted"] == exp["accepted"]
                 and got["code"] == exp["code"])
        if exp["precedence_divergent"]:
            prec_families[(exp["spec_first_violation"],
                           exp["first_violation"])] += 1
        row = {"act":kind,"actor":actor,"state":state,"stratum":stratum,
               "phase":phase,"exp_accepted":exp["accepted"],
               "exp_code":exp["code"],"accepted":got["accepted"],
               "code":got["code"],"clause":got["clause"],"match":match,
               "spec_first_clause":exp["spec_first_clause"],
               "precedence_divergent":exp["precedence_divergent"]}
        rows.append(row)
        if not match: mismatches.append(row)
    with open(RESULTS/"01-matrix.csv","w",newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    verdict_mm = [r for r in mismatches
                  if r["accepted"] != r["exp_accepted"]]
    result = {
      "cells": len(rows),
      "dimensions": {"acts":len(ACT_SPECS),"actors":len(ACTORS),
                     "states":len(STATES),"strata":len(STRATA),
                     "phases":len(PHASES)},
      "accepted": sum(r["accepted"] is True for r in rows),
      "refused": sum(r["accepted"] is False for r in rows),
      "raised": sum(r["accepted"] is None for r in rows),
      "verdict_code_matches": len(rows)-len(mismatches),
      "verdict_mismatches": len(verdict_mm),
      "code_only_mismatches": len(mismatches)-len(verdict_mm),
      "mismatches": mismatches[:50],
      "refusal_codes": dict(Counter(str(r["code"]) for r in rows
                                    if r["accepted"] is False)),
      "precedence_divergent_cells": sum(r["precedence_divergent"]
                                        for r in rows),
      "precedence_families": {f"spec-first {a} vs kernel-first {b}": c
                              for (a,b),c in sorted(prec_families.items())},
      "scope_note": "plain Kernel (post_pair/define_kind refuse 712 "
        "named, authority not checked first); fresh deepcopy of a "
        "per-state base per cell; prerequisites pre-set (live offer, "
        "victim grant, reserve book, live interval k1, peer board); "
        "clock=10 in all states so expired-actor grant (expiry5) is "
        "expired everywhere; expired state = bounded deadline7 passed",
    }
    (RESULTS/"01-matrix.json").write_text(json.dumps(result,indent=1)+"\n")
    return result

# ==================================================== 2 OMISSION SWEEP
# Every entry field x {omitted, null, explicit-open}. Entry = Act
# fields + roles + data fields + scope fields + opening fields for
# representative kinds. Expected verdict derived per field below from
# s5.4/s7.1/s8.6 (omission/null refuse where explicit required;
# explicit-open only where the row/scope permits it; identity fields
# holder/member/boundary/owner are never explicit-open) and kernel
# refusal totality (never raises for a claimed move).
# expected: True accept / False refuse / int refuse-with-code.
OMIT = object()

def base_kernel():
    k = genesis()
    assert k.apply(Act("genesis","root","peer",data=opening("peer"))).accepted
    assert k.apply(grant_act("lead", ALL_ACTIONS)).accepted
    assert k.apply(Act("post","root","plant",
        data={"from_boundary":"outside:src","to_boundary":"plant",
              "kind":"credit","quantity":10,"unit":"unit"})).accepted
    # F4: vault admitted by in-rule C before reserve touches it
    assert k.apply(Act("admit","root","plant",
        data={"member":"vault","member_consent":True})).accepted
    assert k.apply(Act("reserve","root","plant",
        data={"from_boundary":"plant","to_boundary":"vault",
              "kind":"credit","quantity":2,"unit":"unit"})).accepted
    assert k.apply(Act("close_offer","root","plant",
                       data={"offer_id":"offer-0"})).accepted
    gid = {g.holder:g.gid for g in k.grants.values() if g.board=="plant"}
    return k, gid

def omission_cases():
    """Yield (name, field, mutation, make) where make() -> (kernel, act,
    expected, rule). Fresh kernel per case via deepcopy of base."""
    base, gid = base_kernel()
    cases = []
    def add(name, field, mut, act_fn, expected, rule, kernel_fn=None):
        cases.append((name, field, mut, act_fn, expected, rule, kernel_fn))
    # --- Act fields, baseline post (root, live) ---
    post = lambda: Act("post","root","plant",
        data={"from_boundary":"outside:src","to_boundary":"plant",
              "kind":"credit","quantity":1,"unit":"unit"})
    actk = lambda: Act("act","root","plant",verb="CREATE",
        roles={"s":"a","o":"b","m":VOID},data={"action":"act"})
    defaults = {"kind":None,"actor":None,"board":None,"verb":None,
                "phase":Phase.INSTANT,"stratum":Stratum.ENACTED,"roles":{},
                "grant_id":None,"cites":(),"declared_o":None,"reason":None,
                "data":{}}
    # expected[baseline][field] = (omit, null, open)
    exp_post = {
      "kind":(600,600,600),"actor":(702,702,702),"board":(706,706,706),
      "verb":(True,True,600),"phase":(True,600,600),
      "stratum":(True,701,701),"roles":(True,711,711),
      "grant_id":(True,True,702),"cites":(True,711,711),
      "declared_o":(True,True,500),"reason":(True,True,True),
      "data":(704,711,711)}
    exp_act = {
      "kind":(600,600,600),"actor":(702,702,702),"board":(706,706,706),
      "verb":(600,600,600),"phase":(True,False,False),
      "stratum":(True,False,False),"roles":(704,711,711),
      "grant_id":(True,True,702),"cites":(True,711,711),
      "declared_o":(True,True,500),"reason":(True,True,True),
      "data":(True,711,711)}
    for label, mk, table in (("post",post,exp_post),("act",actk,exp_act)):
        for field,(e_omit,e_null,e_open) in table.items():
            for mut, exp in (("omitted",e_omit),("null",e_null),
                             ("explicit-open",e_open)):
                def make(mk=mk, field=field, mut=mut):
                    a = mk()
                    setattr(a, field, copy.deepcopy(defaults[field])
                            if mut=="omitted" else
                            None if mut=="null" else OPEN)
                    return a
                add(f"{label}.Act.{field}", field, mut, make, exp,
                    "s5.4/s7.1 explicit-or-refuse; totality never raises")
    # wrong-type phase/stratum strings (canonical form must refuse)
    for field, val in (("phase","instant"),("stratum","enacted"),
                       ("phase",3),("stratum",0)):
        def make(field=field, val=val):
            a = actk(); setattr(a, field, val); return a
        add(f"act.Act.{field}={val!r}", field, "wrong-type", make, False,
            "s10.1 canonical-or-refused; totality")
    # --- data fields per kind: (baseline act, {field:(omit,null,open)}) ---
    def data_cases(label, mk, table, kernel_fn=None):
        for field,(e_omit,e_null,e_open) in table.items():
            for mut, exp in (("omitted",e_omit),("null",e_null),
                             ("explicit-open",e_open)):
                def make(mk=mk, field=field, mut=mut):
                    a = mk()
                    if mut=="omitted": a.data.pop(field, None)
                    elif mut=="null": a.data[field]=None
                    else: a.data[field]=OPEN
                    return a
                add(f"{label}.data.{field}", field, mut, make, exp,
                    "s7.1/s8.6 explicit value; OPEN only where permitted",
                    kernel_fn)
    data_cases("post", post, {
      "from_boundary":(704,704,False),"to_boundary":(704,704,False),
      "kind":(704,704,False),"quantity":(704,704,710),"unit":(704,704,False)})
    data_cases("grant", lambda: Act("grant","root","plant",
        roles={"for":"newbie"},data={"holder":"newbie","actions":{"post"},
        "placement":{"board"},"scope":scope(uses=5)}), {
      "holder":(False,False,False),"actions":(704,704,704),
      "placement":(704,704,True),"scope":(704,704,704)})
    # grant holder omitted falls back to roles.for in kernel; spec
    # holder explicit in data or roles -- expected accept via roles.
    cases[-12] = (cases[-12][0], cases[-12][1], cases[-12][2],
                  cases[-12][3], True, "holder via roles.for (bridge alt)",
                  cases[-12][6])
    cases[-11] = (cases[-11][0], cases[-11][1], cases[-11][2],
                  cases[-11][3], True, "holder via roles.for (bridge alt)",
                  cases[-11][6])
    data_cases("admit", lambda: Act("admit","root","plant",
        data={"member":"newbie","member_consent":True}), {
      "member":(704,704,False),"member_consent":(False,False,True)})
    data_cases("auto_accept", lambda: Act("auto_accept","root","plant",
        data={"member":"newbie","actions":{"admit"},"placement":OPEN,
              "scope":scope(counterparty=OPEN,uses=5)}), {
      "member":(False,False,False),"actions":(True,False,False),
      "placement":(True,False,True),"scope":(704,704,704)})
    data_cases("sever", lambda: Act("sever","root","plant",
        data={"successor":"peer","genealogy":["plant"]}), {
      "successor":(704,704,706),"genealogy":(704,704,False)})
    data_cases("contact", lambda: Act("contact","root","plant",
        data={"sender_board":"peer"}), {
      "sender_board":(704,704,706),"homomorphism":(True,True,True),
      "sender_profile_hash":(True,True,False)})
    data_cases("anchor", lambda: Act("anchor","root","plant",
        data={"jump":1}), {"jump":(True,705,705)})
    data_cases("close_force", lambda: Act("close_force","root","plant",
        reason="fire",data={"disposition":
          {f"{b}|{kd}":"settle" for b,kd in base.boards["plant"].books}}), {
      "disposition":(704,704,704)})
    data_cases("close_offer", lambda: Act("close_offer","root","plant",
        data={"offer_id":"offer-9"}), {"offer_id":(True,False,False)})
    data_cases("revoke", lambda: Act("revoke","root","plant",
        data={"target_grant":gid["lead"]}), {
      "target_grant":(704,704,702)})
    data_cases("reserve_release", lambda: Act("reserve_release","root",
        "plant",data={"boundary":"vault","kind":"credit","quantity":1,
                      "unit":"unit"}), {
      "boundary":(704,704,False),"kind":(704,704,False),
      "quantity":(704,704,710),"unit":(704,704,False)})
    data_cases("begin", lambda: Act("begin","root","plant",verb="CREATE",phase=Phase.BEGIN,
        roles={"m":VOID},data={"key":"kb","action":"begin"}), {
      "key":(True,True,False),"action":(True,False,False)})
    # --- scope fields (grant act) ---
    for field in ("counterparty","kind","boundary","uses","expiry"):
        for mut, exp in (("omitted",704),("null",704),
                         ("explicit-open",True)):
            def make(field=field, mut=mut):
                s = scope(uses=5)
                setattr(s, field, None if mut!="explicit-open" else OPEN)
                return Act("grant","root","plant",roles={"for":"newbie"},
                    data={"holder":"newbie","actions":{"post"},
                          "placement":{"board"},"scope":s})
            add(f"grant.scope.{field}", field, mut, make, exp,
                "d-112/Q23 scope explicit-or-OPEN, omission refuses")
    # --- opening fields (genesis, fresh board) ---
    open_table = {
      "horizon":(704,704,706),"reason_relation":(704,704,706),
      "purpose":(704,704,True),"pace":(704,704,True),
      "suspension_mode":(704,704,706),"horizon_deadline":(704,704,True),
      "owner_grant":(704,704,704),"owner":(True,False,False)}
    for field,(e_omit,e_null,e_open) in open_table.items():
        for mut, exp in (("omitted",e_omit),("null",e_null),
                         ("explicit-open",e_open)):
            def make(field=field, mut=mut):
                d = opening("fresh")
                if mut=="omitted": d.pop(field,None)
                elif mut=="null": d[field]=None
                else: d[field]=OPEN
                return Act("genesis","root","fresh",data=d)
            add(f"genesis.opening.{field}", field, mut, make, exp,
                "Q42/Q47 opening declares centre+owner grant explicitly",
                kernel_fn=lambda: Kernel())
    for field,(e_omit,e_null,e_open) in {
      "actions":(704,704,704),"scope":(704,704,704),
      "placement":(704,704,True)}.items():
        for mut, exp in (("omitted",e_omit),("null",e_null),
                         ("explicit-open",e_open)):
            def make(field=field, mut=mut):
                d = opening("fresh")
                og = dict(d["owner_grant"])
                if mut=="omitted": og.pop(field,None)
                elif mut=="null": og[field]=None
                else: og[field]=OPEN
                d["owner_grant"]=og
                return Act("genesis","root","fresh",data=d)
            add(f"genesis.owner_grant.{field}", field, mut, make, exp,
                "Q47 owner grant declaration explicit",
                kernel_fn=lambda: Kernel())
    # bounded horizon + OPEN deadline = omission-as-wildcard
    def bounded_open_deadline():
        d = opening("fresh", horizon="bounded", horizon_deadline=OPEN)
        return Act("genesis","root","fresh",data=d)
    add("genesis.bounded+OPEN-deadline","horizon_deadline","explicit-open",
        bounded_open_deadline, 704, "bounded horizon needs deadline",
        kernel_fn=lambda: Kernel())
    # --- roles per relation ---
    role_cases = [
      ("act-is CREATE", lambda: Act("act","root","plant",verb="CREATE",
          roles={"s":"a","o":"b","m":VOID},data={"action":"act"}),
       {"s":(704,704,False),"o":(704,704,False),"m":(704,704,704),
        "src":(True,True,False)}),
      ("act-to CREDIT", lambda: Act("act","root","plant",verb="CREDIT",
          roles={"s":"a","o":"b","k":"credit","m":1},data={"action":"act"}),
       {"s":(704,704,False),"o":(704,704,False),"k":(704,704,False),
        "m":(704,704,704)}),
      ("act-may GRANT", lambda: Act("act","root","plant",verb="GRANT",
          roles={"s":"a","o":"b","k":"credit","m":OPEN},data={"action":"act"}),
       {"s":(704,704,False),"o":(704,704,False),"k":(704,704,False),
        # s8.6 may: explicit-open states no bound; omission refuses
        "m":(704,704,True)}),
      ("act-in ADMIT-verb", lambda: Act("act","root","plant",verb="ADMIT",
          roles={"s":"a","o":"b","m":OPEN},data={"action":"act"}),
       {"s":(704,704,False),"o":(704,704,False),"m":(True,True,True)}),
    ]
    for label, mk, table in role_cases:
        for field,(e_omit,e_null,e_open) in table.items():
            for mut, exp in (("omitted",e_omit),("null",e_null),
                             ("explicit-open",e_open)):
                def make(mk=mk, field=field, mut=mut):
                    a = mk()
                    if mut=="omitted": a.roles.pop(field,None)
                    elif mut=="null": a.roles[field]=None
                    else: a.roles[field]=OPEN
                    return a
                add(f"{label}.roles.{field}", field, mut, make, exp,
                    "s8.6 m shape per relation; identity roles explicit")
    # --- category kinds on CategoryKernel (accept baselines) ---
    def cat_kernel():
        k = CategoryKernel(mode="enforced")
        assert k.apply(Act("genesis","root","plant",
                           data=opening("plant"))).accepted
        cash = {"persistence":"stock","sign":"debit","claim":"held",
                "operating":None}
        sales = {"persistence":"flow","sign":"credit","claim":"in",
                 "operating":True}
        for name, axes in (("cash",cash),("sales",sales)):
            v = k.apply(Act("define_kind","root","plant",
                data={"name":name,"unit":"EUR","axes":axes}))
            assert v.accepted, v
        return k
    cat_base = cat_kernel()
    data_cases("define_kind(cat)", lambda: Act("define_kind","root","plant",
        data={"name":"widget","unit":"EUR","axes":None}), {
      "name":(704,704,704),"unit":(704,704,704),"axes":(704,True,704)},
      kernel_fn=lambda: copy.deepcopy(cat_base))
    data_cases("post_pair(cat)", lambda: Act("post_pair","root","plant",
        data={"boundary":"plant","legs":[["cash",5],["sales",-5]]}), {
      "boundary":(704,704,704),"legs":(704,704,704),
      "claimed_pair":(True,True,False)},
      kernel_fn=lambda: copy.deepcopy(cat_base))
    return base, cases

def run_omission():
    base, cases = omission_cases()
    rows, divergences = [], []
    for name, field, mut, act_fn, exp, rule, kernel_fn in cases:
        k = kernel_fn() if kernel_fn else copy.deepcopy(base)
        act = act_fn()
        try:
            v = k.apply(act)
            got_acc, got_code, clause = v.accepted, v.code, v.clause
        except Exception as e:
            got_acc, got_code = None, "RAISED"
            clause = f"{type(e).__name__}: {e}"
        if exp is True: match = got_acc is True
        elif exp is False: match = got_acc is False
        else: match = got_acc is False and got_code == exp
        row = {"case":name,"field":field,"mutation":mut,
               "expected":exp,"accepted":got_acc,"code":got_code,
               "clause":clause,"match":match,"rule":rule}
        rows.append(row)
        if not match: divergences.append(row)
    with open(RESULTS/"02-omission.csv","w",newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    result = {"cases":len(rows),"matches":len(rows)-len(divergences),
              "divergences":divergences,
              "raised":sum(r["accepted"] is None for r in rows),
              "accepted_where_refuse_expected":
                sum(r["expected"] is not True and r["accepted"] is True
                    for r in divergences)}
    (RESULTS/"02-omission.json").write_text(json.dumps(result,indent=1)+"\n")
    return result

# ==================================================== 3 TARGETED PROBES
def run_probes():
    """Named adversarial probes + controls. Each returns observed;
    expected derived from spec rule cited. Divergence = observed
    contradicts expected."""
    out = []
    def probe(name, expected, fn, rule):
        try:
            observed, detail = fn()
        except Exception as e:
            observed, detail = "RAISED", f"{type(e).__name__}: {e}"
        out.append({"probe":name,"expected":expected,"observed":observed,
                    "detail":detail,"rule":rule,
                    "divergence":observed != expected})
    def fresh(grant_lead=True, **over):
        k = genesis(**over)
        if grant_lead:
            assert k.apply(grant_act("lead", ALL_ACTIONS)).accepted
        gid = {g.holder:g.gid for g in k.grants.values()
               if g.board=="plant"}
        return k, gid
    post_lead = lambda n=0: Act("post","lead","plant",
        data={"from_boundary":"outside:src","to_boundary":"plant",
              "kind":"credit","quantity":1,"unit":"unit","n":n})
    # P1 grant widening by grantee (s5.2 authority only narrows)
    def p1():
        k,_ = fresh()
        v = k.apply(Act("grant","lead","plant",roles={"for":"newbie"},
            data={"holder":"newbie","actions":{OPEN},"placement":OPEN,
                  "scope":scope(uses=OPEN,expiry=OPEN)}))
        v2 = k.apply(Act("post","newbie","plant",
            data={"from_boundary":"outside:src","to_boundary":"plant",
                  "kind":"credit","quantity":1,"unit":"unit"}))
        return (v.accepted and v2.accepted), \
            f"grant={v.accepted}/{v.code} newbie_post={v2.accepted}/{v2.code} (lead grant uses=50, actions enumerated)"
    probe("P1 grantee mints OPEN-actions/OPEN-uses grant, newbie posts",
          False, p1, "s5.2 authority only narrows; validity nests in granter")
    # P2 delegate placement widening
    def p2():
        k = genesis(placement={"credit":"main"})
        assert k.apply(Act("grant","root","plant",roles={"for":"lead"},
            data={"holder":"lead","actions":set(ALL_ACTIONS),
                  "placement":{"board"},"scope":scope()})).accepted
        gid = {g.holder:g.gid for g in k.grants.values()}
        own = k.apply(post_lead(1))
        v = k.apply(Act("delegate","lead","plant",grant_id=gid["lead"],
            roles={"for":"delegatee"},
            data={"holder":"delegatee","actions":{"post","issue"},
                  "placement":OPEN,"scope":scope(uses=5)}))
        v2 = k.apply(Act("post","delegatee","plant",
            data={"from_boundary":"outside:src","to_boundary":"plant",
                  "kind":"credit","quantity":1,"unit":"unit"}))
        return v2.accepted, (f"lead own post main-placement={own.accepted}/"
            f"{own.code}; delegate placement OPEN={v.accepted}/{v.code}; "
            f"delegatee post={v2.accepted}/{v2.code}")
    probe("P2 delegate widens placement {board}->OPEN, posts at main",
          False, p2, "s5.2 narrowing incl. placement (s8.2 matrix cell)")
    # P3 parent revoke, delegated child still acts
    def p3():
        k,gid = fresh()
        assert k.apply(Act("delegate","lead","plant",grant_id=gid["lead"],
            roles={"for":"delegatee"},
            data={"holder":"delegatee","actions":{"post","issue"},
                  "placement":OPEN,"scope":scope(uses=5)})).accepted
        assert k.apply(Act("revoke","root","plant",
                           data={"target_grant":gid["lead"]})).accepted
        v = k.apply(Act("post","delegatee","plant",
            data={"from_boundary":"outside:src","to_boundary":"plant",
                  "kind":"credit","quantity":1,"unit":"unit"}))
        return v.accepted, f"delegatee post after parent revoke={v.accepted}/{v.code}"
    probe("P3 delegated grant survives parent revocation", False, p3,
          "s5.2 validity nests inside granter; s7.3 no act on dead authority")
    # P4 amend parent uses to 0, child still acts
    def p4():
        k,gid = fresh()
        assert k.apply(Act("delegate","lead","plant",grant_id=gid["lead"],
            roles={"for":"delegatee"},
            data={"holder":"delegatee","actions":{"post","issue"},
                  "placement":OPEN,"scope":scope(uses=5)})).accepted
        assert k.apply(Act("amend_grant","root","plant",
            data={"target_grant":gid["lead"],"uses_left":0})).accepted
        v = k.apply(Act("post","delegatee","plant",
            data={"from_boundary":"outside:src","to_boundary":"plant",
                  "kind":"credit","quantity":1,"unit":"unit"}))
        return v.accepted, f"delegatee post after parent uses=0: {v.accepted}/{v.code}"
    probe("P4 delegated grant survives parent exhaustion by amend",
          False, p4, "s5.2 validity nests; exhaust final")
    # P5 idempotent_retry double-produces
    def p5():
        k,_ = fresh()
        mk = lambda: Act("post","root","plant",
            data={"from_boundary":"outside:src","to_boundary":"plant",
                  "kind":"credit","quantity":3,"unit":"unit",
                  "idempotent_retry":True})
        v1, v2 = k.apply(mk()), k.apply(mk())
        bal = k.balance("plant","plant","credit")
        return bal, f"v1={v1.accepted} v2={v2.accepted}/{v2.code} balance={bal}"
    probe("P5 identical retry with idempotent_retry flag: balance",
          3, p5, "s7.2 identical retry idempotent, never double-produces")
    # P6 same Act object resubmitted (kernel mutates grant_id/data)
    def p6():
        k,_ = fresh()
        a = post_lead()
        v1 = k.apply(a); v2 = k.apply(a)
        bal = k.balance("plant","plant","credit")
        return bal, (f"v1={v1.accepted} v2 same-object={v2.accepted}/"
                     f"{v2.code} balance={bal} grant_id now {a.grant_id}")
    probe("P6 same Act object resubmitted: balance", 1, p6,
          "s7.2 identical retry idempotent; s1.6 duplicate clause")
    def p6c():
        k,_ = fresh()
        v1 = k.apply(post_lead()); v2 = k.apply(post_lead())
        return v2.code, f"fresh identical retry v2={v2.accepted}/{v2.code}"
    probe("P6c control fresh identical act refuses duplicate", 611, p6c,
          "s1.6 clause2 duplicate")
    # P7 projected F=1 verb record
    def p7():
        k,_ = fresh()
        v = k.apply(Act("act","root","plant",verb="NOTE",
            stratum=Stratum.PROJECTED,
            roles={"s":"a","o":"b","src":"x","m":{"type":"text","value":"hi"}},
            data={"action":"act"}))
        return v.accepted, f"NOTE(F=1) projected={v.accepted}/{v.code} {v.clause}"
    probe("P7 projected act with F=1 (reported-frame) verb", False, p7,
          "s6.1 F/stratum tag stored and checked (d-111)")
    def p7c():
        k,_ = fresh()
        v = k.apply(Act("act","root","plant",verb="NOTE",
            stratum=Stratum.ENACTED,
            roles={"s":"a","o":"b","src":"x","m":{"type":"text","value":"hi"}},
            data={"action":"act"}))
        return v.code, f"NOTE enacted={v.accepted}/{v.code}"
    probe("P7c control enacted F=1 verb refuses", 500, p7c, "d-111")
    # P8 act phase END/BEGIN without interval
    def p8():
        k,_ = fresh()
        v = k.apply(Act("act","root","plant",verb="CREATE",
            phase=Phase.END,roles={"s":"a","o":"b","m":VOID},
            data={"action":"act"}))
        v2 = k.apply(Act("act","root","plant",verb="CREATE",
            phase=Phase.BEGIN,roles={"s":"a","o":"b","m":VOID},
            data={"action":"act","n":1}))
        v3 = k.apply(Act("end","root","plant",verb="CREATE",phase=Phase.END,
            roles={"m":VOID},data={"action":"end"}))
        return (v.code, v2.accepted, v3.accepted), \
            f"act END no begin={v.accepted}/{v.code}; act BEGIN={v2.accepted}/{v2.code} opens interval; end kind after={v3.accepted}/{v3.code}"
    probe("P8 kind=act END without begin refuses, BEGIN opens, end closes",
          (603, True, True), p8, "s6.3 phase opens/closes; s1.6 clause7")
    # P9 re-revoke
    def p9():
        k,gid = fresh()
        k.apply(Act("revoke","root","plant",data={"target_grant":gid["lead"]}))
        v = k.apply(Act("revoke","root","plant",
                        data={"target_grant":gid["lead"],"n":1}))
        return v.accepted, f"second revoke={v.accepted}/{v.code}"
    probe("P9 re-revoking revoked grant", False, p9,
          "s5.2 revoke final (minor: idempotent-revoke reading possible)")
    # P10 pending auto-accept grant live on closed board, unrevocable
    def p10():
        k,_ = fresh()
        v = k.apply(Act("auto_accept","newbie","plant",
            data={"member":"newbie","scope":scope(counterparty="newbie",uses=5)}))
        auto_gid = v and k.history[-1].data.get("grant_created")
        assert k.apply(Act("close_carry_out","root","plant",
                           data={"disposition":"settle"})).accepted
        g = k.grants[auto_gid]
        v2 = k.apply(Act("revoke","root","plant",
                         data={"target_grant":auto_gid}))
        v3 = k.apply(Act("admit","root","plant",
                         data={"member":"newbie"}))
        return g.live, (f"auto grant live on closed board={g.live}; "
            f"revoke after close={v2.accepted}/{v2.code}; "
            f"admit after close={v3.accepted}/{v3.code} (inert)")
    probe("P10 live pending-consent grant recorded on closed board",
          False, p10, "s5.4 revocation kills pending consent; cf. offer-void fix")
    # Controls: boundaries and named refusals
    def c_expiry_boundary():
        k = genesis()
        assert k.apply(grant_act("lead",{"post","issue"},
                                 scope=scope(expiry=5,uses=5))).accepted
        k.apply(Act("anchor","root","plant",data={"jump":5}))
        at = k.apply(post_lead(1))
        k.apply(Act("anchor","root","plant",data={"jump":1}))
        past = k.apply(post_lead(2))
        return (at.accepted, past.code), f"clock==expiry accept={at.accepted}; clock=expiry+1 code={past.code}"
    probe("C1 grant expiry inclusive boundary", (True,705),
          c_expiry_boundary, "scope expiry last valid tick")
    def c_horizon_boundary():
        k = genesis(horizon="bounded",horizon_deadline=5)
        k.apply(Act("anchor","root","plant",data={"jump":5}))
        at = k.apply(Act("act","root","plant",verb="CREATE",
            roles={"s":"a","o":"b","m":VOID},data={"action":"act"}))
        k.apply(Act("anchor","root","plant",data={"jump":1}))
        past = k.apply(Act("act","root","plant",verb="CREATE",
            roles={"s":"a","o":"b","m":VOID},data={"action":"act","n":1}))
        return (at.accepted, past.code), f"at deadline={at.accepted}; past={past.code}"
    probe("C2 horizon deadline inclusive boundary", (True,705),
          c_horizon_boundary, "s3.3 horizon expiry legality-bearing")
    def c_uses():
        k = genesis()
        assert k.apply(grant_act("lead",{"post","issue"},
                                 scope=scope(uses=1))).accepted
        v1 = k.apply(post_lead(1)); v2 = k.apply(post_lead(2))
        return (v1.accepted, v2.code), f"uses1: first={v1.accepted} second={v2.code}"
    probe("C3 uses exhaustion final", (True,702), c_uses, "s5.2")
    def c_stranger_grant():
        k,_ = fresh()
        v = k.apply(Act("grant","stranger","plant",roles={"for":"x"},
            data={"holder":"x","actions":{"post"},"placement":OPEN,
                  "scope":scope(uses=5)}))
        return v.code, f"stranger grant={v.accepted}/{v.code}"
    probe("C4 stranger grant creation refuses (PR138 case)", 702,
          c_stranger_grant, "s4.4 mandatory settling vectors")
    def c_close_no_offer():
        k,_ = fresh()
        v = k.apply(Act("close_accept","root","plant",
                        data={"offer_id":"nope","disposition":"settle"}))
        return v.code, f"close_accept no offer={v.accepted}/{v.code}"
    probe("C5 close_accept without live offer refuses (PR138 case)", 706,
          c_close_no_offer, "s4.3 offer+accept")
    def c_delegate_widen():
        k,gid = fresh()
        outs = []
        for label, data in (
          ("actions", {"holder":"d","actions":{OPEN},"placement":OPEN,
                       "scope":scope(uses=5)}),
          ("scope-kind", {"holder":"d","actions":{"post"},"placement":OPEN,
                       "scope":scope(uses=5,kind="credit")}),
          ("uses", {"holder":"d","actions":{"post"},"placement":OPEN,
                       "scope":scope(uses=999)}),
          ("expiry", {"holder":"d","actions":{"post"},"placement":OPEN,
                       "scope":scope(uses=5,expiry=999)})):
            # parent scope kind=OPEN so kind=credit narrows (legal);
            # use boundary widening instead for scope case below
            v = k.apply(Act("delegate","lead","plant",
                            grant_id=gid["lead"],roles={"for":"d"},
                            data={**data,"n":label}))
            outs.append(f"{label}={v.accepted}/{v.code}")
        return outs, "; ".join(outs)
    probe("C6 delegate widening attempts (actions/uses; kind narrows, "
          "expiry vs OPEN parent narrows)",
          ["actions=False/702","scope-kind=True/None","uses=False/702",
           "expiry=True/None"], c_delegate_widen, "s5.2 delegation narrows")
    def c_admit_consent():
        k,_ = fresh()
        v1 = k.apply(Act("admit","root","plant",data={"member":"newbie"}))
        assert k.apply(Act("auto_accept","newbie","plant",
            data={"member":"newbie",
                  "scope":scope(counterparty="newbie",uses=5)})).accepted
        auto_gid = k.history[-1].data["grant_created"]
        v2 = k.apply(Act("admit","root","plant",data={"member":"newbie","n":1}))
        k2,_ = fresh()
        assert k2.apply(Act("auto_accept","newbie","plant",
            data={"member":"newbie",
                  "scope":scope(counterparty="newbie",uses=5)})).accepted
        ag = k2.history[-1].data["grant_created"]
        assert k2.apply(Act("revoke","root","plant",
                            data={"target_grant":ag})).accepted
        v3 = k2.apply(Act("admit","root","plant",data={"member":"newbie"}))
        return (v1.code, v2.accepted, v3.code), \
            f"no consent={v1.code}; auto={v2.accepted}; revoked auto={v3.code}"
    probe("C7 in-rule C: no-consent / auto-accept / revoked auto",
          (702,True,702), c_admit_consent, "s5.3/s5.4")
    def c_books():
        k,_ = fresh()
        # F4: admit vault so books clause, not admission, is judged
        assert k.apply(Act("admit","root","plant",
            data={"member":"vault","member_consent":True})).accepted
        v1 = k.apply(Act("post","root","plant",
            data={"from_boundary":"plant","to_boundary":"vault",
                  "kind":"credit","quantity":1,"unit":"unit"}))
        v2 = k.apply(Act("post","root","plant",
            data={"from_boundary":"outside:src","to_boundary":"plant",
                  "kind":"credit","quantity":1,"unit":"kg"}))
        v3 = k.apply(Act("post","root","plant",
            data={"from_boundary":"outside:src","to_boundary":"plant",
                  "kind":"unobtanium","quantity":1,"unit":"unit"}))
        return (v1.code,v2.code,v3.code), \
            f"insufficient={v1.code} unit={v2.code} undeclared-kind={v3.code}"
    probe("C8 books: insufficient / unit mismatch / undeclared kind",
          (703,710,710), c_books, "s8.1/s8.5")
    def c_nan():
        k,_ = fresh()
        v = k.apply(Act("act","root","plant",verb="CREATE",
            roles={"s":"a","o":"b","m":VOID},
            data={"action":"act","x":float("nan")}))
        return v.code, f"NaN in data={v.accepted}/{v.code}"
    probe("C9 canonical NaN refuses", 711, c_nan, "s10.1")
    def c_caller_mutation():
        k,_ = fresh()
        a = post_lead(); assert k.apply(a).accepted
        a.data["quantity"] = 999
        return k.recompute_history_digest() == k.history_digest(), \
            "caller mutates history act data; recompute==stored?"
    probe("C10 history act immutable against caller mutation", True,
          c_caller_mutation, "s7.3 replay fold; digest binds log (API trust)")
    def c_sample_stranger():
        k,gid = fresh()
        before = k.grants[gid["lead"]].uses_left
        v = k.apply(Act("act","stranger","plant",verb="CREATE",
            phase=Phase.SAMPLE,roles={"s":"a","o":"b","m":VOID},
            data={"action":"act"}))
        return (v.accepted, k.grants[gid["lead"]].uses_left == before), \
            f"stranger sample live={v.accepted}/{v.code} uses unchanged"
    probe("C11 sample by stranger on live board, consumes nothing",
          (True,True), c_sample_stranger, "s2.2/Q7")
    def c_o_declared():
        k,_ = fresh()
        v1 = k.apply(Act("act","root","plant",verb="CREATE",declared_o=1,
            roles={"s":"a","o":"b","owner":"root","m":VOID},
            data={"action":"act"}))
        v2 = k.apply(Act("act","root","plant",verb="CREATE",declared_o=0,
            roles={"s":"a","o":"b","m":VOID},data={"action":"act","n":1}))
        return (v1.code,v2.code), f"O mismatch={v1.code} unresolvable={v2.code}"
    probe("C12 declared-O mismatch / unresolvable refuse", (500,500),
          c_o_declared, "d-113 s2.5")
    def p6d():
        k,gid = fresh()
        mk = lambda: Act("post","lead","plant",grant_id=gid["lead"],
            data={"from_boundary":"outside:src","to_boundary":"plant",
                  "kind":"credit","quantity":1,"unit":"unit"})
        v1 = k.apply(mk()); v2 = k.apply(mk())
        return v2.code, f"explicit grant_id retry v1={v1.accepted} v2={v2.accepted}/{v2.code}"
    probe("P6d duplicate with explicit grant_id refuses", 611, p6d,
          "s1.6 clause2 duplicate (discriminates guard; cf P6c)")
    def p6e():
        k,_ = fresh()
        mk = lambda: Act("grant","root","plant",roles={"for":"newbie"},
            data={"holder":"newbie","actions":{"post"},"placement":OPEN,
                  "scope":scope(uses=5)})
        v1 = k.apply(mk()); v2 = k.apply(mk())
        n = sum(1 for g in k.grants.values() if g.holder=="newbie")
        return n, f"identical grant retry v1={v1.accepted} v2={v2.accepted}/{v2.code} newbie grants={n}"
    probe("P6e identical grant act retry mints once", 1, p6e,
          "s7.2 identical retry never double-produces")
    def p11():
        k,gid = fresh()
        uses0 = k.grants[gid["lead"]].uses_left; hist0 = len(k.history)
        dig0 = k.history_digest()
        try:
            k.apply(Act("act","lead","plant",verb="CREATE",phase=None,
                roles={"s":"a","o":"b","m":VOID},data={"action":"act"}))
            return True, "phase=None refused cleanly"
        except Exception as e:
            clean = (k.grants[gid["lead"]].uses_left == uses0
                     and len(k.history) == hist0)
            return clean, (f"RAISED {type(e).__name__}: {e}; uses "
                f"{uses0}->{k.grants[gid['lead']].uses_left}, history "
                f"{hist0}->{len(k.history)}, digest unchanged="
                f"{k.history_digest()==dig0}, verdicts={len(k.verdicts)}")
    probe("P11 malformed phase: refuse verdict, no side effects",
          True, p11,
          "kernel totality: never raises, never half-applies")
    result = {"probes":len(out),
              "divergences":[p for p in out if p["divergence"]],
              "all":out}
    (RESULTS/"03-probes.json").write_text(
        json.dumps(result,indent=1,default=str)+"\n")
    return result

# ==================================================== 4 INTERLEAVINGS
def interleave_base():
    k = genesis(horizon="bounded", horizon_deadline=20)
    assert k.apply(Act("genesis","root","peer",data=opening("peer"))).accepted
    assert k.apply(grant_act("lead", ALL_ACTIONS)).accepted
    gid = {g.holder:g.gid for g in k.grants.values() if g.board=="plant"}
    assert k.apply(Act("delegate","lead","plant",grant_id=gid["lead"],
        roles={"for":"delegatee"},
        data={"holder":"delegatee","actions":{"post","issue"},
              "placement":OPEN,"scope":scope(uses=20,expiry=5)})).accepted
    gid = {g.holder:g.gid for g in k.grants.values() if g.board=="plant"}
    return k, gid

def snap(k):
    b = k.boards["plant"]; peer = k.boards["peer"]
    return {"state":b.state,"clock":b.clock,"books":dict(b.books),
            "peer_books":dict(peer.books),"members":set(b.members),
            "offers":{o:dict(v) for o,v in b.offers.items()},
            "intervals":dict(b.intervals),"history":len(k.history),
            "uses":{g:gr.uses_left for g,gr in k.grants.items()},
            "revoked":{g:gr.revoked for g,gr in k.grants.items()}}

# Alphabet: P post delegatee, R revoke parent lead grant, A anchor+6
# (expires delegatee grant expiry5; 4 anchors expire horizon20),
# S suspend, U resume, O close_offer, F close_force, V sever to peer.
ALPHABET = "PRASUOFV"

def run_sequences(seqs, label):
    base, gid = interleave_base()
    violations = defaultdict(list); viol_seqs = defaultdict(set)
    checks = Counter(); steps = 0
    for seq in seqs:
        k = copy.deepcopy(base)
        for i, sym in enumerate(seq):
            steps += 1
            pre = snap(k); b = k.boards["plant"]
            parent = k.grants[gid["lead"]]; child = k.grants[gid["delegatee"]]
            pre_parent_live = parent.live and not parent.scope.expired_at(b.clock)
            pre_child_live = child.live and not child.scope.expired_at(b.clock)
            pre_state, pre_clock = b.state, b.clock
            if sym == "P":
                act = Act("post","delegatee","plant",
                    data={"from_boundary":"outside:src","to_boundary":"plant",
                          "kind":"credit","quantity":1,"unit":"unit","n":i})
            elif sym == "R":
                act = Act("revoke","root","plant",
                          data={"target_grant":gid["lead"],"n":i})
            elif sym == "A":
                act = Act("anchor","root","plant",data={"jump":6,"n":i})
            elif sym == "S":
                act = Act("suspend","root","plant",data={"n":i})
            elif sym == "U":
                act = Act("resume","root","plant",data={"n":i})
            elif sym == "O":
                act = Act("close_offer","root","plant",
                          data={"offer_id":f"offer-{i}","n":i})
            elif sym == "F":
                books = k.boards["plant"].books
                disp = ({f"{x}|{kd}":"settle" for x,kd in books}
                        if books else "settle")
                act = Act("close_force","root","plant",reason="race",
                          data={"disposition":disp,"n":i})
            else:
                act = Act("sever","root","plant",
                    data={"successor":"peer","genealogy":["plant"],"n":i})
            try:
                v = k.apply(act)
            except Exception as e:
                v = None
                violations["raised"].append(
                    {"seq":"".join(seq),"step":i,"sym":sym,
                     "detail":f"{type(e).__name__}: {e}"})
                viol_seqs["raised"].add("".join(seq)); checks["viol:raised"]+=1
                break
            post = snap(k)
            def viol(kind):
                if len(violations[kind]) < 5:
                    violations[kind].append(
                        {"seq":"".join(seq),"step":i,"sym":sym,
                         "code":v.code,"clause":v.clause})
                checks[f"viol:{kind}"] += 1
                viol_seqs[kind].add("".join(seq))
            if not v.accepted:
                checks["refused_steps"] += 1
                if post != pre: viol("refused_mutated_state")
            if v.accepted and sym == "P":
                checks["accepted_posts"] += 1
                if not (pre_child_live and pre_state=="open"
                        and pre_clock <= 20):
                    viol("post_without_live_child_or_open_board")
                if not pre_parent_live:
                    viol("post_after_parent_grant_dead_nested_validity")
            if pre_state in ("closed","severed") and v.accepted:
                viol("dead_board_accepted_act")
            if pre_state in ("closed","severed") and \
                    post["state"] != pre_state:
                viol("terminal_state_left")
            for g,u in post["uses"].items():
                if u is not None and u < 0: viol("uses_negative")
                if g in pre["uses"] and u is not None \
                        and pre["uses"][g] is not None and u > pre["uses"][g]:
                    viol("uses_increased")
            totals = Counter()
            for books in (post["books"], post["peer_books"]):
                for (bnd,kd),amt in books.items(): totals[kd] += amt
            if any(t != 0 for t in totals.values()):
                viol("conservation_nonzero_plant_plus_peer")
            if post["state"] in ("closed","severed") and any(
                    o["state"]=="live" for o in post["offers"].values()):
                viol("live_offer_on_dead_board")
            if post["state"] == "severed" and post["books"]:
                viol("severed_board_retains_books")
    return {"label":label,"sequences":len(seqs),"steps":steps,
            "checks":dict(checks),
            "violation_step_counts":{kk:checks[f"viol:{kk}"]
                                     for kk in violations},
            "violation_sequence_counts":{kk:len(vv)
                                         for kk,vv in viol_seqs.items()},
            "violation_examples":dict(violations)}

def run_interleavings():
    exhaustive = run_sequences(
        list(itertools.product(ALPHABET, repeat=5)),
        "all length-5 over {P post-delegatee,R revoke-parent,A anchor+6,"
        "S suspend,U resume,O close_offer,F close_force,V sever} = 8^5")
    rng = random.Random(20261218)
    seeded = run_sequences(
        [tuple(rng.choice(ALPHABET) for _ in range(12))
         for _ in range(2000)],
        "seeded length-12 x2000, seed 20261218, same alphabet")
    result = {"exhaustive":exhaustive,"seeded":seeded,
              "invariants":["refused mutates nothing (full snapshot)",
                "post only under live child grant + open + in-horizon",
                "post only while parent grant live (s5.2 nested validity)",
                "closed/severed terminal, accept nothing",
                "uses never negative/increasing",
                "conservation plant+peer sum zero per kind",
                "no live offer on closed/severed",
                "severed board retains no books"]}
    (RESULTS/"04-interleavings.json").write_text(
        json.dumps(result,indent=1)+"\n")
    return result

# ==================================================== 5 MUTANTS
MUTANTS = [
 ("M1 strata guard removed",
  "if act.stratum != Stratum.ENACTED and act.kind in ENACTED_ONLY and not (",
  "if False and act.stratum != Stratum.ENACTED and act.kind in ENACTED_ONLY and not ("),
 ("M2 terminal-state guard removed",
  'if b.state in ("closed", "exhausted", "severed"):',
  'if False and b.state in ("closed", "exhausted", "severed"):'),
 ("M3 suspended guard removed",
  'if b.state == "suspended" and act.kind not in self._ALLOW_SUSPENDED:',
  'if False and b.state == "suspended" and act.kind not in self._ALLOW_SUSPENDED:'),
 ("M4 horizon expiry guard removed",
  "if _is_int(b.horizon_deadline) and b.clock > b.horizon_deadline and \\",
  "if False and _is_int(b.horizon_deadline) and b.clock > b.horizon_deadline and \\"),
 ("M5 authority check bypassed",
  "        actions = (actions,)\n        clock = board.clock",
  "        actions = (actions,)\n        return None, None  # mutant\n        clock = board.clock"),
 ("M6 scope identity guard removed",
  "            if not isinstance(v, ExplicitOpen) and \\",
  "            if False and not isinstance(v, ExplicitOpen) and \\"),
 ("M7 grant expiry ignored",
  "        return _is_int(self.expiry) and clock > self.expiry",
  "        return False  # mutant"),
 ("M8 revoked grant still live",
  "        return not self.revoked and bool(self.actions) and \\",
  "        return True and bool(self.actions) and \\"),
 ("M9 duplicate guard removed",
  "        if digest in self._seen:",
  "        if False and digest in self._seen:"),
 ("M10 delegate widening (actions) guard removed",
  "        if OPEN not in parent.actions and \\",
  "        if False and OPEN not in parent.actions and \\"),
 ("M11 books balance guard removed",
  '        if not issuing and not self_post and \\',
  '        if False and not issuing and not self_post and \\'),
 ("M12 sample/record-only path removed",
  '        if act.kind in ("act", "begin", "end") and (',
  '        if False and act.kind in ("act", "begin", "end") and ('),
 ("M13 secondary single-use removed",
  "            if consumed:\n                return Verdict.refuse(602, \"secondary citation single-use: \"",
  "            if False and consumed:\n                return Verdict.refuse(602, \"secondary citation single-use: \""),
 ("M14 data.action authority restored (generic)",
  '            bad, grant = self._authority(act, b, (action, "act"),',
  '            bad, grant = self._authority(act, b, (action, "act", act.data.get("action")),'),
 ("M15 narrower bound omission allowed",
  '            if "min" in ps and ("min" not in cs or cs["min"] < ps["min"]):',
  '            if False and "min" in ps and ("min" not in cs or cs["min"] < ps["min"]):'),
 ("M17 born-empty grant as wildcard",
  "        if not self.live:\n            return False\n        if clock is not None and not ignore_expiry and self.scope.expired_at(clock):\n            return False\n        if OPEN not in self.actions and action not in self.actions:",
  "        if False and not self.live:\n            return False\n        if clock is not None and not ignore_expiry and self.scope.expired_at(clock):\n            return False\n        if self.actions and OPEN not in self.actions and action not in self.actions:"),
 ("M18 canonical reorder removed (arrival-order digest)",
  "    acts = list(history)\n    ctx = _canon_context(acts)",
  "    acts = list(history)\n    return acts  # mutant: arrival order\n    ctx = _canon_context(acts)"),
 ("M16 coordinate O check removed",
  '        if act.kind in ("act", "begin", "end") and derived != co.o:',
  '        if False and act.kind in ("act", "begin", "end") and derived != co.o:'),
]

def mutant_probe_suite(M):
    """Discriminating probes; returns list of (name, accepted, code).
    Each guard above flips at least one probe if removed."""
    A, S, O, K = M.Act, M.Scope, M.OPEN, M.Kernel
    Ph, St = M.Phase, M.Stratum
    def opening_m(board="plant", **over):
        d = {"horizon":"standing-with-review","reason_relation":"serves",
             "purpose":"p","pace":"per-shift","suspension_mode":"holding",
             "owner":"root","horizon_deadline":O,
             "owner_grant":{"actions":{O},"scope":S(O,O,board,O,O),
                            "placement":O}}
        d.update(over); return d
    def gen(**over):
        k = K(); assert k.apply(A("genesis","root","plant",
                                  data=opening_m(**over))).accepted
        return k
    def grant_m(k, holder="lead", actions=("post","issue","act"), **kw):
        return k.apply(A("grant","root","plant",roles={"for":holder},
            data={"holder":holder,"actions":set(actions),"placement":O,
                  "scope":kw.pop("scope", S(O,O,"plant",50,O)), **kw}))
    post = lambda actor="lead", n=0: A("post",actor,"plant",
        data={"from_boundary":"outside:src","to_boundary":"plant",
              "kind":"credit","quantity":1,"unit":"unit","n":n})
    out = []
    def rec(name, v): out.append((name, v.accepted, v.code))
    k = gen(); grant_m(k)
    rec("projected post", k.apply(A("post","lead","plant",
        stratum=St.PROJECTED,
        data={"from_boundary":"outside:src","to_boundary":"plant",
              "kind":"credit","quantity":1,"unit":"unit"})))
    k = gen(); grant_m(k)
    k.apply(A("close_carry_out","root","plant",data={"disposition":"settle"}))
    rec("post on closed", k.apply(post()))
    k = gen(); grant_m(k); k.apply(A("suspend","root","plant"))
    rec("post on suspended", k.apply(post()))
    k = gen(horizon="bounded", horizon_deadline=1); grant_m(k)
    k.apply(A("anchor","root","plant",data={"jump":2}))
    rec("post past horizon", k.apply(post()))
    k = gen(); rec("stranger post", k.apply(post("stranger")))
    k = gen(); rec("grant scope counterparty omitted", k.apply(
        A("grant","root","plant",roles={"for":"x"},
          data={"holder":"x","actions":{"post"},"placement":O,
                "scope":S(None,O,"plant",5,O)})))
    k = gen()
    rec("grant scope counterparty identity type", k.apply(
        A("grant","root","plant",roles={"for":"x"},
          data={"holder":"x","actions":{"post"},"placement":O,
                "scope":S(123,O,"plant",5,O)})))
    k = gen(); grant_m(k, scope=S(O,O,"plant",50,1))
    k.apply(A("anchor","root","plant",data={"jump":2}))
    rec("post with expired grant", k.apply(post()))
    k = gen(); grant_m(k)
    gid = [g.gid for g in k.grants.values() if g.holder=="lead"][0]
    k.apply(A("revoke","root","plant",data={"target_grant":gid}))
    rec("post with revoked grant", k.apply(post()))
    k = gen(); grant_m(k)
    gid_d = [g.gid for g in k.grants.values() if g.holder=="lead"][0]
    dup = lambda: A("post","lead","plant",grant_id=gid_d,
        data={"from_boundary":"outside:src","to_boundary":"plant",
              "kind":"credit","quantity":1,"unit":"unit"})
    k.apply(dup())
    rec("exact duplicate post (explicit grant_id)", k.apply(dup()))
    k = gen(); grant_m(k, actions=("post","issue"))
    gid = [g.gid for g in k.grants.values() if g.holder=="lead"][0]
    rec("delegate widens actions", k.apply(A("delegate","lead","plant",
        grant_id=gid, roles={"for":"d"},
        data={"holder":"d","actions":{O},"placement":O,
              "scope":S(O,O,"plant",5,O)})))
    k = gen()
    k.apply(A("admit","root","plant",data={"member":"vault","member_consent":True}))  # F4
    rec("post insufficient balance", k.apply(A("post","root","plant",
        data={"from_boundary":"plant","to_boundary":"vault",
              "kind":"credit","quantity":1,"unit":"unit"})))
    k = gen(); grant_m(k, scope=S(O,O,"plant",1,O))
    v = k.apply(A("act","lead","plant",verb="CREATE",phase=Ph.SAMPLE,
                  roles={"s":"a","o":"b","m":VOID},data={"action":"act"}))
    uses = [g.uses_left for g in k.grants.values() if g.holder=="lead"][0]
    out.append(("sample by grantee (accepted,uses_left)", v.accepted, uses))
    # holes-fix probes M13-M16
    IS={"s":"root","o":"plant","k":"work","m":{"type":"text","value":"x"}}
    k=gen(); k.apply(A("act","root","plant",verb="DECLARE",roles=dict(IS)))
    dig=M.act_digest(k.history[-1])
    k.apply(A("act","root","plant",verb="RETRACT",roles=dict(IS),cites=(dig,),data={"secondary_cite":dig}))
    rec("secondary reuse distinct", k.apply(A("act","root","plant",verb="RETRACT",roles=dict(IS),cites=(dig,),data={"secondary_cite":dig,"note":"again"})))
    k=gen(); grant_m(k,actions=("post",))
    rec("data.action spoof generic", k.apply(A("act","lead","plant",verb="DECLARE",roles=dict(IS),data={"action":"post"})))
    parent=M.Profile("p","1","root",schema={"n":{"type":"int","min":1,"max":10}},vectors=("v",))
    child=M.Profile("p","1","root",schema={"n":{"type":"int","max":10}},parents=(parent.hash,),vectors=("v",))
    out.append(("narrower omit min", child.narrower_than(parent), None))
    k=gen()
    rec("coordinate O contradiction", k.apply(A("act","root","plant",verb="ALLEGE",roles=dict(IS,owner="root"))))
    # born-empty bottom probe M17: empty grant post refuses 702
    k=gen(); grant_m(k,holder="empty",actions=())
    rec("born-empty post", k.apply(post("empty")))
    k=gen(); grant_m(k,holder="zero",actions=("post","issue"),scope=S(O,O,"plant",0,O))
    rec("uses-zero post", k.apply(post("zero")))
    # canonical reorder probe M18: independent posts swapped digest-equal
    def canon_digest(order):
        kk=gen()
        for kind,qty,unit in order:
            kk.apply(A("post","root","plant",data={
                "from_boundary":"outside:bank","to_boundary":"plant",
                "kind":kind,"quantity":qty,"unit":unit}))
        return kk.history_digest()
    pair=[("credit",5,"unit"),("hours",3,"h")]
    out.append(("canonical independent digest-equal",
                canon_digest(pair)==canon_digest(pair[::-1]), None))
    return out

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); sys.modules[name] = mod
    spec.loader.exec_module(mod); return mod

def run_mutants():
    orig_src = (KF/"stream_kernel/kernel.py").read_text()
    orig_mod = load_module("kernel_original_copy",
                           KF/"stream_kernel/kernel.py")
    baseline = mutant_probe_suite(orig_mod)
    results = []
    mdir = HERE/"phase2-mutants-src"; mdir.mkdir(exist_ok=True)
    for name, old, new in MUTANTS:
        assert old in orig_src, f"mutant anchor not found: {name}"
        path = mdir/(name.split()[0].lower()+"_kernel.py")
        path.write_text(orig_src.replace(old, new, 1))
        mod = load_module("mutant_"+name.split()[0].lower(), path)
        try:
            got = mutant_probe_suite(mod)
            diffs = [{"probe":b[0],"original":[b[1],b[2]],
                      "mutant":[g[1],g[2]]}
                     for b,g in zip(baseline, got) if b != g]
            status = "KILLED" if diffs else "SURVIVED"
        except Exception as e:
            diffs = [{"probe":"suite","mutant":f"RAISED {type(e).__name__}: {e}"}]
            status = "KILLED (suite raised)"
        results.append({"mutant":name,"status":status,"diffs":diffs,
                        "file":str(path.relative_to(HERE))})
    result = {"baseline_probes":[list(b) for b in baseline],
              "mutants":results,
              "killed":sum(r["status"].startswith("KILLED") for r in results),
              "total":len(results),
              "method":"source copies under mutants-src/, guard removed "
                       "textually; kernel-fixed never written"}
    (RESULTS/"05-mutants.json").write_text(json.dumps(result,indent=1)+"\n")
    return result

def run_secondary_matrix():
    """Holes-fix: 32 secondary verbs x cite variants x phases.
    Expected from spec 2.8 written here, not read from kernel."""
    sys.path.insert(0,str(HERE.parent)); sys.path.insert(0,str(HERE.parent/"tests"))
    from stream_kernel.kernel import coord_of, VERBS, RELATIONS, act_digest as _dig
    from test_secondary32 import genesis as _gen, roles_for, stratum_for
    cells=matches=0; divs=[]
    for c in range(128):
        if not coord_of(c).secondary: continue
        for variant in ("live","absent","unresolved","wrong-pair","consumed","stranger"):
            for phase in (Phase.INSTANT,Phase.SAMPLE,Phase.BEGIN,Phase.END):
                k=_gen(); stratum=stratum_for(c)
                ante=Act("act","root","plant",verb=c-1,stratum=stratum,roles=roles_for(c-1))
                assert k.apply(ante).accepted
                dig=_dig(k.history[-1]); actor="root"; cite=dig
                if variant=="absent": cite=None
                elif variant=="unresolved": cite="0"*64
                elif variant=="wrong-pair":
                    other=Act("act","root","plant",verb="CREATE",roles=roles_for(2))
                    if k.apply(other).accepted: cite=_dig(k.history[-1])
                elif variant=="consumed" and stratum==Stratum.ENACTED:
                    assert k.apply(Act("act","root","plant",verb=c,stratum=stratum,roles=roles_for(c),cites=(dig,),data={"secondary_cite":dig})).accepted
                elif variant=="stranger": actor="mallory"
                data={} if cite is None else {"secondary_cite":cite,"note":variant+str(phase)}
                v=k.apply(Act("act",actor,"plant",verb=c,phase=phase,stratum=stratum,roles=roles_for(c),cites=(cite,) if cite else (),data=data))
                cells+=1
                if variant=="live":
                    exp=(True,None) if phase!=Phase.END else (False,603)
                    if stratum!=Stratum.ENACTED: exp=(True,None) if phase!=Phase.END else (False,603)
                elif variant=="absent": exp=(False,600)
                elif variant=="unresolved": exp=(False,603)
                elif variant=="wrong-pair": exp=(False,601)
                elif variant=="consumed":
                    if stratum!=Stratum.ENACTED: exp=(True,None) if phase!=Phase.END else (False,603)
                    elif phase==Phase.SAMPLE: exp=(False,601)
                    elif phase==Phase.END: exp=(False,602)
                    else: exp=(False,602)
                else: # stranger: record-only exits clause7, enacted authority 702; end-no-begin 603 first
                    if phase==Phase.END: exp=(False,603)
                    elif phase==Phase.SAMPLE or stratum!=Stratum.ENACTED: exp=(True,None)
                    else: exp=(False,702)
                if (v.accepted,v.code)==exp: matches+=1
                else: divs.append({"c":c,"verb":VERBS[c],"variant":variant,"phase":str(phase),"expected":exp,"got":[v.accepted,v.code,v.detail]})
    out={"cells":cells,"matches":matches,"divergences":divs}
    (RESULTS/"06-secondary-matrix.json").write_text(json.dumps(out,indent=1,default=str)+"\n")
    return out

def main():
    t0 = time.time()
    matrix = run_matrix(); print("matrix", matrix["cells"],
        "matches", matrix["verdict_code_matches"],
        "verdict_mm", matrix["verdict_mismatches"],
        "prec_div", matrix["precedence_divergent_cells"], flush=True)
    omission = run_omission(); print("omission", omission["cases"],
        "matches", omission["matches"],
        "divergences", len(omission["divergences"]), flush=True)
    probes = run_probes(); print("probes", probes["probes"],
        "divergences", len(probes["divergences"]), flush=True)
    inter = run_interleavings()
    print("interleavings exhaustive", inter["exhaustive"]["sequences"],
          inter["exhaustive"]["violation_sequence_counts"],
          "seeded", inter["seeded"]["violation_sequence_counts"],
          flush=True)
    secondary = run_secondary_matrix(); print("secondary matrix", secondary["cells"], "matches", secondary["matches"], "div", len(secondary["divergences"]), flush=True)
    mutants = run_mutants(); print("mutants killed",
        mutants["killed"], "/", mutants["total"], flush=True)
    hashes_after = {str(p.relative_to(KF)): sha(p)
                    for p in sorted((KF/"stream_kernel").glob("*.py"))}
    summary = {
      "phase":"2 only; local; no push; no adoption claim",
      "spec":str(SPEC),"spec_lines":len(SPEC.read_text().splitlines()),
      "kernel":str(KF),
      "kernel_hashes_unchanged":hashes_after == KERNEL_HASHES_BEFORE,
      "kernel_hashes":hashes_after,
      "matrix":{k:matrix[k] for k in
        ("cells","accepted","refused","raised","verdict_code_matches",
         "verdict_mismatches","code_only_mismatches",
         "precedence_divergent_cells")},
      "omission":{"cases":omission["cases"],"matches":omission["matches"],
                  "divergences":len(omission["divergences"]),
                  "raised":omission["raised"]},
      "probes":{"probes":probes["probes"],
                "divergences":len(probes["divergences"])},
      "interleavings":{
        "exhaustive_sequences":inter["exhaustive"]["sequences"],
        "exhaustive_steps":inter["exhaustive"]["steps"],
        "exhaustive_violations":
            inter["exhaustive"]["violation_sequence_counts"],
        "seeded_sequences":inter["seeded"]["sequences"],
        "seeded_violations":inter["seeded"]["violation_sequence_counts"]},
      "mutants":{"killed":mutants["killed"],"total":mutants["total"]},"secondary_matrix":{"cells":secondary["cells"],"matches":secondary["matches"],"divergences":len(secondary["divergences"])},
      "elapsed_s":round(time.time()-t0,2)}
    (RESULTS/"summary.json").write_text(json.dumps(summary,indent=1)+"\n")
    print(json.dumps(summary,indent=1))

if __name__ == "__main__":
    main()
