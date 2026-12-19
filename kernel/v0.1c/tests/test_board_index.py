"""Local discovery is a disposable replay view and fails closed on privacy."""
import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'app'))
import board_index
import gen2_adapter
import writer_boundary


class BoardIndexTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.workspace = pathlib.Path(cls.temp.name)
        writer = writer_boundary.Writer(cls.workspace / '.writer', gen2_adapter.judge,
                                        canonicalize=gen2_adapter.canonical_act)
        for env in gen2_adapter.grant_demo_envelopes(board='demo-books'):
            assert writer.submit(env)['status'] == 'accepted'
        cls.log = cls.workspace / '.writer' / 'demo-books' / 'log.jsonl'
        cls.original = cls.log.read_text()

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def tearDown(self):
        self.log.write_text(self.original)

    def records(self):
        return [json.loads(line) for line in self.original.splitlines()]

    def write(self, rows):
        self.log.write_text(''.join(json.dumps(row) + '\n' for row in rows))

    def test_summary_matches_full_replay_and_has_drill_positions(self):
        records = self.records()
        acts = [{**r['envelope']['act'], 'actor': r['envelope']['principal'],
                 'board': r['envelope']['board']} for r in records]
        expected = gen2_adapter.derived_state(acts)['boards']['demo-books']
        result = board_index.discover(self.workspace)
        self.assertFalse(result['partial'])
        board = result['boards'][0]
        self.assertEqual(board['genesis_digest'], records[0]['act_digest'])
        self.assertEqual(board['chain']['head'], records[-1]['act_digest'])
        self.assertEqual(board['visible_positions'], list(range(1, len(records) + 1)))
        self.assertEqual(board['members'], expected['members'])
        self.assertEqual(board['state'], expected['state'])

    def test_private_or_missing_genesis_hides_the_board(self):
        for sensitivity in ('private', None, 'unrecognised'):
            records = self.records()
            records[0]['envelope']['facets']['sensitivity'] = sensitivity
            self.write(records)
            result = board_index.discover(self.workspace)
            self.assertTrue(result['partial'])
            self.assertEqual(result['boards'], [])

    def test_private_act_withholds_replay_derived_state_and_position(self):
        records = self.records()
        records[1]['envelope']['facets']['sensitivity'] = 'private'
        self.write(records)
        board = board_index.discover(self.workspace)['boards'][0]
        self.assertNotIn(2, board['visible_positions'])
        self.assertEqual(board['state'], 'open')
        self.assertEqual(board['field_positions']['state'], [1])
        self.assertIsNone(board['members'])
        self.assertIn('partial', board['replay'])

    def test_corrupt_chain_and_envelope_mismatch_do_not_expose_rows(self):
        for change in ('canonical', 'envelope'):
            records = self.records()
            if change == 'canonical':
                records[0]['canonical'] += ' '
            else:
                records[0]['envelope']['act']['data']['kernel']['purpose'] = 'changed'
            self.write(records)
            result = board_index.discover(self.workspace)
            self.assertTrue(result['partial'])
            self.assertEqual(result['boards'], [])

    def test_private_facet_escalation_hides_target_and_its_facets(self):
        def record(digest, kind, kernel, sensitivity='internal'):
            return {'act_digest': digest, 'envelope': {'principal': 'owner',
                'facets': {'sensitivity': sensitivity}, 'act': {'kind': kind,
                'data': {'kernel': kernel}}}}
        genesis = record('g', 'genesis', {'owner': 'owner'})
        target = record('t', 'act', {})
        assertion = record('f', 'act', {'facet_assertion': {
            'target_digest': 't', 'facet': 'sensitivity', 'value': 'private'}})
        self.assertEqual([r['act_digest'] for r in board_index._visible_records(
            [genesis, target, assertion])], ['g'])

    def test_facet_fold_hides_private_topics_and_links_visible_evidence(self):
        def rec(position, digest, act, sensitivity='internal'):
            return {'position': position, 'act_digest': digest, 'envelope': {
                'principal': 'owner', 'board': 'sample',
                'facets': {'sensitivity': sensitivity}, 'act': act}}
        def assertion(position, digest, target, facet, value, sensitivity='internal'):
            return rec(position, digest, {'kind': 'act', 'data': {'kernel': {
                'facet_assertion': {'target_digest': target, 'facet': facet, 'value': value}}}}, sensitivity)
        genesis = rec(1, 'g', {'kind': 'genesis', 'data': {'kernel': {'owner': 'owner'}}})
        public = rec(2, 'p', {'kind': 'act', 'data': {'bridge': {'question': {
            'topic': 'reader', 'service': 'questions', 'sensitivity': 'public'}}}})
        private = rec(3, 's', {'kind': 'act', 'data': {'bridge': {'note': {
            'topic': 'secret-topic', 'service': 'secret-service', 'sensitivity': 'private'}}}}, 'private')
        topic = assertion(4, 't', 'p', 'topic', 'design')
        secret_facet = assertion(5, 'z', 's', 'topic', 'secret-new-topic', 'private')
        rows = [genesis, public, private, topic, secret_facet]
        facets = board_index._capture_facets(rows, board_index._visible_records(rows))
        self.assertEqual(facets['topic'], [{'value': 'design', 'count': 1, 'positions': [2, 4]}])
        self.assertEqual(facets['service'], [{'value': 'questions', 'count': 1, 'positions': [2]}])
        self.assertEqual(facets['sensitivity'], [{'value': 'public', 'count': 1, 'positions': [2]}])
        self.assertEqual(facets['withheld_captures'], 1)
        self.assertNotIn('secret', json.dumps(facets))

    def test_hidden_facet_assertion_makes_value_unknown(self):
        rows = [
            {'position': 1, 'act_digest': 'g', 'envelope': {'principal': 'owner',
                'facets': {'sensitivity': 'internal'}, 'act': {'kind': 'genesis', 'data': {'kernel': {'owner': 'owner'}}}}},
            {'position': 2, 'act_digest': 'p', 'envelope': {'principal': 'owner',
                'facets': {'sensitivity': 'public'}, 'act': {'kind': 'act', 'data': {'bridge': {'note': {
                    'topic': 'public-topic', 'service': 'logger', 'sensitivity': 'public'}}}}}},
            {'position': 3, 'act_digest': 'x', 'envelope': {'principal': 'owner',
                'facets': {'sensitivity': 'private'}, 'act': {'kind': 'act', 'data': {'kernel': {'facet_assertion': {
                    'target_digest': 'p', 'facet': 'topic', 'value': 'secret-topic'}}}}}},
        ]
        facets = board_index._capture_facets(rows, board_index._visible_records(rows))
        self.assertEqual(facets['topic'], [])
        self.assertNotIn('secret', json.dumps(facets))

    def test_missing_directory_is_empty_without_creating_it(self):
        path = self.workspace / 'missing'
        result = board_index.discover(path)
        self.assertEqual(result['boards'], [])
        self.assertFalse(path.exists())


if __name__ == '__main__':
    unittest.main()
