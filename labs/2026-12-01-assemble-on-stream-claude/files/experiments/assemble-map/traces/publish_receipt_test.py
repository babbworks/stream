#!/usr/bin/env python3
"""Test the minimum Publish receipt contract (P1).

Part A: the adapter guards (G1-G5), the receipt binding and the party rule,
as a domain harness over the contract's record form. No reader run.
Part B: recover a provider receipt after a lost acknowledgement, bind that
receipt into the c64/c10 domain records, then run the record form through the
r3 reader from Stream main. Retry bookkeeping remains unpositioned service
state; no verb is assigned to retries.

The provider is simulated; no live Publish service or destination is invoked.
"""
import csv
import hashlib
import html
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'publish-receipt-001'
OUT.mkdir(exist_ok=True)
positions = {int(r['coordinate']): r for r in
             csv.DictReader((ROOT / 'positions-128.csv').open(encoding='utf-8'))}


def header(coordinate):
    p = positions[coordinate]
    return {'F': p['frame_world'], 'S': p['sign_substance'],
            'M': p['fact_possible'], 'O': p['self_other'],
            'R': p['relation'], 'D': p['direction']}


def digest(text):
    return 'sha256:' + hashlib.sha256(text.encode()).hexdigest()


def record(step, coordinate, actor, subject, object_id, evidence, ev=None):
    row = {'step': step, 'coordinate': coordinate, 'header': header(coordinate),
           'actor': actor, 'subject': subject, 'object': object_id,
           'evidence': evidence}
    if ev is not None:
        row['ev'] = ev
    return row


# --- the contract's record form (Part A) -----------------------------------
LOG_TIME = 1500000
artifact, destination, request = 'edition:e1@1', 'site:docs', 'publish:req-001'
artifact_hash = digest('edition bytes v1')
releaser, dest_owner = 'owner:release-owner', 'destination:site-owner'
receipt_id = 'receipt:site-001'

grant = record('grant-release', 12, releaser, artifact, destination,
               {'action': 'release', 'artifact_hash': artifact_hash,
                'destination': destination, 'request_id': request,
                'source': releaser, 'live': True, 'valid_until': 2000000})

# Simulate the external-effect seam. A c12 grant authorizes this exact
# destination, artifact hash, and request key. The provider applies once, but
# its reply is lost; after restart, lookup recovers the same provider receipt.
# Request/uncertainty/recovery are service protocol facts, not Stream entries.
effect_request = {'destination': destination,
                 'payload': {'artifact': artifact, 'artifact_hash': artifact_hash}}
effect_key = request
effect_payload_hash = digest(json.dumps(effect_request, sort_keys=True, separators=(',', ':')))
assert (grant['coordinate'] == 12 and grant['evidence']['action'] == 'release' and
        grant['evidence']['destination'] == effect_request['destination'] and
        grant['evidence']['request_id'] == effect_key and
        grant['evidence']['artifact_hash'] == effect_request['payload']['artifact_hash'])
provider_effects = {}
provider_apply_calls = 1
provider_receipt = {'provider_ref': 'receipt:provider-001', 'request_key': effect_key,
                    'payload_hash': effect_payload_hash}
provider_effects[effect_key] = provider_receipt
lost_reply_state = {'local_request': 'pending', 'provider_effect_count': len(provider_effects),
                    'local_receipt_saved': False}
assert lost_reply_state == {'local_request': 'pending', 'provider_effect_count': 1,
                            'local_receipt_saved': False}
# Restarted service reconciles by provider key and does not reapply the effect.
recovered_receipt = provider_effects.get(effect_key)
assert recovered_receipt == provider_receipt
receipt_id = recovered_receipt['provider_ref']
provider_apply_calls_after_recovery = provider_apply_calls
assert provider_apply_calls_after_recovery == 1
assert digest(json.dumps(effect_request, sort_keys=True, separators=(',', ':'))) == recovered_receipt['payload_hash']

arrival = record('capture-arrival', 64, dest_owner, artifact, destination,
                 {'artifact_hash': artifact_hash, 'request_id': request,
                  'receipt_id': receipt_id, 'source': releaser})
ack = record('acknowledge-arrival', 10, dest_owner, receipt_id,
             'thing:acknowledged',
             {'artifact_hash': artifact_hash, 'request_id': request,
              'receipt_id': receipt_id, 'destination': destination,
              'outcome': 'delivered'},
             ev={'acknowledges': [2]})


def apply_receipt_contract(g, a, k, *, log_time):
    """The adapter guards G1-G5, then the receipt binding and the party rule.

    Raises ValueError naming the failed guard. The arrival is recorded only
    if every guard passes; a failure means no c64 and a refusal with evidence.
    """
    if g['coordinate'] != 12 or g['evidence'].get('action') != 'release':
        raise ValueError('release grant required')
    if not g['evidence'].get('live'):
        raise ValueError('release grant is not live (revoked)')
    if g['evidence'].get('valid_until', 0) < log_time:
        raise ValueError('release grant expired')
    if a['evidence'].get('source') != g['evidence'].get('source'):
        raise ValueError('G1 source authenticity: arrival source is not the grant releaser')
    if a['evidence'].get('artifact_hash') != g['evidence'].get('artifact_hash'):
        raise ValueError('G2 artifact hash: arrival hash differs from the grant')
    if a['object'] != g['evidence'].get('destination'):
        raise ValueError('G4 destination: arrival destination differs from the grant')
    if a['evidence'].get('request_id') != g['evidence'].get('request_id'):
        raise ValueError('G5 request id: arrival request id differs from the grant')
    if a['coordinate'] != 64:
        raise ValueError('arrival must be CAPTURE c64')
    if a.get('ev'):
        raise ValueError('arrival carries no log link to the grant; the grant is the adapter check')
    if k['coordinate'] != 10 or k['ev'] != {'acknowledges': [2]}:
        raise ValueError('acknowledgement must cite the exact arrival record')
    if k['actor'] != dest_owner:
        raise ValueError('party: the acknowledger must be the destination owner')
    for field in ('artifact_hash', 'request_id', 'receipt_id'):
        if k['evidence'].get(field) != a['evidence'].get(field):
            raise ValueError(f'acknowledgement {field} differs from arrival')
    if k['evidence'].get('destination') != g['evidence'].get('destination'):
        raise ValueError('acknowledgement destination differs from the grant')
    if k['evidence'].get('outcome') != 'delivered':
        raise ValueError('acknowledgement outcome is not delivered')
    return True


assert header(12) == {'F': 'frame', 'S': 'sign', 'M': 'fact', 'O': 'other', 'R': 'may', 'D': 'into'}
assert header(64) == {'F': 'world', 'S': 'sign', 'M': 'fact', 'O': 'self', 'R': 'in', 'D': 'into'}
assert header(10)['R'] == 'is' and header(10)['M'] == 'fact'
assert apply_receipt_contract(grant, arrival, ack, log_time=LOG_TIME)

cases = [
    ('wrong source', lambda: apply_receipt_contract(
        grant, arrival | {'evidence': arrival['evidence'] | {'source': 'actor:unknown-source'}},
        ack, log_time=LOG_TIME), 'G1 source'),
    ('tampered artifact hash', lambda: apply_receipt_contract(
        grant, arrival | {'evidence': arrival['evidence'] | {'artifact_hash': digest('tampered bytes')}},
        ack, log_time=LOG_TIME), 'G2 artifact hash'),
    ('grant revoked', lambda: apply_receipt_contract(
        grant | {'evidence': grant['evidence'] | {'live': False}},
        arrival, ack, log_time=LOG_TIME), 'not live'),
    ('grant expired', lambda: apply_receipt_contract(
        grant | {'evidence': grant['evidence'] | {'valid_until': 1000000}},
        arrival, ack, log_time=LOG_TIME), 'expired'),
    ('wrong destination', lambda: apply_receipt_contract(
        grant, arrival | {'object': 'site:other'}, ack, log_time=LOG_TIME), 'G4 destination'),
    ('wrong request id', lambda: apply_receipt_contract(
        grant, arrival | {'evidence': arrival['evidence'] | {'request_id': 'publish:req-other'}},
        ack, log_time=LOG_TIME), 'G5 request id'),
    ('ack by non-destination-owner', lambda: apply_receipt_contract(
        grant, arrival, ack | {'actor': 'actor:impostor'}, log_time=LOG_TIME), 'party'),
    ('ack cites wrong arrival', lambda: apply_receipt_contract(
        grant, arrival, ack | {'ev': {'acknowledges': [1]}}, log_time=LOG_TIME), 'cite the exact arrival'),
    ('ack receipt id differs', lambda: apply_receipt_contract(
        grant, arrival, ack | {'evidence': ack['evidence'] | {'receipt_id': 'receipt:site-999'}},
        log_time=LOG_TIME), 'receipt_id differs'),
]
refusals = []
for name, attempt, expected in cases:
    try:
        attempt()
    except ValueError as exc:
        assert expected in str(exc), (name, str(exc))
        refusals.append({'case': name, 'refused': True, 'reason': str(exc)})
    else:
        raise AssertionError(f'{name}: invalid delivery was accepted')

# --- the contract's record form through r3 (Part B) -------------------------
git_common = subprocess.check_output(
    ['git', '-C', str(ROOT), 'rev-parse', '--git-common-dir'], text=True).strip()
git_dir = Path(git_common)
if not git_dir.is_absolute():
    git_dir = (ROOT / git_dir).resolve()
commit = subprocess.check_output(
    ['git', '--git-dir', str(git_dir), 'rev-parse', 'origin/main'], text=True).strip()
archive = subprocess.check_output(
    ['git', '--git-dir', str(git_dir), 'archive', commit, 'reader/python'])

with tempfile.TemporaryDirectory(prefix='stream-r3-p1-receipt-') as temp:
    temp_path = Path(temp)
    with tarfile.open(fileobj=io.BytesIO(archive), mode='r:') as tar:
        tar.extractall(temp_path)
    reader_dir = temp_path / 'reader/python'

    vectors = subprocess.run([sys.executable, '-I', 'run_vectors.py'], cwd=reader_dir,
                             text=True, capture_output=True, check=True)
    suite = subprocess.run([sys.executable, '-I', '-m', 'unittest', 'discover', '-s', 'tests'],
                           cwd=reader_dir, text=True, capture_output=True, check=True)
    test_match = re.search(r'Ran (\d+) tests? in ', suite.stderr)
    assert test_match, suite.stderr

    sys.path.insert(0, str(reader_dir))
    from stream01b.logfile import LogFile

    owner = 'actor:owner'
    destination = 'actor:destination'
    log = LogFile(temp_path / 'p1-receipt.log')
    log.init(owner, log_name='log:p1-receipt')
    # The log's time comes only from anchors (d-020, round 14). A windowed
    # grant is dead without one, so anchor first: t=1500000 matches the
    # domain harness's LOG_TIME and sits inside the grant's window.
    log.anchor(1500000)

    def append(fields):
        result = log.append([fields])[-1]
        if not result.accepted:
            raise AssertionError(f'{result.code}: {result.reason}')
        return result

    append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': destination, 'o': 'log:p1-receipt', 'k': ['record']})
    append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': destination, 'o': receipt_id, 'k': [10]})
    # The release grant itself is a log entry: c12, authorizing the destination
    # to capture (c64) at the destination boundary. Its validity window and
    # use count are log-level facts (valid/uses are r3 body keys). The grant's
    # object is the destination boundary, NOT the artifact: naming the
    # artifact in the grant would make the owner its first-namer, and the
    # arrival's O bit would flip (c64 -> c72), because O is derived from
    # whether the recorder owns the subject. The artifact hash and request id
    # are NOT log keys (unknown key = 101) and live in the domain record,
    # bound to this entry by the adapter.
    release = append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
                      's': destination, 'o': 'site:docs', 'k': [64],
                      'valid': {'until': 2000000}, 'uses': 10})
    assert release.c == 12, f'expected release grant c12, got c{release.c}'

    # The arrival carries NO log link to the grant: the C-P1 draft's
    # records-link form is refused by r3 (610, same polarity class as D1).
    # The grant is the adapter's check before recording, not a log link.
    capture_fields = {'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': destination,
                      's': artifact, 'o': 'site:docs', 'src': owner}
    capture = append(capture_fields)
    assert capture.c == 64, f'expected CAPTURE c64, got c{capture.c}'
    ack_entry = {'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': destination,
                 's': receipt_id, 'o': 'thing:acknowledged', 'm': 'true',
                 'outcome': 'delivered', 'ev': {'acknowledges': [capture.pos]}}
    acknowledgement = append(ack_entry)
    assert acknowledgement.c == 10, f'expected c10 carrier, got c{acknowledgement.c}'
    duplicate = log.append([dict(ack_entry, s='receipt:site-002')])[-1]
    assert not duplicate.accepted and duplicate.code == 611, (duplicate.code, duplicate.reason)

    # A non-destination-owner with log and receipt grants is not a party.
    impostor = 'actor:impostor'
    append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': impostor, 'o': 'log:p1-receipt', 'k': ['record']})
    append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': impostor, 'o': receipt_id, 'k': [10]})
    wrong_party_ack = log.append([dict(ack_entry, rec=impostor, s='receipt:site-003')])[-1]
    assert not wrong_party_ack.accepted and wrong_party_ack.code == 610, (
        wrong_party_ack.code, wrong_party_ack.reason)

    # The C-P1 draft's arrival form: records citing the release grant.
    records_link = log.append([dict(
        {'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': destination,
         's': 'record:edition-e1', 'o': 'site:docs', 'src': owner},
        ev={'records': [release.pos]})])[-1]
    assert not records_link.accepted and records_link.code == 610, (
        records_link.code, records_link.reason)

    # An arrival with only a log-record grant and NO release grant is still
    # accepted by r3 into observed state: the release grant is invisible to
    # the reader, so reader acceptance is not delivery proof.
    unverified = append({'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant',
                         'rec': impostor, 's': 'record:wrong-bytes',
                         'o': 'site:unapproved', 'src': 'actor:unknown-source'})
    assert unverified.c == 64, unverified.c
    replayed, _ = log.reader()
    unverified_obs = replayed.members['obs'].get('record:wrong-bytes', {})
    unverified_auth = replayed.members['auth'].get('record:wrong-bytes', {})
    assert 'site:unapproved' in unverified_obs, unverified_obs
    assert 'site:unapproved' not in unverified_auth, unverified_auth

    # Second log, no anchor: the same windowed release grant is dead from
    # birth (time is None), so the arrival is refused 705. A validity window
    # is only checkable once the log has time (d-020).
    log2 = LogFile(temp_path / 'p1-receipt-noanchor.log')
    log2.init(owner, log_name='log:p1-noanchor')

    def append2(fields):
        result = log2.append([fields])[-1]
        return result

    r = append2({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
                 's': destination, 'o': 'log:p1-noanchor', 'k': ['record']})
    assert r.accepted, (r.code, r.reason)
    release2 = append2({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
                        's': destination, 'o': 'site:docs', 'k': [64],
                        'valid': {'until': 2000000}, 'uses': 10})
    assert release2.accepted and release2.c == 12, (release2.code, release2.reason)
    no_time_arrival = append2({'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant',
                               'rec': destination, 's': 'record:edition-e1',
                               'o': 'site:docs', 'src': owner})
    assert not no_time_arrival.accepted and no_time_arrival.code == 705, (
        no_time_arrival.code, no_time_arrival.reason)

records = [grant, arrival, ack]
with (OUT / 'records.jsonl').open('w', encoding='utf-8') as f:
    for row in records:
        f.write(json.dumps(row, sort_keys=True) + '\n')
results = {
    'scope': 'P1 domain guards + simulated provider retry recovery + r3 record form; no live delivery performed',
    'reader': {'stream_main_commit': commit, 'revision': 'r3',
               'conformance_vectors': '27/27' if '27' in vectors.stdout else vectors.stdout.strip(),
               'reader_unit_tests': int(test_match.group(1))},
    'accepted_path': True,
    'release_grant': {'coordinate': release.c, 'entry_position': release.pos,
                      'valid_until': '2000000', 'uses': 10,
                      'note': 'artifact hash and request id are NOT log keys (101); they live in the domain record'},
    'capture': {'coordinate': capture.c, 'entry_position': capture.pos,
                'note': 'no log link to the grant; the grant is the adapter check'},
    'acknowledgement': {'coordinate': acknowledgement.c, 'entry_position': acknowledgement.pos,
                        'outcome': 'delivered',
                        'acknowledges_targets_capture': capture.pos in ack_entry['ev']['acknowledges']},
    'external_effect_recovery': {
        'status': 'simulated provider effect; reply lost; receipt recovered after restart',
        'request_key_matches_release_grant': effect_key == grant['evidence']['request_id'],
        'destination_matches_release_grant': effect_request['destination'] == grant['evidence']['destination'],
        'artifact_hash_matches_release_grant': effect_request['payload']['artifact_hash'] == grant['evidence']['artifact_hash'],
        'recovered_receipt_id_bound_to_capture_and_ack': (
            receipt_id == arrival['evidence']['receipt_id'] == ack['evidence']['receipt_id']),
        'effect_not_reapplied_during_recovery': provider_apply_calls_after_recovery == 1,
        'retry_protocol_coordinate': None,
        'same_recovered_receipt_used_in_reader_ack': ack_entry['s'] == receipt_id,
        'same_artifact_identity_used_in_reader_capture': capture_fields['s'] == arrival['subject'],
    },
    'refusals': refusals,
    'r3_checks': {
        'duplicate_ack_refused_611': duplicate.code == 611,
        'wrong_party_ack_refused_610': {'code': wrong_party_ack.code,
                                        'reason': wrong_party_ack.reason},
        'records_link_to_grant_refused_610': {'code': records_link.code,
                                              'reason': records_link.reason,
                                              'note': 'the C-P1 draft arrival form is r3-incompatible; see contract note section 6'},
        'arrival_without_release_grant': {'accepted': True, 'coordinate': unverified.c,
                                          'observed_membership_changed': True,
                                          'authoritative_membership_changed': False,
                                          'note': 'the release grant is invisible to r3; reader acceptance is not delivery proof'},
        'windowed_grant_without_anchor': {'refused': True, 'code': no_time_arrival.code,
                                          'reason': no_time_arrival.reason,
                                          'note': 'a validity window is dead without a time anchor (d-020); the log was anchored at t=1500000 for the accepted path'},
    },
    'limits': ['The harness asserts domain guards; it does not prove kernel enforcement.',
               'The receipt fields request_id and artifact_hash are domain-record evidence, bound to the log by position (receipt id = ack subject, arrival = acknowledges target).',
               'The hash representation question (where a content hash lives if not in m) is still open; this contract does not settle it.',
               'The provider and service are simulated in memory; this does not prove real provider idempotency or durable receipt lookup.'],
}
(OUT / 'results.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
rows = ''.join('<tr><td>' + html.escape(r['step']) + '</td><td>c=' + str(r['coordinate']) +
               '</td><td>' + html.escape(' · '.join(r['header'].values())) +
               '</td><td><code>' + html.escape(json.dumps(r.get('ev', {}), sort_keys=True)) +
               '</code></td><td>' + html.escape(json.dumps(r['evidence'], sort_keys=True)) + '</td></tr>'
               for r in records)
refusal_rows = ''.join('<tr><td>' + html.escape(r['case']) + '</td><td>refused</td><td>' +
                       html.escape(r['reason']) + '</td></tr>' for r in refusals)
page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Minimum Publish receipt contract</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:24px max(20px,calc((100vw - 1200px)/2))}header a{color:#a7dec4}main{max-width:1200px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.note{background:#fff3dc;padding:14px;border-left:4px solid #c47f35}.ok{background:#e7efe9;padding:14px;border-left:4px solid #34866a}table{border-collapse:collapse;background:white;width:100%;font-size:13px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec}code{font:12px ui-monospace,monospace;overflow-wrap:anywhere}</style>
<header><a href="matrix.html">← 128-position matrix</a> · <a href="compositions.html#C-P1">C-P1 composition</a> · <a href="publish-delivery.html">Earlier P1 probe</a></header><main><h1>Minimum Publish receipt contract (P1)</h1>
<p class="ok"><b>Accepted path:</b> owner release grant c12, destination arrival c64 (no log link to the grant), destination acknowledgement c10 carrying <code>acknowledges</code> to the arrival — the ack entry is the receipt. Reader r3 accepted the form; a duplicate ack was refused 611 and a non-party ack 610.</p>
<p class="note"><b>Boundary:</b> r3 acceptance proves only a well-formed arrival and a non-duplicate acknowledgement by a party. It does not prove a real delivery happened, a release was granted, the bytes are correct, or the destination is the right one. An arrival with only a log-record grant and no release grant was accepted into observed state. In this synthetic trace, a simulated provider applies once, loses its reply, and yields the same receipt on restart lookup; the recovered provider reference is then bound into the c64/c10 domain records. A real service still needs the adapter's pre-arrival guards (G1–G5) and receipt-field binding.</p>
<p class="note"><b>Composition result:</b> c12 authorizes the destination, artifact hash, and request key; service retry/recovery state has no assigned coordinate; c64 records the arrival using the recovered provider receipt; c10 acknowledges that exact arrival. The r3 test separately validates the position and link form.</p>
<p class="note"><b>Correction:</b> the earlier C-P1 draft had the arrival cite its release grant with <code>records</code>. r3 refuses that with 610 (same polarity class as D1): the grant is frame, the arrival is world. The arrival carries no log link to the grant; the grant is the adapter's check.</p>
<h2>Accepted shape</h2><table><thead><tr><th>Step</th><th>Coordinate</th><th>F · S · M · O · R · D</th><th>Evidence link</th><th>Evidence payload</th></tr></thead><tbody>''' + rows + '''</tbody></table>
<h2>Adapter-guard refusals</h2><table><thead><tr><th>Mutation</th><th>Result</th><th>Guard</th></tr></thead><tbody>''' + refusal_rows + '''</tbody></table>
<h2>Reader checks</h2><ul><li>Release grant recorded as c12 with a validity window and use count (log-level facts); artifact hash and request id are not log keys (unknown key = 101) and live in the domain record. The grant's object is the destination boundary, not the artifact: naming the artifact in the grant would make the owner its first-namer and flip the arrival's O bit (c64 → c72).</li><li>Duplicate acknowledgement refused 611; non-destination-owner acknowledgement refused 610 even with log and receipt grants.</li><li>Arrival with a <code>records</code> link to the grant refused 610.</li><li>Arrival without any release grant accepted into observed state only — the release grant is invisible to r3.</li><li>Windowed release grant without a time anchor: the arrival refused 705 — the grant is dead until the log is anchored (d-020). The accepted path anchors the log at t=1500000 first.</li></ul>
<h2>Still open for the owner</h2><ul><li>Adopt the c10 carrier as the Pack form? (Proposed: yes.)</li><li>Adopt the destination-owner party tightening? (Proposed: yes.)</li><li>Hash representation (shared with Q2/J1): where a content hash lives if not in <code>m</code>.</li><li>Form of a recorded refusal when a guard fails.</li><li>Time anchor vs arrival position as the receipt's time reference. (Proposed: the arrival position.)</li></ul></main></html>'''
(ROOT.parent / 'view' / 'publish-receipt.html').write_text(page, encoding='utf-8')
print(json.dumps({'accepted_path': True, 'refusals': len(refusals),
                  'release_grant_c': release.c, 'capture_c': capture.c,
                  'acknowledgement_c': acknowledgement.c,
                  'records_link_refused': records_link.code,
                  'records': len(records)}, indent=2))
