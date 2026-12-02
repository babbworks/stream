#!/usr/bin/env python3
"""Render the 128-position coordinate grid; verb names are reference annotations only."""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
positions = {int(r['coordinate']): r for r in csv.DictReader((ROOT/'positions-128.csv').open(encoding='utf-8'))}
events = defaultdict(list)
for r in csv.DictReader((ROOT/'assemble-128-crosswalk.csv').open(encoding='utf-8')):
    if r['coordinate']:
        events[int(r['coordinate'])].append(r)
for r in csv.DictReader((ROOT/'assemble-128-compositions.csv').open(encoding='utf-8')):
    if r['coordinate']:
        events[int(r['coordinate'])].append({'case':r['composition_id'],'event':r['component'],
                                             'composition_id':r['composition_id'],'step':r['step']})
assert len(positions)==128 and set(positions)==set(range(128))

relations = [('in','membership: where is it?'),('is','property: what is it?'),('may','permission: is it allowed?'),('to','quantity/effect: what crosses?')]
rows=[]
for F in ('frame','world'):
 for S in ('sign','substance'):
  for M in ('fact','possible'):
   for O in ('self','other'):
    cells=[]
    for R, question in relations:
     for D in ('into','out of'):
      c=next(c for c,p in positions.items() if p['frame_world']==F and p['sign_substance']==S and p['fact_possible']==M and p['self_other']==O and p['relation']==R and p['direction']==D)
      p=positions[c]
      tags=''.join((f'<a class="event composed" href="compositions.html#{e["composition_id"]}">{e["composition_id"]}: {e.get("step",e["event"])}</a>' if e.get('composition_id') else '<span class="event">'+e['case']+': '+e['event']+'</span>') for e in events[c]) or '<span class="none">No Assemble event assigned in this pass</span>'
      label=f'{F} · {S} · {M} · {O} · {R} · {D}'
      cells.append(f'<td class="cell" title="{label}. Proposed name reference: {p["proposed_name"]}."><b>c={c}</b><small>{R} / {D}</small><em>{p["proposed_name"]}</em>{tags}</td>')
    rows.append('<tr><th>'+F+' · '+S+' · '+M+' · '+O+'</th>'+''.join(cells)+'</tr>')

head=''.join(f'<th colspan="2"><abbr title="{q}">{r}</abbr><small>{q}</small></th>' for r,q in relations)
directions=''.join('<th>into</th><th>out of</th>' for _ in relations)
html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Assemble and the 128-position matrix</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:14px/1.45 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1400px)/2))}header a{color:#a7dec4}main{max-width:1500px;margin:auto;padding:22px}h1,h2{font-family:Georgia,serif}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;min-width:1350px;background:white}th,td{border:1px solid #d5ddd7;padding:7px;vertical-align:top}thead th{background:#e3ece6}thead tr:nth-child(2) th{font-size:11px;color:#52635c}.rowhead{min-width:190px;background:#f0f4f0;text-align:left}.cell{min-width:130px}.cell b{font-size:15px;color:#12675f}.cell small{display:block;color:#65736c}.cell em{display:block;font-size:11px;color:#8b958f;font-style:normal}.event{display:block;margin-top:5px;padding:3px 4px;background:#def1e6;border-radius:3px;font-size:11px}.event.composed{background:#d7e6ff;color:#254d82;text-decoration:none}.none{display:block;margin-top:5px;color:#bdc2be;font-size:10px}.guide{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px}.guide p{margin:4px 0;padding:10px;background:white;border-left:3px solid #7ca28d}code{background:#e9eee9;padding:2px 4px}</style><header><a href="./">← Architecture map</a> · <a href="compositions.html">Confirmed compositions</a> · <a href="preparation.html">Question/bundle test</a> · <a href="authorization.html">Assignment/permission test</a> · <a href="transfer.html">Frozen transfer test</a> · <a href="join.html">Join baseline test</a> · <a href="seams.html">Seam overview</a> · <a href="crosswalk.html">Event details</a> · <a href="positions.html">Proposed names (reference)</a></header><main><h1>Assemble against the 128-position matrix</h1><p>The primary object here is the coordinate combination, not its proposed verb label. Each cell combines F, S, M, O, R and D; phase remains separate. Green annotations show Assemble events provisionally placed at that coordinate. Empty cells mean this pass has not placed an Assemble event there, not that the position is invalid.</p><section class="guide"><p><b>F</b>: frame = about the record; world = about the work.</p><p><b>S</b>: sign = a record of something; substance = the thing itself.</p><p><b>M</b>: fact or possible. This is distinct from <code>may</code>.</p><p><b>O</b>: self or another party.</p><p><b>R</b>: <code>in</code> membership; <code>is</code> property; <code>may</code> permission; <code>to</code> quantity/effect.</p><p><b>D</b>: into or out of. Direction is not automatically reversal.</p></section><h2>All 128 combinations</h2><div class="scroll"><table><thead><tr><th rowspan="2" class="rowhead">F · S · M · O tuple</th>'''+head+'''</tr><tr>'''+directions+'''</tr></thead><tbody>'''+''.join(rows)+'''</tbody></table></div><h2>Reading the grid</h2><p>For a given Assemble event, decide what kind of thing the operands are, whether the statement concerns the record or the work, whether it is actual or possible, whose side is involved, what relation is being asserted, and which way it points. Then test the resulting cell against concrete records and constraints. The proposed name is shown faintly only as a lookup aid; it does not establish the interpretation.</p><p>Relation descriptions are the candidate questions in <code>design/stream/relations-and-matrix.md</code>. The coordinate interpretation is from <code>labs/2026-11-30-primitives-verbs-lineage-muse/files/docs/stream-128-positions/stream-128-positions.md</code>. Both are design inquiries; operands, definitions, frame and evidence still determine meaning.</p></main></html>'''
(ROOT.parent/'view'/'matrix.html').write_text(html,encoding='utf-8')
assert html.count('class="cell"') == 128
print('Wrote view/matrix.html with 128 cells and',sum(map(len,events.values())),'event annotations')
