#!/usr/bin/env python3
"""Mutation checks on selected *proxy* business invariants."""
import copy
import json
from dataclasses import replace
from corpus import manufacture, research, settlement
from replay import replay_manufacturing, replay_research, replay_settlement


def refused(replay, events):
    try:
        replay(events)
    except AssertionError:
        return True
    return False


def remove_named(events, name):
    result = copy.deepcopy(events)
    index = next(i for i, item in enumerate(result) if item['name'] == name)
    del result[index]
    return result


def main():
    s1 = manufacture()
    no_grant = remove_named(s1, 'grant operator')
    no_defect_report = remove_named(s1, 'report defect')
    s2 = research()
    no_promotion = remove_named(s2, 'source 1: promote finding')
    s3 = settlement()
    double = copy.deepcopy(s3)
    index = next(i for i, item in enumerate(double)
                 if item['name'] == 'invoice 1: settle remainder')
    double.insert(index + 1, copy.deepcopy(double[index]))
    overdraft = copy.deepcopy(s3)
    index = next(i for i, item in enumerate(overdraft)
                 if item['name'] == 'invoice 1: partial settlement')
    entry = overdraft[index]['entry']
    overdraft[index]['entry'] = replace(entry, fields=tuple(
        (key, 3 if key == 22 else value) for key, value in entry.fields))
    checks = {
        'S1_missing_operator_grant': refused(replay_manufacturing, no_grant),
        'S1_promotion_without_report': refused(replay_manufacturing, no_defect_report),
        'S2_publication_without_promotion': refused(replay_research, no_promotion),
        'S3_duplicate_settlement': refused(replay_settlement, double),
        'S3_escrow_overdraft': refused(replay_settlement, overdraft),
    }
    assert all(checks.values())
    print(json.dumps({'proxy_refused': checks,
        'qualification': 'assertion failures in the narrow business model; '
                         'not native Stream typed refusal codes'}, indent=2))


if __name__ == '__main__':
    main()
