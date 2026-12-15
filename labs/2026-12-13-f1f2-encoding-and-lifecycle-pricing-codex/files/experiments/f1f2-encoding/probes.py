#!/usr/bin/env python3
"""Guard-isolation matrix, not a legality implementation.

Each row isolates one stipulated guard while treating all other guards as
passing. Missing specification semantics stay unknown; a row is not a full
stateful execution and cannot prove a material violation or equivalent states.
"""
import json


PROBES = {
    'S1-manufacturing': [
        ('act after horizon expiry', 'horizon', 'gen-spec-1 section 7'),
        ('resume after consuming expiry', 'horizon', 'gen-spec-1 section 7'),
        ('sample takes reserve', 'sample', 'decision card 4'),
        ('reported defect moves stock without promotion', 'stratum', 'gen-spec-1 section 4'),
        ('child grant exceeds parent', 'authority', 'decision card 3'),
        ('close parent forces child close', 'closure_propagation', 'unspecified guard'),
    ],
    'S2-research': [
        ('identical retry counted twice', 'retry', 'decision card 13; exact matching open'),
        ('rival findings merged without supremum', 'rival', 'decision cards 2 and 13'),
        ('publish reported as enacted', 'stratum', 'gen-spec-1 section 4'),
        ('executor exceeds manifest grant', 'authority', 'decision card 3'),
        ('suspended-holding charged horizon', 'holding_clock', 'gen-spec-1 section 7; clock details open'),
    ],
    'S3-settlement': [
        ('transfer exceeds escrow', 'conservation', 'gen-spec-1 section 3'),
        ('release without condition grant', 'authority', 'decision card 3'),
        ('foreign member admitted boundary-only', 'in_c', 'in-rule C owner decision'),
        ('own member placed in foreign boundary', 'in_c', 'in-rule C owner decision'),
        ('double settlement identical retry', 'retry', 'decision card 13; exact matching open'),
        ('negative book', 'conservation', 'gen-spec-1 section 3'),
    ],
}


def guard_result(guard, model, *, removed=None):
    if guard in ('closure_propagation', 'holding_clock', 'retry', 'rival'):
        return 'unknown: transition guard not specified'
    # Passive annotations deliberately omit only horizon enforcement. Other
    # shared guards apply to both models; active annotations enforce horizon.
    if guard == 'horizon' and (removed == 'horizon' or model == 'alpha-passive'):
        return 'passes isolated guard: horizon not enforced'
    return 'refused by isolated assumed guard'


def main():
    report = {}
    for scenario, probes in PROBES.items():
        report[scenario] = [{'probe': name, 'guard': guard, 'basis': basis,
            'centre': guard_result(guard, 'centre'),
            'alpha_passive': guard_result(guard, 'alpha-passive'),
            'alpha_enforced': guard_result(guard, 'alpha-enforced')}
            for name, guard, basis in probes]
    report['F2'] = {
        'horizon': {'probe': 'act after expiry; expiry known',
            'with': guard_result('horizon', 'centre'),
            'without': guard_result('horizon', 'centre', removed='horizon'),
            'qualification': 'conditional model: removal also removes the expiry guard'},
        'pace': {'probe': 'pace mismatch buffer/sample/gate',
            'with': 'unknown', 'without': 'unknown',
            'qualification': 'gen-spec-1 does not define a pace mismatch refusal rule'},
        'reason': {'probe': 'remove child reason relation',
            'with': 'unknown', 'without': 'unknown',
            'qualification': 'required declaration exists; no consequence rule specified'},
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
