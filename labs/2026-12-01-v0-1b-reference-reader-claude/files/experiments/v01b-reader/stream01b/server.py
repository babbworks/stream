"""A local server for the reader and composer: python3 -I terminal.py serve LOG

Binds to 127.0.0.1 only. No authentication: it is for one person on one machine.
"""
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import model
from .kernel import Refusal, LogError
from .logfile import LogFile
from .pacing import PacedOpening

WEB = Path(__file__).resolve().parent / "web"


class App:
    def __init__(self, log_path):
        self.log = LogFile(log_path)
        self.lock = threading.Lock()
        self.paced = None


def make_handler(app):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body, ctype="application/json; charset=utf-8"):
            data = body if isinstance(body, bytes) else body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def _json(self, obj, code=200):
            self._send(code, model.dumps(obj))

        def _body(self):
            n = int(self.headers.get("Content-Length") or 0)
            return json.loads(self.rfile.read(n) or b"{}")

        def do_GET(self):
            path = self.path.split("?")[0]
            if path in ("/", "/index.html"):
                return self._send(200, (WEB / "index.html").read_bytes(), "text/html; charset=utf-8")
            if path == "/api/model":
                with app.lock:
                    if not app.log.path.exists():
                        return self._json({"error": None, "empty": True})
                    return self._json(model.build(app.log))
            if path == "/api/pace/next":
                if not app.paced:
                    return self._json({"done": True})
                return self._json(app.paced.next_event())
            return self._send(404, "{}")

        def do_POST(self):
            path = self.path.split("?")[0]
            try:
                body = self._body()
            except json.JSONDecodeError:
                return self._json({"error": "request is not JSON"}, 400)
            try:
                with app.lock:
                    if path == "/api/init":
                        app.log.init(body.get("root", "actor:owner"), log_name=body.get("log", "log:main"),
                                     time_unit=body.get("time_unit", "1s"), t0=int(time.time()))
                        return self._json({"ok": True})
                    if path == "/api/preview":
                        return self._json({"results": app.log.preview(body["entries"])})
                    if path == "/api/append":
                        res = app.log.append(body["entries"])
                        return self._json({"results": [r.__dict__ for r in res]})
                    if path == "/api/anchor":
                        app.log.anchor(int(body.get("t") or time.time()))
                        return self._json({"ok": True})
                    if path == "/api/seal":
                        return self._json({"chain": app.log.seal()})
                    if path == "/api/bind":
                        return self._json({"hash": app.log.bind(body["pack"], body["rec"])})
                    if path == "/api/pace/start":
                        app.paced = PacedOpening(app.log)
                        app.paced.start()
                        return self._json({"ok": True})
            except Refusal as r:
                return self._json({"error": f"{r.code}: {r.reason}", "code": r.code}, 400)
            except (LogError, FileExistsError, KeyError, ValueError) as e:
                return self._json({"error": str(e)}, 400)
            return self._send(404, "{}")
    return H


def serve(log_path, port=8765):
    app = App(log_path)
    httpd = ThreadingHTTPServer(("127.0.0.1", port), make_handler(app))
    print(f"STREAM v0.1b reader on http://127.0.0.1:{port}/  (log: {log_path})  Ctrl-C to stop")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
