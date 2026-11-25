"""Books two ways over the demo log: today's rules versus flow facts alone."""
import json, sys
from decimal import Decimal
from collections import defaultdict
sys.path.insert(0, '.')
from model import encode, bits

segs = json.load(open('demo.json'))['segments']
entries = []
for i, s in enumerate(segs):
    for j, l in enumerate(s.splitlines()):
        if i == 0 and j == 0: continue
        entries.append((f"{i+1}:{j if i == 0 else j+1}", l))
D = lambda q: Decimal(q.lstrip('~'))

def superseded():
    out = {}
    for a, l in entries:
        p = json.loads(l.split(' ', 3)[3])
        if l.split(' ')[1] == 'AMEND' and 'ref' in p: out[p['ref']] = a
    return out
sup = superseded()

# A. today's rules (stream-books): explicit legs; End phase with use + pool moves pool -> activity
A = defaultdict(Decimal)
for a, l in entries:
    if a in sup: continue
    t, ty, obj, js = l.split(' ', 3); p = json.loads(js)
    for leg in p.get('legs', []):
        A[(leg.get('book', '-'), leg['a'], leg['u'])] += D(leg['q'])
    if ty.endswith(')') and 'use' in p and 'pool' in p:
        for u, q in p['use'].items():
            A[('-', p['pool'], u)] -= D(q); A[('-', p.get('account', obj), u)] += D(q)

# B. the model: every `to` fact in a fact row, not a sample, posts subject -> object. Nothing else.
B = defaultdict(Decimal); skipped = defaultdict(int)
for a, l in entries:
    if a in sup: continue
    e, _, _ = encode(l)
    b = bits(e['code'])
    for f in [dict(e['main'], **({'kind': e['main'].get('kind')} if 'kind' in e['main'] else {}))] + e['facts']:
        if f.get('rel') != 'to' or 'measure' not in f or f.get('kind') in ('basis', 'pack'): continue
        is_main = '_use' not in f and '_legs' not in f                 # modality and phase belong to the main fact only
        if is_main and b['M'] == 1: skipped['possible'] += 1; continue  # not yet: no posting
        if is_main and e['phase'] == 'sample': skipped['sample'] += 1; continue   # looking, not crossing
        q = D(f['measure'])
        if f.get('_legs') == 'leg':
            B[('-', f['subject'], f['kind'])] += q; continue
        B[('-', f['subject'], f['kind'])] -= q; B[('-', f['object'], f['kind'])] += q

clean = lambda d: {k: str(v) for k, v in sorted(d.items()) if v != 0}
print('today\'s rules :', clean(A))
print('flow facts    :', clean(B))
print('identical     :', clean(A) == clean(B))
print('not posted    :', dict(skipped), '(samples are looking, possibles are not yet)')
