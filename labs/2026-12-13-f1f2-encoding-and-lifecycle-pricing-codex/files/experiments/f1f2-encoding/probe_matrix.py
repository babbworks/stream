#!/usr/bin/env python3
"""Per-probe candidate verdicts over explicit isolated pre-states.

The rule functions below are stipulated for this experiment. They are not
native Stream verdicts or a complete state machine. In particular the retry,
rival, closure-propagation and holding-clock policies require design work.
Each input is a hypothetical pre-state at the named corpus point.
"""
import json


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


def main():
    result = []
    for scenario, label, kind, state in CASES:
        centre = verdict(kind, state)
        enforced = verdict(kind, state)
        passive = verdict(kind, state, horizon=False)
        assert centre == enforced and centre.startswith('refuse:')
        assert (centre != passive) == (kind == 'horizon')
        result.append({'scenario':scenario,'probe':label,'guard':kind,
                       'prestate':state,'centre':centre,
                       'alpha_enforced':enforced,'alpha_passive':passive})
    assert len(result) == 17
    print(json.dumps({'cases':result,
        'qualification':'isolated stipulated model; not an independently executed '
                        'legal Stream sequence; accept means only the tested guard passed'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
