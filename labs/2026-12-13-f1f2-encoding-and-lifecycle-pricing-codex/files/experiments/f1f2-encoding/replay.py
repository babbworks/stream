#!/usr/bin/env python3
"""Narrow business-state replay of the synthetic corpus, not a STREAM kernel.

This checks specific balances and lifecycle prerequisites stated below. It
does not establish full authority, path legality, concurrency, time, anchors,
seals or generic phase-pairing conformance.
"""
import json
import re
from corpus import manufacture, research, settlement, build
from pricing import decode, opening


def check_encodings(events, boards):
    variants = [build(form, boards, events) for form in
                ('centre', 'alpha-separate', 'alpha-inline')]
    decoded = [[decode(bytes.fromhex(h)) for h in result['hex']]
               for result in variants]
    # Compare every decoded event to its source; the replacement correction
    # expands to the explicitly charged opening variant at its actual position.
    forms = ('centre', 'alpha-separate', 'alpha-inline')
    for form, records in zip(forms, decoded):
        pos = 0
        for child in range(1, boards + 1):
            path = (1,) if child == 1 else (1, child)
            expected = opening(path, form, purpose=child, reason=child)
            assert records[pos:pos + len(expected)] == expected
            pos += len(expected)
        for item in events:
            if item['name'] == 'spawn correction relationship':
                expected = opening((1, 4, 6), form, purpose=6, mode=2, reason=3)
            else:
                expected = [item['entry']]
            assert records[pos:pos + len(expected)] == expected
            pos += len(expected)
        assert pos == len(records)
    return {'centre': (variants[0]['entries'], variants[0]['bytes']),
            'alpha_separate': (variants[1]['entries'], variants[1]['bytes']),
            'alpha_inline': (variants[2]['entries'], variants[2]['bytes'])}


def replay_manufacturing(events):
    granted = False
    stock = 0
    started, cut, inspected, shipped = set(), set(), set(), set()
    reported = promoted = suspended = False
    for item in events:
        name, entry = item['name'], item['entry']
        fields = dict(entry.fields)
        amount = fields.get(22)
        if name == 'grant operator':
            granted = True
        elif name == 'reserve stock':
            assert granted and amount == 8
            stock += amount
        elif name.startswith('batch '):
            batch = fields[20]
            assert granted
            if name.endswith('begin cut'):
                assert stock > 0 and batch not in started
                started.add(batch)
            elif name.endswith('sample dimension'):
                before = stock
                assert batch in started and fields[21] == 0
                assert stock == before
            elif name.endswith('finish cut'):
                assert batch in started and batch not in cut and stock > 0
                stock -= 1
                cut.add(batch)
            elif name.endswith('inspect result'):
                assert batch in cut
                inspected.add(batch)
            elif name.endswith('transfer completed brackets'):
                assert batch in inspected and batch not in shipped and amount == 1
                shipped.add(batch)
            else:
                raise AssertionError(name)
        elif name == 'report defect':
            reported = True
        elif name == 'promote defect':
            assert reported
            promoted = True
        elif name == 'suspend consuming':
            assert not suspended
            suspended = True
        elif name == 'resume before expiry':
            assert suspended
            suspended = False
        elif name not in ('quality hold', 'close inspection', 'offer closure to rework'):
            raise AssertionError(name)
    assert stock == 0 and len(shipped) == 8 and promoted and not suspended
    return {'reserved_stock_remaining': stock, 'batches_shipped': len(shipped),
            'defect_promoted': promoted, 'suspended': suspended}


def replay_research(events):
    granted = suspended = False
    observed, reviewed, promoted, published = set(), set(), set(), set()
    for item in events:
        name, entry = item['name'], item['entry']
        subject = dict(entry.fields)[20]
        if name == 'grant executor manifest':
            granted = True
        elif name.startswith('source '):
            assert granted and not suspended
            if name.endswith('observe reported'):
                assert subject not in observed
                observed.add(subject)
            elif name.endswith('contact review'):
                assert subject in observed
            elif name.endswith('inspect finding'):
                assert subject in observed and dict(entry.fields)[21] == 0
                reviewed.add(subject)
            elif name.endswith('promote finding'):
                assert subject in reviewed
                promoted.add(subject)
            elif name.endswith('contact publish'):
                assert subject in promoted
                published.add(subject)
            else:
                raise AssertionError(name)
        elif name == 'suspend scan holding':
            assert not suspended
            suspended = True
        elif name == 'resume scan':
            assert suspended
            suspended = False
        elif name not in ('spawn correction relationship', 'close scan A',
                          'cite correction genealogy'):
            raise AssertionError(name)
    assert len(published) == 8 and not suspended
    return {'observed': len(observed), 'reviewed': len(reviewed),
            'promoted': len(promoted), 'publication_contacts': len(published)}


def replay_settlement(events):
    grant = False
    escrow = left = right = external = 0
    placed, partial, settled, reversed_ids = set(), set(), set(), set()
    for item in events:
        name, entry = item['name'], item['entry']
        fields = dict(entry.fields)
        subject, amount = fields[20], fields.get(22)
        if name == 'grant release condition':
            grant = True
        elif name == 'record counterparty contact':
            pass
        elif name.endswith('place escrow'):
            assert subject not in placed and amount == 2
            placed.add(subject)
            escrow += amount
            external -= amount
        elif name.endswith('sample balance'):
            assert subject in placed and fields[21] == 0
        elif name.endswith('condition checked'):
            assert grant and subject in placed
        elif name.endswith('partial settlement'):
            assert grant and subject in placed and subject not in partial and escrow >= amount == 1
            partial.add(subject)
            escrow -= amount
            left += amount
        elif name.endswith('settle remainder'):
            assert subject in partial and subject not in settled and escrow >= amount == 1
            settled.add(subject)
            escrow -= amount
            right += amount
        elif name == 'reverse linked leg':
            assert subject in settled and subject not in reversed_ids and right >= amount == 1
            reversed_ids.add(subject)
            right -= amount
            escrow += amount
        elif name == 'repay reversed leg':
            assert subject in reversed_ids and escrow >= amount == 1
            escrow -= amount
            left += amount
        elif name == 'close escrow':
            assert escrow == 0
        elif name == 'check zero book':
            assert escrow == 0
        else:
            raise AssertionError(name)
        assert escrow >= 0 and left >= 0 and right >= 0
        assert external + escrow + left + right == 0
    assert len(settled) == 8 and escrow == 0
    return {'escrow': escrow, 'left': left, 'right': right,
            'external': external, 'settled_invoices': len(settled)}


def main():
    fixtures = [('S1-manufacturing', 4, manufacture(), replay_manufacturing),
                ('S2-research', 5, research(), replay_research),
                ('S3-settlement', 4, settlement(), replay_settlement)]
    out = {}
    for name, boards, events, replay in fixtures:
        out[name] = {'pricing': check_encodings(events, boards),
                     'proxy_final_state': replay(events),
                     'qualification': 'business checks only; not a STREAM legality verdict'}
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
