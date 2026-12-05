#!/usr/bin/env python3
"""Rebuild the Stream research content catalog from tracked files and preservation metadata."""
from pathlib import Path
import csv,hashlib,html,json,os,subprocess

LAB=Path(__file__).resolve().parent.parent
REPO=LAB.parents[1]
ARCHIVE=REPO/'research-archive/stream-2026-12-05'
MANIFEST=ARCHIVE/'manifest.json'
REVIEW=LAB/'content-review.csv'
OUT=LAB/'content-catalog.csv'
PAGE=LAB/'CONTENT-INDEX.html'
EXT={'.md':'write-up','.html':'explainer page','.htm':'explainer page','.pdf':'document / PDF','.png':'graphic','.svg':'diagram / graphic','.jpg':'graphic','.jpeg':'graphic','.gif':'animated graphic','.webp':'graphic','.ods':'workbook','.xlsx':'workbook'}
FIELDS=['id','title','category','scope','source_ref','original_path','access_path','sha256','site_status','rights_status','attribution','reviewer','review_note']
def ident(scope,path):return hashlib.sha256((scope+'\0'+path).encode()).hexdigest()[:16]
def label(path):
 name=Path(path).stem.replace('-',' ').replace('_',' ')
 return name[:140] or Path(path).name
def main():
 review={}
 if REVIEW.exists():
  with REVIEW.open(newline='',encoding='utf8') as f:review={r['id']:r for r in csv.DictReader(f)}
 raw=subprocess.check_output(['git','ls-files','-z'],cwd=REPO).decode('utf8','surrogateescape').split('\0')
 files=[REPO/x for x in raw if x]
 meta={}
 if MANIFEST.exists():
  for x in json.loads(MANIFEST.read_text(encoding='utf8'))['files']:
   meta[str((ARCHIVE/x['file']).resolve())]=x
 records=[]
 for p in files:
  if not p.is_file() or p.is_symlink() or p.suffix.lower() not in EXT:continue
  rel=p.relative_to(REPO).as_posix()
  if p in [PAGE,LAB/'CONTENT-CATALOG.md']:continue
  local=p.relative_to(LAB).as_posix() if p.is_relative_to(LAB) else os.path.relpath(p,LAB)
  m=meta.get(str(p.resolve()),{})
  if 'research-archive/stream-2026-12-05/muse-launch-extract/' in local:continue
  if 'research-archive/stream-2026-12-05/branch-snapshots/' in local:
   scope='branch snapshot'; source=m.get('source_branch','branch snapshot'); original=m.get('source_path',local); key=source+':'+original
  elif 'research-archive/stream-2026-12-05/local-worktrees/' in local:
   scope='local recovery';source='local worktree, uncommitted';original=local.split('local-worktrees/',1)[1];key='local:'+original
  elif 'research-archive/stream-2026-12-05/original-drafts/' in local:
   scope='source draft';source='local source draft';original=m.get('source_file_name',p.name);key='draft:'+original
  elif p.is_relative_to(LAB):scope='current synthesis';source='current lab';original=local;key='lab:'+local
  else:scope='main tree';source='main tree';original=rel;key='main:'+rel
  i=ident(scope,key);choice=review.get(i,{})
  records.append({'id':i,'title':label(original),'category':EXT[p.suffix.lower()],'scope':scope,'source_ref':source,'original_path':original,'access_path':local,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'site_status':choice.get('site_status') or 'unreviewed','rights_status':choice.get('rights_status') or 'unassessed','attribution':choice.get('attribution') or 'unassessed','reviewer':choice.get('reviewer') or '', 'review_note':choice.get('review_note') or ''})
 records.sort(key=lambda x:(x['scope'],x['original_path'].lower()))
 with OUT.open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(records)
 rows=[]
 for r in records:
  esc=html.escape
  search=' '.join(r.values()).lower()
  href=esc(r['access_path'],quote=True)
  rows.append('<tr data-search="'+esc(search,quote=True)+'" data-scope="'+esc(r['scope'],quote=True)+'" data-kind="'+esc(r['category'],quote=True)+'"><td><a href="'+href+'">'+esc(r['title'])+'</a><small>'+esc(r['original_path'])+'</small></td><td>'+esc(r['category'])+'</td><td>'+esc(r['scope'])+'<small>'+esc(r['source_ref'])+'</small></td><td>'+esc(r['site_status'])+'<small>Rights: '+esc(r['rights_status'])+'</small></td></tr>')
 scopes=sorted(set(r['scope'] for r in records));kinds=sorted(set(r['category'] for r in records))
 opts=lambda xs:''.join('<option>'+html.escape(x)+'</option>' for x in xs)
 PAGE.write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Stream research content index</title><style>
:root{--ink:#18313d;--teal:#087d79;--line:#dae6e1}*{box-sizing:border-box}body{font:15px/1.5 system-ui,sans-serif;color:var(--ink);background:#f2f6f4;margin:0}header{background:#123047;color:white;padding:22px 5vw}header small{letter-spacing:.14em;color:#b8dcd6}main{max-width:1500px;margin:auto;padding:28px 5vw}h1{margin:.25em 0;font-size:clamp(27px,4vw,42px)}.notice{background:#e3f1ed;border-left:4px solid var(--teal);padding:14px 18px}.tools{display:flex;gap:10px;flex-wrap:wrap;margin:20px 0}input,select{border:1px solid #a9c3bc;border-radius:7px;background:white;padding:10px;font:inherit}input{flex:2;min-width:230px}select{flex:1;min-width:170px}.table{overflow-x:auto;background:white;border:1px solid var(--line);border-radius:8px}table{width:100%;border-collapse:collapse;min-width:700px}th{background:#e3efec;text-align:left;position:sticky;top:0}th,td{border-bottom:1px solid var(--line);padding:11px;vertical-align:top}a{color:#087d79;overflow-wrap:anywhere}small{display:block;color:#597178;overflow-wrap:anywhere}tr[hidden]{display:none}.count{font-weight:bold}@media(max-width:700px){main{padding:18px 14px}header{padding:18px 14px}.tools{display:grid}input,select{width:100%}}
</style></head><body><header><small>STREAM / RESEARCH CONTENT</small><h1>Notes, explainers and visual evidence</h1><p>A source-aware index for research, education and future publishing.</p></header><main><p class="notice">Items are indexed for discovery. A listing does not approve a design or authorize publication. Review status, rights, provenance, and link dependencies before reuse. Open this file from a repository checkout; some branch-snapshot pages require files from their original branch.</p><p><a href="CONTENT-CATALOG.md">Catalog guide</a> · <a href="content-catalog.csv">CSV inventory</a> · <a href="HANDOFF.md">Research handoff</a></p><div class="tools"><input id="query" type="search" placeholder="Search titles, paths and sources" aria-label="Search catalog"><select id="scope" aria-label="Filter source"><option value="">All sources</option>'''+opts(scopes)+'''</select><select id="kind" aria-label="Filter format"><option value="">All formats</option>'''+opts(kinds)+'''</select></div><p><span id="count" class="count">'''+str(len(records))+'''</span> items shown</p><div class="table"><table><thead><tr><th>Title / original path</th><th>Type</th><th>Source</th><th>Review</th></tr></thead><tbody>'''+''.join(rows)+'''</tbody></table></div></main><script>const q=document.getElementById('query'),s=document.getElementById('scope'),k=document.getElementById('kind'),rows=[...document.querySelectorAll('tbody tr')];function filter(){let n=0;for(const r of rows){const ok=r.dataset.search.includes(q.value.toLowerCase())&&(!s.value||r.dataset.scope===s.value)&&(!k.value||r.dataset.kind===k.value);r.hidden=!ok;if(ok)n++}document.getElementById('count').textContent=n}for(const x of [q,s,k])x.addEventListener('input',filter);</script></body></html>''',encoding='utf8')
 print('cataloged',len(records),'content items; unreviewed statuses preserved')
if __name__=='__main__':main()
