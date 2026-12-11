"""Optional real-browser smoke check; requires Chromium and websocket-client."""
import hashlib
import json
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

import websocket

browser = shutil.which("chromium") or shutil.which("chromium-browser")
if not browser:
    raise SystemExit("Chromium is required for this optional smoke check")

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as workspace, tempfile.TemporaryDirectory() as profile:
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]
    server = subprocess.Popen(
        [str(root / "cli/stream"), "serve", workspace, "--port", str(port)],
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
    )
    for _ in range(100):
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=.1):
                break
        except OSError:
            time.sleep(.1)
    else:
        server.terminate()
        raise SystemExit("Reader server did not start")
    chrome = subprocess.Popen(
        [browser, "--headless", "--no-sandbox", "--disable-gpu", "--no-first-run",
         "--remote-debugging-port=0", "--remote-allow-origins=*",
         "--user-data-dir=" + profile, f"http://127.0.0.1:{port}"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    try:
        marker = Path(profile) / "DevToolsActivePort"
        for _ in range(100):
            if marker.exists():
                break
            time.sleep(.1)
        port = marker.read_text().splitlines()[0]
        pages = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json"))
        page = next(p for p in pages if p["type"] == "page")
        sock = websocket.create_connection(page["webSocketDebuggerUrl"], timeout=10)
        counter = 0

        def evaluate(expression):
            global counter
            counter += 1
            sock.send(json.dumps({"id": counter, "method": "Runtime.evaluate", "params": {
                "expression": expression, "awaitPromise": True, "returnByValue": True,
            }}))
            while True:
                result = json.loads(sock.recv())
                if result.get("id") == counter:
                    if "error" in result or "exceptionDetails" in result.get("result", {}):
                        raise AssertionError(result)
                    return result["result"]["result"].get("value")

        for _ in range(100):
            if evaluate("typeof model !== 'undefined' && model !== null"):
                break
            time.sleep(.1)
        else:
            raise AssertionError("Reader did not load the workspace")

        result = evaluate("""(async () => {
          const draft = {name: 'example', log: 'log:example', root: 'actor:owner'};
          const review = await api('/api/prepare', draft);
          await api('/api/create', {...draft, review_id: review.review_id});
          await refresh();
          await openLog('example');
          return {name: document.getElementById('active-name').textContent,
                  text: document.getElementById('entries').textContent};
        })()""")
        assert result['name'] == 'log:example' and 'GENESIS' in result['text'], result
        log = Path(workspace) / 'example' / 'log.stream'
        before = hashlib.sha256(log.read_bytes()).digest()
        modes = evaluate("""(() => {
          let result = {};
          for (const name of ['plain', 'slots', 'portrait', 'raised', 'layered', 'human', 'stamp']) {
            document.querySelector(`[data-mode="${name}"]`).click();
            result[name] = document.getElementById('entries').textContent;
          }
          document.querySelector('[data-mode=portrait]').click();
          document.querySelector('#entries .cell').click();
          result.panel = !document.getElementById('inspector').hidden;
          result.details = document.getElementById('panel-body').textContent;
          document.getElementById('close-panel').click();
          return result;
        })()""")
        assert 'GENESIS' in modes['plain'] and 'F0 S0' in modes['slots'], modes
        assert 'GENESIS' in modes['portrait'] and modes['panel'], modes
        assert '∈' in modes['raised'] and '∈' in modes['layered'], modes
        assert 'GENESIS' in modes['human'] and '∈' in modes['stamp'], modes
        assert 'Compare entry treatments' in modes['details'], modes
        assert 'cell' in modes['details'] and 'bits' in modes['details'], modes
        assert hashlib.sha256(log.read_bytes()).digest() == before, 'presentation changed log'
        print('PASS: compact views, side inspection and recorded label')
    finally:
        chrome.terminate()
        server.terminate()
        chrome.wait(timeout=10)
        server.wait(timeout=10)
