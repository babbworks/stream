#!/usr/bin/env python3
"""Deterministic, explicitly synthetic expansions of the three sector outlines.

This produces concrete pricing inputs, not evidence of legal execution. Every
business event is named and one line in the output. Repeated batches are
separate items with their own identifiers, not duplicated identical retries.
"""
import json
from pricing import Entry, opening, price


def event(name, op, board, subject, *, actor=1, delta=1, phase=3, amount=None,
          frame=0, source_board=None, object_id=None, kind_id=None, scope=None):
    # Model fields: subject identity and phase. Real content and dictionary
    # distribution are outside this candidate layout.
    fields = ((20, subject), (21, phase))
    if amount is not None:
        fields += ((22, amount),)
    if (object_id is None) != (kind_id is None):
        raise ValueError('object and kind must be supplied together')
    if object_id is not None:
        fields += ((23, object_id), (24, kind_id))
    if scope is not None:
        # Child and parent scope are small model ordinals; they are not a
        # complete authority manifest or proof of set containment.
        fields += ((35, scope[0]), (36, scope[1]))
    if source_board is not None:
        # Explicit source board path: depth and each (birth, fact, ordinal)
        # component. Tags make this an experimental upper-cost proxy.
        fields += ((25, len(source_board)),)
        for i, birth in enumerate(source_board):
            fields += ((26 + 3*i, birth), (27 + 3*i, 0), (28 + 3*i, 0))
    return {'name': name, 'entry': Entry(op, board, actor, delta, fields, frame)}


def manufacture():
    b = (1, 2)
    out = [event('grant operator', 'grant', b, 1, scope=(1, 1)),
           event('reserve stock', 'reserve', b, 1, amount=8)]
    for batch in range(1, 9):
        out.extend(event(f'batch {batch}: {name}', op, b, batch, phase=phase,
                         amount=1 if op == 'transfer' else None)
                   for name, op, phase in (
                       ('begin cut', 'begin', 2), ('sample dimension', 'sample', 0),
                       ('finish cut', 'finish', 1), ('inspect result', 'observe', 0),
                       ('transfer completed brackets', 'transfer', 3)))
    out += [event('quality hold', 'hold', b, 9),
            event('report defect', 'observe', (1, 2, 5), 9, frame=1, object_id=1, kind_id=1),
            event('promote defect', 'promote', b, 9, source_board=(1, 2, 5), object_id=1, kind_id=1),
            event('suspend consuming', 'suspend', b, 9),
            event('resume before expiry', 'resume', b, 9),
            event('close inspection', 'finish', (1, 3), 9),
            event('offer closure to rework', 'close_offer', (1, 4), 9)]
    return out


def research():
    a, b, review, publish = (1, 2), (1, 3), (1, 4), (1, 5)
    out = [event('grant executor manifest', 'grant', a, 1, scope=(1, 1))]
    for source in range(1, 9):
        board = (1, 2, 6) if source % 2 else (1, 3, 7)
        out += [event(f'source {source}: observe reported', 'observe', board, source, frame=1, object_id=2, kind_id=2),
                event(f'source {source}: contact review', 'contact', review, source),
                event(f'source {source}: inspect finding', 'sample', review, source, phase=0),
                event(f'source {source}: promote finding', 'promote', review, source, source_board=board, object_id=2, kind_id=2),
                event(f'source {source}: contact publish', 'contact', publish, source)]
    out += [event('suspend scan holding', 'suspend', a, 9),
            event('resume scan', 'resume', a, 9),
            event('spawn correction relationship', 'act', review, 9),
            event('close scan A', 'finish', a, 9),
            event('cite correction genealogy', 'cite', review, 9)]
    return out


def settlement():
    escrow, left, right = (1, 2), (1, 3), (1, 4)
    out = [event('grant release condition', 'grant', escrow, 1, scope=(1, 1)),
           event('record counterparty contact', 'contact', right, 1)]
    for invoice in range(1, 9):
        out += [event(f'invoice {invoice}: place escrow', 'transfer', escrow, invoice, amount=2),
                event(f'invoice {invoice}: sample balance', 'sample', escrow, invoice, phase=0),
                event(f'invoice {invoice}: condition checked', 'observe', escrow, invoice),
                event(f'invoice {invoice}: partial settlement', 'transfer', left, invoice, amount=1),
                event(f'invoice {invoice}: settle remainder', 'transfer', right, invoice, amount=1)]
    out += [event('reverse linked leg', 'reverse', right, 8, amount=1),
            event('repay reversed leg', 'transfer', left, 8, amount=1),
            event('close escrow', 'finish', escrow, 9),
            event('check zero book', 'balance', escrow, 9)]
    return out


def board_profiles(events):
    """The source corpus is sparse; every added value is a named assumption.

    Time unit is one hour. horizon_kind: 2 bounded, 3 standing review.
    Reason: 0 root, 1 serves, 3 replaces, 4 contests, 5 watches.
    Purpose IDs are local to each fixture. A child's declared values are
    repeated for comparison, rather than assuming a free inheritance rule.
    """
    first = events[0]['name']
    if first == 'grant operator':
        reasons, horizon, kind, pace, mode = (0, 1, 1, 4), 720, 2, 24, 1
        reported_paths = ((1, 2, 5),)
    elif first == 'grant executor manifest':
        # Review and publishing relations are plausible candidate assignments;
        # the corpus does not state them. Two scans are separate causes.
        reasons, horizon, kind, pace, mode = (0, 1, 1, 5, 1), 168, 3, 168, 2
        reported_paths = ((1, 2, 6), (1, 3, 7))
    elif first == 'grant release condition':
        # Seven-day bound is an explicit experimental choice; corpus says only
        # bounded. Counterparty relations are likewise assumptions.
        reasons, horizon, kind, pace, mode = (0, 1, 1, 1), 168, 2, 0, 1
        reported_paths = ()
    else:
        raise ValueError(first)
    base = [((1,) if index == 1 else (1, index),
             dict(purpose=index, reason=reason, horizon=horizon,
                  horizon_kind=kind, pace=pace, mode=mode))
            for index, reason in enumerate(reasons, 1)]
    # Candidate reported observation boards are explicit children; their
    # creation and metadata are charged. Their watches relation is stipulated.
    for index, path in enumerate(reported_paths, len(base) + 1):
        base.append((path, dict(purpose=index, reason=5, horizon=horizon,
                    horizon_kind=kind, pace=pace, mode=mode, frame=1)))
    return base


def correction_profile():
    # Standing weekly research correction replaces identified prior item 1.
    return (1, 4, 6), dict(purpose=6, reason=3, reason_target=1,
                           horizon=168, horizon_kind=3, pace=168, mode=2)


def build(form, child_count, events):
    entries = []
    labels = []
    profiles = board_profiles(events)
    assert child_count <= len(profiles)
    for child, (path, details) in enumerate(profiles, 1):
        created = opening(path, form, **details)
        entries.extend(created)
        labels.extend(f'open board {child}: {e.op}' for e in created)
    for item in events:
        if item['name'] == 'spawn correction relationship':
            # A real candidate opening, not an ordinary act placeholder.
            # reason=3 is the local dictionary's 'replaces' relation.
            path, details = correction_profile()
            correction = opening(path, form, **details)
            entries.extend(correction)
            labels.extend(f"{item['name']}: {e.op}" for e in correction)
        else:
            entries.append(item['entry'])
            labels.append(item['name'])
    assert len(entries) == len(labels)
    return {'act_names': labels, **price(entries),
            # Candidate UI assumption: one action per persisted entry.
            'author_steps_proxy': len(entries)}


def main():
    scenarios = {'S1-manufacturing': (4, manufacture()),
                 'S2-research': (5, research()),
                 'S3-settlement': (4, settlement())}
    output = {}
    for name, (boards, events) in scenarios.items():
        assert len(events) + boards >= 50, (name, len(events), boards)
        output[name] = {form: build(form, boards, events) for form in
                        ('centre', 'alpha-separate', 'alpha-inline')}
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
