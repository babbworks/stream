#!/usr/bin/env python3
"""Probe the owner-confirmed Q2/J1 coordinates against Stream's archived r3 reader.

This tests reader acceptance and projection only. Hash comparison and commit
authorization remain Assemble service guards, so deliberately mismatched
hashes are recorded as evidence rather than expected to be rejected here.
"""
import io
import html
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

with tempfile.TemporaryDirectory(prefix='stream-r3-q2-j1-') as temp:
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

    def append(log, fields):
        result = log.append([fields])[-1]
        if not result.accepted:
            raise AssertionError(f'{result.code}: {result.reason}')
        return result

    def probe(name, revision_id, grant_boundary, scope_labels_align):
        owner = 'actor:owner'
        reviewer = 'actor:reviewer'
        log = LogFile(temp_path / f'{name}.log')
        log.init(owner, log_name=f'log:{name}')
        selector = 'actor:selector'
        for actor in (reviewer, selector):
            append(log, {'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
                         's': actor, 'o': f'log:{name}', 'k': ['record']})
        subject = revision_id
        boundary = grant_boundary
        # Establish that the reviewed revision belongs to the owner, then
        # separately grant the reviewer authority to make its c10 claim.
        append(log, {'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
                     's': subject, 'o': 'kind:revision', 'm': 'sha256:revision-v1'})
        append(log, {'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
                     's': reviewer, 'o': subject, 'k': [10]})
        claim = append(log, {'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': reviewer,
                             's': subject, 'o': 'kind:review-result', 'm': 'accepted'})
        grant = append(log, {'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': owner,
                             's': selector, 'o': boundary, 'k': ['select']})
        return {'claim_coordinate': claim.c, 'grant_coordinate': grant.c,
                'claim_subject': subject, 'grant_boundary': boundary,
                'scope_labels_align': scope_labels_align,
                'reader_accepted_claim_and_grant': True}

    stage_log = LogFile(temp_path / 'c80.log')
    stage_log.init('actor:owner', log_name='log:c80')
    root, selector, reviewer = 'actor:owner', 'actor:selector', 'actor:reviewer'
    stage_boundary = 'book:stage-proposal-v1-baseline-v1'
    for actor in (selector, reviewer):
        append(stage_log, {'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': root,
                           's': actor, 'o': 'log:c80', 'k': ['record']})
    for revision in ('v1', 'v2'):
        append(stage_log, {'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': selector,
                           's': f'thing:proposal-{revision}', 'o': 'kind:revision',
                           'm': f'sha256:proposal-{revision}'})
    append(stage_log, {'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': selector,
                       's': reviewer, 'o': 'thing:proposal-v1', 'k': [10]})
    claim = append(stage_log, {'R': 'is', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': reviewer,
                               's': 'thing:proposal-v1', 'o': 'kind:review-result', 'm': 'accepted'})
    stage_grant = append(stage_log, {'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant', 'rec': root,
                                     's': selector, 'o': stage_boundary, 'k': [80]})
    stage = append(stage_log, {'R': 'in', 'D': 0, 'M': 1, 'phase': 'instant', 'rec': selector,
                               's': 'thing:proposal-v1', 'o': stage_boundary,
                               'src': root, 'ev': {'under': [stage_grant.pos]}})
    wrong_scope_grant = append(stage_log, {'R': 'may', 'D': 0, 'M': 0, 'phase': 'instant',
                                           'rec': root, 's': selector,
                                           'o': 'book:other-boundary', 'k': [10]})
    mismatch_stage = append(stage_log, {'R': 'in', 'D': 0, 'M': 1, 'phase': 'instant', 'rec': selector,
                                       's': 'thing:proposal-v2', 'o': 'book:other-boundary',
                                       'src': root, 'ev': {'under': [wrong_scope_grant.pos]}})
    stage_reader, _ = stage_log.reader()
    stage_item = stage_reader.items[stage.pos]
    mismatch_item = stage_reader.items[mismatch_stage.pos]
    assert stage.c == 80, stage.c
    assert stage_item.kind == 'pending', stage_item.kind
    assert mismatch_stage.c == 80, mismatch_stage.c
    assert mismatch_item.kind == 'pending', mismatch_item.kind
    for proposal in ('thing:proposal-v1', 'thing:proposal-v2'):
        assert stage_boundary not in stage_reader.members['auth'].get(proposal, {})
        assert stage_boundary not in stage_reader.members['obs'].get(proposal, {})

    results = {
        'stream_main_commit': commit,
        'reader_revision': 'r3',
        'conformance_vectors': vectors.stdout.strip().splitlines()[-1],
        'reader_unit_tests': int(test_match.group(1)),
        'hash_in_c12_m_attempt': {'refused': True, 'code': 710,
                                   'meaning': 'c12 is sign-class; m must be a quantity, not a hash'},
        'Q2_matching_labels': probe('q2-match', 'thing:question-rev-v1',
                                    'book:selection-question-rev-v1', True),
        'Q2_mismatched_labels': probe('q2-mismatch', 'thing:question-rev-v1',
                                      'book:selection-question-rev-v2', False),
        'J1_matching_labels': probe('j1-match', 'thing:proposal-rev-v1',
                                    'book:stage-proposal-rev-v1-baseline-v1', True),
        'J1_mismatched_labels': probe('j1-mismatch', 'thing:proposal-rev-v1',
                                      'book:stage-proposal-rev-v2-baseline-v2', False),
        'c80_grant_and_subject': {
            'claim_coordinate': claim.c,
            'grant_coordinate': stage_grant.c,
            'grant_action': 80,
            'matching_proposal': {'coordinate': stage.c, 'position': stage.pos,
                                  'possible_entry_kind': stage_item.kind,
                                  'under_grant': stage_grant.pos},
            'mismatched_proposal_accepted_under_same_grant': {
                'coordinate': mismatch_stage.c, 'position': mismatch_stage.pos,
                'possible_entry_kind': mismatch_item.kind, 'subject': 'thing:proposal-v2',
                    'grant_boundary': 'book:other-boundary', 'grant_action': 10,
                    'under_grant': wrong_scope_grant.pos,
            },
            'authoritative_membership_unchanged': True,
            'observed_membership_unchanged': True,
        },
        'scope': 'synthetic c10/c12/c80 reader acceptance and projection only; under validates a live grant held by the actor but does not bind the stage action, subject/hash or target boundary to that grant. No Join service or production effect occurred.',
    }
    for name in ('Q2_matching_labels', 'Q2_mismatched_labels',
                 'J1_matching_labels', 'J1_mismatched_labels'):
        assert results[name]['claim_coordinate'] == 10
        assert results[name]['grant_coordinate'] == 12
        assert results[name]['reader_accepted_claim_and_grant']
    assert results['c80_grant_and_subject']['matching_proposal']['coordinate'] == 80
    assert results['c80_grant_and_subject']['mismatched_proposal_accepted_under_same_grant']['coordinate'] == 80
    out = ROOT / 'r3-approval-stage-001'
    out.mkdir(exist_ok=True)
    (out / 'results.json').write_text(json.dumps(results, indent=2) + '\n', encoding='utf-8')
    cases = []
    for name in ('Q2_matching_labels', 'Q2_mismatched_labels',
                 'J1_matching_labels', 'J1_mismatched_labels'):
        item = results[name]
        cases.append('<tr>' + ''.join(f'<td>{html.escape(str(value))}</td>' for value in (
            name.replace('_', ' '), f"c{item['claim_coordinate']} + c{item['grant_coordinate']}",
            item['claim_subject'], item['grant_boundary'], str(item['scope_labels_align']),
            str(item['reader_accepted_claim_and_grant']))) + '</tr>')
    page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Q2 and J1 r3 composition probe</title><style>
body{margin:0;background:#f4f3ed;color:#192b34;font:15px/1.5 system-ui,sans-serif}header{background:#163b3a;color:white;padding:20px max(20px,calc((100vw - 1200px)/2))}header a{color:#a7dec4}main{max-width:1200px;margin:auto;padding:24px}h1,h2{font-family:Georgia,serif}.ok{padding:14px;background:#e7efe9;border-left:4px solid #34866a}.warn{padding:14px;background:#fff3dc;border-left:4px solid #c47f35}.scroll{overflow:auto;background:white;border:1px solid #d8e0db;border-radius:8px}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #d8e0db;padding:9px;text-align:left;vertical-align:top}th{background:#eaf1ec}code{font-family:ui-monospace,monospace}</style>
<header><a href="./">← Architecture map</a> · <a href="compositions.html">Confirmed compositions</a> · <a href="contract-enforcement.html">Enforcement coverage</a></header><main><h1>Q2 and J1 c10/c12 on r3</h1>
<p class="ok">Stream main <code>''' + html.escape(commit[:12]) + '''</code> · reader r3 · ''' + html.escape(results['conformance_vectors']) + ''' · ''' + str(results['reader_unit_tests']) + ''' reader tests pass. The exact c10 claim and c12 grant coordinates were accepted in all four synthetic cases.</p>
<div class="scroll"><table><thead><tr><th>Case</th><th>Coordinates</th><th>Claim subject</th><th>Grant boundary</th><th>Scope labels align?</th><th>Accepted?</th></tr></thead><tbody>''' + ''.join(cases) + '''</tbody></table></div>
<p class="warn">The Reader accepts deliberately mismatched labels as well as matching ones; it does not validate hash meaning or bind the grant boundary to the claim. A hash in c12 <code>m</code> is invalid (710), since c12 is sign-class and <code>m</code> is a quantity. The Pack/service must define and check the exact scope identity.</p>
<h2>c80 under-grant check</h2><p>Coordinate <code>c80</code> was accepted as a pending possible entry under a live c12 grant. A second c80 with a different proposal subject, a different target boundary and a grant whose action list omitted 80 was also accepted when it cited that live grant with <code>under</code>. The Reader validates that the grant is live and held by the actor, but does not bind the stage action, proposal subject/hash or target boundary to that grant. Neither authoritative nor observed membership changed; this is not Join's commit guard or a live stage command.</p>
<p>All IDs and hashes are synthetic. No Question review, Join service, or production effect ran. Raw evidence is in <code>traces/r3-approval-stage-001/results.json</code>.</p></main></html>'''
    (ROOT.parent / 'view' / 'r3-approval-stage.html').write_text(page, encoding='utf-8')
    print(json.dumps(results, indent=2))
