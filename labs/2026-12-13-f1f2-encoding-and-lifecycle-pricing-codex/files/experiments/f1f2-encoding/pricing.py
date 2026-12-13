#!/usr/bin/env python3
"""Reproducible candidate entry pricing. This is not a Stream implementation."""
from __future__ import annotations

import json
from dataclasses import dataclass


def varint(value: int) -> bytes:
    if value < 0:
        raise ValueError(value)
    output = bytearray()
    while value >= 128:
        output.append((value & 127) | 128)
        value >>= 7
    output.append(value)
    return bytes(output)


def read_varint(data: bytes, offset: int) -> tuple[int, int]:
    start = offset
    value = shift = 0
    while True:
        if offset >= len(data) or shift > 63:
            raise ValueError('truncated or oversized varint')
        part = data[offset]
        offset += 1
        value |= (part & 127) << shift
        if not part & 128:
            break
        shift += 7
    if data[start:offset] != varint(value):
        raise ValueError('non-canonical varint')
    return value, offset


# Numeric dictionary identifiers are a model input. Exchanging the dictionary,
# board genesis, signatures/seals and causal ordering is not included. The
# candidate sequence frame is charged. Depth steps are short triplets.
OP = {name: i + 1 for i, name in enumerate((
    'initiate', 'alpha', 'annotate', 'suspend', 'resume', 'promote',
    'close_offer', 'consent_request', 'grant', 'admit', 'auto_grant',
    'auto_accept', 'act', 'sample', 'transfer', 'contact', 'observe',
    'reserve', 'begin', 'finish', 'reverse', 'hold', 'cite', 'balance',
))}
META = {'purpose': 1, 'horizon': 2, 'pace': 3, 'mode': 4, 'reason': 5,
        'horizon_kind': 6, 'reason_target': 7}


@dataclass(frozen=True)
class Entry:
    op: str
    board: tuple[int, ...] = (1,)
    actor: int = 1
    delta: int = 1
    fields: tuple[tuple[int, int], ...] = ()
    frame: int = 0


def encode(entry: Entry) -> bytes:
    """Candidate: selector, depth/triplets, signifier, delta, extras+recorder,
    field count then tag/value pairs. Each field and ID is an unsigned varint.
    """
    keys = [key for key, _ in entry.fields]
    if keys != sorted(set(keys)):
        raise ValueError('field tags must be unique and increasing')
    path = varint(len(entry.board)) + b''.join(
        varint(birth) + varint(0) + varint(0) for birth in entry.board)
    fields = b''.join(varint(key) + varint(value) for key, value in entry.fields)
    if entry.frame not in (0, 1):
        raise ValueError('invalid stored F bit')
    # The operation number is a surrogate, not the full generated coordinate.
    # Bit 6 explicitly carries F as in the owner decision d-111.
    signifier = OP[entry.op] | (entry.frame << 6)
    return (b'\x01' + path + varint(signifier) + varint(entry.delta)
            + b'\x01' + varint(entry.actor) + varint(len(entry.fields)) + fields)


def decode(data: bytes) -> Entry:
    if not data or data[0] != 1:
        raise ValueError('selector')
    depth, pos = read_varint(data, 1)
    board = []
    for _ in range(depth):
        birth, pos = read_varint(data, pos)
        fact, pos = read_varint(data, pos)
        child, pos = read_varint(data, pos)
        if fact or child:
            raise ValueError('unsupported path component')
        board.append(birth)
    signifier, pos = read_varint(data, pos)
    if signifier >= 128:
        raise ValueError('oversized surrogate signifier')
    frame, op = signifier >> 6, signifier & 63
    delta, pos = read_varint(data, pos)
    if pos >= len(data) or data[pos] != 1:
        raise ValueError('recorder extras')
    actor, pos = read_varint(data, pos + 1)
    count, pos = read_varint(data, pos)
    fields = []
    for _ in range(count):
        key, pos = read_varint(data, pos)
        value, pos = read_varint(data, pos)
        if fields and key <= fields[-1][0]:
            raise ValueError('non-canonical or duplicate field tag')
        fields.append((key, value))
    if pos != len(data) or op not in OP.values():
        raise ValueError('trailing data or unknown operation')
    return Entry(next(k for k, v in OP.items() if v == op), tuple(board), actor,
                 delta, tuple(fields), frame)


def metadata(**values: int) -> tuple[tuple[int, int], ...]:
    return tuple((META[k], v) for k, v in values.items())


def opening(board: tuple[int, ...], form: str, *, purpose: int = 1,
            horizon: int = 30, pace: int = 1, mode: int = 1,
            reason: int = 1, horizon_kind: int = 2,
            reason_target: int | None = None, frame: int = 0) -> list[Entry]:
    fields = metadata(purpose=purpose, horizon=horizon, pace=pace,
                      mode=mode, reason=reason, horizon_kind=horizon_kind)
    if reason_target is not None:
        fields += metadata(reason_target=reason_target)
    if form == 'centre':
        return [Entry('initiate', board, fields=fields, frame=frame)]
    if form == 'alpha-separate':
        # The metadata is authored at the same logical instant as its opening;
        # an extra entry must not silently shift the rest of the scenario.
        return [Entry('alpha', board, frame=frame),
                Entry('annotate', board, delta=0, fields=fields, frame=frame)]
    if form == 'alpha-inline':
        return [Entry('alpha', board, fields=fields, frame=frame)]
    raise ValueError(form)


def price(entries: list[Entry]) -> dict:
    encoded = [encode(e) for e in entries]
    assert [decode(b) for b in encoded] == entries
    frame = b'F1P1' + varint(len(encoded)) + b''.join(
        varint(len(record)) + record for record in encoded)
    assert frame[:4] == b'F1P1'
    count, pos = read_varint(frame, 4)
    restored = []
    for _ in range(count):
        size, pos = read_varint(frame, pos)
        if pos + size > len(frame):
            raise ValueError('truncated record')
        restored.append(decode(frame[pos:pos + size]))
        pos += size
    assert pos == len(frame) and restored == entries
    raw = sum(map(len, encoded))
    return {'entries': len(entries), 'bytes': len(frame),
            'entry_bytes': raw, 'framing_bytes': len(frame) - raw,
            'lengths': [len(b) for b in encoded],
            'hex': [b.hex() for b in encoded]}


def lifecycle(form: str) -> dict[str, list[Entry]]:
    # These are alternatives with explicit stipulated operations, not claims
    # that alpha or gen-spec has this concrete wire or transition semantics.
    root = (1,)
    child = (1, 2)
    opened = opening(child, form)
    return {
        'initiate': opened,
        'suspend_resume_consuming': opening(child, form, mode=1) + [
            Entry('suspend', child), Entry('resume', child, delta=5)],
        'suspend_resume_holding': opening(child, form, mode=2) + [
            Entry('suspend', child), Entry('resume', child, delta=5)],
        # Existing reported and enacted boards assumed. Explicitly charge a
        # three-level reported source path in addition to the destination.
        'promote': [Entry('observe', (1, 2, 5), fields=((20, 1), (23, 1), (24, 1)), frame=1),
                    Entry('promote', child, fields=((20, 1), (23, 1), (24, 1),
                        (25, 3), (26, 1), (27, 0), (28, 0), (29, 2), (30, 0),
                        (31, 0), (32, 5), (33, 0), (34, 0)))],
        'close_offer': [Entry('close_offer', child, fields=((13, 2),))],
        # One foreign owner; actor 1 holds boundary authority, actor 2 member
        # authority. Request/grant identifiers and target references are model
        # fields; routing and authentication are excluded.
        'cross_owner_manual': [Entry('consent_request', root, 1, fields=((14, 2),)),
            Entry('grant', root, 2, fields=((15, 1),)),
            Entry('admit', child, 1, fields=((16, 2), (17, 1)))],
        'cross_owner_both_manual': [Entry('consent_request', root, 3, fields=((14, 1),)),
            Entry('consent_request', root, 3, fields=((14, 2),)),
            Entry('grant', root, 1, fields=((15, 3),)),
            Entry('grant', root, 2, fields=((15, 3),)),
            Entry('admit', child, 3, fields=((16, 2), (17, 1)))],
        # New auto-accept grant is an unadopted proposal; no assumption about
        # whether an additional acceptance entry is required is hidden.
        'cross_owner_auto_once_explicit_receipt': [Entry('auto_grant', root, 2,
            fields=((15, 1), (18, 1))), Entry('consent_request', root, 1,
            fields=((14, 2),)), Entry('auto_accept', root, 2, fields=((19, 1),)),
            Entry('admit', child, 1, fields=((16, 2), (17, 1)))],
        'cross_owner_auto_existing_explicit_receipt': [
            Entry('consent_request', root, 1, fields=((14, 2),)),
            Entry('auto_accept', root, 2, fields=((19, 1),)),
            Entry('admit', child, 1, fields=((16, 2), (17, 1)))],
        'cross_owner_existing_standing_grant': [Entry('admit', child, 1,
            fields=((16, 2), (17, 1)))],
    }


def main() -> None:
    for n in (0, 1, 127, 128, 16383, 16384):
        assert read_varint(varint(n), 0) == (n, len(varint(n)))
    # A duplicate tag is not a second spelling of the same record.
    try:
        encode(Entry('act', fields=((20, 1), (20, 2))))
    except ValueError:
        pass
    else:
        raise AssertionError('duplicate tag accepted by encoder')
    canonical = encode(Entry('act', fields=((20, 1), (21, 1))))
    assert canonical[-5:] == bytes((2, 20, 1, 21, 1))
    duplicate = canonical[:-2] + bytes((20, 1))
    try:
        decode(duplicate)
    except ValueError:
        pass
    else:
        raise AssertionError('duplicate tag accepted by decoder')
    result = {form: {name: price(entries) for name, entries in lifecycle(form).items()}
              for form in ('centre', 'alpha-separate', 'alpha-inline')}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
