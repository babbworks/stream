#!/usr/bin/env python3
"""Inventory every tracked Stream file against the Telegraph publication register.

Lists each tracked file outside design/, labs/ and releases/ (which keep
their own indexes) with its content hash, matching
published posts and disposition. design/ is the record itself, so it is left
out: an inventory cannot carry its own hash. Untracked files are ignored.
The result has no revision field; the commit that contains it says that.
"""
import argparse
import hashlib
import os
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stream', type=Path, help='Stream checkout')
    parser.add_argument('--write', type=Path, help='Write JSON inventory instead of printing it')
    parser.add_argument('--register', type=Path, default=None, help='Telegraph posts.json (default: babb-home _data/telegraph/posts.json)')
    parser.add_argument('--dispositions', type=Path, default=None, help='Dispositions JSON (default: design/dispositions.json)')
    args = parser.parse_args()
    stream = args.stream.resolve()
    tracked = subprocess.check_output(['git', '-C', str(stream), 'ls-files', '-z'], text=True).split('\0')
    names = sorted(name for name in tracked
                   if name and not name.startswith(('design/', 'labs/', 'releases/')) and (stream / name).is_file()
                   and not (stream / name).is_symlink())
    register_path = args.register
    if register_path is None and os.environ.get('BABB_HOME'):
        register_path = Path(os.environ['BABB_HOME']) / '_data/telegraph/posts.json'
    if register_path is None:
        raise SystemExit('no publication register: pass --register or set BABB_HOME to the babb-home checkout')
    register = json.loads(Path(register_path).read_text())
    dispositions_file = args.dispositions or (ROOT / 'design' / 'dispositions.json')
    dispositions = json.loads(dispositions_file.read_text()) if dispositions_file.exists() else {}
    rows = []
    for name in names:
        path = stream / name
        matches = [r for r in register if r.get('status') == 'live' and (r.get('source_path') == name or any(s.get('repository') == 'babbworks/stream' and s.get('path') == name for s in r.get('sources', [])))]
        # Existing Creation posts predate source_path metadata; identify their exact numbered sources only.
        if not matches and name.startswith('docs/creation/analysis/') and path.name[:2].isdigit():
            matches = [r for r in register if r.get('series') == 'creation' and r.get('series_order') == int(path.name[:2]) and r.get('status') == 'live']
        deferred = name.startswith('docs/labs/')
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        def recorded_hash(row):
            source = next((s for s in row.get('sources', []) if s.get('repository') == 'babbworks/stream' and s.get('path') == name), None)
            return source.get('sha256') if source else (row.get('source_sha256') if row.get('source_path') == name else None)
        changed = matches and all(recorded_hash(r) and recorded_hash(r) != digest for r in matches)
        status = 'published-source-changed' if changed else ('adapted' if matches and all(r.get('publication_kind') == 'adaptation' for r in matches) else 'published')
        rows.append({'path': name, 'sha256': digest,
                     'status': status if matches else ('deferred-labs' if deferred else ('classified-not-published' if name in dispositions else 'unreviewed')),
                     'posts': [{'id': r['id'], 'url': r['telegraph_url']} for r in matches],
                     'disposition': dispositions.get(name)})
    result = {'repository': 'babbworks/stream', 'files': rows}
    output = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.write:
        args.write.parent.mkdir(parents=True, exist_ok=True)
        args.write.write_text(output)
    else:
        print(output, end='')


if __name__ == '__main__':
    main()
