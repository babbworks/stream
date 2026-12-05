#!/usr/bin/env python3
"""Derive a focused coordinate/enforcement audit from the confirmed compositions."""
import csv
import html
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rows = list(csv.DictReader((ROOT / 'assemble-128-compositions.csv').open(encoding='utf-8')))
uses = defaultdict(list)
for row in rows:
    if row['status'] != 'Confirmed composition' or not row['coordinate'].strip().isdigit():
        continue
    uses[int(row['coordinate'])].append(f"{row['composition_id']} / step {row['step']}: {row['component']}")

readings = {
  2: {'dimensions':'frame · sign · fact · self · is · into',
      'structural':'A framed factual property assertion by its subject owner, directed into the record.',
      'kernel':'The reader derives F/S/O and applies generic property, birth and authority rules.',
      'domain':'No built-in bundle schema or canonical full-document hash. Preparation supplies the content and ordered member list; the contract checks its hash.',
      'conformance':'B1 synthetic r3 probe accepted c2 as question identity at entry #2. This is generic property behavior; canonical bundle hashing remains domain logic.'},
  3: {'dimensions':'frame · sign · fact · self · is · out of',
      'structural':'A framed factual property relation directed out of the record; the replacement/supersession link is additional domain meaning.',
      'kernel':'The reader applies its generic undo/removal rules; it does not infer which bundle or store version supersedes which.',
      'domain':'Bind old and new hashes, preserve the old standing, and define rollback and correction separately from a claim retraction.',
      'conformance':'B1 synthetic r3 probe accepted cited c3 withdrawal at entry #7. The reader retains the property key with an undefined value; domain supersession and rollback remain separate.'},
  8: {'dimensions':'frame · sign · fact · other · in · into',
      'structural':'A framed factual membership relation to another boundary.',
      'kernel':'The reader applies generic membership and boundary-authority rules.',
      'domain':'Identify the exact question revision and snapshot hash; enforce duplicate-member policy and composition order.',
      'conformance':'B1 synthetic r3 probe accepted c8 membership at entry #6 under c12 membership grant #5. This does not test bundle duplicate/order/hash rules.'},
  10: {'dimensions':'frame · sign · fact · other · is · into',
       'structural':'A framed factual property claim concerning another-side subject.',
       'kernel':'The reader applies generic claim authority. In r3, `acknowledges` can be attached as evidence and is checked for a live target, party relationship and one-time use.',
       'domain':'For review, bind the reviewer claim to exact bytes and the decision scope. For P1, the c10 row is a tested carrier; the evidence kind itself has no coordinate.',
       'conformance':'P1 c10 carrier passed against r3 at main 0a26d6c; duplicate acknowledgement refused with 611. Q2/J1 c10 forms remain untested in r3.'},
  12: {'dimensions':'frame · sign · fact · other · may · into',
       'structural':'A framed factual permission grant directed to another holder.',
       'kernel':'The reader checks generic grant authority, target, actions and supported limits/validity.',
       'domain':'Interpret the action and bind permission to exact question/proposal/baseline/artifact hashes and one transition.',
       'conformance':'B1 synthetic r3 probe accepted c12 log-append and membership grants at entries #3 and #5. Exact Q2/J1/S1/P1 scope bindings remain domain rules.'},
  64: {'dimensions':'world · sign · fact · self · in · into',
        'structural':'A world-side factual membership report about the recorder-owned subject.',
        'kernel':'The reader requires a source for a world-side entry and stores it as an observation; it does not verify copied bytes.',
        'domain':'The worker verifies the frozen Dispatch identity and artifact hash before recording arrival. Copy/transport remains external.',
        'conformance':'P1 c64 arrival passed against r3 at main 0a26d6c; its c10 acknowledgement targeted the capture entry.'},
  72: {'dimensions':'world · sign · fact · other · in · into',
        'structural':'A world-side factual membership report concerning another boundary.',
        'kernel':'The reader requires a source for a world-side entry and treats it as a report; c72 does not enact an authoritative store write.',
        'domain':'Store Promote commits DB state and later materializes CSV/Git exports under its recovery protocol. A c72 record can report verified resulting membership; cross-store effect and atomicity remain external.',
        'conformance':'S1-shaped c72 accepted at entry #8 on r3; observed membership changed while authoritative membership stayed unchanged. No Store service integration was run.'},
  80: {'dimensions':'world · sign · possible · self · in · into',
        'structural':'A world-side possible membership, distinct from actual production membership.',
        'kernel':'The reader records a possible/pending form; it does not create an isolated writable Bay or promote production.',
        'domain':'Join owns the stage, receipt, baseline check and promotion boundary. The stage remains separate from production.',
        'conformance':'Direct r3 c80 under-grant probe is accepted as pending even when the live grant names a different boundary and omits action 80; both membership projections stay unchanged. This does not run Join commit or the baseline guard.'},
}
assert set(uses) == set(readings) - {80}, (sorted(uses), sorted(readings))
uses[80] = ['Adjacent J1 stage trace; not part of the six owner-confirmed compositions']

fields=['coordinate','dimensions','composition_uses','structural_reading','generic_kernel_boundary','domain_enforcement','current_r3_evidence']
out=ROOT/'position-enforcement-001.csv'
with out.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader()
    for c in sorted(readings):
        r=readings[c]
        w.writerow({'coordinate':f'c{c}','dimensions':r['dimensions'],
          'composition_uses':' | '.join(uses[c]),'structural_reading':r['structural'],
          'generic_kernel_boundary':r['kernel'],'domain_enforcement':r['domain'],
          'current_r3_evidence':r['conformance']})

tr=''.join('<tr><td><code>c'+str(c)+'</code><small>'+html.escape(readings[c]['dimensions'])+
  '</small></td><td>'+html.escape(' · '.join(uses[c]))+'</td><td>'+html.escape(readings[c]['structural'])+
  '</td><td>'+html.escape(readings[c]['kernel'])+'</td><td>'+html.escape(readings[c]['domain'])+
  '</td><td>'+html.escape(readings[c]['conformance'])+'</td></tr>' for c in sorted(readings))
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Coordinate and enforcement audit</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:20px max(20px,calc((100vw - 1500px)/2))}header a{color:#a7dec4}main{max-width:1550px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.callout{padding:14px;background:#fff3dc;border-left:4px solid #c47f35;margin:12px 0}.ok{background:#e7efe9;border-left-color:#34866a}table{border-collapse:collapse;background:white;min-width:1500px;width:100%;font-size:13px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec;position:sticky;top:0}small{display:block;color:#62726b;margin-top:5px;font:12px/1.4 ui-monospace,monospace}code{font:700 15px ui-monospace,monospace;color:#12675f}.scroll{overflow:auto}</style>
<header><a href="./">← Architecture map</a> · <a href="matrix.html">128-position matrix</a> · <a href="compositions.html">Confirmed compositions</a> · <a href="log-volume.html">Log volume</a> · <a href="log-topology.html">Log topology probe</a></header><main><h1>Coordinate and enforcement audit</h1>
<p class="callout">This audits the full F/S/M/O/R/D combination at every position used by the six confirmed compositions, plus c80 from the adjacent Join-stage trace (not a confirmed-composition part). Proposed English names are omitted as a selection rule. Phase remains separate. Stream's generic checks and an Assemble service's transition contract are separate layers.</p>
<div class="scroll"><table><thead><tr><th>Position and dimensions</th><th>Composition use</th><th>Structural reading</th><th>What the current reader/kernel checks</th><th>What Assemble must enforce</th><th>Evidence against current r3</th></tr></thead><tbody>'''+tr+'''</tbody></table></div>
<h2>Two distinctions that change the service design</h2>
<p class="callout ok"><b>c72 is world-side.</b> Its combination is world · sign · fact · other · in · into. It can record a sourced report that staged items became members of the owning store; it does not itself perform Store Promote's database transaction or CSV/Git materialization. Keep that real effect and its recovery contract in the owning service.</p>
<p class="callout"><b>c64 is also world-side, while c80 is possible.</b> c64 can record a sourced arrival after the worker verifies the artifact; it does not move or hash-check the bytes. c80 expresses possible membership for staging and does not change production membership. These are materially different record combinations even when their English labels are similar.</p>
<p>Current r3 probes exercise generic B1 positions c2, c12, c8 and c3, plus P1's c64 arrival and c10 acknowledgement and an S1-shaped c72 report. They do not execute Assemble Preparation, Publish or Store services. Domain hash/snapshot/review checks and external effects still require service-level evidence. This audit does not amend the owner-confirmed coordinate sequences or choose log topology.</p></main></html>'''
(ROOT.parent/'view'/'position-enforcement.html').write_text(page,encoding='utf-8')
print(f'Wrote {out} and view/position-enforcement.html ({len(readings)} positions)')
