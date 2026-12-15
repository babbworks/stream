#!/usr/bin/env python3
"""Narrow business-state replay of the synthetic corpus, not a STREAM kernel.

This checks specific balances and lifecycle prerequisites stated below. It
does not establish full authority, path legality, concurrency, time, anchors,
seals or generic phase-pairing conformance.
"""
import json
import re
from dataclasses import replace
from corpus import manufacture, research, settlement, build, board_profiles, correction_profile
from pricing import decode, opening, META


def check_encodings(events, boards):
    variants = [build(form, boards, events) for form in
                ('centre', 'alpha-separate', 'alpha-inline')]
    decoded = [[decode(bytes.fromhex(h)) for h in result['hex']]
               for result in variants]
    # Compare every decoded event to its source; the replacement correction
    # expands to the explicitly charged opening variant at its actual position.
    forms = ('centre', 'alpha-separate', 'alpha-inline')
    decoded_business = []
    for form, records in zip(forms, decoded):
        pos = 0
        business = []
        for path, details in board_profiles(events):
            expected = opening(path, form, **details)
            assert records[pos:pos + len(expected)] == expected
            pos += len(expected)
        for item in events:
            if item['name'] == 'spawn correction relationship':
                path, details = correction_profile()
                expected = opening(path, form, **details)
            else:
                expected = [item['entry']]
            assert records[pos:pos + len(expected)] == expected
            actual = records[pos]
            if item['name'] == 'spawn correction relationship' and len(expected) == 2:
                # Combine the decoded alpha and its concurrent metadata for
                # the common proxy fold; both records remain charged.
                actual = replace(actual, fields=records[pos + 1].fields)
            business.append({'name': item['name'], 'entry': actual})
            pos += len(expected)
        assert pos == len(records)
        decoded_business.append(business)
    clocks = [check_clock(records) for records in decoded]
    # Compare logical time for each meaningful event: the separate metadata
    # entry is concurrent with the alpha opening, not an extra hour of elapsed
    # horizon. This remains a simple experiment clock, not an anchor clock.
    assert clocks[0]['event_times'] == clocks[1]['event_times'] == clocks[2]['event_times']
    return {'centre': (variants[0]['entries'], variants[0]['bytes']),
            'alpha_separate': (variants[1]['entries'], variants[1]['bytes']),
            'alpha_inline': (variants[2]['entries'], variants[2]['bytes']),
            'clock': {'logical_time_hours': clocks[0]['end'],
                      'event_times_match': True,
                      'bounded_horizon_events_checked': clocks[0]['bounded_events']}}, decoded_business


def check_clock(records):
    """One global proxy clock in hours; standing review is not expiry."""
    now = 0
    opened = {}
    observations = {}
    promotions = set()
    event_times = []
    bounded_events = 0
    for entry in records:
        now += entry.delta
        assert entry.actor > 0
        if entry.op in ('initiate', 'alpha'):
            assert entry.board not in opened
            if len(entry.board) > 1:
                assert entry.board[:-1] in opened
            opened[entry.board] = {'start': now, 'metadata': None, 'frame': entry.frame,
                                   'held_at': None, 'held': 0}
            if entry.fields:
                opened[entry.board]['metadata'] = dict(entry.fields)
            event_times.append(now)
            continue
        assert entry.board in opened
        state = opened[entry.board]
        assert entry.frame == state['frame']
        if entry.op == 'annotate':
            assert state['metadata'] is None and entry.delta == 0
            state['metadata'] = dict(entry.fields)
            continue
        metadata = state['metadata']
        assert metadata is not None and set(META.values()) - {META['reason_target']} <= metadata.keys()
        fields = dict(entry.fields)
        if entry.op == 'observe' and entry.frame == 1:
            identity = (fields[20], fields[23], fields[24])
            key = (entry.board, fields[20])
            assert key not in observations
            observations[key] = identity
        if entry.op == 'promote':
            depth = fields[25]
            source = tuple(fields[26 + 3*i] for i in range(depth))
            assert all(fields[27 + 3*i] == fields[28 + 3*i] == 0 for i in range(depth))
            assert entry.frame == 0 and source in opened and opened[source]['frame'] == 1
            key = (source, fields[20])
            assert key in observations and key not in promotions
            assert observations[key] == (fields[20], fields[23], fields[24])
            promotions.add(key)
        held = state['held'] + (now - state['held_at'] if state['held_at'] is not None else 0)
        elapsed = now - state['start'] - held
        if metadata[META['horizon_kind']] == 2:
            assert elapsed < metadata[META['horizon']]
            bounded_events += 1
        if entry.op == 'suspend' and metadata[META['mode']] == 2:
            assert state['held_at'] is None
            state['held_at'] = now
        elif entry.op == 'resume' and metadata[META['mode']] == 2:
            assert state['held_at'] is not None
            state['held'] += now - state['held_at']
            state['held_at'] = None
        event_times.append(now)
    assert all(b['metadata'] is not None for b in opened.values())
    return {'end':now, 'bounded_events':bounded_events, 'event_times':event_times}


def replay_manufacturing(events):
    granted = False
    stock = 0
    started, cut, inspected, shipped = set(), set(), set(), set()
    held = reported = promoted = suspended = inspection_closed = False
    report_identity = None
    for item in events:
        name, entry = item['name'], item['entry']
        assert entry.frame == (1 if name == 'report defect' else 0)
        fields = dict(entry.fields)
        amount = fields.get(22)
        if name == 'grant operator':
            assert fields[35] <= fields[36]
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
                assert fields.get(22, 0) == 0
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
        elif name == 'quality hold':
            assert len(shipped) == 8
            held = True
        elif name == 'report defect':
            assert held
            reported = True
            report_identity = (fields[20], fields[23], fields[24])
        elif name == 'promote defect':
            assert reported and not promoted
            assert report_identity == (fields[20], fields[23], fields[24])
            promoted = True
        elif name == 'suspend consuming':
            assert not suspended
            suspended = True
        elif name == 'resume before expiry':
            assert suspended
            suspended = False
        elif name == 'close inspection':
            assert promoted and not suspended
            inspection_closed = True
        elif name == 'offer closure to rework':
            assert inspection_closed
        else:
            raise AssertionError(name)
    assert stock == 0 and len(shipped) == 8 and promoted and not suspended
    return {'reserved_stock_remaining': stock, 'batches_shipped': len(shipped),
            'defect_promoted': promoted, 'suspended': suspended}


def replay_research(events):
    granted = suspended = correction = False
    observed, reviewed, promoted, published = set(), set(), set(), set()
    identities = {}
    for item in events:
        name, entry = item['name'], item['entry']
        assert entry.frame == (1 if name.endswith('observe reported') else 0)
        if name == 'spawn correction relationship':
            fields = dict(entry.fields)
            # The original fixture labels this as an event placeholder; the
            # independently decoded encodings carry a real opening instead.
            target = fields.get(META['reason_target'], correction_profile()[1]['reason_target'])
            if entry.op in ('initiate', 'alpha'):
                assert fields[META['reason']] == 3
            assert target in promoted
            correction = True
            continue
        subject = dict(entry.fields)[20]
        if name == 'grant executor manifest':
            fields = dict(entry.fields)
            assert fields[35] <= fields[36]
            granted = True
        elif name.startswith('source '):
            assert granted and not suspended
            if name.endswith('observe reported'):
                assert subject not in observed
                observed.add(subject)
                fields = dict(entry.fields)
                identities[subject] = (subject, fields[23], fields[24])
            elif name.endswith('contact review'):
                assert subject in observed
            elif name.endswith('inspect finding'):
                assert subject in observed and dict(entry.fields)[21] == 0
                reviewed.add(subject)
            elif name.endswith('promote finding'):
                fields = dict(entry.fields)
                assert subject in reviewed and subject not in promoted
                assert identities[subject] == (subject, fields[23], fields[24])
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
        elif name == 'close scan A':
            assert correction and not suspended
        elif name == 'cite correction genealogy':
            assert correction
        else:
            raise AssertionError(name)
    assert len(published) == 8 and correction and not suspended
    return {'observed': len(observed), 'reviewed': len(reviewed),
            'promoted': len(promoted), 'publication_contacts': len(published)}


def replay_settlement(events):
    grant = False
    escrow = left = right = external = 0
    placed, checked, partial, settled, reversed_ids = set(), set(), set(), set(), set()
    for item in events:
        name, entry = item['name'], item['entry']
        assert entry.frame == 0
        fields = dict(entry.fields)
        subject, amount = fields[20], fields.get(22)
        if name == 'grant release condition':
            assert fields[35] <= fields[36]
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
            checked.add(subject)
        elif name.endswith('partial settlement'):
            assert grant and subject in checked and subject not in partial and escrow >= amount == 1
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
        prices, decoded_variants = check_encodings(events, boards)
        states = [replay(variant) for variant in decoded_variants]
        assert states[0] == states[1] == states[2]
        out[name] = {'pricing': prices,
                     'proxy_final_state': states[0],
                     'decoded_variant_states_equal': True,
                     'qualification': 'business checks only; not a STREAM legality verdict'}
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
