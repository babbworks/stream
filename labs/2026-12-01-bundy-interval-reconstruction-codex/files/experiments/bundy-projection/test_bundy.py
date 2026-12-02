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

    def test_partial_replay_refuses_batches(self):
        from stream01b import writer
        from stream01b.logfile import LogFile
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'case.stream';log=LogFile(path);log.init('actor:one',t0=T0)
            fields={'R':'is','D':0,'M':0,'phase':'begin','rec':'actor:one','s':'thing:a','o':'activity','k':'text','m':'x','batch':'atomic'}
            with path.open('a') as f: f.write(writer.line_of(fields)+'\n')
            with self.assertRaisesRegex(ValueError,'atomic batches'):
                project(path,(T0,T0+120),T0+120,prefix=2)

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

    # --- Round 2 (BQ-02/03/05/06/07/08/10) --------------------------------
    def _new_log(self, d, name='case.stream'):
        from stream01b.logfile import LogFile
        path=Path(d)/name
        log=LogFile(path)
        log.init('actor:one',log_name='log:test',t0=T0)
        return log, path

    def _add(self, log, subject, phase, delta, cites=None, rec='actor:one', for_=None, src=None, m='work'):
        fields={'R':'is','D':0,'M':0,'phase':phase,'rec':rec,'s':subject,'o':'activity','k':'text','m':m,'delta':delta}
        if cites is not None: fields['cites']=cites
        if for_ is not None: fields['for']=for_
        if src is not None: fields['src']=src
        result=log.append([fields])[0]
        self.assertTrue(result.accepted, result.reason)
        return result.pos

    def test_duplicate_begin_pairs_by_cites(self):
        # BQ-06: the kernel accepts two begins on one subject. An end cites
        # one of them by position, so pairing is exact; the other begin stays
        # open. The two histories give different totals, and both are right.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            self._add(log,'thing:a','begin',0)
            second=self._add(log,'thing:a','begin',10)
            self._add(log,'thing:a','end',20,second)
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual([(x['begin'],x['end']) for x in r['intervals']],[(3,4)])
            self.assertEqual([(x['begin'],x['age']) for x in r['open_spans']],[(2,120)])
            self.assertEqual((r['run_time'],r['actor_time'],r['wall_coverage'],r['peak_concurrency']),(20,20,20,1))
            self.assertEqual(r['excluded'],[])
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            first=self._add(log,'thing:a','begin',0)
            self._add(log,'thing:a','begin',10)
            self._add(log,'thing:a','end',20,first)
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual([(x['begin'],x['end']) for x in r['intervals']],[(2,4)])
            self.assertEqual([(x['begin'],x['age']) for x in r['open_spans']],[(3,110)])
            self.assertEqual((r['run_time'],r['actor_time'],r['wall_coverage'],r['peak_concurrency']),(30,30,30,1))

    def test_zero_length_interval_is_closed(self):
        # BQ-06: a begin and end at the same instant used to vanish from the
        # output entirely. It is a completed interval of length 0.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            first=self._add(log,'thing:a','begin',0)
            self._add(log,'thing:a','end',0,first)
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual([(x['begin'],x['end'],x['start'],x['finish']) for x in r['intervals']],
                             [(2,3,T0,T0)])
            self.assertEqual((r['run_time'],r['actor_time'],r['wall_coverage'],r['peak_concurrency']),(0,0,0,0))
            self.assertEqual(r['excluded'],[])
            self.assertEqual(r['summary'],{'closed':1,'open':0,'excluded':0,'refused':0})

    def test_actor_is_the_for_not_the_recorder(self):
        # BQ-05: actor is the kernel-derived actor (for, else rec), and the
        # 706 grant check backs it. A root grants actor:two record rights,
        # then records a begin/end for them; the interval belongs to two.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            grant={'R':'may','D':0,'M':0,'phase':'instant','rec':'actor:one',
                   's':'actor:two','o':'log:test','k':['record'],'delta':0}
            result=log.append([grant])[0]
            self.assertTrue(result.accepted, result.reason)
            first=self._add(log,'thing:a','begin',10,rec='actor:one',for_='actor:two')
            self._add(log,'thing:a','end',20,first,rec='actor:one',for_='actor:two')
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual([(x['actor'],x['begin'],x['end']) for x in r['intervals']],
                             [('actor:two',3,4)])
            self.assertEqual((r['run_time'],r['actor_time'],r['wall_coverage'],r['peak_concurrency']),(20,20,20,1))

    def test_retired_begin_is_excluded(self):
        # BQ-03: retiring an open begin excludes it with its state; it is
        # not reported as open and not closed.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            first=self._add(log,'thing:c','begin',10)
            fields={'R':'is','D':0,'M':0,'phase':'instant','rec':'actor:one','s':'thing:c',
                    'o':'activity','k':'text','m':'work','delta':5,'retire':first,'reason':'void'}
            result=log.append([fields])[0]
            self.assertTrue(result.accepted, result.reason)
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual(r['intervals'],[])
            self.assertEqual(r['open_spans'],[])
            self.assertEqual(r['excluded'],
                             [{'begin':first,'reason':'not live and no matching accepted end','state':'retired'}])

    def test_reported_boundaries_are_included_today(self):
        # BQ-03, known limitation pinned: a reported (F=1, src present)
        # begin/end pair is currently treated as an ordinary boundary. The
        # method has not yet declared which part (auth or obs) it reads.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            first=self._add(log,'thing:a','begin',10,src='actor:one')
            self._add(log,'thing:a','end',20,first,src='actor:one')
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual([(x['begin'],x['end']) for x in r['intervals']],[(2,3)])
            self.assertEqual((r['run_time'],r['actor_time'],r['wall_coverage'],r['peak_concurrency']),(20,20,20,1))

    def test_open_span_outside_window_is_excluded_not_dropped(self):
        # BQ-07/08: an open span whose [begin, evaluation) does not overlap
        # the window used to vanish silently. It is now excluded with a reason.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            self._add(log,'thing:a','begin',10)
            r=project(path,(T0+60,T0+120),T0+30)
            self.assertEqual(r['open_spans'],[])
            self.assertEqual(r['excluded'],
                             [{'begin':2,'reason':'open span does not overlap window at evaluation'}])

    def test_late_end_changes_full_result_not_prefix(self):
        # BQ-10: appending an end after the evaluation changes the full-log
        # result (the machine run closes) and leaves the pinned prefix-15
        # result exactly as it was.
        with tempfile.TemporaryDirectory() as d:
            clone=Path(d)/'case.stream'
            shutil.copyfile(HAND,clone)
            shutil.copyfile(str(HAND)+'.policy.json',str(clone)+'.policy.json')
            before=project(clone,(T0,T0+120),T0+120,prefix=15)
            self.assertEqual((before['run_time'],before['actor_time'],before['wall_coverage'],before['peak_concurrency']),(130,130,90,3))
            self.assertEqual([(x['begin'],x['age']) for x in before['open_spans']],[(12,40)])
            from stream01b.logfile import LogFile
            log=LogFile(clone)
            # Time only moves forward: the appended end lands at the last
            # entry's time (T0+116), so the machine interval is [80,116).
            fields={'R':'is','D':0,'M':0,'phase':'end','rec':'actor:machine','s':'thing:c0000-machine',
                    'o':'activity','k':'text','m':'monitor','delta':0,'cites':12}
            result=log.append([fields])[0]
            self.assertTrue(result.accepted, result.reason)
            after_prefix=project(clone,(T0,T0+120),T0+120,prefix=15)
            self.assertEqual(after_prefix['intervals'],before['intervals'])
            self.assertEqual(after_prefix['open_spans'],before['open_spans'])
            self.assertEqual(after_prefix['basis']['prefix_sha256'],before['basis']['prefix_sha256'])
            after_full=project(clone,(T0,T0+120),T0+120)
            self.assertEqual({(x['begin'],x['end']) for x in after_full['intervals']},{(4,11),(6,13),(8,10),(12,16)})
            self.assertEqual(after_full['open_spans'],[])
            self.assertEqual((after_full['run_time'],after_full['actor_time'],after_full['wall_coverage'],after_full['peak_concurrency']),(166,166,106,3))

    # --- Round 3 (BQ-03): per-position refusal handling -------------------
    def test_refused_begin_is_listed_and_rest_projects(self):
        # BQ-03: a delta-overflow begin (302) is journaled as a refusal
        # line. The projection lists it by position and code and still
        # projects the valid work that follows it. A journaled refusal
        # carries code and digest only: the reason is empty on replay,
        # because the refusal line does not record it.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            bad={'R':'is','D':0,'M':0,'phase':'begin','rec':'actor:one','s':'thing:a',
                 'o':'activity','k':'text','m':'work','delta':20000}
            result=log.append([bad])[0]
            self.assertFalse(result.accepted)
            self.assertEqual(result.code,302)
            first=self._add(log,'thing:a','begin',10)
            self._add(log,'thing:a','end',20,first)
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual([(x['begin'],x['end']) for x in r['intervals']],[(3,4)])
            self.assertEqual((r['run_time'],r['actor_time'],r['wall_coverage'],r['peak_concurrency']),(20,20,20,1))
            self.assertEqual(len(r['refused']),1)
            self.assertEqual((r['refused'][0]['position'],r['refused'][0]['code'],r['refused'][0]['reason']),(2,302,''))
            self.assertRegex(r['refused'][0]['digest'],'^[0-9a-f]{64}$')
            self.assertEqual(r['summary'],{'closed':1,'open':0,'excluded':0,'refused':1})

    def test_refused_end_leaves_begin_open(self):
        # BQ-03: an end that cites GENESIS is refused 603. The begin it
        # meant to close stays open, and the refusal is listed.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            self._add(log,'thing:a','begin',10)
            bad={'R':'is','D':0,'M':0,'phase':'end','rec':'actor:one','s':'thing:a',
                 'o':'activity','k':'text','m':'work','delta':20,'cites':1}
            result=log.append([bad])[0]
            self.assertFalse(result.accepted)
            self.assertEqual(result.code,603)
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual([(x['begin'],x['age']) for x in r['open_spans']],[(2,110)])
            self.assertEqual(r['intervals'],[])
            self.assertEqual([(x['position'],x['code']) for x in r['refused']],[(3,603)])

    def test_failed_batch_refuses_every_entry(self):
        # BQ-03: a batch commits only if every entry is accepted. Here the
        # end cites nothing live, so both entries are refused with the
        # first failing entry's code, and no interval is ever opened.
        with tempfile.TemporaryDirectory() as d:
            log,path=self._new_log(d)
            fields=[
                {'R':'is','D':0,'M':0,'phase':'begin','rec':'actor:one','s':'thing:a',
                 'o':'activity','k':'text','m':'work','delta':10},
                {'R':'is','D':0,'M':0,'phase':'end','rec':'actor:one','s':'thing:a',
                 'o':'activity','k':'text','m':'work','delta':20,'cites':99},
            ]
            results=log.append(fields)
            self.assertEqual([x.accepted for x in results],[False,False])
            self.assertEqual([x.code for x in results],[603,603])
            r=project(path,(T0,T0+120),T0+120)
            self.assertEqual(r['intervals'],[])
            self.assertEqual(r['open_spans'],[])
            self.assertEqual([(x['position'],x['code']) for x in r['refused']],[(2,603),(3,603)])

    def test_prefix_with_refusal_inside_and_outside(self):
        # BQ-03: a refusal after the prefix boundary is not in the prefix
        # result; a prefix that reaches the refusal lists it, and the full
        # result lists it too, without changing any interval.
        with tempfile.TemporaryDirectory() as d:
            clone=Path(d)/'case.stream'
            shutil.copyfile(HAND,clone)
            shutil.copyfile(str(HAND)+'.policy.json',str(clone)+'.policy.json')
            from stream01b.logfile import LogFile
            log=LogFile(clone)
            bad={'R':'is','D':0,'M':0,'phase':'end','rec':'actor:human','s':'thing:c0000-human',
                 'o':'activity','k':'text','m':'assign','delta':0,'cites':1}
            result=log.append([bad])[0]
            self.assertFalse(result.accepted)
            self.assertEqual(result.code,603)
            before=project(clone,(T0,T0+120),T0+120,prefix=15)
            self.assertEqual(before['refused'],[])
            self.assertEqual((before['run_time'],before['actor_time'],before['wall_coverage'],before['peak_concurrency']),(130,130,90,3))
            at_refusal=project(clone,(T0,T0+120),T0+120,prefix=16)
            self.assertEqual([(x['position'],x['code']) for x in at_refusal['refused']],[(16,603)])
            self.assertEqual(at_refusal['intervals'],before['intervals'])
            full=project(clone,(T0,T0+120),T0+120)
            self.assertEqual([(x['position'],x['code']) for x in full['refused']],[(16,603)])
            self.assertEqual(full['intervals'],before['intervals'])
            self.assertEqual(full['basis']['last_position'],16)

if __name__=='__main__':unittest.main()
