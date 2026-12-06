#!/usr/bin/env python3
"""Serve the local lens reading room and an explicit set of source files."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
import mimetypes
import json
import re
import html
import markdown
import importlib.util
import sys
sys.dont_write_bytecode = True
from functools import lru_cache
import os
import os

ROOT = Path(__file__).resolve().parent
LAB_ID = '2026-12-01-bundy-interval-reconstruction-codex'
def find_stream_root():
    explicit = os.environ.get('STREAM_REPO')
    candidates = [Path(explicit).expanduser()] if explicit else []
    candidates.extend(parent for parent in (ROOT, *ROOT.parents))
    candidates.append(Path.home() / 'work/stream--na-0-lens-register')
    for candidate in candidates:
        candidate = candidate.resolve()
        if (candidate / 'spec/versions').is_dir() and (candidate / 'labs' / LAB_ID / 'files/references/library.json').is_file():
            return candidate
    raise RuntimeError('Cannot find the STREAM checkout with the Bundy lab catalog; set STREAM_REPO')
STREAM = find_stream_root()
LAB = STREAM / 'labs' / LAB_ID
CATALOG_FILE = LAB / 'files/references/library.json'

@lru_cache(maxsize=1)
def read_catalog():
    data = json.loads(CATALOG_FILE.read_text(encoding='utf-8'))
    documents = data.get('documents', [])
    for document in documents:
        path = (STREAM / document['path']).resolve()
        if not path.is_relative_to(STREAM.resolve()):
            raise ValueError(f"Catalog path escapes STREAM root: {document['id']}")
    return data

def source_for(doc_id):
    document = next((d for d in read_catalog()['documents'] if d['id'] == doc_id), None)
    if document is None: return None
    return (STREAM / document['path']).resolve()

PROJECTION = LAB / 'files/experiments/bundy-projection'
READER = LAB / 'files/references/source-pack/stream-reader-round14/reader/python'
DATASETS = {
    'hand': (PROJECTION / 'fixtures/answer-key/case.stream', 120),
    'mixed': (PROJECTION / 'fixtures/mixed/workshop.stream', 7 * 86400),
    'handoffs': (PROJECTION / 'fixtures/handoffs/case.stream', 86400),
}
EPOCH = 1767225600

@lru_cache(maxsize=1)
def bundy_module():
    sys.path.insert(0, str(READER))
    spec = importlib.util.spec_from_file_location('bundy_experiment', PROJECTION / 'bundy.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def bundy_result(query):
    args = parse_qs(query, keep_blank_values=True)
    name = args.get('dataset', ['hand'])[0]
    if name not in DATASETS: raise ValueError('Unknown dataset')
    path, limit = DATASETS[name]
    start = int(args.get('start', ['0'])[0]); end = int(args.get('end', [str(limit)])[0])
    if not 0 <= start < end <= limit: raise ValueError('Select a window within the dataset range')
    actor = args.get('actor', [''])[0]
    if len(actor) > 120 or (actor and not re.fullmatch(r'actor:[a-zA-Z0-9_-]+', actor)): raise ValueError('Invalid actor')
    result = bundy_module().project(path, (EPOCH + start, EPOCH + end), EPOCH + limit, {actor} if actor else None)
    result['dataset'] = name
    result['dataset_seconds'] = limit
    result['epoch'] = EPOCH
    return result

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        route = urlsplit(self.path).path
        if route == '/catalog.json':
            try: content = json.dumps(read_catalog()).encode('utf-8')
            except (OSError, ValueError, json.JSONDecodeError) as error: self.send_error(500, str(error)); return
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(content)
            return
        if route == '/api/bundy':
            try:
                content = json.dumps(bundy_result(urlsplit(self.path).query)).encode('utf-8')
            except (ValueError, OSError, ImportError) as error:
                self.send_error(400, str(error)); return
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(content)
            return
        if route.startswith('/render/'):
            target = source_for(route.removeprefix('/render/'))
            if target is None or not target.is_file():
                self.send_error(404)
                return
            raw = target.read_text(encoding='utf-8')
            # Markdown is data, not a place to execute embedded HTML.
            raw = re.sub(r'<(?=/?[A-Za-z!])[^>]*>', lambda m: html.escape(m.group()), raw)
            rendered = markdown.markdown(raw, extensions=['tables', 'fenced_code', 'toc', 'sane_lists'])
            content = json.dumps({'html': rendered}).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(content)
            return
        target = {'/': ROOT / 'index.html', '/bundy-results': ROOT / 'bundy-results.html', '/bundy-results.js': ROOT / 'bundy-results.js', '/app.js': ROOT / 'app.js', '/style.css': ROOT / 'style.css'}.get(route)
        if target is None and route.startswith('/sources/'):
            target = source_for(route.removeprefix('/sources/'))
        if target is None or not target.is_file():
            self.send_error(404)
            return
        content = target.read_bytes()
        self.send_response(200)
        self.send_header('Content-Type', (mimetypes.guess_type(target.name)[0] or 'text/plain') + '; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(content)

if __name__ == '__main__':
    server = ThreadingHTTPServer(('127.0.0.1', 8765), Handler)
    print('Lens reading room: http://127.0.0.1:8765/', flush=True)
    server.serve_forever()
