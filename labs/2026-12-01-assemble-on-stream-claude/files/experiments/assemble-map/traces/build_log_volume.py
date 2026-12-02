#!/usr/bin/env python3
"""Derive a service-boundary and event-count model from confirmed compositions."""
import csv
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
compositions = list(csv.DictReader((ROOT/'assemble-128-compositions.csv').open(encoding='utf-8')))
confirmed = {r['composition_id'] for r in compositions if r['status']=='Confirmed composition'}
assert confirmed == {'C-Q2','C-B1','C-D1','C-J1','C-S1','C-P1'}

rows = [
 {'id':'Q2','composition_id':'C-Q2','boundary':'MAKE Preparation / review authority',
  'events':'ATTEST c10 + GRANT c12','formula':'2 × Q','variables':'Q = accepted question revisions',
  'basis':'One exact-revision claim and one selection grant per approved question revision.',
  'confidence':'Confirmed composition; count is per revision, not per question identity.'},
 {'id':'B1','composition_id':'C-B1','boundary':'MAKE Preparation',
  'events':'CREATE c2 + ADMIT c8 per member + SUPERSEDE c3 on revision',
  'formula':'1 + ΣMᵥ + R','variables':'Mᵥ = admitted member snapshots in each bundle revision; R = substantive revisions after the first',
  'basis':'One bundle identity; member snapshot admissions are counted per revision; each replacement supersedes prior standing.',
  'confidence':'Confirmed composition; exact lifetime replay policy for unchanged members is not fixed by this count.'},
 {'id':'B1-review','composition_id':'','boundary':'MAKE Preparation / review authority',
  'events':'ATTEST c10 + GRANT c12 (candidate mapping)',
  'formula':'2 × B','variables':'B = accepted bundle revisions',
  'basis':'Current Assemble requires a separate review of each exact composition hash; c10+c12 is a candidate mapping by analogy.',
  'confidence':'Source-required decision; not one of the six owner-confirmed compositions.'},
 {'id':'D1','composition_id':'C-D1','boundary':'Worker / News Researcher arrival',
  'events':'CAPTURE c64 + records link','formula':'A','variables':'A = verified Dispatch artifact arrivals',
  'basis':'One arrival record after Dispatch identity and artifact hash verification; the copy itself is outside the log.',
  'confidence':'Owner-confirmed count, but r3 refuses c64 + records with 610. The link adds no row; the provenance relationship needs owner review before an r3-compatible count is claimed.'},
 {'id':'J1','composition_id':'C-J1','boundary':'MAKE Join / reviewer authority',
  'events':'ATTEST c10 + GRANT c12 + STAGE c80','formula':'3 × J','variables':'J = accepted proposals staged once',
  'basis':'Two approval entries and one separate possible-stage entry per matching proposal/baseline.',
  'confidence':'Owner-confirmed count; synthetic Join guard passes. r3 accepts c10/c12/c80 records but also accepts c80 under a live grant for another boundary/action; it remains pending with no membership effect. Join must enforce scope/baseline. Rework/reject paths excluded.'},
 {'id':'S1','composition_id':'C-S1','boundary':'Store owner / promotion service',
  'events':'GRANT c12 + JOIN c72 + SUPERSEDE c3','formula':'2P + ΣKₚ','variables':'P = promotions; Kₚ = membership assertions represented by JOIN for promotion p',
  'basis':'One grant and one supersede per promotion; JOIN may be one batch record or one entry per joined native record.',
  'confidence':'Owner-confirmed sequence; unit of JOIN and row-level expansion need a record schema. Plan 29 remains the source protocol.'},
 {'id':'P1','composition_id':'C-P1','boundary':'Release owner + destination',
  'events':'GRANT c12 + CAPTURE c64 + acknowledges evidence entry','formula':'3 × D','variables':'D = destination deliveries; final entry has no assigned coordinate',
  'basis':'Two positioned entries plus one acknowledgement record referring to arrival; no `to` quantity for copying.',
  'confidence':'Owner-confirmed future composition; current Publish does not deliver. r3 accepts c64 plus c10 acknowledges, refuses duplicate and non-party acknowledgements, but accepts an unverified sourced arrival; service must enforce release/destination/hash before c64. c10 is a test carrier, not a confirmed acknowledgement coordinate.'},
 {'id':'X1','composition_id':'X1','boundary':'External-effect adapter + provider',
  'events':'Domain retry/reconciliation protocol; no position assigned','formula':'not countable from the 128 table','variables':'Attempts, conflicts and provider reconciliations are not enumerated in the source contract.',
  'basis':'Stable key, same-content replay, changed-content conflict, lost-ack lookup and durable receipt.',
  'confidence':'Confirmed domain gap; excluded from coordinate totals.'},
]

fields=['id','composition_id','boundary','events','formula','variables','basis','confidence']
out=ROOT/'log-volume-001.csv'
with out.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)

table=''.join('<tr><td>'+html.escape(r['id'])+'</td><td>'+html.escape(r['boundary'])+
  '</td><td>'+html.escape(r['events'])+'</td><td><code>'+html.escape(r['formula'])+
  '</code><small>'+html.escape(r['variables'])+'</small></td><td>'+html.escape(r['basis'])+
  '</td><td>'+html.escape(r['confidence'])+'</td></tr>' for r in rows)

fixture_specs = [
 ('B1 + S1', 'bundle-promotion-001/records.jsonl', 'One bundle revision and one promotion; JOIN is represented as one batch entry.'),
 ('D1 transfer', 'dispatch-transfer-002/dispatch-transfer-records.jsonl', 'One synthetic Dispatch arrival path; transfer effects/copy rows have no coordinate.'),
 ('J1', 'join-commit-001/join-records.jsonl', 'One accepted proposal staged once.'),
 ('P1', 'publish-delivery-001/records.jsonl', 'One synthetic delivery; c10 is a harness carrier for acknowledges, not an owner-confirmed mapping.'),
]
fixture_rows=[]
for label, relpath, note in fixture_specs:
    records=[json.loads(line) for line in (ROOT/relpath).read_text(encoding='utf-8').splitlines() if line.strip()]
    positioned=sum(record.get('coordinate') is not None for record in records)
    fixture_rows.append('<tr><td>'+html.escape(label)+'</td><td>'+str(len(records))+
      '</td><td>'+str(positioned)+'</td><td>'+str(len(records)-positioned)+
      '</td><td>'+html.escape(note)+'</td></tr>')
fixture_table=''.join(fixture_rows)
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Log boundaries and record volume</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1450px)/2))}header a{color:#a7dec4}main{max-width:1500px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.note{padding:14px;background:#fff3dc;border-left:4px solid #c47f35}table{border-collapse:collapse;background:white;min-width:1250px;width:100%;font-size:13px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec;position:sticky;top:0}small{display:block;color:#66756e;margin-top:4px}code{font:13px ui-monospace,monospace;color:#12675f}.scroll{overflow:auto}.alternatives{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px}.alternatives section{background:white;border:1px solid #d8e0db;border-radius:8px;padding:14px}.muted{color:#5a6a63}</style>
<header><a href="./">← Architecture map</a> · <a href="matrix.html">128-position matrix</a> · <a href="compositions.html">Confirmed compositions</a> · <a href="position-enforcement.html">Coordinate/enforcement audit</a> · <a href="log-topology.html">Paired log topology trace</a> · <a href="publish-delivery-r3.html">P1 r3 acknowledgement test</a> · <a href="crosswalk.html">Event crosswalk</a></header><main><h1>Candidate log boundaries and record volume</h1>
<p class="note"><b>Scope:</b> count only records implied by the tested/confirmed seam compositions. These are formulas per workflow unit, not observed event totals or byte estimates. Native artifacts and existing store rows remain outside these counts.</p>
<div class="scroll"><table><thead><tr><th>Seam</th><th>Candidate writer boundary</th><th>Position/evidence sequence</th><th>Formula</th><th>Counting rule</th><th>Status and limitation</th></tr></thead><tbody>'''+table+'''</tbody></table></div>
<h2>Counts in the saved synthetic traces</h2><p>These are fixture sizes, not observations of Assemble production usage. They check that the formulas can be applied to existing seam probes; they do not establish event rates.</p><div class="scroll"><table><thead><tr><th>Fixture</th><th>Rows</th><th>With a coordinate</th><th>Without a coordinate</th><th>Scope</th></tr></thead><tbody>'''+fixture_table+'''</tbody></table></div>
<h2>Two log topologies to keep testable</h2><div class="alternatives"><section><b>One shared log</b><p>All components append to one ordered stream. It gives a straightforward global sequence and shared references. It also concentrates write coordination and access boundaries; its record count is the same sum of the formulas above.</p></section><section><b>Owner-scoped logs plus a read index</b><p>Each component/authority boundary appends its own records; links cite source log and entry IDs. A read index joins the streams without copying source events. This follows the current writer/record ownership table, while cross-log ordering and multi-store commit remain domain contracts.</p></section></div>
<h2>Worked symbolic path</h2><p>For Q reviewed questions, one bundle identity with member snapshots Mᵥ, A verified arrivals, J accepted Join stages, P promotions with Kₚ membership entries, and D deliveries, the confirmed-position rows count as <code>2Q + 1 + ΣMᵥ + R + A + 3J + 2P + ΣKₚ + 2D</code>. Add one acknowledgement evidence entry per delivery; its <code>acknowledges</code> evidence kind has no confirmed coordinate. The P1 harness carries it on c10 only as a test carrier. Treat bundle review as a separate candidate <code>+2B</code> only if its c10+c12 mapping is confirmed. X1 retries, executions, refusal records, edits to native artifacts and byte volume are not included.</p>
<p class="muted">No topology is selected here. Confirmed compositions fix relationship combinations; they do not settle log count, cross-log causal ordering, whether JOIN is one record per row, or storage for artifact bytes.</p></main></html>'''
page=page.replace('<a href="publish-delivery-r3.html">P1 r3 acknowledgement test</a>', '<a href="publish-delivery-r3.html">P1 r3 acknowledgement test</a> · <a href="r3-approval-stage.html">Q2/J1 r3 composition probe</a>')
(ROOT.parent/'view'/'log-volume.html').write_text(page,encoding='utf-8')
assert len(rows)==8
print(f'Wrote {out} and view/log-volume.html ({len(rows)} rows)')
