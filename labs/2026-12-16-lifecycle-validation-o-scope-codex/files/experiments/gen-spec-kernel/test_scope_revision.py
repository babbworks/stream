import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_kernel as gk
import gen_legal as gl
import vectors_new as vn

class ScopeRevision(unittest.TestCase):
    def test_27_combinations_follow_explicit_scope_intent(self):
        s = next(x for x in vn.vectors() if x.id == 'A07')
        k = gk.GenKernel()
        rows = []
        for e, (intent, note) in zip(s.entries, s.intent):
            v = k.submit(e)
            if note.startswith('P admits'):
                rows.append((intent, v.accepted, v.clause))
        self.assertEqual(len(rows), 27)
        self.assertEqual(sum(accepted for _,accepted,_ in rows), 1)
        self.assertTrue(all((intent == 'ok') == accepted for intent,accepted,_ in rows))
        self.assertTrue(all(accepted or clause == 4 for _,accepted,clause in rows))
    def test_missing_and_empty_scope_fail_in_admission_context(self):
        class K: _scope_ctx = {'counterparty':1,'kind':2,'boundary':3}
        for scope in (None, {}, {'counterparty':1,'kind':2}, {'counterparty':None,'kind':2,'boundary':3}):
            self.assertFalse(gl.scope_ok(K(), {'scope':scope}))
        self.assertTrue(gl.scope_ok(K(), {'scope':{'counterparty':1,'kind':2,'boundary':3}}))
        self.assertFalse(gl.scope_ok(K(), {'scope':{'counterparty':1,'kind':2,'boundary':4}}))
if __name__ == '__main__': unittest.main()
