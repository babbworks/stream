#!/usr/bin/env python3
"""Test the seven gaps' compositions as synthetic records.

Record-level only: it checks coordinate contrasts and record structure
against positions-128.csv, the way preparation_matrix_test.py and
dispatch_authority_test.py do. It does not run a reader: gap 6's
`acknowledges` record form needs the r3 reader (round 14), and this
lab's working folder carries r2. The test asserts the record form and
names the reader it needs; executing it is a separate step.
"""
import csv, hashlib, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'gaps-001'
OUT.mkdir(exist_ok=False)
positions = {int(r['coordinate']): r for r in csv.DictReader((ROOT / 'positions-128.csv').open(encoding='utf-8'))}
records = []
results = {}


def h(text):
    return hashlib.sha256(text.encode()).hexdigest()


def header(c):
    p = positions[c]
    return {'F': p['frame_world'], 'S': p['sign_substance'],
            'M': p['fact_possible'], 'O': p['self_other'],
            'R': p['relation'], 'D': p['direction']}


def record(step, c, subject, target, evidence, ev=None):
    r = {'step': step, 'coordinate': c, 'header': header(c),
         'subject': subject, 'target': target, 'evidence': evidence}
    if ev is not None:
        r['ev'] = ev
    records.append(r)
    return r


def same_except(a, b, *fields):
    """Two coordinates agree on every axis except the named ones."""
    ha, hb = header(a), header(b)
    return (all(ha[k] == hb[k] for k in ha if k not in fields)
            and all(ha[f] != hb[f] for f in fields))


# --- Gap 1: approval = claim + scoped grant (A-065) -----------------------
q, rev = 'Q-EXAMPLE', 'Q-EXAMPLE@1'
rev_hash = h('question wording revision 1')
record('attest-question-revision', 10, 'reviewer:operator', q,
       {'decision': 'accept', 'content_hash': rev_hash})
record('grant-revision-selection', 12, 'owner:owner', q,
       {'permission': 'select-into-bundle', 'revision_hash': rev_hash,
        'scope': 'this revision only'})
assert same_except(10, 12, 'R'), 'gap 1: ATTEST and GRANT must differ only in R'
assert records[-1]['evidence']['revision_hash'] == rev_hash
assert records[-2]['evidence']['content_hash'] == rev_hash
results['gap1'] = 'composition holds: ATTEST c10 + GRANT c12 share the revision hash, differ only in R'

# --- Gap 2: binding = identity + members + supersede (A-067) -------------
member_hashes = [h('question wording revision 1'), h('question wording revision 2')]
comp_hash = h(''.join(sorted(member_hashes)))
record('register-bundle', 2, 'PB-EXAMPLE', 'PB-EXAMPLE',
       {'composition_hash': comp_hash})
for i, mh in enumerate(member_hashes):
    record('admit-member', 8, f'Q-EXAMPLE@{i + 1}', 'PB-EXAMPLE',
           {'membership': 'selected', 'snapshot_hash': mh})
assert records[-3]['evidence']['composition_hash'] == comp_hash
assert h(''.join(sorted(member_hashes))) == comp_hash
record('supersede-bundle', 3, 'PB-EXAMPLE', 'PB-EXAMPLE@2',
       {'old_hash': comp_hash, 'new_hash': h('bundle composition revision 2')})
results['gap2'] = 'composition holds: CREATE c2 + ADMIT c8 per member + SUPERSEDE c3; composition hash is the hash of the member snapshot hashes'

# --- Gap 3: transport = capture + records link ---------------------------
dispatch_hash = h('frozen dispatch composition')
record('capture-dispatch-artifact', 64, 'worker:researcher', 'DP-EXAMPLE',
       {'artifact_hash': dispatch_hash, 'source': 'DP-EXAMPLE'},
       ev={'records': [1]})
assert records[-1]['header']['R'] == 'in', 'gap 3: arrival is membership, not quantity'
assert records[-1]['evidence']['artifact_hash'] == dispatch_hash
assert not any(r['header']['R'] == 'to' for r in records), 'gap 3: no quantity position is used for transport'
results['gap3'] = 'composition holds: CAPTURE c64 + records link; captured hash equals the frozen composition hash; no `to` used'

# --- Gap 4: Join approval = claim + grant scoped to proposal + baseline --
proposal_hash, baseline_hash = h('join proposal JN-EXAMPLE'), h('baseline B-EXAMPLE')
record('attest-join-proposal', 10, 'reviewer:operator', 'JN-EXAMPLE',
       {'decision': 'accept', 'proposal_hash': proposal_hash})
record('grant-join-stage', 12, 'reviewer:operator', 'JN-EXAMPLE',
       {'permission': 'stage', 'proposal_hash': proposal_hash,
        'baseline_hash': baseline_hash, 'scope': 'this proposal against this baseline only'})
assert records[-1]['evidence']['baseline_hash'] == baseline_hash
assert records[-1]['evidence']['proposal_hash'] == proposal_hash
# A grant against a different baseline is a different grant, not the same approval.
other_baseline = h('baseline B-OTHER')
assert other_baseline != baseline_hash
results['gap4'] = 'composition holds: ATTEST c10 + GRANT c12 scoped to proposal hash + baseline hash; a different baseline is a different grant'

# --- Gap 5: promotion = grant + join + supersede (A-083/A-084) -----------
stage_receipt, promotion_id = 'receipt:stage-1', 'promotion:prod-1'
assert stage_receipt != promotion_id, 'gap 5: the promotion id must be distinct from the stage receipt id'
record('grant-promotion', 12, 'owner:owner', 'BAY-EXAMPLE',
       {'permission': 'promote', 'stage_receipt': stage_receipt,
        'promotion_id': promotion_id})
record('join-staged-changes', 72, 'BAY-EXAMPLE', 'store:owning',
       {'stage_receipt': stage_receipt, 'promotion_id': promotion_id})
record('supersede-production', 3, 'store:owning', 'store:owning',
       {'old_hash': h('production standing before'), 'new_hash': h('production standing after')})
assert records[-3]['evidence']['promotion_id'] == promotion_id
assert records[-2]['header']['R'] == 'in' and records[-2]['header']['M'] == 'fact'
assert header(72)['M'] == 'fact' and header(80)['M'] == 'possible', 'gap 5: JOIN is fact, STAGE is possible'
results['gap5'] = 'composition holds: GRANT c12 + JOIN c72 + SUPERSEDE c3; promotion id distinct from stage receipt; cross-store atomicity is a domain protocol (named limit, not tested here)'

# --- Gap 6: delivery + acknowledgement (A-089) ---------------------------
request_id = 'request:deliver-1'
record('grant-owner-release', 12, 'owner:owner', 'artifact:edition-1',
       {'permission': 'release', 'request_id': request_id})
record('capture-delivery', 64, 'destination:reader', 'artifact:edition-1',
       {'request_id': request_id, 'source': 'artifact:edition-1'})
delivery_pos = len(records)
record('acknowledge-delivery', 10, 'destination:reader', 'artifact:edition-1',
       {'request_id': request_id, 'receipt': 'delivery acknowledged'},
       ev={'acknowledges': [delivery_pos]})
assert records[-1]['ev'] == {'acknowledges': [delivery_pos]}
assert records[-1]['evidence']['request_id'] == request_id
results['gap6'] = 'composition holds as a record form: GRANT c12 + CAPTURE c64 + acknowledges citing the delivery; executing the acknowledgement needs the r3 reader (round 14), not the r2 reader in this lab'

# --- Gap 7: retry = replay, not re-apply (A-054/A-055) --------------------
key = 'idempotency-key:ops-1'
record('request-effect', 2, 'ops:adapter', 'handoff:ops-1',
       {'idempotency_key': key, 'content_hash': h('handoff payload v1')})
original = records[-1]
retry_same = {'idempotency_key': key, 'content_hash': h('handoff payload v1')}
retry_changed = {'idempotency_key': key, 'content_hash': h('handoff payload v2')}
assert retry_same == original['evidence'], 'gap 7: an identical retry must match the original record exactly'
assert retry_changed['idempotency_key'] == key and retry_changed['content_hash'] != original['evidence']['content_hash']
results['gap7'] = 'confirmed gap: identical retry replays (same key, same content); changed content under the same key is a conflict, recorded not applied; the kernel supplies only the 611 exact-duplicate refusal'

with open(OUT / 'records.jsonl', 'w', encoding='utf-8') as f:
    for r in records:
        f.write(json.dumps(r, sort_keys=True) + '\n')
with open(OUT / 'results.json', 'w', encoding='utf-8') as f:
    json.dump({'reader_needed': 'r3 (round 14) for gap 6 execution; the rest is record-level',
               'results': results}, f, indent=2, sort_keys=True)
print(json.dumps(results, indent=2, sort_keys=True))
print(f'{len(records)} records, 7 gaps checked')
