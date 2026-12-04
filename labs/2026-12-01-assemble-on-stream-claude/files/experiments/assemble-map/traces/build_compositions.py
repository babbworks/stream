#!/usr/bin/env python3
"""Build a matrix-composition register from the owner-confirmed gap analysis."""
import csv, html
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent
POSITIONS={int(r['coordinate']):r for r in csv.DictReader((ROOT/'positions-128.csv').open(encoding='utf-8'))}
REL={'in':0,'is':1,'may':2,'to':3}; DIRECTION={'into':0,'out of':1}
assert len(POSITIONS)==128 and set(POSITIONS)==set(range(128))
for c,p in POSITIONS.items():
 encoded=(64*(p['frame_world']=='world')+32*(p['sign_substance']=='substance')+
          16*(p['fact_possible']=='possible')+8*(p['self_other']=='other')+
          2*REL[p['relation']]+DIRECTION[p['direction']])
 assert c==encoded, f'coordinate {c} does not match its six header facets'
GROUPS=[
 ('C-Q2','Q2','Confirmed composition','Exact question approval',[
  ('1','review claim',10,'Reviewer asserts acceptance against exact question content hash.'),
  ('2','permission grant',12,'Owner grants selection permission scoped to exact revision hash and action.'),
  ('domain','revision scope',None,'A grant for revision R does not authorize R+1; this is a domain rule.')],
  'reference/make/docs/preparation-bundles.md; notes/gaps-001.md#Gap-1'),
 ('C-B1','B1','Confirmed composition','Bind Preparation Bundle members',[
  ('1','register bundle identity',2,'Composition hash is a property carried in evidence.'),
  ('2','admit each member',8,'Each exact member snapshot hash is carried in evidence.'),
  ('3','supersede changed composition',3,'Prior composition remains in history when replaced.'),
  ('domain','composition hash',None,'Composer computes hash from member snapshot hashes; reader can verify.')],
  'reference/make/docs/preparation-bundles.md; notes/gaps-001.md#Gap-2'),
 ('C-D1','D1','Confirmed composition','Receive frozen Dispatch artifact',[
  ('1','capture verified arrival',64,'Worker records the artifact after its hash matches the frozen Dispatch.'),
  ('evidence','provenance link',None,'Owner-confirmed records link cites the frozen Dispatch entry; current r3 rejects c64 + records with 610 because records requires reported→enacted polarity and c64 is F=world. The accepted acknowledges syntax is not provenance.'),
  ('domain','hash check',None,'Capture only after equality; mismatch is a rejection, not a capture.')],
  'reference/make/docs/regional-routing.md; notes/gaps-001.md#Gap-3'),
 ('C-J1','J1','Confirmed composition','Approve exact Join proposal against baseline',[
  ('1','proposal claim',10,'Reviewer attests to the exact proposal hash.'),
  ('2','scoped stage permission',12,'Grant scope names proposal hash and baseline hash.'),
  ('domain','commit guard',None,'Join checks current baseline at commit; this is service logic, not a coordinate law.')],
  'reference/make/docs/regional-routing.md; notes/gaps-001.md#Gap-4'),
 ('C-S1','S1','Confirmed composition','Promote accepted Join(s) to the owning Store (staging optional)',[
  ('1','promotion grant',12,'Owner scopes permission to the exact promotion plan, starting Store baseline, ordered Join IDs and proposal hashes; promotion ID is generated after commit.'),
  ('2','join into owning store',72,'Accepted changes become members of the owning store; MAKE can promote an accepted Join without consuming a J1 bay receipt.'),
  ('3','supersede prior production standing',3,'Old standing remains available for recovery.'),
  ('domain','cross-store protocol',None,'Atomicity across stores, receipts and draft-id mapping is a domain protocol, not a kernel guarantee.')],
  'reference/machine-plans/plans/29-store-promote-design.md; notes/gaps-001.md#Gap-5'),
 ('C-P1','P1','Confirmed composition','Release and acknowledge delivery',[
  ('1','release permission',12,'Grant scoped to the exact artifact revision and destination action.'),
  ('2','capture destination arrival',64,'Destination records arrival with source and time.'),
  ('evidence','acknowledges kind',None,'r3 evidence kind points to the delivery entry; receipt/request id stays in evidence.'),
  ('domain','effect protocol',None,'Define what counts as delivery and the required receipt; record form needs r3 reader.')],
  'Assemble Publish catalogue A-089; notes/gaps-001.md#Gap-6'),
 ('X1','X1','Domain contract gap','Retry after uncertain acknowledgement',[
  ('protocol','stable identity',None,'Same key and same content reuses the original result.'),
  ('protocol','conflict rule',None,'Same key with changed content is refused and recorded as conflict.'),
  ('protocol','remote reconciliation',None,'Lost acknowledgement requires lookup/reconciliation of provider effect; no position supplies this.')],
  'reference/make/docs/backlog/27-tracker/items.csv#A-054-A-055; notes/gaps-001.md#Gap-7'),
]

fields=['composition_id','case','status','seam','step','component','coordinate','F','S','M','O','R','D','phase','relationship_or_rule','source']
rows=[]
for cid,case,status,seam,parts,source in GROUPS:
 for step,component,c,meaning in parts:
  p=POSITIONS[c] if c is not None else {}
  rows.append({'composition_id':cid,'case':case,'status':status,'seam':seam,'step':step,'component':component,
   'coordinate':'' if c is None else c,'F':p.get('frame_world',''),'S':p.get('sign_substance',''),
   'M':p.get('fact_possible',''),'O':p.get('self_other',''),'R':p.get('relation',''),'D':p.get('direction',''),
   'phase':'separate / not assigned here','relationship_or_rule':meaning,'source':source})

out=ROOT/'assemble-128-compositions.csv'
with out.open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
assert len([g for g in GROUPS if g[2]=='Confirmed composition'])==6
assert len([g for g in GROUPS if g[2]=='Domain contract gap'])==1
assert all(r['phase']=='separate / not assigned here' for r in rows)

cards=[]
for cid,case,status,seam,parts,source in GROUPS:
 items=[]
 for step,component,c,meaning in parts:
  if c is None:
   label='<span class="coord">'+html.escape(step.upper())+'</span>'
   dims='relationship/evidence/domain rule; no position assigned'
  else:
   p=POSITIONS[c]
   label=f'<span class="coord">c={c}</span>'
   dims=' · '.join(p[k] for k in ('frame_world','sign_substance','fact_possible','self_other','relation','direction'))
  items.append(f'<tr><td>{html.escape(component)}</td><td>{label}<small>{html.escape(dims)}</small></td><td>{html.escape(meaning)}</td></tr>')
 d1_note = ('<p class="note"><b>Compatibility review required:</b> the owner-confirmed c64 + <code>records</code> relationship is refused by current r3 (610). The reader-accepted <code>acknowledges</code> form does not establish provenance and is not a substitute. The confirmed mapping remains unchanged pending owner review.</p>' if cid=='C-D1' else '')
 cls='open' if status=='Domain contract gap' else 'confirmed'
 cards.append(f'<section class="card {cls}" id="{cid}"><h2>{html.escape(cid)} · {html.escape(seam)}</h2><p class="status">{html.escape(status)} · case {html.escape(case)}</p>{d1_note}<table><thead><tr><th>Composition part</th><th>Coordinate combination</th><th>Typed relationship / domain rule</th></tr></thead><tbody>'+''.join(items)+f'</tbody></table><p class="source"><b>Sources:</b> {html.escape(source)} · <b>Phase:</b> kept separate; not assigned by this composition note.</p></section>')
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Confirmed matrix compositions for Assemble</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1200px)/2))}header a{color:#a7dec4}main{max-width:1200px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.card{background:white;border:1px solid #d8e0db;border-radius:8px;margin:18px 0;padding:16px}.confirmed{border-left:5px solid #34866a}.open{border-left:5px solid #b85f3f}.status{font-weight:700;color:#42554e}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec}.coord{font:700 16px ui-monospace,monospace;color:#12675f}small{display:block;font:12px/1.4 ui-monospace,monospace;color:#62726b;margin-top:4px}.source{font-size:12px;color:#64736c}.intro{background:#e7efe9;padding:14px;border-radius:8px}.note{margin:14px 0;padding:12px;background:#fff3dc;border-left:4px solid #c47f35}code{background:#f0f2ef;padding:2px 4px}</style>
<header><a href="./">← Architecture map</a> · <a href="matrix.html">128-position matrix</a> · <a href="crosswalk.html">Event crosswalk</a> · <a href="join.html">Join baseline test</a> · <a href="bundle-promotion.html">B1/S1 probes</a> · <a href="publish-delivery.html">Publish delivery test</a></header><main><h1>Assemble seams as matrix compositions</h1><p class="intro">The owner confirmed six typed compositions on 2026-12-02. Each combines position relationships with explicit evidence and domain rules; phase remains a separate field. X1 remains a domain protocol gap. These confirmations are not an adopted or executable Verb Pack.</p>'''+''.join(cards)+'''<p class="source">The composition analysis is preserved in <code>notes/gaps-001.md</code>. The test trace checks record forms for all seven cases; the r3 <code>acknowledges</code> behavior still needs that reader before execution can be claimed. See the <a href="publish-delivery.html">P1 release and acknowledgement test</a> for contract guard probes.</p></main></html>'''
page=page.replace('<a href="matrix.html">128-position matrix</a>', '<a href="matrix.html">128-position matrix</a> · <a href="log-volume.html">Candidate log boundaries and volume</a> · <a href="log-topology.html">Paired log topology trace</a> · <a href="r3-approval-stage.html">Q2/J1 r3 composition probe</a>')
page=page.replace('<a href="publish-delivery.html">Publish delivery test</a>', '<a href="publish-delivery.html">Publish delivery test</a> · <a href="publish-delivery-r3.html">P1 r3 acknowledgement test</a>')
page=page.replace('<a href="log-topology.html">Paired log topology trace</a>', '<a href="log-topology.html">Paired log topology trace</a> · <a href="position-enforcement.html">Coordinate/enforcement audit</a>')
page=page.replace('The test trace checks record forms for all seven cases; the r3 <code>acknowledges</code> behavior still needs that reader before execution can be claimed.', 'The test trace checks record forms for all seven cases; separate r3 probes exercise P1 acknowledgement and Q2/J1 claim/grant headers. D1 link polarity remains incompatible with r3.')
(ROOT.parent/'view'/'compositions.html').write_text(page,encoding='utf-8')
print(f'Wrote {out} and view/compositions.html ({len(rows)} composition parts)')
