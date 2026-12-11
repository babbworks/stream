#!/usr/bin/env python3
"""Read-only local browser for a Stream lab and its working checkout."""
import argparse
import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[2]
MAX_BYTES = 2_000_000


def inventory(lab):
    result = []
    for p in sorted(lab.rglob('*')):
        if not p.is_file() or p.is_symlink() or p.name == '.gitkeep':
            continue
        rel = p.relative_to(lab).as_posix()
        group = rel.split('/')[0] if '/' in rel else 'lab'
        result.append({'id': 'lab/' + rel, 'name': p.name, 'path': rel,
                       'group': {'files': 'Saved files', 'artifacts': 'Artifacts',
                                 'notes': 'Notes', 'evidence': 'Evidence'}.get(group, 'Lab record'),
                       'size': p.stat().st_size})
    # The live files evolve before the lab's next save. The manifest also
    # provides selected source references, when present in this checkout.
    manifest = json.loads((lab / 'lab.json').read_text(encoding='utf-8'))
    refs = {x['ref'][5:] for x in manifest.get('engages', []) if x.get('ref', '').startswith('file:')}
    for base in ('kernel/v0.1c/app', 'kernel/v0.1c/reader', 'kernel/v0.1c/lab-desk'):
        d = WORK / base
        if d.exists():
            refs.update(p.relative_to(WORK).as_posix() for p in d.rglob('*')
                        if p.is_file() and not p.is_symlink() and '__pycache__' not in p.parts)
    for rel in sorted(refs):
        p = WORK / rel
        if p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(WORK):
            result.append({'id': 'work/' + rel, 'name': p.name, 'path': rel,
                           'group': 'Working files', 'size': p.stat().st_size})
    return result


def make_handler(lab):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def respond(self, status, raw, typ, sandbox=False):
            self.send_response(status)
            self.send_header('Content-Type', typ)
            self.send_header('Content-Length', str(len(raw)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            if sandbox:
                self.send_header('Content-Security-Policy', "sandbox allow-scripts; default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:")
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self):
            if self.headers.get('Host') not in {f'127.0.0.1:{self.server.server_port}', f'localhost:{self.server.server_port}'}:
                return self.respond(403, b'Forbidden', 'text/plain')
            parsed = urlsplit(self.path)
            if parsed.path == '/':
                return self.respond(200, (HERE / 'index.html').read_bytes(), 'text/html; charset=utf-8')
            if parsed.path == '/api/catalog':
                data = json.dumps({'items': inventory(lab)}, ensure_ascii=False).encode()
                return self.respond(200, data, 'application/json; charset=utf-8')
            if parsed.path == '/api/file':
                ident = parse_qs(parsed.query).get('id', [''])[0]
                # Serve only current inventory entries, never arbitrary paths.
                if ident not in {item['id'] for item in inventory(lab)}:
                    return self.respond(404, b'Not found', 'text/plain')
                scope, rel = ident.split('/', 1)
                root = lab if scope == 'lab' else WORK
                path = (root / rel).resolve()
                if not path.is_relative_to(root) or not path.is_file() or path.stat().st_size > MAX_BYTES:
                    return self.respond(400, b'File unavailable or too large', 'text/plain')
                typ = mimetypes.guess_type(path.name)[0] or 'text/plain'
                if typ.startswith('text/') or typ in ('application/json', 'application/javascript'):
                    typ += '; charset=utf-8'
                return self.respond(200, path.read_bytes(), typ, sandbox=typ.startswith('text/html'))
            return self.respond(404, b'Not found', 'text/plain')
    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lab', type=Path, help='path to the lab record directory')
    parser.add_argument('--port', type=int, default=18880)
    args = parser.parse_args()
    lab = args.lab.expanduser().resolve(strict=True)
    if not (lab / 'lab.json').is_file():
        parser.error('lab must contain lab.json')
    server = ThreadingHTTPServer(('127.0.0.1', args.port), make_handler(lab))
    print(f'Lab desk: http://127.0.0.1:{server.server_port}/', flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
