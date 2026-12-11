"""Compare one book under a sole root and two independent roots using native v0.1c."""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'kernel/v0.1c/bridge'))
import v01b_bridge as bridge

SOURCE = ROOT / 'kernel/v0.1c/vectors/kernel-v0.1c-step3.jsonl'


def run_case(base, roots, lines):
    vec = copy.deepcopy(base)
    vec['lines'] = [copy.deepcopy(base['lines'][0])] + [copy.deepcopy(x) for x in lines]
    vec['lines'][0]['genesis']['roots'] = roots
    vec.pop('state', None)
    _, writer, verdicts, kernel = bridge.native(vec)
    return writer, verdicts, kernel


def main():
    base = next(json.loads(x) for x in SOURCE.read_text().splitlines() if json.loads(x)['id'] == 'KU01')
    fund, record_grant, bounded_grant, transfer, over_limit = base['lines'][1:]
    auditor_transfer = copy.deepcopy(transfer)
    auditor_transfer['rec'] = 'actor:auditor'
    cases = [
        ('single-root / no target grant', ['actor:owner'], [fund, record_grant, transfer], False, 705),
        ('single-root / bounded target grant', ['actor:owner'], [fund, record_grant, bounded_grant, transfer], True, None),
        ('single-root / amount above grant', ['actor:owner'], [fund, record_grant, bounded_grant, over_limit], False, 705),
        ('two-roots / second root no target grant', ['actor:owner', 'actor:auditor'], [fund, auditor_transfer], True, None),
    ]
    print('Source KU01; same book:ops and EUR; independent logs, not real bank control')
    for name, roots, lines, accepted, code in cases:
        writer, verdicts, kernel = run_case(base, roots, lines)
        pos = len(lines) + 1
        verdict = verdicts[pos]
        assert all(verdicts[i]['accept'] for i in range(1, pos)), (name, verdicts)
        assert verdict['at'] == 'native' and verdict['accept'] == accepted, (name, verdicts)
        if code is not None:
            assert verdict['code'] == code, (name, verdicts)
        # Native expected balances tie the verdict to the money movement, not just its status.
        expected = {'books': {'book:ops/EUR': '460.00' if accepted else '500.00'}}
        problems = bridge.native_state_problems(expected, writer, kernel)
        assert not problems, (name, problems)
        print(json.dumps({'case': name, 'roots': roots, 'position': pos, 'verdict': verdict,
                          'book_ops_EUR': '460.00' if accepted else '500.00'}, sort_keys=True))
    print('PASS: target grant can constrain a non-root; a second root can act on the same owner-created book')
    print('LIMIT: root authority is kernel authorization, not legal rights, bank control or proven governance policy')


if __name__ == '__main__':
    main()
