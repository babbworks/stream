#!/usr/bin/env python3
"""Build a standalone, labelled experimental Reader topology page."""
import argparse
import json
from pathlib import Path
import topology

PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reader semantic topology — experimental</title>
<style>body{font:16px/1.5 system-ui,sans-serif;max-width:1050px;margin:auto;padding:1rem;color:#222}section{border-top:1px solid #bbb;padding:1rem 0}label{display:inline-block;margin:.4rem}select,input,button{font:inherit;max-width:100%}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f3f4f6;padding:1rem}.note{background:#fff2c6;padding:1rem}h1{font-size:1.8rem}</style></head><body>
<h1>Reader semantic topology</h1>
<p class="note">Experimental, derived, disposable view. Bit neighbours are coordinate edits, not legal acts. Replay edges show only tested candidates on observed prefixes. A missing path or outgoing edge is not proof of impossibility or a dead state. Phase distance is a partial model, not complete meaning. Nothing adopted.</p>
<p id="summary"></p>
<section><h2>Position neighbourhood</h2><label>Position <select id="position"></select></label><button id="showpos">Show</button><pre id="posout"></pre></section>
<section><h2>Observed state and continuations</h2><label>Prefix state <select id="state"></select></label><button id="showstate">Show</button><pre id="stateout"></pre></section>
<section><h2>Phase model</h2><p>Eight-state phase-law model only: listed non-admissions and unreachable pairs are not full kernel refusals.</p><label>From <select id="phasefrom"></select></label><label>To <select id="phaseto"></select></label><button id="showphase">Show continuations and path</button><pre id="phaseout"></pre></section>
<section><h2>Shortest observed accepted path</h2><label>From <select id="from"></select></label><label>To <select id="to"></select></label><button id="showpath">Find</button><pre id="pathout"></pre></section>
<section><h2>Phase distance and name similarity</h2><p>Phase distance counts differing outcomes over 96 phase-law inputs and observes only M and D. It is a pseudometric: distance zero does not mean equivalent Stream semantics. Name similarity is a character comparison, not an embedding.</p><label>First <select id="a"></select></label><label>Second <select id="b"></select></label><button id="compare">Compare</button><pre id="compareout"></pre></section>
<script>
const data=__DATA__;
const get=id=>document.getElementById(id), out=(id,x)=>get(id).textContent=typeof x==='string'?x:JSON.stringify(x,null,2);
const pos=id=>{for(const p of data.positions){let o=document.createElement('option');o.value=p.position;o.textContent=p.position+' '+p.name;get(id).append(o)}};
const state=id=>{for(const n of data.state_nodes){let o=document.createElement('option');o.value=n.id;o.textContent=(n.id==='root'?'root':n.id.slice(0,12))+' — prefix '+n.prefix_entries+(n.tainted?' (unmodelled)':'');get(id).append(o)}};
['position','a','b'].forEach(pos);['state','from','to'].forEach(state);get('b').value='8';
for(const id of ['phasefrom','phaseto'])for(const n of data.phase_model.nodes){let o=document.createElement('option');o.value=n.id;o.textContent=n.id+' '+JSON.stringify(n.flags);get(id).append(o)}
out('summary', data.summary.positions+' positions; '+data.summary.vectors+' non-batch vectors; '+data.summary.observed_edges+' observed replay edges. Two atomic-batch vectors are excluded.');
get('showpos').onclick=()=>{let c=Number(get('position').value),p=data.positions[c];out('posout',{...p,observed_uses:data.observed_edges.filter(e=>e.position===c)})};
get('showstate').onclick=()=>{let id=get('state').value,n=data.state_nodes.find(x=>x.id===id),edges=data.observed_edges.filter(e=>e.source===id);out('stateout',{state:n,observed_outgoing:edges,frontier:edges.length?'Observed candidates only':'No outgoing edge observed; not proof of a dead state'})};
get('showphase').onclick=()=>{let s=get('phasefrom').value,t=get('phaseto').value,q=[[s,[]]],seen=new Set([s]),found=null;while(q.length){let [n,path]=q.shift();if(n===t){found=path;break}for(const e of data.phase_model.edges){if(e.source===n&&e.outcome==='accepted'&&!seen.has(e.target)){seen.add(e.target);q.push([e.target,path.concat([e])])}}}out('phaseout',{qualification:data.phase_model.qualification,admitted:data.phase_model.edges.filter(e=>e.source===s&&e.outcome==='accepted'),not_admitted:data.phase_model.edges.filter(e=>e.source===s&&e.outcome!=='accepted'),path:found===null?'Unreachable in phase model':found,no_non_sample_continuation:data.phase_model.no_non_sample_continuation})};
get('showpath').onclick=()=>{let s=get('from').value,t=get('to').value,q=[[s,[]]],seen=new Set([s]),found=null;while(q.length){let [n,path]=q.shift();if(n===t){found=path;break}for(const e of data.observed_edges){if(e.source===n&&e.outcome==='accepted'&&!seen.has(e.target)){seen.add(e.target);q.push([e.target,path.concat([e])])}}}out('pathout',found===null?'No observed accepted path; this does not establish unreachability.':{length:found.length,edges:found})};
get('compare').onclick=()=>{let a=Number(get('a').value),b=Number(get('b').value),key=c=>((c>>4)&1)+','+(c&1),s=data.summary.phase_signatures_by_MD,x=s[key(a)],y=s[key(b)],count=x.reduce((n,v,i)=>n+(v!==y[i]),0),v=a^b,bits=0;while(v){bits+=v&1;v>>=1}out('compareout',{a:data.positions[a].name,b:data.positions[b].name,coordinate_distance:bits,phase_distance:count,phase_inputs:x.length,name_similarity:data.name_similarity[a][b]})};
get('showpos').click();get('showstate').click();get('showphase').click();get('compare').click();
</script></body></html>'''


def render():
    data = topology.build()
    data['name_similarity'] = [[topology.name_similarity(a['name'], b['name'])
                               for b in data['positions']] for a in data['positions']]
    payload = json.dumps(data, ensure_ascii=True, separators=(',', ':')).replace('<', '\\u003c')
    return PAGE.replace('__DATA__', payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    page = render()
    if args.output:
        args.output.write_text(page, encoding='utf-8')
    elif not args.check:
        parser.error('supply --output or --check')
    assert '__DATA__' not in page and 'No outgoing edge observed' in page
    print(json.dumps({'html_bytes': len(page.encode()), 'standalone': True,
                      'output': str(args.output) if args.output else None}))


if __name__ == '__main__':
    main()
