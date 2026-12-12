"""Initial independent v0.1c native-kernel probes; output every verdict and owners."""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'kernel/v0.1c/bridge'))
import v01b_bridge as bridge

rows = [json.loads(x) for x in (ROOT / 'kernel/v0.1c/vectors/kernel-v0.1c-step3.jsonl').read_text().splitlines()]
base = next(x for x in rows if x['id'] == 'KU01')
genesis, fund, grant_record, grant_book, transfer, _ = copy.deepcopy(base['lines'])

def run(name, lines):
    v = copy.deepcopy(base)
    v['lines'] = [copy.deepcopy(genesis)] + copy.deepcopy(lines)
    v.pop('state', None)
    _, w, verdicts, k = bridge.native(v)
    print(json.dumps({'case': name, 'verdicts': verdicts, 'paths': w.paths,
                      'owners': {str(i): str(s.owner) for i, s in k.sym.items() if s.owner is not None}, 'properties': repr(k.reg['auth'])}, sort_keys=True))
    if name in ('p-owned-book-root-records-for', 'p-owned-book-alice-granted'):
        assert all(v['accept'] for v in verdicts.values()), verdicts
        assert not bridge.native_state_problems({'state': {'owners': {'book:p': 'actor:p'}}}, w, k)
    if name == 'p-owned-book-alice-not-granted':
        assert verdicts[3].get('code') == 706 and not verdicts[3]['accept'], verdicts
    if name.startswith('corresponding-records'):
        assert all(verdicts[i]['accept'] for i in range(1, 6)), verdicts
        assert verdicts[7]['accept'] == name.endswith('-1') and verdicts[8].get('code') == 705, verdicts
        idx = lambda n: k.register.index(w.paths[n])
        prop = idx('thing:status')
        expected = 'event-40' if name.endswith('-1') else 'initial'
        assert k.reg['auth'][(idx('thing:alice-record'), prop)] == {'str': expected}
        assert k.reg['auth'][(idx('thing:bob-record'), prop)] == {'str': 'initial'}
        assert not bridge.native_state_problems({'state': {'owners': {'thing:alice-record': 'actor:alice', 'thing:bob-record': 'actor:bob'}}}, w, k)
    if name == 'two-records-own-actors':
        assert all(v['accept'] for v in verdicts.values()), verdicts
        idx = lambda n: k.register.index(w.paths[n])
        prop = idx('thing:status')
        for target in ('thing:alice-record', 'thing:bob-record'):
            assert k.reg['auth'][(idx(target), prop)] == {'str': 'event-40'}
    if name == 'shared-book-baseline':
        assert all(v['accept'] for v in verdicts.values()), verdicts
        assert not bridge.native_state_problems({'state': {'books': {'book:ops/EUR': '460.00'}}}, w, k)

# A known accepted transfer, observed once; two views would read the same state.
run('shared-book-baseline', [fund, grant_record, grant_book, transfer])

# Subject book is born in an is fact; root recorder acts for new P.
p_birth = {'D': 0, 'M': 0, 'R': 'is', 'k': 'text', 'm': 'undertaking', 'o': 'thing:label',
           'phase': 'instant', 'rec': 'actor:owner', 'for': 'actor:p', 's': 'book:p',
           'stored': {'F': 0, 'O': 0, 'S': 0}}
run('p-owned-book-root-records-for', [p_birth])

# P's record-for grant to Alice, issued by root; Alice then tries the same P-actor birth.
p_grant = {'D': 0, 'M': 0, 'R': 'may', 'k': ['record'], 'm': None, 'o': 'actor:p',
           'phase': 'instant', 'rec': 'actor:owner', 's': 'actor:alice',
           'stored': {'F': 0, 'O': 1, 'S': 0}}
p_alice = copy.deepcopy(p_birth)
p_alice['rec'] = 'actor:alice'
run('p-owned-book-alice-granted', [grant_record, p_grant, p_alice])
run('p-owned-book-alice-not-granted', [grant_record, p_alice])

# Separately owned record subjects, both principals allowed to write to the log.
grant_bob = copy.deepcopy(grant_record)
grant_bob['s'] = 'actor:bob'
def mark(subject, rec, value, other=0):
    return {'D': 0, 'M': 0, 'R': 'is', 'k': 'text', 'm': value, 'o': 'thing:status',
            'phase': 'instant', 'rec': rec, 's': subject,
            'stored': {'F': 0, 'O': other, 'S': 0}}
setup = [grant_record, grant_bob, mark('thing:alice-record', 'actor:alice', 'initial'),
         mark('thing:bob-record', 'actor:bob', 'initial')]
first = mark('thing:alice-record', 'actor:alice', 'event-40')
second = mark('thing:bob-record', 'actor:alice', 'event-40', other=1)
for mode in (0, 1):
    run(f'corresponding-records-no-bob-authority-batch-{mode}',
        setup + [{'batch': 'open', 'mode': mode}, first, second, {'batch': 'close'}])

# Both partners write their own subjects in one all-or-nothing batch.
second_by_owner = mark('thing:bob-record', 'actor:bob', 'event-40')
run('two-records-own-actors', setup + [{'batch': 'open', 'mode': 0}, first, second_by_owner, {'batch': 'close'}])
