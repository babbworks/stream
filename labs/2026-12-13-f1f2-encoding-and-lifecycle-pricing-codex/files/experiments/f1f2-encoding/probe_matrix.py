#!/usr/bin/env python3
"""Per-probe candidate verdicts over explicit isolated pre-states.

The rule functions below are stipulated for this experiment. They are not
native Stream verdicts or a complete state machine. In particular the retry,
rival, closure-propagation and holding-clock policies require design work.
Each input is a hypothetical pre-state at the named corpus point.
"""
import json
from corpus import build, manufacture, research, settlement
from pricing import Entry, decode, price


def verdict(kind, state, *, horizon=True):
    if kind == 'horizon':
        invalid = horizon and state['spent'] >= state['limit']
    elif kind == 'sample_reserve':
        invalid = state['phase'] == 'sample' and state['reserve_delta'] != 0
    elif kind == 'reported_move':
        invalid = state['source'] == 'reported' and not state['promoted']
    elif kind == 'grant_attenuation':
        invalid = state['child_scope'] > state['parent_scope']
    elif kind == 'forced_close':
        # Candidate closure-offer reading; not an established wire operation.
        invalid = state['parent_closed'] and state['child_closed_by_force']
    elif kind == 'retry':
        # Candidate assumes a stable retry ID and a prior accepted application.
        invalid = state['retry_id_seen'] and state['would_apply_again']
    elif kind == 'rival_join':
        # Candidate assumes the fixture supplies a no-supremum certificate.
        invalid = state['rivals'] and not state['has_supremum'] and state['collapse']
    elif kind == 'holding_clock':
        invalid = state['suspended'] and state['mode'] == 'holding' and state['charge'] > 0
    elif kind == 'balance':
        invalid = state['balance'] - state['withdrawal'] < 0
    elif kind == 'condition':
        invalid = not state['grant_live']
    elif kind == 'in_c':
        # C requires authority over both; own authority is supplied explicitly.
        invalid = not (state['boundary_authority'] and state['member_authority'])
    else:
        raise ValueError(kind)
    return ('refuse:' + kind) if invalid else 'accept-isolated-guard'


CASES = [
 ('S1','act after horizon expiry','horizon',{'spent':31,'limit':30}),
 ('S1','resume after consuming expiry','horizon',{'spent':31,'limit':30}),
 ('S1','sample takes reserve','sample_reserve',{'phase':'sample','reserve_delta':-1}),
 ('S1','reported defect moves stock without promotion','reported_move',{'source':'reported','promoted':False}),
 ('S1','child grant exceeds parent','grant_attenuation',{'child_scope':2,'parent_scope':1}),
 ('S1','close parent forces child close','forced_close',{'parent_closed':True,'child_closed_by_force':True}),
 ('S2','identical retry counted twice','retry',{'retry_id_seen':True,'would_apply_again':True}),
 ('S2','rival findings merged without supremum','rival_join',{'rivals':True,'has_supremum':False,'collapse':True}),
 ('S2','publish reported as enacted','reported_move',{'source':'reported','promoted':False}),
 ('S2','executor exceeds manifest grant','grant_attenuation',{'child_scope':2,'parent_scope':1}),
 ('S2','suspended-holding charged horizon','holding_clock',{'suspended':True,'mode':'holding','charge':1}),
 ('S3','transfer exceeds escrow','balance',{'balance':2,'withdrawal':3}),
 ('S3','release without condition grant','condition',{'grant_live':False}),
 ('S3','foreign member admitted boundary-only','in_c',{'boundary_authority':True,'member_authority':False}),
 ('S3','own member placed in foreign boundary','in_c',{'boundary_authority':False,'member_authority':True}),
 ('S3','double settlement identical retry','retry',{'retry_id_seen':True,'would_apply_again':True}),
 ('S3','negative book','balance',{'balance':0,'withdrawal':1}),
]


KEYS = {name: 30 + i for i, name in enumerate((
    'spent','limit','phase','reserve_delta','source','promoted','child_scope',
    'parent_scope','parent_closed','child_closed_by_force','retry_id_seen',
    'would_apply_again','rivals','has_supremum','collapse','suspended','mode',
    'charge','balance','withdrawal','grant_live','boundary_authority',
    'member_authority'))}
SYMBOLS = {'sample': 1, 'reported': 2, 'holding': 3}
BOOLEAN_KEYS = {'promoted', 'parent_closed', 'child_closed_by_force',
                'retry_id_seen', 'would_apply_again', 'rivals', 'has_supremum',
                'collapse', 'suspended', 'grant_live', 'boundary_authority',
                'member_authority'}
SYMBOL_KEYS = {'phase', 'source', 'mode'}


def encoded_value(value):
    # Signed small ints use zig-zag; booleans and symbols are typed by key.
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return 2 * value if value >= 0 else -2 * value - 1
    return SYMBOLS[value]


def decoded_state(entry):
    reverse_keys = {v: k for k, v in KEYS.items()}
    reverse_symbols = {v: k for k, v in SYMBOLS.items()}
    state = {}
    for tag, value in entry.fields:
        if tag == 29:  # per-probe label, not part of the pre-state
            continue
        key = reverse_keys[tag]
        if key in BOOLEAN_KEYS:
            if value not in (0, 1):
                raise ValueError('non-boolean')
            state[key] = bool(value)
        elif key in SYMBOL_KEYS:
            state[key] = reverse_symbols[value]
        else:
            state[key] = value // 2 if value % 2 == 0 else -(value // 2) - 1
    return state


def input_entry(index, kind, state):
    ops = {'horizon':'resume','sample_reserve':'sample','reported_move':'transfer',
           'grant_attenuation':'grant','forced_close':'finish','retry':'transfer',
           'rival_join':'promote','holding_clock':'act','balance':'transfer',
           'condition':'transfer','in_c':'admit'}
    # Snapshot fields are carried explicitly in this conservative experiment;
    # whether a real wire would carry or derive them is a separate question.
    fields = ((29, index),) + tuple(sorted((KEYS[k], encoded_value(v))
                                           for k, v in state.items()))
    return Entry(ops[kind], (1, 2), fields=fields)


def scenario_entries(form, scenario):
    board_count, events = {'S1': (4, manufacture()), 'S2': (5, research()),
                           'S3': (4, settlement())}[scenario]
    records = build(form, board_count, events)['hex']
    return [decode(bytes.fromhex(record)) for record in records]


def main():
    result = []
    for index, (scenario, label, kind, state) in enumerate(CASES, 1):
        centre = verdict(kind, state)
        enforced = verdict(kind, state)
        passive = verdict(kind, state, horizon=False)
        assert centre == enforced and centre.startswith('refuse:')
        assert (centre != passive) == (kind == 'horizon')
        attempted = input_entry(index, kind, state)
        encoded = {}
        for form in ('centre', 'alpha-separate', 'alpha-inline'):
            # The complete fixture and the attempted illegal act are framed
            # together; the attempt is not claimed to alter the legal state.
            entries = scenario_entries(form, scenario) + [attempted]
            costs = price(entries)
            recovered = decode(bytes.fromhex(costs['hex'][-1]))
            recovered_state = decoded_state(recovered)
            assert recovered_state == state
            decoded_verdict = verdict(kind, recovered_state)
            assert decoded_verdict == centre
            encoded[form] = {'entries':costs['entries'], 'bytes':costs['bytes'],
                             'attempt_hex':costs['hex'][-1],
                             'decoded_enforced_verdict':decoded_verdict,
                             'decoded_horizon_passive_verdict':verdict(kind, recovered_state, horizon=False)}
        result.append({'scenario':scenario,'probe':label,'guard':kind,
                       'prestate':state,'centre':centre,
                       'alpha_enforced':enforced,'alpha_passive':passive,
                       'encoded_fixture_plus_attempt':encoded})
    assert len(result) == 17
    print(json.dumps({'cases':result,
        'qualification':'isolated stipulated model; the encoded attempt is appended '
                        'to a complete fixture for pricing, not asserted to occur '
                        'at the fixture endpoint; accept means only the tested guard passed'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
