"""Check that the visual specimen contains real reproducible kernel results."""
import importlib.util
import hashlib
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / 'cli'))
import stream
import view

spec = importlib.util.spec_from_file_location('reader_example', HERE / 'examples' / 'make_reader_study.py')
example = importlib.util.module_from_spec(spec)
spec.loader.exec_module(example)


class ReaderExamples(unittest.TestCase):
    def test_sample_is_reproducible_and_kernel_checked(self):
        data, policy = example.fixture()
        folder = HERE / 'examples' / 'reader-study'
        self.assertEqual(data, (folder / 'log.stream').read_bytes())
        self.assertEqual(policy, json.loads((folder / 'policy.json').read_text()))
        pack, _ = stream.parse_label_pack((folder / 'labels.json').read_bytes())
        self.assertEqual(pack, example.labels())
        records = view.View(data, pack['labels']).records()
        movement = next(r for r in records if r.get('pos') == 5)
        self.assertEqual((movement['s'], movement['o'], movement['k']), ('Operations', 'Reserve', 'Study units'))
        status, verdicts = stream.replay_log(data, policy)
        self.assertEqual(status['status'], 'complete')
        self.assertEqual([(verdicts[i].accepted, verdicts[i].code) for i in range(1, 34)],
                         [(True, 0)] * 7 + [(False, 500)] + [(True, 0)] * 25)
        _, entries, _ = stream.w.read_log(data)
        self.assertEqual([entry['facts'][0]['c'] for entry in entries],
                         [0, 34, 6, 12, 22, 6, 66, 98, 2, 2, 66, 0, 2, 2, 2, 2, 2, 66,
                          22, 6, 2, 2, 6, 34, 2, 2, 0, 0, 2, 35, 0, 0, 0])
        self.assertEqual(entries[6]['facts'][0]['phase'], 'sample')
        self.assertEqual(entries[5]['facts'][0]['move'], ['sigma'])
        self.assertIn('src', entries[6]['facts'][0]['extras'])
        self.assertEqual(hashlib.sha256(data[:326]).hexdigest(), '8c763dba5161b8942d91c3cf42ea15bd8c800517eded11ba028d2f62f5dfe722')
        self.assertEqual(entries[9]['facts'][0]['slots']['s']['id'], '3.0.o')
        self.assertIn('Operations', entries[9]['facts'][0]['slots']['m']['str'])
        self.assertIn('src', entries[10]['facts'][0]['extras'])
        self.assertEqual(entries[10]['facts'][0]['phase'], 'sample')
        related = stream.identity_details(folder, 'r16')
        self.assertEqual(related['path'], '3.0.o')
        positions = {item['position'] for item in related['occurrences']}
        self.assertTrue({3, 5, 6, 7, 8, 10}.issubset(positions))
        refused = next(item for item in related['occurrences'] if item['position'] == 8)
        self.assertFalse(refused['verdict']['accepted'])


if __name__ == '__main__':
    unittest.main()
