"""Run inspectable STREAM scenario variants through its writer and native kernel."""
import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'kernel/v0.1c/bridge'))
import v01b_bridge as bridge

DEFAULT = Path(__file__).with_name('unfolding-scenarios.json')


def load_vector(path, ident):
    for line in path.read_text(encoding='utf-8').splitlines():
        value = json.loads(line)
        if value['id'] == ident:
            return value
    raise ValueError(f'vector not found: {path.name}#{ident}')


def apply_patch(lines, patch):
    item = lines[patch['entry']]
    for key in patch['path'][:-1]:
        item = item[key]
    key = patch['path'][-1]
    if key not in item:
        raise ValueError(f'patch target does not exist: {patch}')
    item[key] = patch['value']


def evaluate(case):
    source_path = (ROOT / case['source']).resolve()
    if not source_path.is_relative_to(ROOT):
        raise ValueError('source must be inside repository')
    base = load_vector(source_path, case['vector'])
    vec = copy.deepcopy(base)
    vec['lines'] = [copy.deepcopy(base['lines'][index]) for index in case['take']]
    for patch in case.get('patches', []):
        apply_patch(vec['lines'], patch)
    vec.pop('state', None)
    data, writer, verdicts, kernel = bridge.native(vec)
    failures = []
    trace = []
    for pos in range(1, len(vec['lines']) + 1):
        verdict = verdicts.get(pos)
        wanted = case['expect'].get(str(pos))
        if wanted is None or verdict is None:
            failures.append(f'position {pos}: missing verdict or expectation')
            continue
        for key, value in wanted.items():
            if verdict.get(key) != value:
                failures.append(f'position {pos}: expected {key}={value}, got {verdict.get(key)}')
        wire_pos = writer.posmap.get(pos)
        native = kernel.verdicts.get(wire_pos)
        trace.append({'position': pos, 'input': vec['lines'][pos - 1],
                      'stage': verdict.get('at'), 'accepted': verdict['accept'],
                      'code': verdict.get('code'), 'reason': native.reason if native else None,
                      'warnings': verdict.get('warnings', [])})
    state = {'books': case.get('books', {})}
    failures.extend(bridge.native_state_problems({'state': state}, writer, kernel))
    return {'id': case['id'], 'question': case['question'],
            'source': f"{case['source']}#{case['vector']}",
            'log_sha256': hashlib.sha256(data).hexdigest(), 'trace': trace,
            'checked_balances': case.get('books', {}), 'passed': not failures,
            'failures': failures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cases', type=Path, default=DEFAULT)
    parser.add_argument('--case', help='run a single case ID')
    parser.add_argument('--json', action='store_true', help='print full machine-readable traces')
    args = parser.parse_args()
    bundle = json.loads(args.cases.read_text(encoding='utf-8'))
    assert bundle['version'] == 1
    cases = [case for case in bundle['cases'] if not args.case or case['id'] == args.case]
    if not cases:
        parser.error('no matching case')
    ids = [case['id'] for case in cases]
    if len(ids) != len(set(ids)):
        parser.error('case IDs must be unique')
    results = [evaluate(case) for case in cases]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        for result in results:
            print(f"{result['id']}: {result['question']}")
            for entry in result['trace']:
                outcome = 'accepted' if entry['accepted'] else f"refused {entry['code']}: {entry['reason']}"
                warning = f"; warnings {entry['warnings']}" if entry['warnings'] else ''
                print(f"  {entry['position']}: {outcome}{warning}")
            print('  checked final balances:', result['checked_balances'] or '(none)')
            for failure in result['failures']:
                print('  FAILED:', failure)
        print(f"{sum(result['passed'] for result in results)}/{len(results)} scenarios match expectations")
    return 0 if all(result['passed'] for result in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
