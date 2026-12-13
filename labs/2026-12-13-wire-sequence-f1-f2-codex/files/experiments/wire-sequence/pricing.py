#!/usr/bin/env python3
"""Illustrative byte ledger, not a STREAM encoder or legality implementation."""
import json

# Each item is an explicit authoring action. The setup and context of each
# scenario are shared; the arrays describe the complete incremental sequence.
SEQUENCES = {
    'initiate': ['open'],
    'suspend': ['open', 'suspend'],
    'resume': ['open', 'suspend', 'resume'],
    'promote': ['open', 'report', 'promote'],
    'contact': ['open', 'contact'],
    'grant': ['open', 'grant'],
    'settle': ['open', 'offer', 'settle'],
    'reverse': ['open', 'offer', 'settle', 'reverse'],
}

def u(n):
    if n < 0: raise ValueError('unsigned only')
    return max(1, (n.bit_length() + 6) // 7)

def envelope(depth, recorder=True, time=True):
    if not 1 <= depth <= 4: raise ValueError('model covers depth 1..4')
    return 1 + u(depth) + 3 * depth + 2 + 2 + int(time) + 2 * int(recorder)

def sequence(actions, implicit, focus=False):
    # 2-byte lead/signifier; short explicit target 1 byte, recorder 2,
    # time 1; focus declaration control + short reference 2 bytes.
    # An opener is conservatively explicit; all other actions are assumed
    # to have a single resolved target. This is a cost scenario, not proof.
    return sum(2 + (1 if i == 0 or not implicit else 0) + 2 + 1
               for i, _ in enumerate(actions)) + (2 if focus and len(actions) > 1 else 0)

def report():
    return {'assumptions': 'short refs, one-byte time and recorder reference; unique target after opener; no payload',
            'sequences': {name: {'actions': acts, 'author_steps': len(acts),
                         'explicit_bytes': sequence(acts, False),
                         'implicit_bytes': sequence(acts, True),
                         'focus_bytes': sequence(acts, True, True)}
                          for name, acts in SEQUENCES.items()},
            'cross_board': {str(d): {'bare': envelope(d, False), 'recorder': envelope(d)} for d in range(1, 5)}}

if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
