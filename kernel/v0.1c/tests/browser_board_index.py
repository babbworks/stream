"""Optional browser interaction check. Self-contained: copies the seeded demo
workspace (STREAM_DEMO_WORKSPACE, default ~/work/stream-shots/muse-demo) to a
temp dir, starts its own server and Chromium on free ports, and stops only what
it started, so a leftover server on another port cannot be hit by mistake.
Requires Chromium and websocket-client.
"""
import json, os, shutil, signal, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
import websocket

def free_port():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0)); return sock.getsockname()[1]

def stop(proc):
    for sig in (signal.SIGTERM, signal.SIGKILL):
        try: os.killpg(proc.pid, sig)
        except ProcessLookupError: return
        try: proc.wait(timeout=5); return
        except subprocess.TimeoutExpired: pass

APP = Path(__file__).resolve().parents[1] / 'app' / 'server.py'
SRC = Path(os.environ.get('STREAM_DEMO_WORKSPACE', '~/work/stream-shots/muse-demo')).expanduser()
PORT, DEBUG = free_port(), free_port()
with tempfile.TemporaryDirectory() as profile, tempfile.TemporaryDirectory() as scratch:
    workspace = Path(scratch) / 'demo'; shutil.copytree(SRC, workspace)
    server = subprocess.Popen([sys.executable, '-u', '-I', str(APP), str(workspace), '--port', str(PORT)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(100):
        try: urllib.request.urlopen(f'http://127.0.0.1:{PORT}/', timeout=1); break
        except Exception: time.sleep(.1)
    else: raise AssertionError('test server did not start')
    browser = subprocess.Popen(['chromium','--headless','--no-sandbox','--disable-gpu','--disable-dev-shm-usage',f'--remote-debugging-port={DEBUG}','--remote-allow-origins=*',f'--user-data-dir={profile}',f'http://127.0.0.1:{PORT}/#t=boards'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        for _ in range(100):
            try:
                pages=json.load(urllib.request.urlopen(f'http://127.0.0.1:{DEBUG}/json', timeout=1))
                if pages: break
            except Exception: pass
            time.sleep(.2)
        ws=websocket.create_connection(pages[0]['webSocketDebuggerUrl'],timeout=30, suppress_origin=True)
        seq=0
        def call(method, params=None):
            global seq
            seq+=1; n=seq; ws.send(json.dumps({'id':n,'method':method,'params':params or {}}))
            while True:
                x=json.loads(ws.recv())
                if x.get('id')==n:
                    if 'error' in x: raise RuntimeError(x['error'])
                    return x.get('result',{})
        def js(expr):
            r=call('Runtime.evaluate',{'expression':expr,'returnByValue':True,'awaitPromise':True})
            if 'exceptionDetails' in r: raise RuntimeError(r['exceptionDetails'])
            return r['result'].get('value')
        for _ in range(100):
            if js("document.body && document.body.innerText.includes('3 of 3 visible boards')"): break
            time.sleep(.2)
        else: raise AssertionError('demo boards did not load')
        # Freshness: checked against log heads on load; a new act makes the row stale (labelled, not silent).
        for _ in range(100):
            if js("document.body.innerText.includes('checked') && document.body.innerText.includes('against log heads')"): break
            time.sleep(.2)
        else: raise AssertionError('freshness was not checked on load')
        assert not js("document.body.innerText.includes('stale')")
        js("fetch('/api/questions/capture',{method:'POST',headers:{'X-Stream-Token':TOKEN,'Content-Type':'application/json'},body:JSON.stringify({board:'babb-work',principal:'morgen',text:'browser stale probe',topic:'stream',sensitivity:'public',request_key:'browser-stale-'+Date.now()})}).then(r=>r.json())")
        js("[...document.querySelectorAll('button')].find(b=>b.textContent==='Check freshness').click()")
        for _ in range(100):
            if js("document.body.innerText.includes('⚠ stale')"): break
            time.sleep(.2)
        else: raise AssertionError('stale board was not labelled')
        js("[...document.querySelectorAll('.chip')].find(x=>x.textContent==='morgen 2').click()")
        assert js("document.body.innerText.includes('2 of 3 visible boards')")
        assert 'boards%3Aowner%3Amorgen%3Ain' in js('location.hash') or 'boards:owner:morgen:in' in js('location.hash')
        js("[...document.querySelectorAll('.chip')].find(x=>x.textContent.includes('morgen 2')).click()")
        assert js("document.body.innerText.includes('1 of 3 visible boards')")
        js("document.activeElement.blur()")
        call('Input.dispatchKeyEvent',{'type':'keyDown','key':'/','text':'/','unmodifiedText':'/'})
        call('Input.dispatchKeyEvent',{'type':'keyUp','key':'/'})
        assert js("document.activeElement.id")=='filter'
        call('Input.insertText',{'text':'demo-books'})
        assert js("document.body.innerText.includes('1 of 3 visible boards')")
        assert js("document.querySelector('#entries .entry .board-open').textContent.includes('demo-books')")
        # Pin and save the currently filtered board; preferences survive reload.
        js("document.querySelector('#entries .entry button[aria-pressed]').click()")
        assert js("JSON.parse(localStorage.getItem('stream.boardDiscovery.preferences.v1')).pins.length") == 1
        js("document.querySelector('#board-set-name').value='demo set';document.querySelector('#board-set-save').click()")
        assert js("JSON.parse(localStorage.getItem('stream.boardDiscovery.preferences.v1')).sets[0].boards.length") == 1
        assert 'set=' in js('location.hash') and 'q=demo-books' in js('location.hash')
        call('Page.reload')
        for _ in range(100):
            if js("document.body.innerText.includes('1 of 3 visible boards')"): break
            time.sleep(.2)
        else: raise AssertionError('saved set/hash did not survive reload')
        assert js("document.querySelector('#board-set').value") == 'set:demo set'
        assert js("document.querySelector('#filter').value") == 'demo-books'
        js("document.querySelector('#entries .entry .board-open').click()")
        assert js("document.querySelector('#inspector').hidden === false")
        assert js("document.querySelector('#panel-body').innerText.includes('Genesis digest')")
        # Summary drill-through: a displayed fact opens the act it was derived from.
        js("[...document.querySelectorAll('#panel-body dd button')].find(b=>b.textContent==='act 1').click()")
        for _ in range(50):
            if js("document.getElementById('panel-title').textContent==='Act 1'"): break
            time.sleep(.2)
        else: raise AssertionError('fact drill-through did not open the source act')
        # Awaiting-me without a verified viewer is unknown, never an empty result.
        js("location.hash='#t=boards&set=awaiting'"); call('Page.reload')
        for _ in range(100):
            if js("document.body.innerText.includes('not evaluated')"): break
            time.sleep(.2)
        else: raise AssertionError('awaiting-me did not render')
        assert js("document.body.innerText.includes('unknown, not empty')")
        assert js("document.querySelector('#board-set').value")=='awaiting'
        print('PASS: demo boards, filters, pins, saved set, URL restoration, slash focus, detail panel, stale label, fact drill-through, awaiting-me unknown')
    finally:
        stop(browser); stop(server)
