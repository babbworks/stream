#!/usr/bin/env python3
"""Price one explicit UTF-8 event-name manifest around the proxy sequence.

The manifest supplies the event labels consumed by replay.py; it is not a
complete domain schema, source dictionary, authentication or native wire.
"""
import json
from corpus import build, manufacture, research, settlement
from pricing import read_varint, varint


def pack(boards, events, form):
    built = build(form, boards, events)
    names = built['act_names']
    records = [bytes.fromhex(h) for h in built['hex']]
    frame = b'F1P1' + varint(len(records)) + b''.join(
        varint(len(record)) + record for record in records)
    assert len(frame) == built['bytes']
    manifest = bytearray(varint(len(events)))
    offsets = []
    for item in events:
        label = item['name']
        # A correction expands into an opening and (for separate metadata) an
        # annotation. Its label attaches to the opening, not the annotation.
        matches = [i for i, value in enumerate(names)
                   if value == label or (label == 'spawn correction relationship'
                       and value in (label + ': initiate', label + ': alpha'))]
        assert len(matches) == 1
        index = matches[0]
        raw = label.encode('utf-8')
        manifest += varint(index) + varint(len(raw)) + raw
        offsets.append((index, label))
    envelope = b'F1M1' + varint(len(manifest)) + bytes(manifest) + varint(len(frame)) + frame
    # Parse the actual bytes, including entry associations and length widths.
    assert envelope[:4] == b'F1M1'
    manifest_size, pos = read_varint(envelope, 4)
    end = pos + manifest_size
    count, pos = read_varint(envelope, pos)
    restored = []
    for _ in range(count):
        index, pos = read_varint(envelope, pos)
        size, pos = read_varint(envelope, pos)
        assert pos + size <= end
        label = envelope[pos:pos+size].decode('utf-8')
        pos += size
        assert index < len(records)
        restored.append((index, label))
    assert pos == end and restored == offsets
    frame_size, pos = read_varint(envelope, pos)
    assert frame_size == len(frame) and envelope[pos:] == frame
    return {'entries':len(records), 'labels':len(events),
            'external_manifest_sequence_bytes':len(frame),
            'inline_manifest_envelope_bytes':len(envelope),
            'inline_added_bytes':len(envelope)-len(frame),
            'manifest_payload_bytes':len(manifest)}


def main():
    out = {}
    for name, boards, events in [('S1',4,manufacture()), ('S2',5,research()),
                                  ('S3',4,settlement())]:
        out[name] = {form:pack(boards, events, form)
                     for form in ('centre','alpha-separate','alpha-inline')}
    print(json.dumps({'scenarios':out, 'qualification':
        'UTF-8 labels and short entry indices only; event semantics, purpose '
        'and identity dictionaries, authentication and distribution remain extra'},
        indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
