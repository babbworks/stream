#!/usr/bin/env python3
"""Lab room: a local reading room for Stream labs while they are being worked on.

    python3 serve.py [--port 8137] [--root DIR ...]

Finds labs in every checkout under the roots (default: $PROJECT_ROOT/stream and the
stream--* worktrees in ~/work), shows the freshest copy of each lab, and serves
its files to index.html. Read-only. Binds to 127.0.0.1 only. Standard library only.
"""
import argparse
import csv
import json
import mimetypes
import os
import subprocess
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

HERE = Path(__file__).resolve().parent
SKIP = {"__pycache__", ".git", "node_modules", ".DS_Store"}
TEXT_EXT = {".md", ".txt", ".csv", ".json", ".jsonl", ".py", ".rs", ".toml", ".sh", ".patch", ".diff", ".html", ".css",
            ".js", ".yml", ".yaml", ".stdout", ".stderr", ".sha256", ".cfg", ".ini", ".lock", ".svg", ".rst", ""}
MAX_FILE = 8_000_000


def default_roots():
    roots = [Path.home() / "make" / "stream"]
    roots += sorted((Path.home() / "work").glob("stream--*"))
    return [r for r in roots if (r / "labs").is_dir()]


class Rooms:
    def __init__(self, roots):
        self.roots = roots
        self._cache, self._at = {}, 0.0

    def labs(self):
        if time.time() - self._at < 3 and self._cache:
            return self._cache
        cands = {}
        primary = self.roots[0] if self.roots else None
        for root in self.roots:
            for meta in (root / "labs").glob("*/lab.json"):
                folder = meta.parent
                try:
                    data = json.loads(meta.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    continue
                dirty = bool(subprocess.run(["git", "-C", str(root), "status", "--porcelain", "--", f"labs/{folder.name}"],
                                            capture_output=True, text=True).stdout.strip())
                cands.setdefault(folder.name, []).append(
                    {"id": folder.name, "folder": folder, "root": root, "data": data, "stamp": self.stamp_of(folder),
                     "rank": (dirty, root == primary)})
        # prefer the copy with uncommitted work, then the main checkout, then the newest
        found = {i: max(c, key=lambda x: (x["rank"], x["stamp"])) for i, c in cands.items()}
        self._cache, self._at = found, time.time()
        return found

    @staticmethod
    def stamp_of(folder):
        newest, n = 0.0, 0
        for dirpath, dirnames, filenames in os.walk(folder):
            dirnames[:] = [d for d in dirnames if d not in SKIP]
            for name in filenames:
                try:
                    newest = max(newest, os.stat(os.path.join(dirpath, name)).st_mtime)
                except OSError:
                    pass
                n += 1
                if n > 4000:
                    return newest
        return newest

    def workdir(self, lab):
        d = Path.home() / "work" / f"stream-lab--{lab['id']}"
        return d if (d / ".git").exists() else None

    def status_rows(self, lab):
        rows = []
        path = lab["root"] / "labs" / "status.csv"
        try:
            with path.open(newline="", encoding="utf-8") as f:
                rows = [r for r in csv.DictReader(f) if r.get("lab") == lab["id"]]
        except OSError:
            pass
        return rows

    def summary(self, lab):
        d = lab["data"]
        rows = self.status_rows(lab)
        return {"id": lab["id"], "title": d.get("title", lab["id"]), "question": d.get("question", ""),
                "author": d.get("author", ""), "created": d.get("created", ""), "kind": d.get("kind", ""),
                "base": d.get("base", {}), "published": (lab["folder"] / "published.json").exists(),
                "status": rows[-1]["status"] if rows else "", "learned": rows[-1].get("learned", "") if rows else "",
                "location": str(lab["folder"]).replace(str(Path.home()), "~"), "stamp": lab["stamp"],
                "working": bool(self.workdir(lab))}

    def tree(self, lab):
        out, base = [], lab["folder"]
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(d for d in dirnames if d not in SKIP)
            for name in sorted(filenames):
                p = Path(dirpath) / name
                try:
                    st = p.stat()
                except OSError:
                    continue
                out.append({"path": str(p.relative_to(base)), "size": st.st_size, "mtime": st.st_mtime})
                if len(out) > 4000:
                    return out
        wd = self.workdir(lab)
        if wd:
            done = subprocess.run(["git", "-C", str(wd), "status", "--porcelain", "-uall"], capture_output=True, text=True)
            for line in done.stdout.splitlines():
                rel = line[3:].strip().strip('"')
                p = wd / rel
                if p.is_file():
                    st = p.stat()
                    out.append({"path": "@working/" + rel, "size": st.st_size, "mtime": st.st_mtime, "state": line[:2].strip()})
        return out

    def resolve(self, lab, rel):
        if rel.startswith("@working/"):
            base, rel = self.workdir(lab), rel[len("@working/"):]
            if base is None:
                return None
        else:
            base = lab["folder"]
        target = (base / rel).resolve()
        if base.resolve() not in target.parents and target != base.resolve():
            return None
        return target if target.is_file() else None

    def search(self, lab, q):
        q, hits = q.lower(), []
        for item in self.tree(lab):
            path = self.resolve(lab, item["path"])
            if not path or path.suffix.lower() not in TEXT_EXT or item["size"] > 1_500_000:
                continue
            try:
                for n, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                    if q in line.lower():
                        hits.append({"path": item["path"], "line": n, "text": line.strip()[:200]})
                        if len(hits) >= 300:
                            return hits
            except OSError:
                continue
        return hits


def make_handler(rooms, port):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send(self, code, body, ctype="application/json; charset=utf-8", csp=None):
            if isinstance(body, str):
                body = body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            if csp:
                self.send_header("Content-Security-Policy", csp)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.headers.get("Host", "").split(":")[0] not in ("127.0.0.1", "localhost"):
                return self.send(403, "forbidden", "text/plain")
            url = urlparse(self.path)
            q = {k: v[0] for k, v in parse_qs(url.query).items()}
            if url.path in ("/", "/index.html"):
                return self.send(200, (HERE / "index.html").read_bytes(), "text/html; charset=utf-8")
            if url.path == "/api/labs":
                labs = sorted(rooms.labs().values(), key=lambda l: -l["stamp"])
                return self.send(200, json.dumps([rooms.summary(l) for l in labs]))
            lab = rooms.labs().get(q.get("lab", ""))
            if lab is None:
                return self.send(404, '{"error":"no such lab"}')
            if url.path == "/api/lab":
                return self.send(200, json.dumps({"summary": rooms.summary(lab), "status": rooms.status_rows(lab),
                                                  "tree": rooms.tree(lab)}))
            if url.path == "/api/stamp":
                return self.send(200, json.dumps({"stamp": Rooms.stamp_of(lab["folder"])}))
            if url.path == "/api/search":
                return self.send(200, json.dumps(rooms.search(lab, q.get("q", ""))))
            if url.path == "/api/file":
                path = rooms.resolve(lab, q.get("path", ""))
                if path is None or path.stat().st_size > MAX_FILE:
                    return self.send(404, '{"error":"no such file"}')
                ctype = mimetypes.guess_type(str(path))[0] or "text/plain"
                if path.suffix.lower() in TEXT_EXT and not ctype.startswith(("image/", "application/pdf")):
                    ctype = "text/html; charset=utf-8" if path.suffix.lower() == ".html" else "text/plain; charset=utf-8"
                # Lab files are untrusted. Never let one run with this app's origin: sandbox every file response
                # (no allow-same-origin). Scripts only when the request asks for them, which the page does from a
                # sandboxed iframe after the reader ticks "allow scripts".
                csp = "sandbox" + (" allow-scripts" if q.get("scripts") == "1" else "")
                return self.send(200, path.read_bytes(), ctype, csp=csp)
            return self.send(404, '{"error":"not found"}')

    return Handler


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8137)
    ap.add_argument("--root", action="append", help="a checkout that has a labs/ folder; repeatable")
    args = ap.parse_args()
    roots = [Path(r).expanduser().resolve() for r in args.root] if args.root else default_roots()
    rooms = Rooms(roots)
    server = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(rooms, args.port))
    print(f"lab room on http://127.0.0.1:{args.port}  ({len(roots)} checkouts, {len(rooms.labs())} labs)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        sys.exit(0)


if __name__ == "__main__":
    main()
