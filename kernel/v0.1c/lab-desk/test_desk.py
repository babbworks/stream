"""Exercise discovery and the read-only request boundary without a socket."""
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

spec = importlib.util.spec_from_file_location('desk', Path(__file__).with_name('serve.py'))
desk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(desk)


class DeskTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.lab = Path(self.tmp.name).resolve()
        (self.lab / 'lab.json').write_text('{"engages": []}')
        (self.lab / 'notes').mkdir()
        (self.lab / 'notes' / 'first.md').write_text('# First')
        (self.lab / 'artifacts').mkdir()
        (self.lab / 'artifacts' / 'sample.html').write_text('<script>1</script>')

    def tearDown(self):
        self.tmp.cleanup()

    def request(self, path, host='127.0.0.1:18880'):
        cls = desk.make_handler(self.lab)
        handler = cls.__new__(cls)
        handler.path = path
        handler.headers = {'Host': host}
        handler.server = SimpleNamespace(server_port=18880)
        handler.wfile = io.BytesIO()
        captured = {}
        handler.send_response = lambda code: captured.update(code=code)
        handler.send_header = lambda key, value: captured.update({key: value})
        handler.end_headers = lambda: None
        handler.do_GET()
        return captured, handler.wfile.getvalue()

    def test_discovery_refresh_and_read(self):
        head, raw = self.request('/api/catalog')
        self.assertEqual(head['code'], 200)
        self.assertIn('lab/notes/first.md', {i['id'] for i in json.loads(raw)['items']})
        (self.lab / 'notes' / 'new.md').write_text('new material')
        self.assertIn('lab/notes/new.md', {i['id'] for i in json.loads(self.request('/api/catalog')[1])['items']})
        self.assertEqual(self.request('/api/file?id=lab%2Fnotes%2Fnew.md')[1], b'new material')

    def test_restrict_paths_host_and_sandbox_html(self):
        self.assertEqual(self.request('/api/file?id=lab%2F..%2Fsecret')[0]['code'], 404)
        self.assertEqual(self.request('/api/catalog', 'example.com')[0]['code'], 403)
        headers, _ = self.request('/api/file?id=lab%2Fartifacts%2Fsample.html')
        self.assertIn('sandbox allow-scripts', headers['Content-Security-Policy'])
        self.assertNotIn('allow-same-origin', headers['Content-Security-Policy'])


if __name__ == '__main__':
    unittest.main()
