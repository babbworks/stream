#!/usr/bin/env python3
"""Regenerate the state and authority map CSVs.

Curated evidence tables, not a kernel: rows state what spec v0.1c,
the native kernel, the mathematical atlas, the dataset base and the
Findings Register support on 2026-12-12. Standing is map, not spec.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def write(name, rows):
    fields = list(rows[0])
    with (ROOT / name).open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows))

# ---------------------------------------------------------------- state objects
# object_id, object, kernel_state, identity_key, fields, partitions,
# lifecycle, authority_relevance, evidence, unknown_or_gap, findings
OBJECTS = [
 ("OBJ-01","log and GENESIS","Kernel.log; roots; policy; items[1] genesis item","log identity born 1.0.s; Register index","clock label; policy hash and resolved policies; seed/kernel hash; roots; time unit; time zone","single authoritative log","created entry 1 only; roots fixed at GENESIS in native kernel","roots bypass most authority checks; policy has no kernel defaults","spec 2.3.1 13.10; kernel _genesis","root addition/removal after GENESIS not mapped; policy 700/800 guard sites absent in native kernel","FND-055 FND-060"),
 ("OBJ-02","Register and identity symbols","Kernel.register from wire; Kernel.sym {reg: Sym}","birth path pos.fact.role; Register index in log; genesis digest plus path across logs","kind Register index; owner Register index or root tuple; principal flag; kind class record/resource","single; births staged per entry/batch then committed or discarded","seed kinds 0-7; kernel properties 8-10; outside 11; issuer 12; births from 13; refused birth index consumed and late birth possible","owner and kind class drive derivation and authority; labels never decide identity","spec 3.1 3.2 13.1-13.3; kernel Sym _birth","ownership transfer transition not present; pack-item identity state only by reference","FND-055"),
 ("OBJ-03","kinds and classes","Sym rows whose kind is KIND; cls on kind symbol","Register index","class record or resource fixed at birth; owner roots for born kinds","single","seed kinds preloaded; new kind may be born with identity subject to policy","S bit derived from subject kind class","spec 13.2 13.3; atlas F/S/O census; FND-048","kind amendment/reclassification not present; class inference policy effect not fully mapped","FND-048"),
 ("OBJ-04","principals recorder actor source","Sym principal flag; Item.rec and Item.actor","Register index","owner self for principal; recorder rec; actor for else rec; reported source src","single identity space; actor/recorder per item","born as principal by role default or stated kind; known-identity check 403 second site shadowed by birth","record right to log 709; record-for grant 706; root/owner/grant authority","spec 13.2 13.7; kernel _actor _guard_rights","reach of a grant to members not stored or checked in native kernel","FND-022 FND-056"),
 ("OBJ-05","boundaries and memberships","Kernel.members {auth:{s:{boundary:pos}} obs:{...}}","subject Register index plus boundary Register index","membership position value; in m location role is not retained in membership state","auth enacted and obs reported partitions","in D0 adds; in D1 removes; begin/sample/pending do not apply membership","boundary authority for committed in; resource one-place guard 702 narrow","spec 7 13.4 13.8; kernel _entry _apply; signatures batches 1-2","same-boundary repeat and second-place non-establishing forms diverge from d-056 wording","FND-046 FND-047"),
 ("OBJ-06","property register","Kernel.reg {auth:{(s,o):m or None} obs:{...}}","subject plus object/property Register indexes","typed measure value m; kind k is in item slots not register key","auth and obs partitions","is instant/end M0 sets; D1 withdraws by setting None, key remains","subject authority when O=1 enacted; reported is accepted without subject authority in kernel path","spec 13.4 13.8; kernel _apply","withdrawn versus never-set distinction is key presence with None; undo-is dead sub-site","FND-022"),
 ("OBJ-07","books and balances","Kernel.books {auth:{(book,unit):steps} obs:{...}}","book Register index plus unit Register index","whole-step integer balance; outside and issuer books may go negative in auth","auth guarded; obs reported no balance guard","to instant/end M0 posts two legs; D1 posts exact inverse of cited transfer; sample posts nothing","source pull/cell authority; destination authority not separately checked; issuer exception","spec 8 13.4 13.8; atlas quantity sweep","outside catch-all identity collapses counterparties; obs fence is Reader/view discipline","FND-001 FND-008 FND-017"),
 ("OBJ-08","reserved holds","Kernel.reserved {(from-book,unit):steps}","from-book plus unit","reserved whole steps; pending item carries amount and parties","not partitioned by auth/obs in native kernel","pending to adds reserve; settle releases whole hold; retire pending to releases; partial settle adjust releases whole hold","available balance is auth balance minus reserved, settle adds back its hold","spec 13.5 13.8; atlas quantity and authority probes","reported pending reserve measured global and blocks enacted posting FND-051; missing k/m crash shapes","FND-021 FND-057"),
 ("OBJ-09","units and steps","Kernel.steps {unit:decimal places}; unit Sym","unit Register index","step places 0-18 declared by pack or step extra at birth; quantities whole steps","single","unit born by to k or grant unit extra; step recorded only when unit born in same fact","grant limit unit must match act unit; mixed-unit chain covers nothing","spec 6.0 8; kernel _grant_limit _min _within","unit step amendment and pack-declared step state not in native kernel map","FND-055"),
 ("OBJ-10","grants","Kernel.grants list of dicts in creation order","grant entry position pos; parent grant position","holder; over; actions; limit unit/steps or None; uses or None; valid window; granter; parent; live flag; delegated flag","single authoritative list; reported may is not partitioned in native kernel","may instant/end M0 D0 creates; D1 undo revokes live=False; amend mutates actions/limit/uses in place; expiry/exhaustion derived live check","least fixed point chain to root/owner; effective actions intersection and limit min; validity and uses gates","spec 6.1 6.2 13.4 13.7; atlas authority batches 2-3","reach extra not stored/checked; amend ignores valid/c/phase/o and resurrects exhausted; uses lattice questions","FND-023 FND-024 FND-025 FND-056"),
 ("OBJ-11","items","Kernel.items {pos:Item}","entry position; fact index not in kernel item key","c; phase; actor; rec; fact; slots; kind; state; link; target; anchor time; anchor grant","single; fact partition carried by c F bit and effect partition","kind genesis/context/bookkeeping/amend/retire/pending/inprogress/reading/establishment; state live/done/settled/undone/retired","continuation, retire, revoke, settle and undo authority read target item","spec 4 13.5 13.8; kernel Item _entry","compound entry facts overwrite items[pos], so kernel item state is last fact only although links may target pos.fact","FND-058"),
 ("OBJ-12","contexts","wire segment context table; Kernel.items context item with empty slots","segment-local context number from 0; entry position","header; role values; default mask; cadence; recorder inheritance","segment scope; definition entry posts nothing","context entry defines for current segment; refused context still takes number in spec/wire","spec needs only write right to log; native kernel context path does not call guard rights","spec 2.7.1; kernel _fact context branch","context authority and refused-context kernel state need vectors; context state lives in wire reader not Kernel fields","FND-059"),
 ("OBJ-13","time anchors and authority clock","Kernel.time; anchor Item.anchor and Item.grant","anchor entry position; clock seconds or None","anchor time; grant used; live/undone state; previous live anchor determines rewound clock","single authority clock; entry deltas do not move it","anchor sets/monotonic; mu reversal undoes and rewinds; second reversal 602; unsupported marking is Reader view","root or anchor grant; limit advance 715; reversal root or granter only","spec 6 13.7; atlas validity probes; dataset Reader anchor reversal","bind/pin reversal open d-093; unsupported recomputation not kernel state","FND-025"),
 ("OBJ-14","packs and peers","Kernel.packs list; Kernel.peers list","bind/pin order; pack hash; peer genesis digest plus chain","pack hash value; peer typed value; label pack path-to-label outside kernel","single append lists","bind appends pack; peer pin appends peer; no withdrawal transition in native kernel","root or bind grant for pack; root or record grant for peer","spec 2.3.1 14; kernel _bookkeeping","pack contents, mask defaults, label resolution and peer evidence state are Reader/wire side, not Kernel objects","FND-055"),
 ("OBJ-15","issuers","Kernel.issuers set of book Register indexes; outside kind implies issuer","book Register index","declared issuer for record-class units; outside books issuer by kind","auth balance guard exception","root issuer declaration m=1 adds, m=0 discards; outside permanent by kind","root only declares/withdraws; issuer may go below zero within class rule","spec 2.3.1 13.6; kernel _is_issuer","issuer declaration continuation/reversal only by counter-declaration; resource-unit issuer boundary needs teaching vectors","FND-055"),
 ("OBJ-16","evidence-link use","Kernel.used set of tuples","records: kind plus target pos plus book; actuates/acknowledges: kind plus target pos","once-only markers for records actuates acknowledges","single","added on accepted entry effects; anticipates and realises add no used marker","acknowledges party check; under pins grant selection separately","spec 2.9 13.5; kernel evidence links","anticipates/realises repeatability and peer-reference evidence state unprobed","FND-055"),
 ("OBJ-17","verdicts warnings refusal journal","Kernel.verdicts {pos:Verdict}; Kernel.warnings {pos:[codes]}; wire refusal control record","entry position","accepted; refusal code/reason; deference warnings 950-952; digest in refusal journal","single; refused entries take positions","verdict decided once at position; anchor reversal does not retroactively refuse; warnings after accepted effect","deference warn/reason/acknowledge policy; acknowledge pending state not represented in native kernel","spec 6.2 9 13.9; kernel submit _deference","diagnostics record persistence and deference acknowledgement pending lifecycle unmapped in kernel","FND-060"),
 ("OBJ-18","batches segments seals chain","wire control state; Kernel._batch transient deepcopy for mode 0","segment chain hash; batch open/close; entry positions","mode 0 all-or-nothing or 1 each-on-own; segment hash; chain hash; context numbering resets by segment","framing state, no authority of its own","batch commits at close mode 0 or per entry mode 1; seal closes segment; batches do not nest or cross seal","entries inside batch checked in order seeing prior births/effects","spec 2.3 2.7 2.8 4; kernel run _batch","batch refusal coupling and generated replay probes staged; multi-journal state absent","FND-029 FND-033"),
 ("OBJ-19","views and label packs","computed Reader state, never written back","log position plus identity path/Register index","labels; verdicts; unsupported marks; reported-not-owned labelling; contact/entity projections","derived auth/obs presentation must stay separated","recomputed from log; label pack replacement changes reading only","views must not leak authority or sum obs into owned balances; composition/hiding undefined","spec 14; dataset; atlas contact/entity; FND-001 FND-016","view composition hiding and computed contact judgement parked","FND-001 FND-015 FND-016"),
]
objects = [dict(zip(
 ["object_id","object","kernel_state","identity_key","fields","partitions",
  "lifecycle","authority_relevance","evidence","unknown_or_gap","findings"], r))
 for r in OBJECTS]

# ---------------------------------------------------------------- transitions
REL_EFFECT = {
 "in": ("membership add in partition", "membership remove in partition"),
 "is": ("property register set (s,o)=m", "property register withdraw (s,o)=None"),
 "may": ("grant append live", "cited grant live=False revoke"),
 "to": ("post source -q and destination +q same unit", "post exact inverse of cited transfer"),
}
REL_AUTHORITY = {
 "in": "committed: boundary authority unless root/owner; O subject rule may also apply",
 "is": "committed enacted O=1: subject authority; reported F=1 kernel accepts without subject authority",
 "may": "committed D0: granter root/owner or holds actions/limit over o; D1 revoke granter/owner/root",
 "to": "committed O=1: source cell or pull authority within quantity/unit; undo debit book owner/pull authority",
}
transitions = []
n = 0
for rel in ("in","is","may","to"):
    for phase in ("instant","begin","end","sample"):
        for M in (0,1):
            for D in (0,1):
                n += 1
                if M == 1 and D == 1:
                    pre = "no lawful cited shape in probes: no cites 600; cites pending 602; cites committed 601"
                    eff = "refused; no state effect"
                    changes = "none"
                    status = "unreachable-in-probes"
                    findings = "FND-037"
                elif M == 1:
                    pre = "pending fact; derivation and write rights still checked; most committed authority guards skipped when no link"
                    eff = ("open pending item; reserve from-book quantity" if rel == "to"
                           else "open pending item; no relation effect yet")
                    changes = "items pending" + ("; reserved += q" if rel == "to" else "")
                    status = "mapped"
                    findings = "FND-021" if rel == "to" else ""
                elif phase == "sample":
                    pre = "gauge reading; lone sample stands alone or cites begin/same act; D1 requires cited live establishment"
                    eff = "add reading item; no relation posting"
                    changes = "items reading" + ("; cited target marked undone in kernel D1 shape" if D else "")
                    status = "anomaly" if D else "mapped"
                    findings = "FND-013 FND-037" if D else "FND-013"
                elif phase == "begin":
                    pre = "opens in-progress item; D1 cites live establishment as undo shape"
                    eff = "open in-progress item; no relation effect yet"
                    changes = "items inprogress" + ("; cited target marked undone" if D else "")
                    status = "mapped-with-shape-question" if D else "mapped"
                    findings = "FND-037" if D else ""
                elif phase == "end":
                    pre = "must cite live in-progress begin with same c else 603"
                    eff = REL_EFFECT[rel][D]
                    changes = "target state done; " + REL_EFFECT[rel][D]
                    status = "mapped"
                    findings = "FND-037"
                else:
                    pre = ("must cite live establishment else 600/601/602" if D
                           else "establishing fact; optional same-act/other-side citation")
                    eff = REL_EFFECT[rel][D]
                    changes = REL_EFFECT[rel][D] + ("; target state undone" if D else "; items establishment")
                    status = "mapped"
                    findings = ""
                if rel == "to" and M == 0 and phase in ("instant","end"):
                    pre += "; posting needs o k m else 704; q>0 else 710 wire-shadowed"
                if rel == "in" and M == 0 and phase in ("instant","end") and D == 0:
                    pre += "; resource S=1 one-place guard 702 only establishing different boundary"
                transitions.append({
                    "transition_id": f"TR-{n:03d}", "kind": "relation-phase",
                    "relation": rel, "phase": phase, "M": M, "D": D,
                    "preconditions": pre, "effect": eff, "state_changes": changes,
                    "authority": REL_AUTHORITY[rel] + "; recorder write right 709 and record-for 706",
                    "refusals": "500 501 600 601 602 603 610 611 701 702 703 704 705 706 707 709 710 as applicable",
                    "evidence": "spec 13.5-13.8; kernel _entry _apply; verb signatures batches 1-3 c0-95",
                    "status": status, "findings": findings,
                })

SPECIAL = [
 ("genesis","special","is","instant",0,0,"entry 1; roots non-empty; seed matches kernel; policy complete","birth log roots policy; roots members of log","sym roots log policy members items genesis","recorder and further root facts are roots","200 210 211 212 213","spec 13.10","mapped",""),
 ("context-define","special","any","any",0,0,"context extra; fact0 header/values; segment scope","define segment context; posts nothing","wire context table; items context","spec write right only; native kernel does not guard-check context branch","123 128","spec 2.7.1; kernel _fact","gap","FND-059"),
 ("context-use","special","any","any",0,0,"named context assigned current segment; inherited header/values resolve","fact checked with context header values mask cadence recorder","no direct state beyond resulting fact","resulting fact authority as relation row","123 128","spec 2.5-2.7.1","mapped","FND-059"),
 ("anchor","bookkeeping","is","instant",0,0,"k=time; integer time; not backwards","authority clock set; anchor item live with grant","time items bookkeeping; grant uses decrement if grant used","root or anchor grant within advance limit","102 203 705 715","spec 6; kernel _bookkeeping","mapped","FND-025"),
 ("anchor-reverse","bookkeeping","is","instant",0,1,"mu cites live anchor; only bookkeeping continuation allowed","anchor undone; clock rewinds to latest live anchor or None","items anchor state time; Reader unsupported marks derived","root or granter of anchor grant; maker under grant may not","600 601 602 705","spec 6 d-092 d-093","mapped-open-bind-pin","FND-013"),
 ("bind-pack","bookkeeping","is","instant",0,0,"k=pack; pack hash value","append pack in bind order","packs items bookkeeping","root or bind grant over log","705","spec 2.3.1 14","mapped",""),
 ("peer-pin","bookkeeping","is","instant",0,0,"k=peer; peer genesis digest and chain value","append peer in pin order","peers items bookkeeping","root or record grant over log","705","spec 2.3.1","mapped","FND-033"),
 ("issuer-declare","bookkeeping","is","instant",0,0,"k=issuer; known book; m integer","m=1 add issuer; m=0 discard issuer","issuers items bookkeeping","root only","400 705","spec 2.3.1 d-090","mapped",""),
 ("grant-amend","authority","may","any",0,0,"adjust extra cites live grant; same holder s","mutate grant actions limit uses in place; children clipped by effective computation","grants items amend","narrow granter/holder/owner/root; widen holds wider rights and not holder unless root","601 705 707","spec 6.1; atlas batch3","anomaly","FND-023"),
 ("retire","continuation","any","any",0,0,"retire link to live pending/inprogress same c and subject","close item without relation effect; release pending to reserve","target retired; reserved decrement for pending to; items retire","target actor root or subject owner; write rights","600 601 602 705 706 709","spec 13.5; kernel retire branch","mapped",""),
 ("settle","continuation","any","instant/end",0,0,"cites live pending; M 1 to 0; same s/o/k; O flip iff other party; amount exact or adjust+reason","apply relation effect; release whole reserve for to","target settled; books/members/reg/grants by relation","committed authority of settling fact; used grant consumes","600 601 602 704 705 707","spec 13.5 d-086","mapped-crash-shapes","FND-021"),
 ("undo","continuation","any","instant/begin/sample",0,1,"cites live establishment; continuation bits only D/O/M with M settling only","apply inverse for instant/end; begin/sample mark target undone without relation apply","target undone; relation inverse where phase applies","relation authority plus revoke/pull special rules","600 601 602 704 705","spec 13.5; signatures phase probes","shape-question","FND-037"),
 ("evidence-records","evidence","any","any",0,0,"records link reported target to enacted same relation/class; amount same or adjust+reason","mark records target/book used once; fact effect as relation row","used set; relation state","fact authority; already-recorded 611","610 611","spec 13.5; kernel evidence","mapped",""),
 ("evidence-actuates","evidence","any","any",0,0,"actuates enacted pending/begin intent to reported outcome same relation; outcome extra","mark actuates target used once; reported fact effect partition obs","used set; obs state","reported source and write rights; subject authority depends relation/F","610 611 701","spec 13.5","mapped",""),
 ("evidence-anticipates","evidence","any","pending",1,0,"anticipates committed target; forecast M=1; model and horizon extras","open pending forecast item; no used marker","items pending","pending guards largely skipped; write rights","610","spec 13.5","unprobed-repeat","FND-055"),
 ("evidence-realises","evidence","any","settle",0,0,"realises reported target and current fact settles pending","settle effect; no used marker","target pending settled; relation state","settling authority","610","spec 13.5","unprobed-repeat","FND-055"),
 ("evidence-under","evidence","any","any",0,0,"under cites live may grant held by actor","pin authority selection to named grant; consume its uses if used","grant uses; relation state","named grant must be live and held; expired/exhausted can surface 610 with root pinned shape","610 705","spec 13.5; atlas uses probes","mapped","FND-024"),
 ("evidence-acknowledges","evidence","any","any",0,0,"acknowledges live entry; actor party by identity or holds over s/o","mark acknowledges target used once; fact effect as relation row","used set; relation state","party check; deference acknowledgement lifecycle separate warning state","610 611","spec 6.2 13.5","gap","FND-060"),
 ("compound-entry","framing","multiple","multiple",0,0,"facts checked in order seeing prior effects; one position/digest","all facts commit or entry refused; each to balances itself","all relation state; items[pos] overwritten per fact in native kernel","each fact authority; entry atomic","any fact refusal code","spec 4; kernel submit","gap","FND-058"),
 ("batch-mode-0","framing","multiple","multiple",0,0,"batch open mode0; entries checked in order on copied state","commit all at close or refuse every entry with first failing code","whole kernel state or none; verdicts per position","each entry authority in sequence","127 plus first entry refusal","spec 2.7; kernel _batch","mapped-probes-staged","FND-029"),
 ("batch-mode-1","framing","multiple","multiple",0,0,"batch open mode1; back-references allowed","each entry commits or refuses alone","state per accepted entry; verdicts","each entry authority","127 plus entry refusals","spec 2.7; kernel _batch","mapped",""),
 ("segment-seal","framing","control","none",0,0,"segment open cites previous chain; seal hash/chain match; no open batch","close segment; chain advances; context numbering scope ends","wire chain/context state","control records need no authority","121 127 201 202","spec 2.3 2.8","mapped",""),
 ("refusal-journal","framing","control","none",0,0,"refused entry position digest code","journal refusal; position consumed; births discarded indices consumed","verdicts; Register numbering; no relation effect","refusal decided once at position","journal code is recorded refusal","spec 2.3 2.8 13.3 13.9","mapped",""),
]
for i, r in enumerate(SPECIAL, start=len(transitions)+1):
    kind, relation, phase, M, D = r[1], r[2], r[3], r[4], r[5]
    transitions.append({
        "transition_id": f"TR-{i:03d}", "kind": f"{kind}:{r[0]}",
        "relation": relation, "phase": phase, "M": M, "D": D,
        "preconditions": r[6], "effect": r[7], "state_changes": r[8],
        "authority": r[9], "refusals": r[10], "evidence": r[11],
        "status": r[12], "findings": r[13],
    })

# ---------------------------------------------------------------- invariants
INV = [
 ("identity equality is birth path; labels never decide identity","identities","spec law","spec 3.1 13.1 14","held-by-construction","",""),
 ("Register numbering deterministic; refused births consume indices; late birth keeps index/kind","register","spec rule","spec 3.2 13.3 P9 P14","held-by-construction","pack/back-reference edge cases in wire vectors",""),
 ("stored F/S/O equal derived F/S/O or 500; subject absent 501","derivation","spec/kernel","spec 5 13.2; atlas census 64/64","measured","unknown-bit policy accept-unresolved marking Reader side","FND-006 FND-048"),
 ("continuation changes only D/O/M and M only pending to committed; 768 pairs local islands","continuation","law","spec 13.5; atlas batch1","measured","phase extension of symmetry/continuation not mapped","FND-009 FND-026"),
 ("end cites live begin same c; sample gauge posts nothing; instant pairs with nothing","phase","spec rule","spec 7 d-054; FND-013","partly-measured","pending begin end 603 and D1 sample undo anomaly","FND-037"),
 ("compound entry atomic; facts see prior facts; each to balances itself","compound","spec rule","spec 4; kernel submit deepcopy","held-by-construction","kernel item state last fact only","FND-058"),
 ("batch mode0 atomic at close; mode1 independent; no nesting or seal crossing","batch","spec rule","spec 2.7; kernel _batch","held-by-construction","batch refusal coupling probes staged","FND-029"),
 ("resource in one place; nothing same boundary twice","membership","spec law d-056","spec 7 13.4; signatures batch2","divergent-measured","702 narrow; same-boundary repeat accepted","FND-046"),
 ("one value per property; withdraw leaves None key","property","spec law/kernel","spec 13.4; kernel reg","measured-shape","withdrawn versus absent teaching","FND-022"),
 ("quantity legs sum zero per partition/unit including outside; reserved >=0 in sweep","quantity","law","spec 13.4; atlas 21 steps","measured","reported pending reserve leak measured FND-051","FND-017 FND-057"),
 ("auth balance not below zero except outside/issuer; available subtracts reserved","quantity guard","spec/kernel","spec 13.6; kernel 703","measured","obs partition deliberately unguarded","FND-001"),
 ("obs reported partition never summed into owned balances in views","quantity view","owner-agreed fence","FND-001 dataset README","staged","Reader design confirmation","FND-001"),
 ("grant never exceeds outlasts or out-uses granter at creation/re-grant","authority","spec law","spec 13.4 13.7; atlas chains 45/45","measured-creation","amend path bypass shapes","FND-023"),
 ("effective grant actions intersection and limit min along parent chain; mixed units cover nothing","authority","kernel model","kernel _effective _min; spec 6.0","measured","effective truncation dead site shadowed by 708","FND-022"),
 ("grant live only if live flag uses nonzero validity window contains anchor clock and parent live","authority","kernel model","kernel _grant_live; atlas validity/uses","measured","uses consumption lattice disposition","FND-024 FND-025"),
 ("children clipped to parent current rights; parent widening restores stated room","authority amend","spec rule","spec 6.1; atlas amend probes","partly-measured","third-party widen and ignored fields","FND-023"),
 ("anchor clock monotonic; grant advance limit; reversal rewinds and Reader marks unsupported","time","spec rule","spec 6 d-092; dataset Reader study","measured","bind/pin reversal d-093 open","FND-025"),
 ("context only current segment; refused context takes number and dependents refuse 123","context","spec rule","spec 2.7.1","spec-only-in-map","native kernel context authority/state vectors","FND-059"),
 ("seal and chain hashes bind segment bytes and previous chain","framing","wire rule","spec 2.8; wire fuzz","measured-wire","state hash/end-state canonical schema not affirmed","FND-055"),
 ("evidence records/actuates/acknowledges once-only markers","evidence","kernel","kernel used set; spec 13.5","held-by-construction","anticipates/realises repeatability","FND-055"),
 ("views computed never written back; labels change reading only","views","spec rule","spec 14 d-085","held-by-design","composition/hiding undefined","FND-016"),
 ("refusal decided once at position; anchor reversal marks unsupported not retroactive refusal","verdicts","spec rule","spec 6 13.9","held-by-design","diagnostics persistence","FND-060"),
 ("deference warnings 950-952 never refuse; acknowledge level keeps act pending in spec","authority process","spec rule","spec 6.2 d-075; kernel _deference","divergent-implementation","native kernel warns only, no pending acknowledgement state","FND-060"),
 ("replay tier-B contact-disconnected adjacent swaps preserve verdicts/end state on 52-vector corpus","replay","measured","atlas batch3 20/20","measured-narrow","generated corpus gaps before computed view claim","FND-028 FND-029"),
]
invariants = [{"invariant_id": f"INV-{i:02d}", "invariant": r[0], "scope": r[1],
               "basis": r[2], "evidence": r[3], "status": r[4], "gap": r[5],
               "findings": r[6]} for i, r in enumerate(INV, 1)]

# ---------------------------------------------------------------- authority
AUTH = [
 ("root standing","GENESIS roots","root in roots tuple","bypass most holds checks; members of log","705 where root-only or non-root path fails","spec 13.7 13.10","",""),
 ("record to log","recorder","root or live record grant over log; under pin cleared for guard rights","entry may be written","709","kernel _guard_rights","context branch skips guard rights","FND-059"),
 ("record for actor","recorder for actor","rec equals actor or live record grant over actor","actor is authority subject, recorder is writer","706","kernel _guard_rights","reach members not checked","FND-056"),
 ("own subject/boundary/book","actor owner","owner equals actor or actor in root tuple owner","holds returns ok without grant","705 if neither owner nor grant","kernel _holds _owns","ownership transfer absent","FND-055"),
 ("join boundary","actor over boundary o","committed in D0 root/owner or grant action c over boundary","membership add if other guards pass","702 705","kernel in guard; signatures","702 scope divergence","FND-046"),
 ("grant by root/owner","granter over o","root or owns over; parent None","append grant holder/actions/limit/uses/valid/delegated","705 707 412","spec 13.7; kernel may apply","reach not stored","FND-056"),
 ("re-grant","granter holding grant over o","live grant covers actions/limit; grant action required; uses and validity within parent","append child grant parent=used grant; parent uses carved at creation for may","705 707","atlas authority chains","multiple grant selection order creation order","FND-024"),
 ("revoke grant","granter owner root","may D1 undo cites live grant establishment","grant live=False; descendants fail parent-live check","601 602 705","kernel may undo","revoked amend 601; resurrection only exhausted not revoked","FND-023"),
 ("amend narrow","granter holder owner root","actions subset limit within uses not greater","mutate grant terms; children clipped effectively","601 705","spec 6.1; atlas amend","valid window cannot narrow by amend","FND-023"),
 ("amend widen","amender holds wider rights over o; not holder unless root","holds clip=False actions/limit; third party big grant can widen","mutate grant terms; exhausted grant can resurrect","601 707","atlas amend 24 probes","intended amend authority disposition","FND-023"),
 ("validity window","grant holder acts","non-empty valid needs anchor clock; from <= time <= until inclusive; parent live","grant live or dead derived, no state mutation","705 surface; 610 pinned under root shape","atlas validity 10 probes","anchor reversal reactivates","FND-025"),
 ("uses exhaustion","grant holder acts","uses nonzero to be live; consumption by act shape","decrement used grant; re-grant subtracts child uses at grant","705 707","atlas uses 10 probes","begin/sample double charge; record-over-log never consumed; uses0 dead","FND-024"),
 ("reach","holder direct members transitive in spec","reach extra default holder","spec covers named reach class","705 if not covered","spec 7 13.7 d-055","native kernel does not store/check reach","FND-056"),
 ("deference","actor above delegate in delegated area","authority by another route; policy warn/reason/acknowledge","accepted with warnings 950/951/952 in kernel","warnings only","spec 6.2; kernel _deference","acknowledge pending lifecycle absent kernel","FND-060"),
 ("anchor time","root or anchor grant holder","live anchor grant; advance within limit; monotonic","clock set; grant uses decrement","203 705 715","spec 6; kernel bookkeeping","no-anchor validity interaction","FND-025"),
 ("reverse anchor","root or granter of anchor grant","live anchor; mu only; maker under grant excluded","anchor undone; clock rewind; Reader unsupported","600 601 602 705","spec 6 d-092","bind/pin reversal open",""),
 ("bind pack","root or bind grant holder","holds bind over log","append pack","705","spec 2.3.1","pack content state Reader side","FND-055"),
 ("peer pin","root or record grant holder","holds record over log","append peer","705","spec 2.3.1","multi-journal evidence unbuilt","FND-033"),
 ("declare issuer","root","known book","add/discard issuer set","400 705","spec d-090","counter-declaration only",""),
 ("retire item","target actor root subject owner","live pending/inprogress same c subject","target retired; reserve released pending to","600 601 602 705","kernel retire","retire phase/M shapes beyond probes",""),
 ("pull reverse transfer","owner of debited book or pull grant","root/owner or holds pull amount/unit over destination book","inverse posting; target undone","703 705","kernel to undo","crash missing k/m settle shapes","FND-021"),
 ("under pin","actor holder of named grant","under cites live may grant held by actor","authority selection pinned; uses consumed","610","kernel evidence under","expired pinned root reads 610 not 705 shape","FND-024"),
 ("acknowledge","party to cited entry","actor equals target actor or holds over s/o; not already acknowledged","used marker; fact effect","610 611","kernel acknowledges","deference acknowledgement pending separate","FND-060"),
]
authority = [{"operation_id": f"AUTH-{i:02d}", "operation": r[0],
              "actor_standing": r[1], "checks": r[2], "effect": r[3],
              "refusals_warnings": r[4], "evidence": r[5], "gap": r[6],
              "findings": r[7]} for i, r in enumerate(AUTH, 1)]

# ---------------------------------------------------------------- refusals
SEMANTIC = {
 102:"form",200:"form",203:"state",210:"state",211:"state",212:"form",
 213:"policy",400:"form",401:"policy",403:"form",412:"form",500:"derivation",
 501:"form",600:"state/link",601:"state/link",602:"state/link",603:"state",
 610:"state/link",611:"state/link",701:"form",702:"state",703:"state",
 704:"form/state",705:"authority",706:"authority",707:"authority",
 708:"authority",709:"authority",710:"form",715:"authority"}
MEANING = {
 102:"time anchor not readable",200:"GENESIS seed mismatch with preamble/kernel",
 203:"time anchor goes backwards",210:"first entry not GENESIS or GENESIS not first",
 211:"second GENESIS",212:"GENESIS roots empty or further fact not root birth",
 213:"policy pack missing or incomplete",400:"Register identity/book not known",
 401:"birth not allowed by policy",403:"recorder absent or recorder/actor unknown",
 412:"unit step or grant limit unit missing",500:"stored F/S/O differs derived",
 501:"subject absent derivation impossible",600:"citation/undo/retire target absent",
 601:"continuation/amend/settle shape mismatch",602:"cited item not live/open or already undone/settled",
 603:"end does not cite live begin same c",610:"evidence/under link contract fails",
 611:"evidence link already used",701:"reported fact lacks src",
 702:"resource already in another place",703:"auth balance/available below zero",
 704:"relation precondition or posting roles/unit mismatch",
 705:"no authority on target",706:"no record-for grant",
 707:"exceeds held authority/attenuation",708:"authority trace step limit",
 709:"no record right to log",710:"quantity not greater than zero",
 715:"anchor advance exceeds grant limit"}
STAGE = {
 102:"bookkeeping",200:"genesis",203:"bookkeeping",210:"genesis",211:"genesis",
 212:"genesis",213:"genesis",400:"identities",401:"births/policy",403:"recorder",
 412:"quantity/grant limit",500:"derivation",501:"derivation",600:"links",
 601:"links",602:"links",603:"links",610:"evidence links",611:"evidence links",
 701:"source guard",702:"membership guard",703:"balance guard",
 704:"relation precondition",705:"authority guard",706:"record-for guard",
 707:"attenuation guard",708:"authority trace",709:"write-right guard",
 710:"quantity guard",715:"anchor guard"}
refusals = []
for code in sorted(SEMANTIC):
    findings = ""
    if code in (403,704,708,200,400): findings = "FND-022"
    if code == 710: findings = "FND-019"
    if code in (600,601,602,603): findings = (findings + " FND-037").strip()
    refusals.append({
        "code": code, "semantic_family": SEMANTIC[code],
        "hundred_family": f"{code//100}xx", "pipeline_stage": STAGE[code],
        "meaning": MEANING[code],
        "state_objects": "items grants books members reg anchors register contexts as stage names",
        "evidence": "kernel raise sites; atlas refusal inventory/probes; spec 9 and 13.6",
        "status": "reached-in-atlas-probes" if code in
            (102,200,212,400,403,501,600,603,610,704,706,708) else "kernel-site",
        "findings": findings,
    })
for code, fam, stage, meaning in [
 (110,"form","wire","preamble absent/second/bad magic/version"),
 (120,"form","wire","truncated/nonminimal varint/invalid UTF-8/non-NFC"),
 (121,"form","wire","unknown control code"),
 (122,"form","wire","reserved bit/code/mode"),
 (123,"form","header/context","no header/context or role value absent"),
 (124,"form","wire","move record carries header"),
 (125,"form/state","references","reference/link not back to existing or leaves batch"),
 (126,"form","compound","continuation not a fact"),
 (127,"state","batch/seal","batch nesting/open at seal/close without batch"),
 (128,"state","context","context number unassigned current segment"),
 (201,"state","chain","segment does not cite previous chain"),
 (202,"state","seal/chain","seal or chain mismatch"),
 (700,"policy","guards","workbook validity guard named in spec pipeline"),
 (800,"policy","guards","policy guard named in spec pipeline"),
 (950,"authority/process","deference","acted over delegate warning"),
 (951,"authority/process","deference","deference reason missing warning"),
 (952,"authority/process","deference","deference acknowledgement awaited warning"),
]:
    refusals.append({
        "code": code, "semantic_family": fam, "hundred_family": f"{code//100}xx",
        "pipeline_stage": stage, "meaning": meaning,
        "state_objects": "wire framing contexts batches seals verdicts warnings",
        "evidence": "spec 2 6.2 9 13.6 13.9",
        "status": "spec-named-no-native-kernel-raise-site" if code in (700,800) else "spec/wire",
        "findings": "FND-060" if code >= 700 else "",
    })

# ---------------------------------------------------------------- gaps
GAPS = [
 ("canonical end-state schema","state objects","conformance lists balances holds memberships registry items grants evidence steps issuers kind/owner but map has no affirmed serialization/hash schema","spec 10; native fixtures","owner/spec disposition","FND-055"),
 ("context authority/state","contexts","spec write-right and refused-context dependents versus native kernel context branch without guard rights or Kernel context table","spec 2.7.1; kernel _fact","vectors for unauthorized/refused context","FND-059"),
 ("grant reach","authority","reach holder/direct/transitive in spec, absent grant dict and holds check","spec d-055; kernel grants/_holds","probe direct/transitive reach or remove/defer","FND-056"),
 ("compound item state","items","links target pos.fact but Kernel.items keyed pos overwritten each fact","spec 4 13.5; kernel submit/_entry","compound continuation vectors and item key decision","FND-058"),
 ("deference acknowledgement lifecycle","authority process","spec acknowledge pending, kernel warnings only and no pending acknowledgement state","spec 6.2; kernel _deference","state model and vectors","FND-060"),
 ("700/800 guard sites","refusals","workbook validity and policy guards in spec order, no native kernel raise sites","spec 13.6 13.9; kernel grep","define workbook/policy refusal conditions or remove codes","FND-060"),
 ("amend authority/ignored fields","authority","third-party widen, valid/c/phase/o ignored, exhausted resurrection","atlas batch3 FND-023","owner disposition before freeze","FND-023"),
 ("uses consumption lattice","authority","begin/sample consume, pending none/settle one, record-over-log never, uses0 dead","atlas batch3 FND-024","owner disposition and regression vectors","FND-024"),
 ("crash shapes","refusals","pending settle missing k/m and absent o in instant crash instead of refusal","FND-021 FND-047","refusal-versus-crash disposition and vectors","FND-021 FND-047"),
 ("dead/shadowed sites","refusals","403 second, 704 undo-is, effective truncation, 710 wire shadow","FND-019 FND-022","document/remove/defence-in-depth decision","FND-019 FND-022"),
 ("pending reverse and sample undo","transitions","M1D1 unreachable; D1 sample marks cited undone; pending begin end 603","signatures FND-037","intended reachable/defect decision","FND-037"),
 ("resource membership scope","membership","702 narrow and same-boundary repeat against d-056","signatures FND-046","scope decision and vectors","FND-046"),
 ("reported partition authority/reserve","partitions","obs books/members/reg separated, grants/reserved/items not partitioned; reported may live global and pending reserve blocks enacted posting measured FND-051","kernel state fields; signatures batch3 FND-051","decide reported grants/reserves intended or partition them","FND-001 FND-051 FND-057"),
 ("outside identity","books","catch-all outside identity collapses counterparty provenance","atlas/dataset FND-008","split per counterparty in dataset/spec disposition","FND-008"),
 ("evidence repeatability","evidence","anticipates/realises no used marker; peer reference state evidence only","kernel used set","contract probes","FND-055"),
 ("ownership/kind/unit amendment","identities","owner kind class unit step fixed at birth; no transfer/reclassify/restep transition mapped","kernel Sym steps","decide absence is invariant or design transition","FND-055"),
 ("multi-journal peer state","peers","peer pin and peer reference exist, no multi-journal corpus or cross-log authority state","dataset FND-033","gap scenario encoder/replay","FND-033"),
 ("generated replay corpus gaps","replay","actor-disconnected anchor+validity batch coupling pending/reserve obs/auth delegated probes staged","atlas FND-029","run generated family tier-B","FND-029"),
 ("view composition/hiding","views","derived views exist, composition/hiding and computed contact judgement undefined","FND-015 FND-016","Reader design with settling tests","FND-015 FND-016"),
 ("signatures reported resource","transitions","verb signatures c96-127 undefined; transition rows relation-level not verb-level","verb-table FND-020 FND-050","stem batch 4","FND-020"),
]
gaps = [{"gap_id": f"GAP-{i:02d}", "area": r[0], "state_objects": r[1],
         "unknown_or_unprobed": r[2], "evidence": r[3], "next_check": r[4],
         "findings": r[5]} for i, r in enumerate(GAPS, 1)]

write("state-objects.csv", objects)
write("transitions.csv", transitions)
write("invariants.csv", invariants)
write("authority.csv", authority)
write("refusal-families.csv", refusals)
write("gaps.csv", gaps)
