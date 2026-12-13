#!/usr/bin/env python3
"""One-field-at-a-time byte ablation on decoded F1 fixture records.

Deleting required metadata is a syntactic counterfactual, not a legal Stream
encoding or evidence that the omitted field is semantically redundant.
"""
from dataclasses import replace
import json
from corpus import build, manufacture, research, settlement
from pricing import decode, price, META
from replay import check_clock


def without(records, keys):
    result = []
    changed = 0
    for record in records:
        if record.op in ('initiate', 'alpha', 'annotate') and record.fields:
            fields = tuple(pair for pair in record.fields if pair[0] not in keys)
            changed += fields != record.fields
            record = replace(record, fields=fields)
        result.append(record)
    return result, changed


def rejects_missing(records):
    try:
        check_clock(records)
    except AssertionError:
        return True
    return False


def main():
    corpus = [('S1', 4, manufacture()), ('S2', 5, research()),
              ('S3', 4, settlement())]
    # Reason target is kept: the target reference may have uses beyond its
    # relation label. Horizon includes both kind and value.
    ablations = {'horizon':{META['horizon'], META['horizon_kind']},
                 'pace':{META['pace']}, 'reason':{META['reason']}}
    out = {}
    for scenario, boards, events in corpus:
        out[scenario] = {}
        for form in ('centre', 'alpha-separate', 'alpha-inline'):
            built = build(form, boards, events)
            records = [decode(bytes.fromhex(h)) for h in built['hex']]
            check_clock(records)
            rows = {}
            for label, keys in ablations.items():
                candidate, changed = without(records, keys)
                result = price(candidate)
                assert changed > 0 and rejects_missing(candidate)
                rows[label] = {'baseline_bytes':built['bytes'],
                    'without_field_bytes':result['bytes'],
                    'bytes_removed':built['bytes'] - result['bytes'],
                    'metadata_records_changed':changed,
                    'proxy_requires_field':'refused missing metadata',
                    'behavioral_guard_consequence':'unknown from this byte ablation'}
            out[scenario][form] = rows
    out['qualification'] = ('The explicit-field proxy rejects every omission. '
        'This presence check is not a value-sensitive legality result; '
        'separate candidate policy and native verdict evidence are required.')
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
