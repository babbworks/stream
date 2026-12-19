"""Optional browser smoke check: start the app on port 8766 with the seeded
muse-demo workspace, then run this file. Requires Chromium and websocket-client.
"""
import json, os, signal, subprocess, tempfile, time, urllib.request
import websocket

with tempfile.TemporaryDirectory() as profile:
    browser = subprocess.Popen(['chromium','--headless','--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--remote-debugging-port=9224','--remote-allow-origins=*',f'--user-data-dir={profile}','http://127.0.0.1:8766/#t=boards'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    try:
        for _ in range(100):
            try:
                pages=json.load(urllib.request.urlopen('http://127.0.0.1:9224/json', timeout=1))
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
        print('PASS: demo boards, filters, pins, saved set, URL restoration, slash focus and detail panel')
    finally:
        try: os.killpg(browser.pid, signal.SIGTERM)
        except ProcessLookupError: pass
        try: browser.wait(timeout=5)
        except subprocess.TimeoutExpired: pass
        try: os.killpg(browser.pid, signal.SIGKILL)
        except ProcessLookupError: pass
