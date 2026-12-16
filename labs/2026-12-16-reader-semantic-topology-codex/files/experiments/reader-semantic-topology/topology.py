#!/usr/bin/env python3
"""Derived Reader topology from Verb Table v1 and frozen prototype vectors.

Position neighbours are coordinate edits, not legal acts. State edges are
observed on exact replay prefixes; absence of an edge says nothing universal.
"""
import argparse
import csv
import difflib
import hashlib
import json
import shutil
import sys
import tempfile
from collections import Counter, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LAB = next((ROOT / 'labs').glob('2026-12-13-gen-spec-kernel-prototype-*/files/experiments/gen-spec-kernel'))
AXES = ((64, 'F'), (32, 'S'), (16, 'M'), (8, 'O'), (4, 'R-high'), (2, 'R-low'), (1, 'D'))


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode()


def positions():
    with (ROOT / 'design/verb-table/verb-table-v1.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    found = {int(r['c']): {'position': int(r['c']), 'name': r['v1_name'],
                          'bits': r['bits'], 'stem': r['stem'], 'status': r['status']} for r in rows}
    assert set(found) == set(range(128)) and len(rows) == 128
    for c, row in found.items():
        row['neighbours'] = [{'position': c ^ mask, 'axis': label,
                              'name': found[c ^ mask]['name']} for mask, label in AXES]
    return found


def name_similarity(a, b):
    return round(difflib.SequenceMatcher(None, a.casefold(), b.casefold(), autojunk=False).ratio(), 4)


def signatures(laws):
    states, _ = laws.admitted()
    result = {}
    for c in range(128):
        m, d = (c >> 4) & 1, c & 1
        result[c] = tuple(laws.step(s, (phase, m, d, ref))
                          for s in states for phase, _, _ in laws.PHASES for ref in laws.REFS)
    return result


def phase_distance(a, b, sig):
    """Hamming distance over phase-law outcomes; pseudo-distance on positions."""
    return sum(x != y for x, y in zip(sig[a], sig[b]))


def phase_graph(laws):
    states, _ = laws.admitted()
    nodes = [{'id': laws.NAMES[s], 'flags': list(s)} for s in states]
    edges = []
    for state in states:
        for phase, m, d, ref in laws.COORDS:
            result = laws.step(state, (phase, m, d, ref))
            edges.append({'source': laws.NAMES[state],
                          'target': laws.NAMES[result[0]] if result is not None else None,
                          'outcome': 'accepted' if result is not None else 'not admitted by phase model',
                          'event': {'phase': phase, 'M': m, 'D': d, 'reference': ref},
                          'effect_delta': result[1] if result is not None else None})
    unreachable = [[a['id'], b['id']] for a in nodes for b in nodes
                   if shortest(edges, a['id'], b['id']) is None]
    terminal = [s['id'] for s in nodes if not any(e['source'] == s['id'] and
                e['outcome'] == 'accepted' and e['event']['phase'] != 'sample' for e in edges)]
    return {'qualification': 'Eight-state phase-law model only; absence here is not a full kernel refusal.',
            'nodes': nodes, 'edges': edges, 'unreachable_ordered_pairs': unreachable,
            'no_non_sample_continuation': terminal}


def vectors(folder, kernel, replay):
    records = []
    for name in ('gen-vectors-new.jsonl', 'gen-vectors-ported.jsonl'):
        records += [json.loads(line) for line in (folder / name).read_text().splitlines()]
    excluded = [v['id'] for v in records if v.get('batches')]
    records = [v for v in records if not v.get('batches')]
    nodes = {'root': {'id': 'root', 'prefix_entries': 0, 'tainted': False}}
    edges = []
    for vector in records:
        assert not replay.check(vector), vector['id']
        k = kernel.GenKernel()
        node = 'root'
        for entry in vector['entries']:
            before = k.digests()
            verdict = k.submit(entry)
            outcome = replay.outcome(verdict)
            after = k.digests()
            # Prefix identity includes the complete entry and verdict. It does
            # not merge states merely because an effect digest happens to agree.
            dest = hashlib.sha256(canonical([node, entry, outcome, verdict.clause,
                                              verdict.family, k.tainted])).hexdigest()
            nodes.setdefault(dest, {'id': dest, 'prefix_entries': entry['pos'],
                                    'tainted': k.tainted is not None,
                                    'conformance': after['conformance'], 'effect': after['effect']})
            facts = entry.get('facts', [])
            c = facts[0].get('c') if len(facts) == 1 else None
            edges.append({'source': node, 'target': dest, 'vector': vector['id'],
                          'entry': entry['pos'], 'position': c if isinstance(c, int) and 0 <= c < 128 else None,
                          'phase': facts[0].get('phase') if len(facts) == 1 else None,
                          'outcome': outcome, 'clause': verdict.clause, 'family': verdict.family,
                          'reason': verdict.reason, 'effect_unchanged': before['effect'] == after['effect']})
            node = dest
        assert k.digests() == vector['end']
    return records, nodes, edges, excluded


def shortest(edges, source, target, outcomes=('accepted',)):
    out = {}
    for e in edges:
        if e['outcome'] in outcomes:
            out.setdefault(e['source'], []).append(e)
    q = deque([(source, [])]); seen = {source}
    while q:
        node, path = q.popleft()
        if node == target:
            return path
        for e in out.get(node, []):
            nxt = e['target']
            if nxt not in seen:
                seen.add(nxt); q.append((nxt, path + [e]))
    return None


def build():
    table = positions()
    with tempfile.TemporaryDirectory(prefix='stream-reader-topology-') as tmp:
        temp = Path(tmp); folder = temp/'experiments/gen-spec-kernel'
        shutil.copytree(LAB, folder, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        (temp/'kernel').symlink_to(ROOT/'kernel', target_is_directory=True)
        sys.path.insert(0, str(folder))
        import gen_kernel, run_vectors, phase_laws
        sig = signatures(phase_laws)
        phases = phase_graph(phase_laws)
        rows, nodes, edges, excluded = vectors(folder, gen_kernel, run_vectors)
        names = []
        for a in range(128):
            for b in range(a + 1, 128):
                names.append({'a': a, 'b': b, 'a_name': table[a]['name'], 'b_name': table[b]['name'],
                              'coordinate_distance': (a ^ b).bit_count(),
                              'phase_distance': phase_distance(a, b, sig),
                              'name_similarity': name_similarity(table[a]['name'], table[b]['name'])})
        # Deterministic examples deliberately include both kinds of mismatch.
        lexical_near = sorted((x for x in names if x['phase_distance'] > 0),
                              key=lambda x: (-x['name_similarity'], x['a'], x['b']))[:5]
        phase_same = sorted((x for x in names if x['phase_distance'] == 0),
                            key=lambda x: (x['name_similarity'], x['a'], x['b']))[:5]
        outgoing = Counter(e['source'] for e in edges)
        # Reachability follows only observed accepted edges, never refusals or unknowns.
        reachable = {'root'}; changed = True
        while changed:
            changed = False
            for e in edges:
                if e['outcome'] == 'accepted' and e['source'] in reachable and e['target'] not in reachable:
                    reachable.add(e['target']); changed = True
        return {'qualification': 'Derived experimental Reader view; observed replay edges only. '
                    'Coordinate neighbours are not legal continuations; phase distance is a partial '
                    'law-model pseudometric, not a full semantic metric. No adoption.',
                'sources': {'verb_table': 'design/verb-table/verb-table-v1.csv',
                            'vectors': [str(LAB.relative_to(ROOT)/n) for n in ('gen-vectors-new.jsonl','gen-vectors-ported.jsonl')],
                            'prototype': 'PR #128', 'fixture_limits': 'PR #132'},
                'positions': list(table.values()), 'state_nodes': list(nodes.values()), 'phase_model': phases,
                'observed_edges': edges,
                'summary': {'positions': len(table), 'coordinate_directed_edges': 128 * len(AXES),
                            'vectors': len(rows), 'observed_edges': len(edges),
                            'excluded_batch_vectors': excluded,
                            'outcomes': dict(Counter(e['outcome'] for e in edges)),
                            'prefix_nodes': len(nodes), 'accepted_only_reachable_nodes': len(reachable),
                            'not_reached_by_accepted_observed_edges': len(nodes)-len(reachable),
                            'observed_terminal_prefixes': sum(n not in outgoing for n in nodes),
                            'unseen_positions': sorted(set(range(128))-{e['position'] for e in edges if e['position'] is not None}),
                            'phase_signature_length': len(sig[0]),
                            'phase_signature_classes': len(set(sig.values())),
                            'phase_unreachable_ordered_pairs': len(phases['unreachable_ordered_pairs']),
                            'phase_no_non_sample_continuation': phases['no_non_sample_continuation'],
                            'phase_signatures_by_MD': {f'{m},{d}': [str(x) for x in sig[(m << 4) | d]]
                                                       for m in (0, 1) for d in (0, 1)},
                            'name_similar_phase_different': lexical_near,
                            'phase_same_name_dissimilar': phase_same}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--position', type=int, choices=range(128))
    parser.add_argument('--state', help='show an observed prefix node and outgoing edges')
    parser.add_argument('--distance', nargs=2, type=int, metavar=('POSITION_A', 'POSITION_B'))
    parser.add_argument('--phase-path', nargs=2, metavar=('FROM', 'TO'))
    parser.add_argument('--path', nargs=2, metavar=('SOURCE', 'TARGET'), help='shortest observed accepted path by node IDs')
    parser.add_argument('--summary', action='store_true')
    args = parser.parse_args(); data = build()
    if args.position is not None:
        selected = data['positions'][args.position]
        selected['observed_uses'] = [e for e in data['observed_edges'] if e['position'] == args.position]
        out = {'qualification': data['qualification'], 'position': selected}
    elif args.state:
        found = next((n for n in data['state_nodes'] if n['id'] == args.state), None)
        if found is None:
            parser.error('unknown state node')
        outgoing = [e for e in data['observed_edges'] if e['source'] == args.state]
        out = {'qualification': data['qualification'], 'state': found, 'observed_outgoing': outgoing,
               'frontier': 'no outgoing edge observed; not proof of a dead state' if not outgoing else 'observed candidates only'}
    elif args.distance:
        a, b = args.distance
        if not (0 <= a < 128 and 0 <= b < 128):
            parser.error('positions must be in 0..127')
        x, y = data['positions'][a], data['positions'][b]
        sig = data['summary']['phase_signatures_by_MD']
        ca, cb = f'{(a >> 4) & 1},{a & 1}', f'{(b >> 4) & 1},{b & 1}'
        out = {'qualification': data['qualification'], 'a': x['name'], 'b': y['name'],
               'coordinate_distance': (a ^ b).bit_count(),
               'phase_distance': sum(u != v for u, v in zip(sig[ca], sig[cb])),
               'phase_signature_length': len(sig[ca]),
               'name_similarity': name_similarity(x['name'], y['name'])}
    elif args.phase_path:
        model = data['phase_model']
        ids = {n['id'] for n in model['nodes']}
        if any(x not in ids for x in args.phase_path):
            parser.error('unknown phase state')
        path = shortest(model['edges'], *args.phase_path)
        out = {'qualification': model['qualification'], 'outcome': 'reachable in phase model' if path is not None else 'unreachable in phase model', 'edges': path}
    elif args.path:
        ids = {n['id'] for n in data['state_nodes']}
        if any(x not in ids for x in args.path):
            parser.error('unknown state node')
        path = shortest(data['observed_edges'], *args.path)
        out = {'qualification': data['qualification'], 'outcome': 'observed path' if path is not None else 'no observed accepted path', 'edges': path}
    elif args.summary:
        out = {'qualification': data['qualification'], 'summary': data['summary']}
    else:
        out = data
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
