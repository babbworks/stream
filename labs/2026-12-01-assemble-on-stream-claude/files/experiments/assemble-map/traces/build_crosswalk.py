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

# These are candidate readings, not approved mappings. A row can identify a gap.
CASES = [
 ('Q1','Question intake','Capture received source/question','candidate',64,'Preserves an observed input crossing into the record; does not create the native question identity.'),
 ('Q1','Question intake','Register native question identity','candidate',2,'Creates standing for a new identity; source bytes and identity remain distinct records.'),
 ('Q2','Question review','Inspect exact reviewed wording','candidate',106,'Inspection can assert a measured property; it does not by itself grant approval.'),
 ('Q2','Question review','Attest reviewer claim about wording','candidate',10,'Attributed claim about another party/property; approval authority and hash scope still need a domain rule.'),
 ('Q2','Question review','Authorize approval of this exact revision','gap',None,'No candidate is accepted as the approval act until authority, revision binding and permitted effect are specified.'),
 ('B1','Freeze bundle / Dispatch','Register frozen Dispatch identity','candidate',2,'Creates a record identity; immutability and exact composition binding are additional contract constraints.'),
 ('B1','Freeze bundle / Dispatch','Replace an earlier current bundle claim','candidate',3,'Supersedes current standing while retaining history; does not itself freeze all referenced inputs.'),
 ('B1','Freeze bundle / Dispatch','Bind exact inputs by content hash','gap',None,'The table flags BIND at c6 as a quantity-reading collision; do not silently use it for hash binding.'),
 ('D1','Dispatch assignment','Assign bounded work to another actor','candidate',124,'Possible assignment to another; scope, assignee acceptance and execution permission remain distinct.'),
 ('D1','Dispatch assignment','Grant scoped permission to worker','candidate',12,'Permission interval for another party; must bind action, resource, scope and validity.'),
 ('D1','Dispatch assignment','Transport Dispatch artifact','gap',None,'SEND c79 is explicitly quantity-specific in this naming pass; artifact transport needs a justified typed composition.'),
 ('R1','Worker return','Capture returned artifact/evidence','candidate',64,'World input enters the record boundary; capture is not truth, completeness or approval.'),
 ('R1','Worker return','Inspect artifact property / declared schema','candidate',106,'Inspection records a property claim with measurement/evidence; define verifier and hash scope.'),
 ('R1','Worker return','Attest claim attributed to worker','candidate',10,'Attribution is representable; authenticated identity and correctness need external/domain constraints.'),
 ('J1','Digest → Join','Inspect package and evidence','candidate',106,'Package review and record-level decisions must remain separate.'),
 ('J1','Digest → Join','Attest exact proposal claim','candidate',10,'Could record an attributed claim; does not itself authorize mutation.'),
 ('J1','Digest → Join','Reject a property claim with reason','candidate',107,'A property rejection candidate; do not treat it as blanket rejection of every digest record.'),
 ('J1','Digest → Join','Approve exact proposal against current baseline','gap',None,'Neither ACCEPT candidate is a generic approval: c6 and c110 are quantity-taking readings. Atomic baseline guard is also required.'),
 ('S1','Join staging / promotion','Place proposed changes on trial','candidate',80,'STAGE is explicitly possible and leaves membership unchanged; this fits staging, not promotion.'),
 ('S1','Join staging / promotion','Promote staged changes into owning store','gap',None,'No selected candidate cleanly expresses authorized production promotion plus exact writes and recovery.'),
 ('P1','Publish / destination','Create draft output identity','candidate',2,'Creates a draft identity; artifact bytes/hash and source lineage are separate bindings.'),
 ('P1','Publish / destination','Authorize owner release','candidate',12,'Only if the grant is scoped to this artifact/revision and release action; authority remains a domain contract.'),
 ('P1','Publish / destination','Deliver artifact and acknowledge receipt','gap',None,'SEND/ACCEPT candidates are quantity-specific; delivery and acknowledgement require typed semantics and retained receipts.'),
 ('X1','External retry','Recognize identical retry / reconcile uncertain result','gap',None,'No verb name alone supplies idempotency, remote effect identity, lost-ack recovery or changed-payload conflict handling.'),
]

fields = ['case','seam','event','assessment','coordinate','proposed_name','frame_world','sign_substance','fact_possible','self_other','relation','direction','meaning','assemble_constraint']
out = ROOT / 'assemble-128-crosswalk.csv'
with out.open('w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    for case, seam, event, assessment, coord, constraint in CASES:
        pos = POSITIONS[coord] if coord is not None else {}
        writer.writerow({'case':case,'seam':seam,'event':event,'assessment':assessment,'coordinate':'' if coord is None else coord,
                         'proposed_name':pos.get('proposed_name','—'),'frame_world':pos.get('frame_world','—'),
                         'sign_substance':pos.get('sign_substance','—'),'fact_possible':pos.get('fact_possible','—'),
                         'self_other':pos.get('self_other','—'),'relation':pos.get('relation','—'),'direction':pos.get('direction','—'),
                         'meaning':pos.get('proposed_meaning','No selected position.'),'assemble_constraint':constraint})

rows = list(csv.DictReader(out.open(encoding='utf-8')))
body=[]
for row in rows:
    body.append('<tr class="'+row['assessment']+'"><td>'+row['case']+'</td><td>'+row['seam']+'</td><td>'+row['event']+'</td><td>'+row['assessment'].upper()+'</td><td>'+(row['coordinate'] or '—')+' '+row['proposed_name']+'</td><td>'+ ' · '.join(row[k] for k in ('frame_world','sign_substance','fact_possible','self_other','relation','direction'))+'</td><td>'+row['meaning']+'</td><td>'+row['assemble_constraint']+'</td></tr>')
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Assemble and the 128-position matrix</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1400px)/2))}header a{color:#a7dec4}main{max-width:1500px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.scroll{overflow:auto}table{border-collapse:collapse;background:white;min-width:1300px;width:100%;font-size:13px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec;position:sticky;top:0}td:nth-child(1),td:nth-child(4){white-space:nowrap;font-weight:700}.candidate td:nth-child(4){color:#176b58}.gap td:nth-child(4){color:#9b3c27}.dim{font-family:ui-monospace,monospace;font-size:12px}small{color:#53636a} .legend{padding:12px;background:white;border-left:4px solid #8caa99}</style><header><a href="./">← Architecture map</a> · <a href="matrix.html">128-position matrix</a> · <a href="join.html">Join baseline test</a> · <a href="seams.html">Seam overview</a></header><main><h1>Assemble seam events in the 128-position matrix</h1><p>This working crosswalk asks which coordinate combination could describe each Assemble event. A cell combines <code>F frame/world · S sign/substance · M fact/possible · O self/other · R in/is/may/to · D into/out of</code>; phase remains separate. The proposed verb name is a reference label only. Meaning depends on the operands, definitions, frame and evidence, so each candidate still needs a typed-record test.</p><p class="legend"><b>Candidate</b> = a coordinate combination to test with typed records and constraints. <b>Gap</b> = no coordinate has been assigned to this event in this pass. Neither status approves a Verb Pack or changes Stream.</p><div class="scroll"><table><thead><tr><th>Case</th><th>Assemble seam</th><th>Event being modelled</th><th>Review</th><th>Coordinate (name reference)</th><th>Full header (F·S·M·O·R·D)</th><th>Position table's proposed reading</th><th>Assemble constraint / unresolved rule</th></tr></thead><tbody>'''+''.join(body)+'''</tbody></table></div><h2>What this suggests to test next</h2><p>The model needs typed compositions at the seams: question identity plus captured source; exact revision plus review authority; frozen Dispatch plus scoped assignment/grant; returned evidence plus inspection/attestation; proposal plus baseline-bound decision; stage plus separately authorized promotion; draft plus release, delivery and receipt. The gap rows are deliberate test targets.</p><p><small>Sources: <code>design/stream/relations-and-matrix.md</code> for the candidate relation questions; the proposed coordinate table and source-attributed Assemble seam descriptions in the lab notes. Candidate judgments are analysis, not Assemble source claims.</small></p></main></html>'''
(ROOT.parent / 'view' / 'crosswalk.html').write_text(page, encoding='utf-8')
print(f'Wrote {out} ({len(rows)} event rows) and view/crosswalk.html')
