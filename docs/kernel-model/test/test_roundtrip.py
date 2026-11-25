import json, sys
from collections import Counter
sys.path.insert(0, '.')
from model import encode, decode, bits
corpus = json.load(open('corpus.json'))
ok = fail = 0; hows = Counter(); labels = Counter(); defaulted = Counter(); codes = Counter(); markers = Counter()
for src, line in corpus:
    try:
        e, how, d = encode(line)
    except Exception as x:
        print('ENCODE FAIL', src, line[:90], x); fail += 1; continue
    back = decode(e)
    if back == line: ok += 1
    else:
        fail += 1; print('MISMATCH', src); print('  in ', line[:160]); print('  out', back[:160])
    hows[how] += 1; codes[f"{e['code']:#04x} {e['phase']}"] += 1
    if 'label' in e: labels[e['label']] += 1
    for k in d: defaulted[k] += 1
    for f in e['facts']:
        for m in ('_legs', '_use', '_set'):
            if m in f: markers[m] += 1
print(f'\nround trip: {ok} identical, {fail} not, of {len(corpus)}')
print('placed as:', dict(hows))
print('labels needed to recover a verb name:', dict(labels))
print('positions used:', dict(sorted(codes.items())))
print('keys that fell to the default (an `is` property named by the key):', dict(defaulted))
print('encoding markers still needed:', dict(markers))
