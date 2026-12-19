"""Capture same-viewport screenshots of one app variant, for before/after comparison.

    python3 kernel/v0.1c/tests/variant_shots.py [--app 000-baseline] [--out DIR]

Serves the named frozen variant (default: the working index.html) from a throwaway
workspace seeded with one log, a demo board, a question and a log note, then writes
small PNGs to DIR (default ~/work/stream-shots/<variant>/), outside the repository.
Requires Chromium and websocket-client.
"""
import argparse
import base64
import json
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

import websocket

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 1280, 800

SEED = """(async () => {
  const draft = {name: 'example', log: 'log:example', root: 'actor:owner'};
  const review = await api('/api/prepare', draft);
  await api('/api/create', {...draft, review_id: review.review_id});
  await api('/api/writer/demo-seed', {board: 'babb-work'});
  await api('/api/questions/capture', {board: 'babb-work', principal: 'morgen', topic: 'stream',
    sensitivity: 'private', text: 'Which facets may a member assert?'});
  await api('/api/logger/capture', {board: 'babb-work', principal: 'morgen', topic: 'stream',
    sensitivity: 'internal', text: 'Replay matched the stored chain head.'});
  await refresh();
  await openLog('example');
  return true;
})()"""

SHOTS = [
    ("log", "document.querySelector('[data-writer-tab]') && (mode='plain', renderEntries(), true)"),
    ("log-panel", "(document.querySelector('#entries .cell')||document.querySelector('#entries .piece')).click(), true"),
    ("free-form", "closePanel(), document.querySelector('[data-writer-tab=writer]').click(), true"),
    ("questions", "document.querySelector('[data-writer-tab=questions]').click(), true"),
    ("logger", "document.querySelector('[data-writer-tab=logger]').click(), true"),
    ("act-panel", "document.querySelector('#entries .position.piece').click(), true"),
    ("registry", "document.querySelector('[data-writer-tab=registry]').click(), true"),
    *[(name, f"document.querySelector('[data-writer-tab={name}]').click(), true")
      for name in ("dispatch", "returns", "review", "publishing", "filing", "tracking")],
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", default=None, help="frozen variant name; default is the working file")
    ap.add_argument("--out", default=None)
    ap.add_argument("--theme", default="", help="black-on-green or green-on-black; default black on white")
    ap.add_argument("--only", default=None,
                    help="comma-separated shot names to capture (default: all); "
                         "use to limit output to the tabs that actually changed")
    args = ap.parse_args()
    shots = SHOTS
    if args.only:
        wanted = set(args.only.split(","))
        shots = [s for s in SHOTS if s[0] in wanted]
    out = Path(args.out or Path.home() / "work" / "stream-shots" / (args.app or "working")).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    browser = shutil.which("chromium") or shutil.which("chromium-browser")
    if not browser:
        raise SystemExit("Chromium is required")
    with tempfile.TemporaryDirectory() as workspace, tempfile.TemporaryDirectory() as profile:
        with socket.socket() as s:
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        cmd = [str(ROOT / "cli/stream"), "serve", workspace, "--port", str(port)]
        if args.app:
            cmd += ["--app", args.app]
        server = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        for _ in range(100):
            try:
                socket.create_connection(("127.0.0.1", port), timeout=.1).close()
                break
            except OSError:
                time.sleep(.1)
        else:
            server.terminate()
            raise SystemExit("server did not start: " + (server.stderr.read().decode() if server.stderr else ""))
        chrome = subprocess.Popen([browser, "--headless", "--no-sandbox", "--disable-gpu", "--no-first-run",
                                   "--remote-debugging-port=0", "--remote-allow-origins=*",
                                   f"--window-size={WIDTH},{HEIGHT}", "--user-data-dir=" + profile,
                                   f"http://127.0.0.1:{port}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            marker = Path(profile) / "DevToolsActivePort"
            for _ in range(100):
                if marker.exists():
                    break
                time.sleep(.1)
            dport = marker.read_text().splitlines()[0]
            pages = json.load(urllib.request.urlopen(f"http://127.0.0.1:{dport}/json"))
            sock = websocket.create_connection(next(p for p in pages if p["type"] == "page")["webSocketDebuggerUrl"], timeout=20)
            n = [0]

            def call(method, params=None):
                n[0] += 1
                sock.send(json.dumps({"id": n[0], "method": method, "params": params or {}}))
                while True:
                    r = json.loads(sock.recv())
                    if r.get("id") == n[0]:
                        if "error" in r or "exceptionDetails" in r.get("result", {}):
                            raise AssertionError(r)
                        return r["result"]

            def evaluate(expr):
                return call("Runtime.evaluate", {"expression": expr, "awaitPromise": True, "returnByValue": True})["result"].get("value")

            call("Emulation.setDeviceMetricsOverride", {"width": WIDTH, "height": HEIGHT, "deviceScaleFactor": 1, "mobile": False})
            for _ in range(100):
                if evaluate("typeof model !== 'undefined' && model !== null"):
                    break
                time.sleep(.1)
            evaluate(SEED)
            if args.theme:
                evaluate(f"showTheme({args.theme!r}), true")
            for name, action in shots:
                if name not in ("log-panel", "act-panel"):
                    evaluate("closePanel(), true")
                evaluate(action)
                time.sleep(.8)
                data = call("Page.captureScreenshot", {"format": "png"})["data"]
                (out / f"{name}.png").write_bytes(base64.b64decode(data))
                print(out / f"{name}.png")
        finally:
            chrome.terminate()
            server.terminate()
            chrome.wait(timeout=10)
            server.wait(timeout=10)


if __name__ == "__main__":
    main()
