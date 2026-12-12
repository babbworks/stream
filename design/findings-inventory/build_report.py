#!/usr/bin/env python3
"""Generate naming-resolutions.csv and milestone-report.pdf from milestone-report.md.
PDF: deterministic stdlib writer, Helvetica, wrapped text. Opinionated report;
recommendations are proposals, not adopted spec."""
import csv, pathlib, textwrap
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
# contested resolutions: c -> (proposed, rationale); default attempt2
OVERRIDE={16:('PREPARE','attempt1 clearer than NEST for pending enclosure'),
17:('DUE','attempt1 clearer; M1D1 unreachable, carry marked'),
48:('WAKE','attempt1 clearer than REHEARSE for operation begin-shape'),
125:('DELEGATE','attempt1 without _EVENT suffix; verb not event noun'),
117:('SELF_REVOKE','proposed; ACCESS pending reported own-access reversal, M1D1 unreachable, carry explicitly open')}
rows=list(csv.DictReader(open(ROOT/'design/verb-table/verb-table-draft.csv')))
out=[]
for r in rows:
    if r['agreement']=='agree': continue
    c=int(r['c'])
    if c in OVERRIDE: prop,why=OVERRIDE[c]
    elif r['agreement']=='attempt1_open_attempt2_labelled':
        prop,why=r['attempt2_name'],'accept attempt2; attempt1 open, no contest'
    else:
        prop,why=r['attempt2_name'],'attempt2 stronger proposal; stem-consistent'
    out.append({'c':c,'stem':r['stem'],'agreement':r['agreement'],
      'attempt1_name':r['attempt1_name'],'attempt2_name':r['attempt2_name'],
      'proposed_resolution':prop,'rationale':why,
      'status':'open-carried' if c==117 else 'proposed-at-affirmation-end'})
with open(HERE/'naming-resolutions.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
# --- PDF ---
md=(HERE/'milestone-report.md').read_text()
# append naming table text
lines=[]
for raw in md.splitlines():
    if raw.startswith('# '): lines.append(('title',raw[2:]))
    elif raw.startswith('## '): lines.append(('h',raw[3:]))
    elif raw.strip(): lines.append(('p',raw))
lines.append(('h','Appendix table — contested naming resolutions (37 + c117)'))
for r in out:
    if r['agreement']=='attempt1_open_attempt2_labelled': continue
    lines.append(('p',f"c{r['c']} {r['stem']}: {r['attempt1_name'] or '-'} vs {r['attempt2_name'] or '-'} -> {r['proposed_resolution']} ({r['rationale']})"))
lines.append(('h','Attempt1-open accepted attempt2 (41)'))
acc=[r for r in out if r['agreement']=='attempt1_open_attempt2_labelled']
lines.append(('p',', '.join(f"c{r['c']} {r['proposed_resolution']}" for r in acc)))
# layout
pages=[];page=[];y=770
def emit(kind,text):
    global y,page
    size={'title':20,'h':14,'p':10}[kind]; leading=size+5
    width=52 if kind=='title' else 68 if kind=='h' else 92
    for chunk in textwrap.wrap(text,width=width) or ['']:
        if y<60: pages.append(page);page=[];y=770
        page.append((kind,size,y,chunk));y-=leading
    y-=4
for k,t in lines: emit(k,t)
pages.append(page)
def esc(s):
    s=s.replace('—','--').replace('–','-').replace('’',"'")
    return s.replace('\\','\\\\').replace('(','\\(').replace(')','\\)').encode('latin-1','replace').decode('latin-1')
objs=[]
def obj(body): objs.append(body if isinstance(body,bytes) else body.encode('latin-1','replace'));return len(objs)
font=obj('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>')
fontb=obj('<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>')
page_ids=[]
for pg in pages:
    stream=[]
    for kind,size,yy,text in pg:
        f='F2' if kind in ('title','h') else 'F1'
        stream.append(f"BT /{f} {size} Tf 50 {yy} Td ({esc(text)}) Tj ET")
    data='\n'.join(stream).encode('latin-1','replace')
    cid=obj(b'<< /Length '+str(len(data)).encode()+b' >>\nstream\n'+data+b'\nendstream')
    page_ids.append(obj(f'<< /Type /Page /Parent PAGES /MediaBox [0 0 612 792] /Resources << /Font << /F1 {font} 0 R /F2 {fontb} 0 R >> >> /Contents {cid} 0 R >>'))
pages_id=obj('<< /Type /Pages /Kids ['+' '.join(f'{i} 0 R' for i in page_ids)+f'] /Count {len(page_ids)} >>')
# fix parent refs
objs=[o.replace(b'PAGES',str(pages_id).encode()) for o in objs]
catalog=obj(f'<< /Type /Catalog /Pages {pages_id} 0 R >>')
outpdf=bytearray(b'%PDF-1.4\n');offsets=[]
for i,body in enumerate(objs,1):
    offsets.append(len(outpdf));outpdf+=f'{i} 0 obj\n'.encode()+body+b'\nendobj\n'
xref=len(outpdf)
outpdf+=f'xref\n0 {len(objs)+1}\n0000000000 65535 f \n'.encode()
for o in offsets: outpdf+=f'{o:010d} 00000 n \n'.encode()
outpdf+=f'trailer\n<< /Size {len(objs)+1} /Root {catalog} 0 R >>\nstartxref\n{xref}\n%%EOF\n'.encode()
(HERE/'milestone-report.pdf').write_bytes(outpdf)
print('naming rows',len(out),'contested',sum(r['agreement']=='disagree' for r in out),
 'attempt1_open',len(acc),'pdf pages',len(pages),'bytes',len(outpdf))
