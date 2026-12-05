#!/usr/bin/env python3
"""Exercise a synthetic Assemble release-note path against the pinned r2 reader."""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'reader' / 'python'))
from stream01b.logfile import LogFile

ROOT = 'actor:owner'
STEPS = [
    ('question', 'question:q1', 'thing:content', {'text': 'What changed in the monthly product release?', 'revision': 1}),
    ('question-review', 'question:q1', 'thing:review', {'decision': 'accept', 'content_hash': 'sha256:question-v1'}),
    ('bundle', 'bundle:b1', 'thing:composition', {'question': 'question:q1', 'question_hash': 'sha256:question-v1', 'revision': 1}),
    ('bundle-review', 'bundle:b1', 'thing:review', {'decision': 'accept', 'composition_hash': 'sha256:bundle-v1'}),
    ('dispatch', 'dispatch:d1', 'thing:assignment', {'bundle': 'bundle:b1', 'bundle_hash': 'sha256:bundle-v1', 'attempt': 1}),
    ('execution', 'attempt:a1', 'thing:outcome', {'dispatch': 'dispatch:d1', 'outcome': 'completed', 'report_hash': 'sha256:report-v1'}),
    ('digest', 'digest:g1', 'thing:receipt', {'dispatch': 'dispatch:d1', 'report_hash': 'sha256:report-v1', 'status': 'in-review'}),
    ('digest-review', 'digest:g1', 'thing:review', {'decision': 'accept', 'digest_hash': 'sha256:digest-v1'}),
    ('join', 'join:j1', 'thing:proposal', {'digest': 'digest:g1', 'proposal_hash': 'sha256:proposal-v1', 'baseline': 'sha256:baseline-v1'}),
    ('join-review', 'join:j1', 'thing:review', {'decision': 'accept', 'proposal_hash': 'sha256:proposal-v1', 'baseline': 'sha256:baseline-v1'}),
    ('stage', 'bay:bay1', 'thing:stage', {'join': 'join:j1', 'proposal_hash': 'sha256:proposal-v1', 'baseline': 'sha256:baseline-v1'}),
    ('draft', 'edition:e1', 'thing:draft', {'bay': 'bay:bay1', 'artifact_hash': 'sha256:draft-v1', 'status': 'draft'}),
]

with tempfile.TemporaryDirectory() as tmp:
    log = LogFile(Path(tmp) / 'synthetic.log')
    log.init(ROOT, log_name='log:release-note', t0=1_000_000)
    results = []
    for name, subject, predicate, value in STEPS:
        fields = dict(R='is', D=0, M=0, phase='instant', rec=ROOT, s=subject, o=predicate, m=value)
        result = log.append([fields])[0]
        if not result.accepted:
            raise SystemExit(f'{name}: rejected with code {result.code}')
        results.append({'step': name, 'subject': subject, 'predicate': predicate, 'value': value, 'accepted': True})
    reader, _ = log.reader()
    for _, subject, predicate, value in STEPS:
        assert reader.reg['auth'][(subject, predicate)] == value
    print(json.dumps({'reader': 'python/r2', 'synthetic': True, 'note': 'Placeholder hashes; all writes use a single asserted root. Acceptance does not enforce Assemble domain rules.', 'steps': results, 'replay_verified': True}, indent=2))
