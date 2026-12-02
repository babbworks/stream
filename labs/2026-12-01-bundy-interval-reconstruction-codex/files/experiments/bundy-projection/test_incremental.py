import tempfile
import unittest
from pathlib import Path
from bundy import project
from incremental import Incremental, Unsupported
from stream01b import writer
from stream01b.logfile import LogFile

HERE=Path(__file__).resolve().parent
T0=1767225600
HAND=HERE/'fixtures/answer-key/case.stream'
MIXED=HERE/'fixtures/mixed/workshop.stream'
HANDOFF=HERE/'fixtures/handoffs/case.stream'
FIELDS=('run_time','actor_time','wall_coverage','peak_concurrency','intervals','open_spans','excluded')

class Equivalence(unittest.TestCase):
    def compare_prefixes(self,path,window,evaluation,choose,actor=None):
        inc=Incremental(path);checked=0
        for line in path.read_text().splitlines():
            pos=inc.feed(line)
            if pos is None or not choose(pos):continue
            actual=inc.snapshot(window,evaluation,actor)
            reference=project(path,window,evaluation,actors=actor,prefix=pos)
            for field in FIELDS:self.assertEqual(actual[field],reference[field],f'position {pos}, {field}')
            self.assertEqual(actual['prefix_sha256'],reference['basis']['prefix_sha256'])
            checked+=1
        return checked

    def test_every_hand_position(self):
        self.assertEqual(self.compare_prefixes(HAND,(T0,T0+120),T0+120,lambda _:True),15)
        self.assertEqual(self.compare_prefixes(HAND,(T0+55,T0+65),T0+120,lambda _:True,{'actor:agent'}),15)

    def test_sampled_large_prefixes(self):
        self.assertEqual(self.compare_prefixes(MIXED,(T0,T0+7*86400),T0+7*86400,lambda p:p<=100 or p in (500,1000,2500,5000,9108)),105)
        self.assertEqual(self.compare_prefixes(HANDOFF,(T0,T0+86400),T0+86400,lambda p:p<=50 or p in (300,1000,2327)),53)
        self.assertEqual(self.compare_prefixes(MIXED,(T0,T0+7*86400),T0+7*86400,lambda p:p in (1000,5000,9108),{'actor:agent-00'}),3)

    def test_temporal_progress(self):
        inc=Incremental(HAND)
        for line in HAND.read_text().splitlines():
            pos=inc.feed(line)
            if pos==9:
                s=inc.snapshot((T0,T0+120),T0+55)
                self.assertEqual({(x['begin'],x['age']) for x in s['open_spans']},{(4,45),(6,15),(8,5)})
                with self.assertRaisesRegex(ValueError,'evaluation precedes'):inc.snapshot((T0,T0+120),T0+54)
            if pos==11:
                s=inc.snapshot((T0,T0+120),T0+70)
                self.assertEqual({(x['begin'],x['end']) for x in s['intervals']},{(4,11),(8,10)})
                self.assertEqual([(x['begin'],x['age']) for x in s['open_spans']],[(6,30)])

    def test_intervening_framing_has_no_position_snapshot(self):
        inc=Incremental(HAND)
        for line in HAND.read_text().splitlines():
            result=inc.feed(line)
            if line.startswith('STREAM/1 time '):
                with self.assertRaisesRegex(Unsupported,'immediately after'):
                    inc.snapshot((T0,T0+120),T0+120)
                break

    def test_unsupported_blocks_future_results(self):
        for name,make in [
            ('batch',lambda:writer.line_of({'R':'is','D':0,'M':0,'phase':'begin','rec':'actor:one','s':'thing:a','o':'activity','k':'text','m':'x','batch':'a'})),
            ('retire',lambda:writer.line_of({'R':'is','D':0,'M':0,'phase':'instant','rec':'actor:one','s':'thing:a','o':'activity','k':'text','m':'x','retire':2})),
            ('framing',lambda:'STREAM/1 refused pos=2 digest=x code=603'),
            ('second journal',lambda:'STREAM/1 kernel=sha256:other'),
            ('correction',lambda:writer.line_of({'R':'is','D':0,'M':0,'phase':'instant','rec':'actor:one','s':'thing:a','o':'activity','k':'text','m':'x','ev':{'records':[2]}})),
            ('refusal',lambda:writer.line_of({'R':'is','D':0,'M':0,'phase':'end','rec':'actor:one','s':'thing:a','o':'activity','k':'text','m':'x','cites':999})),
        ]:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                path=Path(tmp)/'case.stream';log=LogFile(path);log.init('actor:one',t0=T0)
                inc=Incremental(path)
                for line in path.read_text().splitlines():inc.feed(line)
                with self.assertRaises(Unsupported):inc.feed(make())
                with self.assertRaises(Unsupported):inc.snapshot((T0,T0+120),T0+120)
                with self.assertRaises(Unsupported):inc.feed('anything')

if __name__=='__main__':unittest.main()
