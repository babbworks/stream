#!/usr/bin/env python3
"""Build a sourceable Assemble seam → proposed 128-position review matrix."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSITIONS = {int(r['coordinate']): r for r in csv.DictReader((ROOT / 'positions-128.csv').open(encoding='utf-8'))}
REL = {'in': 0, 'is': 1, 'may': 2, 'to': 3}
DIRECTION = {'into': 0, 'out of': 1}
for c, p in POSITIONS.items():
    encoded = (64*(p['frame_world'] == 'world') + 32*(p['sign_substance'] == 'substance') +
               16*(p['fact_possible'] == 'possible') + 8*(p['self_other'] == 'other') +
               2*REL[p['relation']] + DIRECTION[p['direction']])
    assert c == encoded, f'position {c} encodes as {encoded}, check all six header facets'

# Single positions remain candidates; confirmed multi-position readings point to the composition register.
CASES = [
 ('Q1','Question intake','Capture received source/question','candidate',64,'Preserves an observed input crossing into the record; does not create the native question identity.'),
 ('Q1','Question intake','Register native question identity','candidate',2,'Creates standing for a new identity; source bytes and identity remain distinct records.'),
 ('Q2','Question review','Inspect exact reviewed wording','candidate',106,'Inspection can assert a measured property; it does not by itself grant approval.'),
 ('Q2','Question review','Attest reviewer claim about wording','composition-part',10,'C-Q2 part 1: claim bound to the exact question content hash.'),
 ('Q2','Question review','Grant permission to select this revision','composition-part',12,'C-Q2 part 2: scope names the revision hash and permitted action.'),
 ('Q2','Question review','Approve this exact revision','composed',None,'C-Q2: ATTEST c10 + GRANT c12; revision binding is an explicit domain rule.'),
 ('B1','Freeze bundle / Dispatch','Register frozen Dispatch identity','candidate',2,'Creates a record identity; immutability and exact composition binding are additional contract constraints.'),
 ('B1','Freeze bundle / Dispatch','Replace an earlier current bundle claim','candidate',3,'Supersedes current standing while retaining history; does not itself freeze all referenced inputs.'),
 ('B1','Freeze bundle / Dispatch','Bind exact inputs by content hash','composed',None,'C-B1: CREATE c2 + ADMIT c8 per member + SUPERSEDE c3; composition hash is checked by a domain rule.'),
 ('D1','Dispatch assignment','Assign bounded work to another actor','candidate',124,'Possible assignment to another; scope, assignee acceptance and execution permission remain distinct.'),
 ('D1','Dispatch assignment','Grant scoped permission to worker','candidate',12,'Permission interval for another party; must bind action, resource, scope and validity.'),
 ('D1','Dispatch assignment','Transport Dispatch artifact','composed',None,'C-D1: CAPTURE c64 on verified arrival + records link to frozen Dispatch; movement is outside the log.'),
 ('R1','Worker return','Capture returned artifact/evidence','candidate',64,'World input enters the record boundary; capture is not truth, completeness or approval.'),
 ('R1','Worker return','Inspect artifact property / declared schema','candidate',106,'Inspection records a property claim with measurement/evidence; define verifier and hash scope.'),
 ('R1','Worker return','Attest claim attributed to worker','candidate',10,'Attribution is representable; authenticated identity and correctness need external/domain constraints.'),
 ('J1','Digest → Join','Inspect package and evidence','candidate',106,'Package review and record-level decisions must remain separate.'),
 ('J1','Digest → Join','Attest exact proposal claim','composition-part',10,'C-J1 part 1: reviewer claim binds exact proposal hash.'),
 ('J1','Digest → Join','Grant scoped permission to stage','composition-part',12,'C-J1 part 2: scope binds proposal hash and baseline hash.'),
 ('J1','Digest → Join','Reject a property claim with reason','candidate',107,'A property rejection candidate; do not treat it as blanket rejection of every digest record.'),
 ('J1','Digest → Join','Approve exact proposal against current baseline','composed',None,'C-J1: ATTEST c10 + GRANT c12 + Join commit-time baseline guard.'),
 ('S1','Join staging / promotion','Place proposed changes on trial','candidate',80,'STAGE is explicitly possible and leaves membership unchanged; this fits staging, not promotion.'),
 ('S1','Join staging / promotion','Promote staged changes into owning store','composed',None,'C-S1: GRANT c12 + JOIN c72 + SUPERSEDE c3; cross-store atomicity is a named domain protocol.'),
 ('P1','Publish / destination','Create draft output identity','candidate',2,'Creates a draft identity; artifact bytes/hash and source lineage are separate bindings.'),
 ('P1','Publish / destination','Authorize owner release','composition-part',12,'C-P1 part 1: grant is scoped to this artifact revision and destination action.'),
 ('P1','Publish / destination','Capture destination arrival','composition-part',64,'C-P1 part 2: destination records the verified arrival.'),
 ('P1','Publish / destination','Acknowledge delivery entry','composition-part',None,'C-P1 evidence kind: r3 acknowledges points to the delivery record; no coordinate assigned to the evidence kind.'),
 ('P1','Publish / destination','Deliver artifact and acknowledge receipt','composed',None,'C-P1: GRANT c12 + CAPTURE c64 + acknowledges evidence kind, with explicit effect protocol.'),
 ('X1','External retry','Recognize identical retry / reconcile uncertain result','domain-gap',None,'No position supplies the full retry contract: stable key, replay same result, conflict on changed content and remote reconciliation.'),
]

COMPOSITION={'Q2':'C-Q2','B1':'C-B1','D1':'C-D1','J1':'C-J1','S1':'C-S1','P1':'C-P1'}

fields = ['case','seam','event','assessment','composition_id','coordinate','proposed_name','frame_world','sign_substance','fact_possible','self_other','relation','direction','meaning','assemble_constraint']
out = ROOT / 'assemble-128-crosswalk.csv'
with out.open('w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
    writer.writeheader()
    for case, seam, event, assessment, coord, constraint in CASES:
        pos = POSITIONS[coord] if coord is not None else {}
        comp_id=COMPOSITION.get(case,'')
        meaning=pos.get('proposed_meaning','')
        if assessment=='composed': meaning=f'{comp_id}: see the confirmed position sequence and domain rules.'
        elif assessment=='domain-gap': meaning='No position composition supplies the full retry and reconciliation protocol.'
        writer.writerow({'case':case,'seam':seam,'event':event,'assessment':assessment,'composition_id':COMPOSITION.get(case,''),'coordinate':'' if coord is None else coord,
                         'proposed_name':pos.get('proposed_name','—'),'frame_world':pos.get('frame_world','—'),
                         'sign_substance':pos.get('sign_substance','—'),'fact_possible':pos.get('fact_possible','—'),
                         'self_other':pos.get('self_other','—'),'relation':pos.get('relation','—'),'direction':pos.get('direction','—'),
                         'meaning':meaning or 'See linked composition.' ,'assemble_constraint':constraint})

rows = list(csv.DictReader(out.open(encoding='utf-8')))
assert sum(r['assessment']=='composed' for r in rows)==6
assert sum(r['assessment']=='domain-gap' for r in rows)==1
assert all(r['composition_id'] for r in rows if r['assessment'] in ('composed','composition-part'))
body=[]
for row in rows:
    coordinate=(row['coordinate']+' '+row['proposed_name']) if row['coordinate'] else (f'<a href="compositions.html#{row["composition_id"]}">{row["composition_id"]}</a>' if row['composition_id'] else 'X1 · domain protocol')
    if row['assessment']=='domain-gap': coordinate='X1 · domain protocol'
    body.append('<tr class="'+row['assessment']+'"><td>'+row['case']+'</td><td>'+row['seam']+'</td><td>'+row['event']+'</td><td>'+row['assessment'].replace('-',' ').upper()+'</td><td>'+coordinate+'</td><td>'+ ' · '.join(row[k] or '—' for k in ('frame_world','sign_substance','fact_possible','self_other','relation','direction'))+'</td><td>'+row['meaning']+'</td><td>'+row['assemble_constraint']+'</td></tr>')
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Assemble and the 128-position matrix</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1400px)/2))}header a{color:#a7dec4}main{max-width:1500px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.scroll{overflow:auto}table{border-collapse:collapse;background:white;min-width:1300px;width:100%;font-size:13px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec;position:sticky;top:0}td:nth-child(1),td:nth-child(4){white-space:nowrap;font-weight:700}.candidate td:nth-child(4),.composition-part td:nth-child(4){color:#176b58}.composed td:nth-child(4){color:#176b58;background:#eef7f1}.domain-gap td:nth-child(4){color:#9b3c27}.dim{font-family:ui-monospace,monospace;font-size:12px}small{color:#53636a}.legend{padding:12px;background:white;border-left:4px solid #8caa99}</style><header><a href="./">← Architecture map</a> · <a href="matrix.html">128-position matrix</a> · <a href="compositions.html">Confirmed compositions</a> · <a href="join.html">Join baseline test</a> · <a href="publish-delivery.html">Publish delivery test</a> · <a href="seams.html">Seam overview</a></header><main><h1>Assemble seam events in the 128-position matrix</h1><p>This working crosswalk asks which coordinate combination or typed composition describes each Assemble event. A cell combines <code>F frame/world · S sign/substance · M fact/possible · O self/other · R in/is/may/to · D into/out of</code>; phase remains separate. The proposed verb name is a reference label only. Meaning depends on operands, definitions, frame and evidence.</p><p class="legend"><b>Candidate</b> = a single coordinate reading still being tested. <b>Confirmed composition</b> = multiple positions plus source-backed evidence/domain rules confirmed by the owner. <b>Domain gap</b> = no position composition supplies the full protocol.</p><div class="scroll"><table><thead><tr><th>Case</th><th>Assemble seam</th><th>Event being modelled</th><th>Review</th><th>Coordinate / composition</th><th>Full header (F·S·M·O·R·D)</th><th>Reference reading</th><th>Assemble constraint / domain rule</th></tr></thead><tbody>'''+''.join(body)+'''</tbody></table></div><h2>Current coverage</h2><p>Six formerly open rows now have confirmed compositions; X1 remains a domain contract gap. See the <a href="compositions.html">composition register</a> for every position, relationship and external rule.</p><p><small>Source inputs: <code>design/stream/relations-and-matrix.md</code>; the owner-confirmed analysis in <code>notes/gaps-001.md</code>; and source-attributed Assemble docs. Confirmed here means the owner confirmed the reading; no Pack is adopted or claimed to run.</small></p></main></html>'''
(ROOT.parent / 'view' / 'crosswalk.html').write_text(page, encoding='utf-8')
print(f'Wrote {out} ({len(rows)} event rows) and view/crosswalk.html')
