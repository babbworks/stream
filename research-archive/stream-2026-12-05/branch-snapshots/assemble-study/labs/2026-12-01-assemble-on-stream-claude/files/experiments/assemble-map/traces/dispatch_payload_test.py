#!/usr/bin/env python3
"""Test the frozen Dispatch payload and its transfer envelope.

The chain, from the catalogue: A-069 freezes a Dispatch manifest
(builder, MAKE; frozen dispatch.json and SHA; DP id + manifest SHA;
"manifest is not permission to run"); A-070 authorizes the exact
manifest and executor (authorized human, gate event; DP id + manifest
SHA + gate receipt; H010 owner authorization); the artifact is
transferred to the worker (gap D1, resolved in notes/gaps-001.md as
CAPTURE c64 + a `records` link to the Dispatch).

Record-level only, like preparation_matrix_test.py and
dispatch_authority_test.py: it checks coordinate contrasts and record
structure against positions-128.csv. It does not run a reader. Records
with coordinate None are native Assemble acts, not Stream entries.
"""
import csv, hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dispatch-payload-002'
OUT.mkdir(exist_ok=False)
positions = {int(r['coordinate']): r for r in csv.DictReader((ROOT / 'positions-128.csv').open(encoding='utf-8'))}
records = []
results = {}


def h(text):
    return hashlib.sha256(text.encode()).hexdigest()


def add(step, coordinate, actor, subject, target, data, source, ev=None):
    p = positions[coordinate] if coordinate is not None else None
    r = {'step': step, 'coordinate': coordinate,
         'header': None if p is None else {
             'F': p['frame_world'], 'S': p['sign_substance'],
             'M': p['fact_possible'], 'O': p['self_other'],
             'R': p['relation'], 'D': p['direction']},
         'phase': 'instant', 'actor': actor, 'subject': subject,
         'target': target, 'data': data, 'source': source}
    if ev is not None:
        r['ev'] = ev
    records.append(r)
    return r


def same_except(a, b, *fields):
    ha, hb = positions[a], positions[b]
    keys = ['frame_world', 'sign_substance', 'fact_possible',
            'self_other', 'relation', 'direction']
    return (all(ha[k] == hb[k] for k in keys if k not in fields)
            and all(ha[f] != hb[f] for f in fields))


# --- The manifest: A-069's inputs, hashed into one SHA -------------------
manifest = {
    'questions': ['Q-EXAMPLE@1', 'Q-EXAMPLE@2'],
    'method': 'regional-news-research',
    'input_hashes': [h('source page 1'), h('source page 2')],
    'budget': '10.00',
    'expected_artifacts': ['digest:DG-EXAMPLE'],
    'basics': 'named-profile:standard',
}
manifest_sha = h(json.dumps(manifest, sort_keys=True))
dp = 'DP-EXAMPLE'
worker = 'worker:researcher'
executor = 'mach:thinkpad1'

# --- 1. Freeze: CREATE c2 registers the frozen identity ------------------
add('freeze-dispatch', 2, 'builder:make', dp, dp,
    {'manifest_sha': manifest_sha, 'manifest': manifest,
     'permission_to_run': False},
    'reference/make/docs/regional-routing.md#Dispatch-and-execution')
assert records[-1]['data']['manifest_sha'] == manifest_sha
assert records[-1]['data']['permission_to_run'] is False, \
    'A-069: the manifest is not permission to run'
results['freeze'] = 'CREATE c2 registers DP id + manifest SHA; the record carries no permission to run'

# --- 2. Immutability: a re-freeze with a different SHA conflicts ---------
revised = dict(manifest)
revised['budget'] = '12.00'
revised_sha = h(json.dumps(revised, sort_keys=True))
assert revised_sha != manifest_sha
add('revised-manifest-is-supersede', 3, 'builder:make', dp, 'DP-EXAMPLE@2',
    {'old_hash': manifest_sha, 'new_hash': revised_sha},
    'reference/make/docs/regional-routing.md#Dispatch-and-execution')
assert same_except(2, 3, 'direction'), 'CREATE and SUPERSEDE must differ only in D'
assert records[-1]['data']['old_hash'] == manifest_sha
results['immutability'] = 'a revised manifest is SUPERSEDE c3 (old SHA -> new SHA), not a re-freeze; the frozen identity does not change'

# --- 3. Gate: GRANT c12 authorizes the exact manifest + executor --------
add('authorize-dispatch', 12, 'owner:owner', dp, executor,
    {'permission': 'execute', 'manifest_sha': manifest_sha,
     'executor': executor, 'gate_receipt': 'gate:receipt-1'},
    'reference/make/docs/regional-routing.md#Dispatch-and-execution')
assert records[-1]['data']['manifest_sha'] == manifest_sha
assert records[-1]['data']['executor'] == executor
# A grant for a different SHA does not authorize this manifest.
assert revised_sha != records[-1]['data']['manifest_sha']
results['gate'] = 'GRANT c12 names DP id + manifest SHA + executor + gate receipt (H010); a grant for another SHA authorizes nothing here'

# --- 4. Assignment: ASSIGN c124 is possible, not permission --------------
add('assign-bounded-work', 124, 'operator:owner', dp, worker,
    {'scope': 'execute frozen regional assignment; reserve; research; report',
     'dispatch_hash': manifest_sha},
    'reference/make/docs/regional-routing.md#Dispatch-and-execution')
assert positions[12]['relation'] == positions[124]['relation'] == 'may'
assert positions[12]['self_other'] == positions[124]['self_other'] == 'other'
assert positions[12]['frame_world'] != positions[124]['frame_world'] \
    and positions[12]['sign_substance'] != positions[124]['sign_substance'] \
    and positions[12]['fact_possible'] != positions[124]['fact_possible'], \
    'GRANT and ASSIGN share R (may) and O (other) but differ in F/S/M'
results['assignment'] = 'ASSIGN c124 shares R (may) and O (other) with GRANT c12 but differs in F/S/M: the assignment is a possible, world, substance invitation, not the fact, frame, sign permission'

# --- 5. Transfer envelope: CAPTURE c64 + records link --------------------
freeze_pos = 1  # position of the freeze record in this log
add('capture-dispatch-artifact', 64, worker, dp, dp,
    {'artifact_hash': manifest_sha, 'source': dp, 'envelope_id': dp},
    'reference/make/docs/regional-routing.md#Dispatch-and-execution',
    ev={'records': [freeze_pos]})
assert records[-1]['data']['artifact_hash'] == manifest_sha
assert records[-1]['ev'] == {'records': [freeze_pos]}
assert records[-1]['header']['R'] == 'in'
assert not any(r['header'] and r['header']['R'] == 'to' for r in records), \
    'no quantity position is used for transport'
results['transfer'] = 'CAPTURE c64 + records link to the freeze; the envelope carries the manifest SHA and the DP id is stable across the transfer; no `to` used. Caveat (owner decision 2026-12-02): r3 refuses this c64 + records form with 610 (records polarity); the composition is kept as the record form with the reader gap noted, not presented as r3-compatible'

# --- 6. Mismatch on arrival: the envelope is rejected, not captured ------
tampered = h('tampered dispatch payload')
assert tampered != manifest_sha
records.append({'step': 'reject-tampered-envelope', 'coordinate': None,
                'header': None, 'phase': 'instant', 'actor': worker,
                'subject': dp, 'target': dp,
                'data': {'state': 'rejected', 'reason': 'hash-mismatch',
                         'expected_hash': manifest_sha,
                         'received_hash': tampered},
                'source': 'reference/make/docs/regional-routing.md#Dispatch-and-execution'})
assert records[-1]['data']['state'] == 'rejected'
assert records[-1]['data']['received_hash'] != manifest_sha
results['mismatch'] = 'a tampered envelope is rejected on arrival (hash mismatch), not captured; the worker verifies the hash before recording anything'

# --- The thread: one SHA ties freeze, gate, assignment, capture ----------
thread_fields = {'freeze-dispatch': 'manifest_sha',
                 'authorize-dispatch': 'manifest_sha',
                 'assign-bounded-work': 'dispatch_hash',
                 'capture-dispatch-artifact': 'artifact_hash'}
for r in records:
    if r['step'] in thread_fields:
        assert r['data'][thread_fields[r['step']]] == manifest_sha, \
            f"{r['step']} does not carry the manifest SHA"
results['thread'] = 'the manifest SHA is the thread: stated at freeze, named in the gate, carried in the assignment and the envelope, verified at capture'

with open(OUT / 'records.jsonl', 'w', encoding='utf-8') as f:
    for r in records:
        f.write(json.dumps(r, sort_keys=True) + '\n')
with open(OUT / 'results.json', 'w', encoding='utf-8') as f:
    json.dump({'results': results}, f, indent=2, sort_keys=True)
print(json.dumps(results, indent=2, sort_keys=True))
print(f'{len(records)} records, 6 checks')
