#!/usr/bin/env python3
import importlib.util
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('topology', Path(__file__).with_name('topology.py'))
t = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t)


class TopologyTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = t.build()
        cls.rows = cls.view['positions']
        cls.edges = cls.view['observed_edges']
        cls.nodes = {x['id']: x for x in cls.view['state_nodes']}

    def test_table_neighbours_are_total_and_reciprocal(self):
        self.assertEqual([x['position'] for x in self.rows], list(range(128)))
        for row in self.rows:
            c = row['position']
            self.assertEqual(len({x['position'] for x in row['neighbours']}), 7)
            for n in row['neighbours']:
                self.assertEqual((c ^ n['position']).bit_count(), 1)
                self.assertIn(c, [x['position'] for x in self.rows[n['position']]['neighbours']])

    def test_frozen_verdicts_are_replayed_and_unmodelled_separate(self):
        self.assertEqual(self.view['summary']['vectors'], 72)
        self.assertEqual(set(self.view['summary']['excluded_batch_vectors']), {'ported/KB01', 'ported/KB02'})
        self.assertTrue(any(e['outcome'] == 'accepted' for e in self.edges))
        self.assertTrue(any(e['outcome'] == 'refused' and e['clause'] is not None for e in self.edges))
        self.assertTrue(any(e['outcome'] == 'not modelled' for e in self.edges))
        self.assertTrue(all(e['source'] in self.nodes and e['target'] in self.nodes for e in self.edges))
        self.assertTrue(all(e['effect_unchanged'] for e in self.edges if e['outcome'] == 'refused'))

    def test_shortest_paths_use_observed_accepted_edges_only(self):
        one = next(e for e in self.edges if e['source'] == 'root' and e['outcome'] == 'accepted')
        path = t.shortest(self.edges, 'root', one['target'])
        self.assertEqual(len(path), 1)
        self.assertEqual(t.shortest(self.edges, 'root', 'root'), [])
        self.assertIsNone(t.shortest([], 'root', one['target']))
        self.assertIsNone(t.shortest([{'source':'root','target':'r','outcome':'refused'}], 'root', 'r'))
        self.assertIsNone(t.shortest([{'source':'root','target':'u','outcome':'not modelled'}], 'root', 'u'))

    def test_phase_pseudodistance_distinguishes_direction_but_not_name(self):
        sig = self.view['summary']['phase_signatures_by_MD']
        distance = lambda a, b: sum(x != y for x, y in zip(sig[a], sig[b]))
        self.assertEqual(distance('0,0', '0,0'), 0)
        self.assertGreater(distance('0,0', '0,1'), 0)
        for a in sig:
            for b in sig:
                self.assertEqual(distance(a, b), distance(b, a))
                for c in sig:
                    self.assertLessEqual(distance(a, c), distance(a, b) + distance(b, c))
        self.assertEqual(t.name_similarity('OPEN', 'OPEN'), 1)
        self.assertEqual(t.name_similarity('OPEN', 'ADMIT'), 0)

    def test_phase_model_paths_and_terminals_are_scoped(self):
        model = self.view['phase_model']
        self.assertEqual(len(model['nodes']), 8)
        self.assertEqual(len(model['edges']), 8 * 48)
        self.assertEqual(len(t.shortest(model['edges'], 'N', 'U')), 2)
        self.assertIsNone(t.shortest(model['edges'], 'U', 'N'))
        self.assertEqual(set(model['no_non_sample_continuation']), {'Rt', 'U'})
        for name in ('Rt', 'U'):
            self.assertTrue(any(e['source'] == name and e['target'] == name and
                                e['event']['phase'] == 'sample' and e['outcome'] == 'accepted'
                                for e in model['edges']))

    def test_reader_html_embeds_usable_data_and_valid_javascript(self):
        if not shutil.which('node'):
            self.skipTest('node is not installed')
        sys.path.insert(0, str(Path(__file__).parent))
        import render
        page = render.render()
        self.assertIn('not proof of a dead state', page)
        script = page.split('<script>', 1)[1].split('</script>', 1)[0]
        self.assertNotIn('__DATA__', script)
        result = subprocess.run(['node', '--check'], input=script, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        mock = '''
class Element {
  constructor(){this.value='';this.textContent='';this.children=[];this.onclick=null}
  append(e){this.children.push(e);if(this.children.length===1)this.value=e.value}
  click(){if(this.onclick)this.onclick()}
}
const nodes = {};
global.document = {getElementById:(id)=>(nodes[id] ||= new Element()),
                   createElement:()=>new Element()};
'''
        verify = '''
if(!nodes.summary.textContent.includes('128 positions') || !nodes.posout.textContent ||
   !nodes.stateout.textContent || !nodes.phaseout.textContent || !nodes.compareout.textContent)
  throw Error('Reader did not initialise all panels');
nodes.to.value=nodes.from.value;nodes.showpath.click();
if(!nodes.pathout.textContent.includes('"length": 0')) throw Error('root path failed');
'''
        result = subprocess.run(['node'], input=mock + script + verify, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == '__main__':
    unittest.main()
