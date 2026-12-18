import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import o_controls as c

class OPinning(unittest.TestCase):
    def test_grant_beneficiary_and_recipient_are_independent(self):
        cases=[c.trial(owner,beneficiary,recipient,O) for owner in ('self','other') for beneficiary in ('self','other') for recipient in ('self','other') for O in (0,1)]
        self.assertEqual(len(cases),16)
        self.assertTrue(all(all(x=='ok' for x in row['setup']) for row in cases))
        # The old O guard follows holder versus actor, not explicit beneficiary
        # versus genesis owner. Pick cases where both paths have authority.
        a=next(r for r in cases if (r['owner'],r['beneficiary'],r['recipient'],r['stored_O'])==('self','self','other',0))
        b=next(r for r in cases if (r['owner'],r['beneficiary'],r['recipient'],r['stored_O'])==('self','self','other',1))
        self.assertEqual((a['expected_O'],a['prototype']['clause'],a['v01c']['code']),(0,1,500))
        self.assertTrue(b['prototype']['accepted'] and b['v01c']['accepted'])
        a=next(r for r in cases if (r['owner'],r['beneficiary'],r['recipient'],r['stored_O'])==('other','other','other',0))
        b=next(r for r in cases if (r['owner'],r['beneficiary'],r['recipient'],r['stored_O'])==('other','other','other',1))
        self.assertEqual(a['expected_O'],1)
        self.assertTrue(a['prototype']['accepted'] and a['v01c']['accepted'])
        self.assertEqual((b['prototype']['clause'],b['v01c']['code']),(1,500))
    def test_control_twins_and_unresolved_beneficiary(self):
        cases=[c.control(relation,target,O) for relation in ('to','is','in','note') for target in ('self','other') for O in (0,1)]
        self.assertEqual(len(cases),16)
        self.assertTrue(all(all(x=='ok' for x in row['setup']) for row in cases))
        for r in cases:
            self.assertEqual(r['prototype']['accepted'],r['v01c']['accepted'])
        mixed=[c.mixed_in(a,b,O) for a,b in (('self','other'),('other','self')) for O in (0,1)]
        self.assertEqual(len(mixed),4)
        self.assertTrue(all(all(x=='ok' for x in row['setup']) for row in mixed))
        self.assertTrue(all(row['prototype']['accepted']==row['v01c']['accepted'] for row in mixed))
        bad=[c.unnamed(O) for O in (0,1)]
        self.assertTrue(all(not r['prototype']['accepted'] and not r['v01c']['accepted'] for r in bad))
        # Refusals arise at O/authority, not an explicit unknown-principal guard.
        self.assertEqual([r['v01c']['code'] for r in bad],[500,705])
if __name__=='__main__': unittest.main()
