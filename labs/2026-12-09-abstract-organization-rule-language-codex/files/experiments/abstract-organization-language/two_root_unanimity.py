"""Compare a native two-root grant with a separately supplied unanimity profile."""
import copy
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'kernel/v0.1c/bridge'))
import v01b_bridge as bridge

SOURCE = ROOT / 'kernel/v0.1c/vectors/kernel-v0.1c-step3.jsonl'
ROOTS = frozenset({'actor:owner', 'actor:auditor'})


def profile(action, approvals):
    """Synthetic claims assumed authentic and complete; not read from the log."""
    eligible = {voter for voter, target in approvals if voter in ROOTS and target == action}
    return {'supported': eligible == ROOTS, 'missing': sorted(ROOTS - eligible)}


def main():
    vector = next(json.loads(line) for line in SOURCE.read_text().splitlines()
                  if json.loads(line)['id'] == 'KR01')
    data, writer, verdicts, kernel = bridge.native(copy.deepcopy(vector))
    assert verdicts[1] == {'accept': True, 'at': 'native'}
    assert verdicts[2] == {'accept': True, 'at': 'native'}
    assert len(kernel.roots) == 2
    assert not bridge.native_state_problems(vector, writer, kernel)
    action = 'grant-record-on-log-to-alice'
    cases = {
        'no approvals': [],
        'auditor only': [('actor:auditor', action)],
        'both roots': [('actor:auditor', action), ('actor:owner', action)],
        'duplicate auditor': [('actor:auditor', action), ('actor:auditor', action)],
        'owner approves other action': [('actor:auditor', action), ('actor:owner', 'other')],
    }
    expected = [False, False, True, False, False]
    print('source: kernel/v0.1c/vectors/kernel-v0.1c-step3.jsonl#KR01')
    print('native log sha256:', hashlib.sha256(data).hexdigest())
    print('action: auditor grants alice record on log:test; cell=12, phase=instant')
    print('GENESIS:', verdicts[1], 'roots:', len(kernel.roots))
    print('grant:', verdicts[2], '; expected grant present in native state')
    for (name, approvals), want in zip(cases.items(), expected):
        result = profile(action, approvals)
        assert result['supported'] is want
        print(json.dumps({'case': name, 'kernel_accepted': verdicts[2]['accept'],
                          'profile': result}, sort_keys=True))
    print('PASS: the same kernel log receives different results from the external profile')
    print('LIMIT: approvals are synthetic inputs, not STREAM facts or verified signatures')


if __name__ == '__main__':
    main()
