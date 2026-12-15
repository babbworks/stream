#!/usr/bin/env python3
"""One-at-a-time conditional policy probes, not specification rules.

Pace and reason behavior below are invented candidate policies to reveal the
dependencies of an ablation, not rules established by gen-spec-1. The same
corpus event shape is examined with and without one enforcement rule.
"""
import json
from lifecycle import run_case


def pace_delivery(*, declared_period, elapsed, enforce):
    # Hypothesis only: block a second unbuffered delivery before its period.
    return 'refused' if enforce and elapsed < declared_period else 'accepted'


def reason_automatic_escalation(*, relation, explicit, enforce):
    # Hypothesis only: a contest cannot auto-promote a reported objection.
    return 'refused' if enforce and relation == 'contests' and not explicit else 'accepted'


def main():
    horizon = {'with': run_case('consuming', True)['resume'],
               'without': run_case('consuming', False)['resume']}
    pace = {'with': pace_delivery(declared_period=24, elapsed=1, enforce=True),
            'without': pace_delivery(declared_period=24, elapsed=1, enforce=False)}
    reason = {'with': reason_automatic_escalation(relation='contests', explicit=False, enforce=True),
              'without': reason_automatic_escalation(relation='contests', explicit=False, enforce=False)}
    assert all(row == {'with': 'refused', 'without': 'accepted'}
               for row in (horizon, pace, reason))
    # Controls prevent interpreting the chosen policy as a blanket ban.
    assert pace_delivery(declared_period=24, elapsed=24, enforce=True) == 'accepted'
    assert reason_automatic_escalation(relation='contests', explicit=True, enforce=True) == 'accepted'
    print(json.dumps({'horizon': {'scenario': 'S1 consuming suspension expiry', **horizon,
          'basis': 'gen-spec-1 section 7, candidate clock arithmetic'},
        'pace': {'scenario': 'S1 daily machining delivery at hour 1', **pace,
          'basis': 'hypothetical gate; gen-spec-1 does not state it'},
        'reason': {'scenario': 'S1 rework contests; automatic escalation', **reason,
          'basis': 'hypothetical contest policy; gen-spec-1 does not state it'},
        'qualification': 'isolated candidate verdicts, not measured corpus or adoption'}, indent=2))


if __name__ == '__main__':
    main()
