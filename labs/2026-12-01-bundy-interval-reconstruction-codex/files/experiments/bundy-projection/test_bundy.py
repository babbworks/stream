import unittest
import tempfile
import shutil
from pathlib import Path
from bundy import project,union_length

HERE=Path(__file__).resolve().parent
T0=1767225600
HAND=HERE/'fixtures/answer-key/case.stream'
MIXED=HERE/'fixtures/mixed/workshop.stream'
HANDOFF=HERE/'fixtures/handoffs/case.stream'

class Projection(unittest.TestCase):
    def test_hand_worked_answer_and_addresses(self):
        result=project(HAND,(T0,T0+120),T0+120)
        self.assertEqual([result[k] for k in ('run_time','actor_time','wall_coverage','peak_concurrency')],[130,130,90,3])
        self.assertEqual({(x['begin'],x['end']) for x in result['intervals']},{(4,11),(6,13),(8,10)})
        self.assertEqual([(x['begin'],x['age']) for x in result['open_spans']],[(12,40)])
        self.assertEqual(result['basis']['last_position'],15)
        self.assertEqual(result['excluded'],[])

    def test_prefix_preserves_then_closes_intervals(self):
        early=project(HAND,(T0,T0+120),T0+55,prefix=9)
        self.assertEqual(early['basis']['last_position'],9)
        self.assertEqual(early['intervals'],[])
        self.assertEqual({(x['begin'],x['age']) for x in early['open_spans']},{(4,45),(6,15),(8,5)})
        later=project(HAND,(T0,T0+120),T0+70,prefix=11)
        self.assertEqual({(x['begin'],x['end']) for x in later['intervals']},{(4,11),(8,10)})
        self.assertEqual([(x['begin'],x['age']) for x in later['open_spans']],[(6,30)])
        self.assertEqual((later['run_time'],later['actor_time'],later['wall_coverage'],later['peak_concurrency']),(70,70,60,2))
        complete=project(HAND,(T0,T0+120),T0+120,prefix=15)
        self.assertEqual((complete['run_time'],complete['wall_coverage']), (130,90))
        self.assertNotEqual(early['basis']['prefix_sha256'],later['basis']['prefix_sha256'])
        with self.assertRaisesRegex(ValueError,'exceeds'):
            project(HAND,(T0,T0+120),T0+120,prefix=16)
        with self.assertRaisesRegex(ValueError,'evaluation precedes'):
            project(HAND,(T0,T0+120),T0+50,prefix=9)

    def test_prefix_hash_ignores_later_suffix(self):
        first=project(HAND,(T0,T0+120),T0+70,prefix=11)
        with tempfile.TemporaryDirectory() as d:
            clone=Path(d)/'case.stream'
            shutil.copyfile(HAND,clone)
            shutil.copyfile(str(HAND)+'.policy.json',str(clone)+'.policy.json')
            with clone.open('a') as f: f.write('STREAM/1 time t=1767226000\n')
            second=project(clone,(T0,T0+120),T0+70,prefix=11)
            self.assertEqual(first['basis']['prefix_sha256'],second['basis']['prefix_sha256'])
            self.assertNotEqual(first['basis']['log_sha256'],second['basis']['log_sha256'])
            self.assertEqual(first['intervals'],second['intervals'])

    def test_partial_replay_refuses_batch_and_refusal_framing(self):
        from stream01b import writer
        from stream01b.logfile import LogFile
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'case.stream';log=LogFile(path);log.init('actor:one',t0=T0)
            fields={'R':'is','D':0,'M':0,'phase':'begin','rec':'actor:one','s':'thing:a','o':'activity','k':'text','m':'x','batch':'atomic'}
            with path.open('a') as f: f.write(writer.line_of(fields)+'\n')
            with self.assertRaisesRegex(ValueError,'atomic batches'):
                project(path,(T0,T0+120),T0+120,prefix=2)
            with path.open('w') as f:
                f.write('STREAM/1 refused pos=1 digest=x code=603\n')
            with self.assertRaisesRegex(ValueError,'refusal framing'):
                project(path,(T0,T0+120),T0+120,prefix=1)

    def test_clip_and_filter_after_pairing(self):
        r=project(HAND,(T0+55,T0+65),T0+120,{'actor:agent'})
        self.assertEqual((r['run_time'],r['actor_time'],r['wall_coverage'],r['peak_concurrency']),(10,10,10,1))
        self.assertEqual([(x['begin'],x['end']) for x in r['intervals']],[(6,13)])
        self.assertEqual(r['open_spans'],[])

    def test_window_and_union(self):
        self.assertEqual(union_length([(0,30),(30,60),(20,40)]),60)
        with self.assertRaises(ValueError):project(HAND,(T0,T0),T0)
        with self.assertRaisesRegex(ValueError,'evaluation precedes accepted evidence'):
            project(HAND,(T0,T0+120),T0+70)

    def test_mixed_workload_counts_and_invariants(self):
        r=project(MIXED,(T0,T0+7*86400),T0+7*86400)
        self.assertEqual(len(r['intervals']),1107)
        self.assertEqual(len(r['open_spans']),93)
        self.assertEqual(r['excluded'],[])
        self.assertLessEqual(r['wall_coverage'],r['actor_time'])
        self.assertLessEqual(r['actor_time'],r['run_time'])

    def test_one_actor_overlapping_and_consecutive_runs(self):
        from stream01b.logfile import LogFile
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'one.stream'
            log=LogFile(path)
            log.init('actor:one',log_name='log:test',t0=T0)
            def add(subject, phase, delta, cites=None):
                fields={'R':'is','D':0,'M':0,'phase':phase,'rec':'actor:one','s':subject,'o':'activity','k':'text','m':'work','delta':delta}
                if cites is not None: fields['cites']=cites
                result=log.append([fields])[0]
                self.assertTrue(result.accepted, result.reason)
                return result.pos
            first=add('thing:first','begin',0)
            second=add('thing:second','begin',30)
            add('thing:first','end',30,first)
            add('thing:second','end',30,second)
            third=add('thing:third','begin',0)
            add('thing:third','end',30,third)
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual((r['run_time'],r['actor_time'],r['wall_coverage'],r['peak_concurrency']),(150,120,120,2))

    def test_handoff_workload(self):
        r=project(HANDOFF,(T0,T0+86400),T0+86400)
        self.assertEqual(len(r['intervals']),600)
        self.assertEqual(len(r['open_spans']),0)
        self.assertEqual(r['excluded'],[])
        self.assertLessEqual(r['wall_coverage'],r['actor_time'])
        self.assertLessEqual(r['actor_time'],r['run_time'])

if __name__=='__main__':unittest.main()
