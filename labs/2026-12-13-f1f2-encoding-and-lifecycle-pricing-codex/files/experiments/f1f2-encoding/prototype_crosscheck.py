#!/usr/bin/env python3
"""Replay selected frozen PR #128 vectors, pinned to its published commit.

Requires the upstream commit object locally: git fetch origin lab/gen-spec-kernel.
This checks selected analogous rules, not the synthetic sector fixtures or wire.
"""
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile

COMMIT = '703e99899a3d868821895edda145cfe9cd98f89f'
PREFIX = ('labs/2026-12-13-gen-spec-kernel-prototype-strict-legal-default-own-effect-'
          'fold-end-state-2-digests-in-rule-c-and-auto-accept-scope-ported-vectors-'
          'reliability-claude/files/experiments/gen-spec-kernel')
RUNNER = r'''
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import run_vectors
selected = {'new/S01','new/S04','new/C01','new/C02','new/A01','new/A02',
            'new/A03','new/A04','new/A05','new/A06'}
rows = [json.loads(line) for line in (Path(__file__).parent/'gen-vectors-new.jsonl').read_text().splitlines()]
rows = [v for v in rows if v['id'] in selected]
assert {v['id'] for v in rows} == selected
result = []
for v in rows:
    errors = run_vectors.check(v)
    assert not errors, (v['id'], errors)
    k, verdicts = run_vectors.replay(v)
    last = v['expect'][-1]
    observed = verdicts[last['pos']]
    result.append({'vector':v['id'], 'title':v['title'], 'entries':len(v['entries']),
                   'last_outcome':run_vectors.outcome(observed),
                   'last_clause':observed.clause,
                   'refusals':[{'pos':row['pos'], 'note':row['note'],
                                'clause':verdicts[row['pos']].clause}
                               for row in v['expect'] if run_vectors.outcome(verdicts[row['pos']]) == 'refused'],
                   'all_verdicts_and_four_digests':'matched'})
assert not any(m in sys.modules for m in ('kernel01c','v01b_bridge','stream_wire'))
print(json.dumps(result, sort_keys=True))
'''


def main():
    root = Path(__file__).resolve().parents[2]
    try:
        data = subprocess.check_output(['git', '-C', str(root), 'archive', COMMIT, PREFIX], stderr=subprocess.PIPE)
    except subprocess.CalledProcessError as exc:
        raise SystemExit('Missing upstream PR #128 commit; fetch origin lab/gen-spec-kernel first: '
                         + exc.stderr.decode(errors='replace')) from exc
    with tempfile.TemporaryDirectory(prefix='f1f2-prototype-') as tmp:
        with tarfile.open(fileobj=io.BytesIO(data)) as archive:
            for member in archive.getmembers():
                target = Path(tmp)/member.name
                if member.name.startswith('/') or '..' in Path(member.name).parts:
                    raise ValueError('unsafe archive path')
                if member.isdir():
                    target.mkdir(parents=True, exist_ok=True)
                elif member.isfile():
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(archive.extractfile(member).read())
                else:
                    raise ValueError('unexpected archive member')
        folder = Path(tmp)/PREFIX
        seed_path = 'kernel/v0.1c2/seed/a1/seed.py'
        seed = subprocess.check_output(['git', '-C', str(root), 'show', f'{COMMIT}:{seed_path}'])
        seed_target = folder.parents[1]/seed_path
        seed_target.parent.mkdir(parents=True, exist_ok=True)
        seed_target.write_bytes(seed)
        runner = folder/'f1f2-crosscheck-runner.py'
        runner.write_text(RUNNER)
        run = subprocess.run([sys.executable, '-I', str(runner)],
                             capture_output=True, text=True)
        if run.returncode:
            raise RuntimeError(run.stderr)
        rows = json.loads(run.stdout)
    print(json.dumps({'source_commit':COMMIT, 'vectors':rows,
        'qualification':'Frozen upstream prototype vectors reexecuted without v0.1c; '
        'analogues for sample and authority probes only, not the F1 scenario traces, '
        'F2 clocks or a wire encoding.'}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
