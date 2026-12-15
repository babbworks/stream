#!/usr/bin/env python3
"""Account for selected charged components; not a valid removal experiment."""
import json
from corpus import build, manufacture, research, settlement
from pricing import decode, encode, varint


def main():
    output = {}
    for name, boards, events in (('S1', 4, manufacture()), ('S2', 5, research()),
                                 ('S3', 4, settlement())):
        result = build('centre', boards, events)
        entries = [decode(bytes.fromhex(h)) for h in result['hex']]
        reported = [entry for entry in entries if entry.op == 'initiate' and entry.frame == 1]
        promotions = [entry for entry in entries if entry.op == 'promote']
        # Include each entry's own length prefix but not a second container
        # header. These entries already belong to the one measured frame.
        board_bytes = sum(len(varint(len(encode(e)))) + len(encode(e)) for e in reported)
        source_bytes = 0
        for entry in promotions:
            fields = dict(entry.fields)
            depth = fields[25]
            keys = [25] + [26 + i for i in range(depth * 3)]
            assert all(k in fields for k in keys)
            component = sum(len(varint(k)) + len(varint(fields[k])) for k in keys)
            # Verify that removing those fields would not alter this record's
            # length-prefix width in the bounded fixture. No claim is made
            # that the resulting sequence is valid or decodable as Stream.
            length = len(encode(entry))
            assert len(varint(length)) == len(varint(length - component))
            source_bytes += component
        subtotal = board_bytes + source_bytes
        output[name] = {'total_bytes':result['bytes'], 'reported_openings':len(reported),
            'reported_openings_bytes_including_entry_frames':board_bytes,
            'promotions':len(promotions), 'promotion_source_path_field_bytes':source_bytes,
            'selected_component_bytes':subtotal,
            'selected_component_percent':round(100 * subtotal / result['bytes'], 2)}
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
