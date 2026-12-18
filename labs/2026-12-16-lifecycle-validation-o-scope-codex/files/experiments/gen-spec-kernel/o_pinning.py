"""O pinning exploratory twins; compare prototype and v0.1c without changing either."""
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import gen_kernel as gk
import vectors_new as vn

def own_book_grant(O):
    s=vn.Scn('O-own-book','grant over own book',['d-113'])
    p=s.principal('delegate')
    book,unit,_=s.fund()
    s.add('ok','root grants delegate pull over root-owned book',vn.cell(0,0,0,2,0,O),'sok',
          {'s':{'reg':p},'o':{'reg':book},'k':['pull']})
    k=gk.GenKernel()
    verdicts=[k.submit(e) for e in s.entries]
    legacy=vn.run_v01c(s.entries)
    v=verdicts[-1]
    return {'O':O,'prototype': 'not modelled' if not v.modelled else ('accepted' if v.accepted else 'refused'),
            'rule':v.rule,'reason':v.reason,'v01c': 'accepted' if legacy[-1][0] else f'refused {legacy[-1][1]}', 'v01c_reason':legacy[-1][2]}
if __name__ == '__main__': print(json.dumps([own_book_grant(0),own_book_grant(1)],indent=2))
