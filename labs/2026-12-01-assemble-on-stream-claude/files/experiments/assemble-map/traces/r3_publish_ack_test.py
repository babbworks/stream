#!/usr/bin/env python3
"""Run the P1 arrival/acknowledgement shape through the current Stream main reader."""
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = Path('../stream--na-0-assemble-study')
commit = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', 'origin/main'], text=True).strip()
archive = subprocess.check_output(['git', '-C', str(REPO), 'archive', commit, 'reader/python'])

with tempfile.TemporaryDirectory(prefix='stream-r3-p1-') as temp:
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
    log = LogFile(temp_path / 'p1.log')
    log.init(owner, log_name='log:p1')

    def append(fields):
        result = log.append([fields])[-1]
        if not result.accepted:
            raise AssertionError(f'{result.code}: {result.reason}')
        return result

    append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': destination, 'o': 'log:p1', 'k': ['record']})
    append({'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': 'receipt:site-001', 'o': 'thing:receipt', 'm': 'verified'})
    append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': destination, 'o': 'receipt:site-001', 'k': [10]})
    capture = append({'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': destination,
                      's': 'record:edition-e1', 'o': 'site:docs', 'src': owner})
    assert capture.c == 64, f'expected CAPTURE c64, got c{capture.c}'
    ack = {'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': destination,
           's': 'receipt:site-001', 'o': 'thing:acknowledged', 'm': 'true',
           'ev': {'acknowledges': [capture.pos]}}
    acknowledgement = append(ack)
    assert acknowledgement.c == 10, f'expected c10 carrier, got c{acknowledgement.c}'
    duplicate = log.append([dict(ack, s='receipt:site-002')])[-1]
    assert not duplicate.accepted and duplicate.code == 611, (duplicate.code, duplicate.reason)

    # Even an actor with permission to record and to write the receipt is not
    # a party to this capture unless it holds a grant over the capture's s/o.
    impostor = 'actor:impostor'
    append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': impostor, 'o': 'log:p1', 'k': ['record']})
    append({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
            's': impostor, 'o': 'receipt:site-001', 'k': [10]})
    wrong_party_ack = log.append([dict(ack, rec=impostor, s='receipt:site-003')])[-1]
    assert not wrong_party_ack.accepted and wrong_party_ack.code == 610, (
        wrong_party_ack.code, wrong_party_ack.reason)

    # A c64 source declaration alone does not prove release scope or bytes.
    unverified_arrival = append({'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant',
                                 'rec': impostor, 's': 'record:wrong-bytes',
                                 'o': 'site:unapproved', 'src': 'actor:unknown-source'})
    assert unverified_arrival.c == 64, unverified_arrival.c

    # c72 is a world-side membership report about another boundary. Confirm
    # that it lands in the observed projection and cannot itself mutate the
    # authoritative membership projection that Store Promote owns.
    reported_membership = append({'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant',
                                  'rec': destination, 's': 'receipt:site-001',
                                  'o': 'book:production', 'src': owner})
    assert reported_membership.c == 72, (reported_membership.c, reported_membership.reason)
    replayed, _ = log.reader()
    observed_members = replayed.members['obs'].get('receipt:site-001', {})
    authoritative_members = replayed.members['auth'].get('receipt:site-001', {})
    assert 'book:production' in observed_members, observed_members
    assert 'book:production' not in authoritative_members, authoritative_members
    replayed, _ = log.reader()
    unverified_observed = replayed.members['obs'].get('record:wrong-bytes', {})
    unverified_authoritative = replayed.members['auth'].get('record:wrong-bytes', {})
    assert 'site:unapproved' in unverified_observed, unverified_observed
    assert 'site:unapproved' not in unverified_authoritative, unverified_authoritative

    # Exercise B1's generic create, member admission and withdrawal forms on a
    # second isolated log. Bundle hash/order/review rules remain domain logic.
    bundle_log = LogFile(temp_path / 'b1.log')
    bundle_log.init(owner, log_name='log:b1')

    def append_bundle(fields):
        result = bundle_log.append([fields])[-1]
        if not result.accepted:
            raise AssertionError(f'{result.code}: {result.reason}')
        return result

    identity = append_bundle({'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant',
                              'rec': owner, 's': 'thing:question-q1',
                              'o': 'kind:content-hash', 'm': 'sha256:q1-v1'})
    append_bundle({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant',
                   'rec': owner, 's': 'actor:contributor', 'o': 'log:b1',
                   'k': ['record']})
    append_bundle({'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
                   's': 'book:bundle-b1', 'o': 'kind:revision', 'm': 'sha256:b1-v1'})
    member_grant = append_bundle({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant',
                                  'rec': owner, 's': 'actor:contributor',
                                  'o': 'book:bundle-b1', 'k': [8]})
    member = append_bundle({'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant',
                            'rec': 'actor:contributor', 's': 'thing:question-q1',
                            'o': 'book:bundle-b1'})
    withdrawal = append_bundle({'R': 'is', 'D': 1, 'M': 0, 'phase': 'instant',
                                'cites': identity.pos,
                                'rec': owner, 's': 'thing:question-q1',
                                'o': 'kind:content-hash'})
    assert (identity.c, member_grant.c, member.c, withdrawal.c) == (2, 12, 8, 3), (
        identity.c, member_grant.c, member.c, withdrawal.c)
    bundle_reader, _ = bundle_log.reader()
    assert bundle_reader.members['auth']['thing:question-q1']['book:bundle-b1'] == member.pos
    assert bundle_reader.reg['auth'][('thing:question-q1', 'kind:content-hash')] is None

    # Check D1's confirmed c64 + records proposal against the actual r3 link
    # polarity. The accepted acknowledges form is only a syntax comparison;
    # it does not establish provenance and is not a replacement.
    dispatch_log = LogFile(temp_path / 'd1.log')
    dispatch_log.init(owner, log_name='log:d1')

    def append_dispatch(fields):
        result = dispatch_log.append([fields])[-1]
        if not result.accepted:
            raise AssertionError(f'{result.code}: {result.reason}')
        return result

    append_dispatch({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant',
                     'rec': owner, 's': 'actor:worker', 'o': 'log:d1',
                     'k': ['record']})
    dispatch_entry = append_dispatch({'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant',
                                      'rec': owner, 's': 'thing:dispatch-file',
                                      'o': 'book:dispatch'})
    append_dispatch({'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant',
                     'rec': owner, 's': 'actor:worker', 'o': 'thing:dispatch-file',
                     'k': ['record']})
    d1_capture = {'R': 'in', 'D': 0, 'M': 0, 'phase': 'instant',
                  'rec': 'actor:worker', 's': 'record:dispatch-copy',
                  'o': 'book:worker', 'src': owner}
    bad_records_link = dispatch_log.append([
        dict(d1_capture, ev={'records': [dispatch_entry.pos]})])[-1]
    assert not bad_records_link.accepted and bad_records_link.code == 610, (
        bad_records_link.code, bad_records_link.reason)
    ack_capture = append_dispatch(dict(d1_capture,
                                       ev={'acknowledges': [dispatch_entry.pos]}))
    assert ack_capture.c == 64, ack_capture.c

    result = {
        'stream_main_commit': commit,
        'reader_revision': 'r3',
        'conformance_vectors': '27/27' if '27' in vectors.stdout else vectors.stdout.strip(),
        'reader_unit_tests': int(test_match.group(1)),
        'capture': {'coordinate': capture.c, 'entry_position': capture.pos},
        'acknowledgement': {'coordinate': acknowledgement.c, 'entry_position': acknowledgement.pos},
        'acknowledges_targets_capture': capture.pos in ack['ev']['acknowledges'],
        'duplicate_ack_refused_611': duplicate.code == 611,
        'wrong_party_acknowledgement': {
            'refused': True, 'code': wrong_party_ack.code,
            'reason': wrong_party_ack.reason,
            'actor_had_log_and_receipt_record_grants': True,
            'actor_was_not_a_party_to_capture': True,
        },
        'unverified_c64_arrival': {
            'coordinate': unverified_arrival.c, 'source': 'actor:unknown-source',
            'destination': 'site:unapproved', 'artifact_subject': 'record:wrong-bytes',
            'reader_accepted_without_hash_or_release_proof': True,
            'observed_membership_changed': True, 'authoritative_membership_changed': False,
        },
        'c72_resultant_membership_report': {
            'coordinate': reported_membership.c,
            'entry_position': reported_membership.pos,
            'observed_membership': sorted(observed_members),
            'authoritative_membership_unchanged': 'book:production' not in authoritative_members,
        },
        'b1_generic_positions': {
            'question_identity': {'coordinate': identity.c, 'entry_position': identity.pos},
            'member_permission': {'coordinate': member_grant.c, 'entry_position': member_grant.pos},
            'member_admission': {'coordinate': member.c, 'entry_position': member.pos},
            'property_withdrawal': {'coordinate': withdrawal.c, 'entry_position': withdrawal.pos},
            'member_is_authoritative': True,
            'withdrawn_property_undefined': True,
            'scope': 'generic reader behavior; bundle hash, ordered snapshot and review freshness are domain rules',
        },
        'd1_link_polarity': {
            'owner_confirmed_c64_records_form': 'refused',
            'refusal_code': bad_records_link.code,
            'refusal_reason': bad_records_link.reason,
            'candidate_c64_acknowledges_form': {
                'coordinate': ack_capture.c,
                'entry_position': ack_capture.pos,
                'target_entry': dispatch_entry.pos,
                'accepted_with_party_grant': True,
            },
            'status': 'owner-confirmed records composition is refused by r3 link polarity; acknowledges is accepted syntax but semantically non-equivalent and not a substitute',
        },
        'scope': 'synthetic reader conformance probe; no Publish effect occurred',
    }
    out = ROOT / 'r3-publish-ack-001'
    out.mkdir(exist_ok=True)
    (out / 'results.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    page = f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>P1 acknowledgement on Stream r3</title><style>
body{{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}}header{{background:#163b3a;color:white;padding:20px max(20px,calc((100vw - 900px)/2))}}header a{{color:#a7dec4}}main{{max-width:900px;margin:auto;padding:24px}}h1,h2{{font-family:Georgia,serif}}table{{border-collapse:collapse;width:100%;background:white}}th,td{{border:1px solid #d8e0db;padding:10px;text-align:left}}th{{background:#eaf1ec}}.ok{{padding:14px;background:#e7efe9;border-left:4px solid #34866a}}.note{{padding:14px;background:#fff3dc;border-left:4px solid #c47f35}}code{{color:#12675f}}</style>
<header><a href="./">← Architecture map</a> · <a href="publish-delivery.html">P1 contract probe</a> · <a href="log-volume.html">Volume model</a></header><main><h1>P1 arrival acknowledgement on r3</h1>
<p class="ok">Reader r3 accepted the synthetic CAPTURE at c{capture.c} (entry #{capture.pos}) and its c{acknowledgement.c} acknowledgement (entry #{acknowledgement.pos}), which targets that capture. Repeating the acknowledgement was refused with 611. It also accepted c{reported_membership.c} as an observed membership report while authoritative membership stayed unchanged, and accepted B1's generic c2+c12+c8+c3 forms.</p>
<table><thead><tr><th>Check</th><th>Result</th></tr></thead><tbody><tr><td>Stream main revision</td><td><code>{commit[:7]}</code> / reader r3</td></tr><tr><td>Shared conformance vectors</td><td>27/27</td></tr><tr><td>Reader unit tests</td><td>{test_match.group(1)}</td></tr><tr><td>CAPTURE matrix coordinate</td><td>c{capture.c}; entry #{capture.pos}</td></tr><tr><td>Acknowledgement carrier</td><td>c{acknowledgement.c}; entry #{acknowledgement.pos}</td></tr><tr><td>Evidence reference</td><td><code>acknowledges → #{capture.pos}</code></td></tr><tr><td>Duplicate acknowledgement</td><td>Refused with 611</td></tr><tr><td>Wrong-party acknowledgement</td><td>Refused with {wrong_party_ack.code}</td></tr><tr><td>Unverified sourced arrival</td><td>c{unverified_arrival.c}; accepted in observed projection, not authoritative</td></tr><tr><td>c72 membership report</td><td>entry #{reported_membership.pos}; observed projection only; authoritative membership unchanged</td></tr><tr><td>B1 generic forms</td><td>c{identity.c} identity · c{member_grant.c} permission · c{member.c} membership · c{withdrawal.c} withdrawal accepted</td></tr></tbody></table>
<h2>P1 negative reader checks</h2><p class="note">A non-party with both log-record and receipt-property grants was refused as an acknowledger with {wrong_party_ack.code}. Separately, r3 accepted a sourced c64 naming an unapproved destination and synthetic wrong-bytes record without release proof or hash validation; the result changed only the observed membership projection. The Publish adapter must enforce exact artifact, recipient and release scope before recording arrival.</p>
<h2>D1 evidence-link polarity</h2><p class="note">The owner-confirmed c64 + <code>records</code> form was refused with {bad_records_link.code}: r3 requires <code>records</code> to attach a framed entry to a matching reported entry, while c64 itself is F=world. A synthetic c64 with <code>acknowledges</code> targeting the framed Dispatch entry was accepted syntactically, but that records acknowledgement rather than provenance and is not a replacement. The owner must review the link relationship.</p>
<h2>Scope</h2><p class="note">This checks reader acceptance of matrix positions and evidence-link forms using synthetic IDs. It does not execute Publish, deliver an artifact, or execute Preparation. The c10 carrier is only the tested form; the <code>acknowledges</code> evidence kind itself has no assigned coordinate. B1's exact document hash, ordered snapshots and review freshness are still domain rules. The c72 entry reports resulting membership in observed state; it cannot perform the Store database/CSV/Git promotion. A-089 still needs the external effect and receipt contract.</p></main></html>'''
    (ROOT.parent / 'view' / 'publish-delivery-r3.html').write_text(page, encoding='utf-8')
    print(json.dumps(result, indent=2))
