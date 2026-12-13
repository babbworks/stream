#!/usr/bin/env python3
"""Deterministic, explicitly synthetic expansions of the three sector outlines.

This produces concrete pricing inputs, not evidence of legal execution. Every
business event is named and one line in the output. Repeated batches are
separate items with their own identifiers, not duplicated identical retries.
"""
import json
from pricing import Entry, opening, price


def event(name, op, board, subject, *, actor=1, delta=1, phase=3, amount=None):
    # Model fields: subject identity and phase. Real content and dictionary
    # distribution are outside this candidate layout.
    fields = ((20, subject), (21, phase))
    if amount is not None:
        fields += ((22, amount),)
    return {'name': name, 'entry': Entry(op, board, actor, delta, fields)}


def manufacture():
    b = (1, 2)
    out = [event('grant operator', 'grant', b, 1),
           event('reserve stock', 'reserve', b, 1, amount=8)]
    for batch in range(1, 9):
        out.extend(event(f'batch {batch}: {name}', op, b, batch, phase=phase,
                         amount=1 if op == 'transfer' else None)
                   for name, op, phase in (
                       ('begin cut', 'begin', 2), ('sample dimension', 'sample', 0),
                       ('finish cut', 'finish', 1), ('inspect result', 'observe', 0),
                       ('transfer completed brackets', 'transfer', 3)))
    out += [event('quality hold', 'hold', b, 9),
            event('report defect', 'observe', b, 9),
            event('promote defect', 'promote', b, 9),
            event('suspend consuming', 'suspend', b, 9),
            event('resume before expiry', 'resume', b, 9),
            event('close inspection', 'finish', (1, 3), 9),
            event('offer closure to rework', 'close_offer', (1, 4), 9)]
    return out


def research():
    a, b, review, publish = (1, 2), (1, 3), (1, 4), (1, 5)
    out = [event('grant executor manifest', 'grant', a, 1)]
    for source in range(1, 9):
        board = a if source % 2 else b
        out += [event(f'source {source}: observe reported', 'observe', board, source),
                event(f'source {source}: contact review', 'contact', review, source),
                event(f'source {source}: inspect finding', 'sample', review, source, phase=0),
                event(f'source {source}: promote finding', 'promote', review, source),
                event(f'source {source}: contact publish', 'contact', publish, source)]
    out += [event('suspend scan holding', 'suspend', a, 9),
            event('resume scan', 'resume', a, 9),
            event('spawn correction relationship', 'act', review, 9),
            event('close scan A', 'finish', a, 9),
            event('cite correction genealogy', 'cite', review, 9)]
    return out


def settlement():
    escrow, left, right = (1, 2), (1, 3), (1, 4)
    out = [event('grant release condition', 'grant', escrow, 1),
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


def build(form, child_count, events):
    entries = []
    labels = []
    for child in range(1, child_count + 1):
        path = (1,) if child == 1 else (1, child)
        created = opening(path, form, purpose=child, reason=child)
        entries.extend(created)
        labels.extend(f'open board {child}: {e.op}' for e in created)
    for item in events:
        if item['name'] == 'spawn correction relationship':
            # A real candidate opening, not an ordinary act placeholder.
            # reason=3 is the local dictionary's 'replaces' relation.
            correction = opening((1, 4, 6), form, purpose=6, mode=2, reason=3)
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
