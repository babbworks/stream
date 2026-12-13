#!/usr/bin/env python3
"""Compare explicitly scoped consent sequences over repeated admissions.

Candidate encodings and a five-use limit are assumptions; no native d-112
grant implementation, request delivery, signature or full board setup exists.
"""
import json
from pricing import AUTO_SCOPE, Entry, admission, consent_request, lifecycle, price


def grant(grant_id, *, automatic, uses=5):
    scope = tuple((tag, uses if tag == 45 else value) for tag, value in AUTO_SCOPE)
    return Entry('auto_grant' if automatic else 'grant', (1,), 2,
                 fields=((15, 1), (18, grant_id)) + scope)


def sequence(kind, count):
    assert 1 <= count <= 10
    records, grant_id, grants = [], 0, 0
    for request_id in range(1, count + 1):
        if kind == 'manual_per_use':
            grant_id += 1
            grants += 1
            records += [consent_request(1, 2, request_id),
                        grant(grant_id, automatic=False, uses=1),
                        admission(1, (grant_id,), (request_id,))]
            continue
        # Five admissions per scoped grant, followed by a fresh grant.
        if (request_id - 1) % 5 == 0:
            grant_id += 1
            grants += 1
            records.append(grant(grant_id, automatic=kind != 'manual_standing'))
        if kind == 'manual_standing':
            records.append(admission(1, (grant_id,), ()))
        elif kind in ('auto_receipt', 'auto_no_receipt'):
            records.append(consent_request(1, 2, request_id))
            if kind == 'auto_receipt':
                records.append(Entry('auto_accept', (1,), 2,
                                     fields=((19, grant_id), (21, request_id))))
            records.append(admission(1, (grant_id,), (request_id,)))
        else:
            raise ValueError(kind)
    # Deltas are one proxy hour; all grants and uses in this bounded experiment
    # occur before their [0,168) expiry, even under this conservative check.
    assert sum(e.delta for e in records) < 168
    return records, grants


def main():
    kinds = ('manual_per_use', 'manual_standing', 'auto_receipt', 'auto_no_receipt')
    result = {}
    for count in range(1, 11):
        result[str(count)] = {}
        for kind in kinds:
            records, grants = sequence(kind, count)
            costs = price(records)
            result[str(count)][kind] = {'entries':costs['entries'], 'bytes':costs['bytes'],
                'grant_creations':grants, 'bytes_per_admission':round(costs['bytes']/count, 3)}
    # One-admission scenarios must agree with the isolated lifecycle prices.
    base = lifecycle('centre')
    assert result['1']['manual_per_use']['bytes'] == price(base['cross_owner_manual'])['bytes']
    assert result['1']['auto_receipt']['bytes'] == price(base['cross_owner_auto_once_explicit_receipt'])['bytes']
    assert result['5']['auto_receipt']['grant_creations'] == 1
    assert result['6']['auto_receipt']['grant_creations'] == 2
    print(json.dumps({'series':result, 'qualification':
        'shared short IDs, five uses, no revocation, scope changes, routing, '
        'authentication or board creation; receipt and direct-standing semantics '
        'are experimental and do not decide d-112 implementation'}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
