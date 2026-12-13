#!/usr/bin/env python3
"""Mutation checks on selected *proxy* business invariants."""
import copy
import json
from dataclasses import replace
from corpus import manufacture, research, settlement, build
from pricing import decode
from replay import replay_manufacturing, replay_research, replay_settlement, check_clock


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
    wide_grant = copy.deepcopy(s1)
    index = next(i for i, item in enumerate(wide_grant) if item['name'] == 'grant operator')
    entry = wide_grant[index]['entry']
    wide_grant[index]['entry'] = replace(entry, fields=tuple(
        (key, 2 if key == 35 else value) for key, value in entry.fields))
    no_defect_report = remove_named(s1, 'report defect')
    sample_reserves = copy.deepcopy(s1)
    index = next(i for i, item in enumerate(sample_reserves)
                 if item['name'] == 'batch 1: sample dimension')
    entry = sample_reserves[index]['entry']
    sample_reserves[index]['entry'] = replace(entry, fields=entry.fields + ((22, 1),))
    s2 = research()
    no_promotion = remove_named(s2, 'source 1: promote finding')
    forged_frame = copy.deepcopy(s2)
    index = next(i for i, item in enumerate(forged_frame)
                 if item['name'] == 'source 1: observe reported')
    forged_frame[index]['entry'] = replace(forged_frame[index]['entry'], frame=0)
    changed_kind = copy.deepcopy(s2)
    index = next(i for i, item in enumerate(changed_kind)
                 if item['name'] == 'source 1: promote finding')
    entry = changed_kind[index]['entry']
    changed_kind[index]['entry'] = replace(entry, fields=tuple(
        (key, 3 if key == 24 else value) for key, value in entry.fields))
    duplicate_promotion = copy.deepcopy(s2)
    duplicate_promotion.insert(index + 1, copy.deepcopy(duplicate_promotion[index]))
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
    unverified = remove_named(s3, 'invoice 1: condition checked')
    framed_s1 = build('centre', 4, s1)
    clock = [decode(bytes.fromhex(h)) for h in framed_s1['hex']]
    first = framed_s1['act_names'].index('grant operator')
    clock[first] = replace(clock[first], delta=721)
    suspend = framed_s1['act_names'].index('suspend consuming')
    resume = framed_s1['act_names'].index('resume before expiry')
    # Reconstruct the valid prefix, then advance beyond the original 720-hour
    # consuming horizon before attempting the resume.
    expired_resume = [decode(bytes.fromhex(h)) for h in framed_s1['hex'][:suspend + 1]]
    expired_resume.append(replace(decode(bytes.fromhex(framed_s1['hex'][resume])), delta=721))
    shifted = [decode(bytes.fromhex(h)) for h in build('alpha-separate', 4, s1)['hex']]
    shifted[1] = replace(shifted[1], delta=1)
    bad_source = [decode(bytes.fromhex(h)) for h in build('centre', 5, s2)['hex']]
    index = next(i for i, entry in enumerate(bad_source) if entry.op == 'promote')
    entry = bad_source[index]
    original = tuple(pair for pair in entry.fields if pair[0] < 25)
    # Point at an enacted board instead of the reported source board.
    bad_source[index] = replace(entry, fields=original + ((25, 2), (26, 1),
        (27, 0), (28, 0), (29, 2), (30, 0), (31, 0)))
    bad_kind_wire = [decode(bytes.fromhex(h)) for h in build('centre', 5, s2)['hex']]
    index = next(i for i, entry in enumerate(bad_kind_wire) if entry.op == 'promote')
    entry = bad_kind_wire[index]
    bad_kind_wire[index] = replace(entry, fields=tuple(
        (key, 3 if key == 24 else value) for key, value in entry.fields))
    duplicate_wire = [decode(bytes.fromhex(h)) for h in build('centre', 5, s2)['hex']]
    duplicate_wire.insert(index + 1, duplicate_wire[index])
    checks = {
        'S1_missing_operator_grant': refused(replay_manufacturing, no_grant),
        'S1_child_grant_exceeds_parent': refused(replay_manufacturing, wide_grant),
        'S1_promotion_without_report': refused(replay_manufacturing, no_defect_report),
        'S1_sample_takes_reserve': refused(replay_manufacturing, sample_reserves),
        'S2_publication_without_promotion': refused(replay_research, no_promotion),
        'S2_reported_observation_forged_enacted': refused(replay_research, forged_frame),
        'S2_promotion_changes_kind': refused(replay_research, changed_kind),
        'S2_duplicate_promotion': refused(replay_research, duplicate_promotion),
        'S3_duplicate_settlement': refused(replay_settlement, double),
        'S3_escrow_overdraft': refused(replay_settlement, overdraft),
        'S3_release_without_condition_check': refused(replay_settlement, unverified),
        'S1_act_after_bounded_horizon': refused(check_clock, clock),
        'S1_resume_after_consuming_expiry': refused(check_clock, expired_resume),
        'S1_annotation_shifts_logical_time': refused(check_clock, shifted),
        'S2_promotion_from_enacted_source': refused(check_clock, bad_source),
        'S2_encoded_promotion_changes_kind': refused(check_clock, bad_kind_wire),
        'S2_encoded_duplicate_promotion': refused(check_clock, duplicate_wire),
    }
    assert all(checks.values())
    print(json.dumps({'proxy_refused': checks,
        'qualification': 'assertion failures in the narrow business model; '
                         'not native Stream typed refusal codes'}, indent=2))


if __name__ == '__main__':
    main()
