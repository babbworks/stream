"""Write the lab's d-113 comparison table and proposed declared break."""
import csv, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import o_controls as c
HERE=Path(__file__).resolve().parent
rows=[]
def add(label, r):
    p=r['prototype']; v=r['v01c']; expected=r['expected_O']; stored=r['stored_O']
    if expected is None:
        comparison='unresolved: '+r.get('expected_note',r.get('expected',''))
    elif p['rule']=='2.3':
        comparison='O guard agrees' if stored!=expected else 'O guard contradicts proposed O'
    elif p['accepted']:
        comparison='O guard agrees' if stored==expected else 'O guard contradicts proposed O'
    else:
        comparison='O guard passed; later '+str(p['rule'])+' refusal' if stored==expected else 'contradiction: mismatched O reached later guard'
    rows.append([label,stored,expected if expected is not None else 'unresolved',p['accepted'],p['clause'],p['rule'],p['reason'],v['accepted'],v['code'],v['reason'],comparison])
for owner in ('self','other'):
 for benef in ('self','other'):
  for recip in ('self','other'):
   for O in (0,1): add(f'grant owner={owner}; for={benef}; recipient={recip}',c.trial(owner,benef,recip,O))
for relation in ('to','is','in','note'):
 for target in ('self','other'):
  for O in (0,1): add(f'{relation} target-owner={target}',c.control(relation,target,O))
for a,b in (('self','other'),('other','self')):
 for O in (0,1): add(f'in member={a}; boundary={b}',c.mixed_in(a,b,O))
for O in (0,1): add('grant unknown for',c.unnamed(O))
with (HERE/'o-control-results.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['vector','stored_O','d113_expected_O','prototype_accepted','prototype_clause','prototype_rule','prototype_reason','v01c_accepted','v01c_code','v01c_reason','comparison']);w.writerows(rows)
with (HERE/'o-declared-break.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['id','baseline','candidate','rule','counterexample','status','limits']);w.writerow(['O-D113-01','v0.1c and PR128 derive O from subject ownership relative to acting principal','gen-spec-2 proposes O from relation-specific beneficiary relative to genesis owner','d-113; gen-spec-2 2.5','grant owner=self, for=self, recipient=other: O0 refused 500; O1 accepted by both old kernels','proposed declared break; not implemented or adopted','explicit for tested; missing for semantics, mixed in boundary/member, and non-O authority require separate disposition'])
print(f'{len(rows)} rows written; declared break O-D113-01')
