#!/usr/bin/env python3
"""Inspect delivery intervals under one explicitly hypothetical pace gate.

The source specification does not define pace as a minimum interval. A
hard, no-buffer gate is deliberately only one candidate interpretation.
"""
import json
from corpus import build, manufacture, research, settlement
from pricing import decode


def measure(boards, events, suffix, minimum):
    results = {}
    for form in ('centre', 'alpha-separate', 'alpha-inline'):
        built = build(form, boards, events)
        now, last, last_accepted, rows = 0, None, None, []
        for name, encoded in zip(built['act_names'], built['hex']):
            entry = decode(bytes.fromhex(encoded))
            now += entry.delta
            if not name.endswith(suffix):
                continue
            interval = None if last is None else now - last
            accepted_interval = None if last_accepted is None else now - last_accepted
            accepted_gate = ('accept' if accepted_interval is None or accepted_interval >= minimum
                             else 'refuse')
            rows.append({'event':name, 'time_hours':now, 'interval_hours':interval,
                         # Compare successive authored attempts, not a
                         # rescheduling algorithm or accepted-event clock.
                         'candidate_hard_gate': 'accept' if interval is None or interval >= minimum else 'refuse',
                         'last_accepted_interval_hours':accepted_interval,
                         'candidate_accepted_clock_gate':accepted_gate,
                         'pace_ablated': 'accept'})
            last = now
            if accepted_gate == 'accept':
                last_accepted = now
        assert len(rows) == 8
        results[form] = rows
    assert results['centre'] == results['alpha-separate'] == results['alpha-inline']
    rows = results['centre']
    return {'minimum_interval_hours':minimum, 'events':rows,
            'candidate_gate_refusals':sum(r['candidate_hard_gate'] == 'refuse' for r in rows),
            'candidate_accepted_clock_refusals':sum(r['candidate_accepted_clock_gate'] == 'refuse' for r in rows),
            'paced_verdict_in_source_spec':'unknown',
            'same_logical_times_across_encodings':True}


def main():
    out = {
        'S1':measure(4, manufacture(), 'transfer completed brackets', 24),
        'S2':measure(5, research(), 'contact publish', 168),
        'S3':measure(4, settlement(), 'settle remainder', 0),
    }
    assert [out[k]['candidate_gate_refusals'] for k in ('S1','S2','S3')] == [7, 7, 0]
    assert [out[k]['candidate_accepted_clock_refusals'] for k in ('S1','S2','S3')] == [6, 7, 0]
    out['qualification'] = ('Two chosen hard-gate clocks applied to these authored times; '
        'neither is a gen-spec rule, a rescheduling algorithm or a native legality verdict.')
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
