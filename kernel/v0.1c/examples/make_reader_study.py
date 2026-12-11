"""Build the fictional, kernel-replayed Reader visual-study log once.

Usage: python3 kernel/v0.1c/examples/make_reader_study.py DESTINATION
DESTINATION must not already exist. Never points at or modifies a real log.
"""
import argparse
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'cli'))
import stream
import seed


def fixture():
    policy = {'policy': 'stream/0.1c', 'values': dict(stream.STARTER)}
    policy_hash = hashlib.sha256(stream.canonical(policy)).hexdigest()
    genesis = {'c': 0, 'phase': 'instant', 'est': False, 'roles': 's',
               'carry': {'s': {'new': True, 'kind': 1}}, 'extras': {
                   'rec': {'new': True, 'kind': 0}, 'genesis': {
                       'clock': 'ntp', 'log': 'Reader study', 'policy': policy_hash,
                       'seed': seed.SEED, 'roots': ['Example owner'], 'time-unit': '1s', 'tz': 'UTC'}}}
    anchor = {'c': 34, 'phase': 'instant', 'est': False, 'roles': 'skm',
              'carry': {'s': {'reg': 13}, 'k': {'reg': 8}, 'm': {'int': 100}}, 'extras': {'rec': {'reg': 14}}}
    establishment = {'c': 6, 'phase': 'instant', 'est': False, 'roles': 'sokm',
                     'carry': {'s': {'new': True, 'kind': 11}, 'o': {'new': True, 'kind': 4},
                               'k': {'new': True, 'kind': 6}, 'm': {'steps': 50000}},
                     'extras': {'rec': {'reg': 14}, 'step': 2}}
    grant = {'c': 12, 'phase': 'instant', 'est': False, 'roles': 'sok',
             'carry': {'s': {'new': True, 'kind': 0}, 'o': {'reg': 13}, 'k': ['anchor']},
             'extras': {'rec': {'reg': 14}, 'valid': {'from': 150}}}
    pending = {'c': 22, 'phase': 'instant', 'est': False, 'roles': 'sokm',
               'carry': {'s': {'reg': 16}, 'o': {'new': True, 'kind': 4},
                         'k': {'reg': 17}, 'm': {'steps': 1200}}, 'extras': {'rec': {'reg': 14}}}
    settle = {'move': ['sigma'], 'cites': 1, 'extras': {'rec': {'reg': 14}}}
    reading = {'c': 66, 'phase': 'sample', 'est': False, 'roles': 'sokm',
               'carry': {'s': {'reg': 16}, 'o': {'reg': 19}, 'k': {'reg': 17}, 'm': {'int': 123}},
               'extras': {'rec': {'reg': 14}, 'src': {'reg': 14}}}
    refused = {**reading, 'c': 98}  # Stored resource bit conflicts with the actual kind class.
    entries = [genesis, anchor, establishment, grant, pending, settle, reading, refused]
    items = [{'control': 'preamble', 'kernel': seed.SEED}, {'control': 'segment', 'prev': '00' * 32}]
    items += [{'entry': [entry]} for entry in entries]
    items.append({'control': 'seal'})
    original = stream.w.encode(items)
    prior_items, _, _ = stream.w.read_log(original)
    note_about_log = {'c': 2, 'phase': 'instant', 'est': False, 'roles': 'sokm',
        'carry': {'s': {'reg': 13}, 'o': {'new': True, 'kind': 5}, 'k': {'new': True, 'kind': 2},
                  'm': {'str': 'Reviewed the Reader study; the next step is a clearer entry line.'}},
        'extras': {'rec': {'reg': 14}}}
    note_about_book = {'c': 2, 'phase': 'instant', 'est': False, 'roles': 'sokm',
        'carry': {'s': {'reg': 16}, 'o': {'reg': 13}, 'k': {'reg': 21},
                  'm': {'str': 'Operations is the book used in this fictional example.'}},
        'extras': {'rec': {'reg': 14}}}
    reported_note = {'c': 66, 'phase': 'sample', 'est': False, 'roles': 'sokm',
        'carry': {'s': {'reg': 19}, 'o': {'reg': 13}, 'k': {'reg': 21},
                  'm': {'str': 'The Reserve book is ready for review.'}},
        'extras': {'rec': {'reg': 14}, 'src': {'reg': 14}}}
    # A second sealed segment keeps the exact original eight-entry prefix.
    suffix = stream.w.encode([{'control': 'segment', 'prev': prior_items[-1]['chain']},
        *({'entry': [fact]} for fact in (note_about_log, note_about_book, reported_note)),
        {'control': 'seal'}])
    notes_log = original + suffix
    note_items, _, _ = stream.w.read_log(notes_log)
    root, log = {'reg': 14}, {'reg': 13}
    def new(kind):
        return {'new': True, 'kind': kind}
    def note(subject, obj, text, cell=2, phase='instant'):
        return {'c': cell, 'phase': phase, 'est': False, 'roles': 'sokm',
                'carry': {'s': subject, 'o': obj, 'k': {'reg': 21}, 'm': {'str': text}},
                'extras': {'rec': root, **({'src': root} if cell & 64 else {})}}
    def movement(steps, pending=False):
        return {'c': 22 if pending else 6, 'phase': 'instant', 'est': False, 'roles': 'sokm',
                'carry': {'s': {'reg': 16}, 'o': {'reg': 19}, 'k': {'reg': 17}, 'm': {'steps': steps}},
                'extras': {'rec': root}}
    def inside(subject, boundary, phase='instant'):
        return {'c': 0, 'phase': phase, 'est': False, 'roles': 'so',
                'carry': {'s': subject, 'o': boundary}, 'extras': {'rec': root}}
    scenario = [
        inside(new(0), log),
        note(new(5), log, 'An order for a small batch of parts was recorded.'),
        note(new(5), log, 'A production task was prepared for the order.'),
        note(new(5), log, 'A workshop machine was selected for the task.'),
        note({'reg': 22}, {'reg': 23}, 'The operator is assigned to the order.'),
        note({'reg': 23}, {'reg': 24}, 'The order is associated with the production task.'),
        note({'reg': 25}, log, 'The machine inspection reported three completed checks.', 66, 'sample'),
        movement(250, True),
        {'move': ['sigma'], 'cites': 1, 'extras': {'rec': root}},
        note({'reg': 23}, {'reg': 25}, 'The order is associated with the workshop machine.'),
        note({'reg': 24}, {'reg': 25}, 'The task was prepared for this machine.'),
        movement(75),
        {'c': 34, 'phase': 'instant', 'est': False, 'roles': 'skm',
         'carry': {'s': log, 'k': {'reg': 8}, 'm': {'int': 200}}, 'extras': {'rec': root}},
        note({'reg': 22}, {'reg': 24}, 'The operator recorded a handoff for the task.'),
        note({'reg': 23}, {'reg': 22}, 'The order was reviewed with the operator.'),
        inside(new(5), log, 'begin'),
        {**inside({'reg': 26}, log, 'end'), 'links': [{'kind': 'cites', 'back': 1}]},
        [note({'reg': 22}, {'reg': 25}, 'The operator inspected the machine.'),
         note({'reg': 25}, {'reg': 22}, 'The machine inspection was acknowledged by the operator.')],
        {'move': ['mu'], 'cites': 6, 'extras': {'rec': root}},
        inside(new(1), log),
        inside(new(1), {'reg': 27}),
        inside({'reg': 25}, {'reg': 28}),
    ]
    third = stream.w.encode([{'control': 'segment', 'prev': note_items[-1]['chain']},
        *({'entry': fact if isinstance(fact, list) else [fact]} for fact in scenario),
        {'control': 'seal'}])
    data = notes_log + third
    status, verdicts = stream.replay_log(data, policy)
    expected = [(True, 0)] * 7 + [(False, 500)] + [(True, 0)] * 25
    observed = [(verdicts[i].accepted, verdicts[i].code) for i in range(1, 34)]
    if status['status'] != 'complete' or observed != expected:
        raise ValueError(f'Example replay differs from expected: {status}, {observed}')
    return data, policy


def labels():
    return {'pack': 'stream/labels', 'version': 1, 'labels': {
        '1.0.s': 'Study log', '1.0.rec': 'Owner', '3.0.s': 'Outside',
        '3.0.o': 'Operations', '3.0.k': 'Study units', '4.0.s': 'Delegate',
        '5.0.o': 'Reserve', '9.0.o': 'Study note', '9.0.k': 'Journal note',
        '12.0.s': 'Operator', '13.0.s': 'Order', '14.0.s': 'Production task',
        '15.0.s': 'Workshop machine', '27.0.s': 'Inspection activity',
        '31.0.s': 'Workshop building', '32.0.s': 'Production zone'}, 'steps': {}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    data, policy = fixture()
    args.destination.mkdir(parents=False, exist_ok=False)
    (args.destination / 'log.stream').write_bytes(data)
    (args.destination / 'policy.json').write_bytes(stream.canonical(policy))
    (args.destination / 'labels.json').write_bytes(stream.canonical(labels()))
    print('Created fictional Reader study: 33 entries, 32 accepted, 1 refused.')


if __name__ == '__main__':
    main()
