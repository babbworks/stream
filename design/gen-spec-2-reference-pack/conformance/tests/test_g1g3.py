"""G1-G3 owner-card compliance (2026-12-18, local, no adoption).
G1 record-only end without begin refuses 603 strict phase;
G2 O principal from d-113 effect-location role source, member-first
for in, generic principal unresolvable 500;
G3 self-post net zero, gross legs recorded, balance unchanged.
Run: python3 -m unittest tests.test_g1g3
"""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import OPEN, Act, Kernel, Phase, Scope, Stratum  # noqa
VOID={"type":"void"}
def genesis():
    k=Kernel(); v=k.apply(Act("genesis","root","plant",data={
        "horizon":"standing-with-review","reason_relation":"serves",
        "purpose":"p","pace":"slow","suspension_mode":"holding",
        "owner":"root","horizon_deadline":OPEN,"units":{"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed:item":"item","parcel":"unit"},
        "owner_grant":{"actions":{OPEN},"scope":Scope(OPEN,OPEN,"plant",OPEN,OPEN),"placement":OPEN}}))
    assert v.accepted, v; return k
def post(frm,to,qty,kind="post"):
    return Act(kind,"root","plant",data={"from_boundary":frm,"to_boundary":to,
        "kind":"credit","quantity":qty,"unit":"unit"})
class G1(unittest.TestCase):
    def test_record_only_end_without_begin_refuses(self):
        k=genesis()
        v=k.apply(Act("act","root","plant",verb="NOTE",phase=Phase.END,
            stratum=Stratum.REPORTED,roles={"s":"root","o":"plant","src":"root","m":{"type":"text","value":"hi"}},
            data={"key":"it1"}))
        self.assertFalse(v.accepted); self.assertEqual(v.code,603)
    def test_projected_end_without_begin_refuses(self):
        k=genesis()
        v=k.apply(Act("act","root","plant",verb="CREATE",phase=Phase.END,
            stratum=Stratum.PROJECTED,roles={"s":"a","o":"b","m":VOID},data={"key":"it2"}))
        self.assertFalse(v.accepted); self.assertEqual(v.code,603)
    def test_enacted_begin_end_and_reported_instant_legal(self):
        k=genesis()
        self.assertTrue(k.apply(Act("act","root","plant",verb="CREATE",phase=Phase.BEGIN,
            roles={"s":"a","o":"b","m":VOID},data={"key":"it3"})).accepted)
        self.assertTrue(k.apply(Act("act","root","plant",verb="CREATE",phase=Phase.END,
            roles={"s":"a","o":"b","m":VOID},data={"key":"it3"})).accepted)
        self.assertTrue(k.apply(Act("act","root","plant",verb="NOTE",phase=Phase.INSTANT,
            stratum=Stratum.REPORTED,roles={"s":"root","o":"plant","src":"root","m":{"type":"text","value":"ended"}},
            data={"key":"it4"})).accepted)
class G2(unittest.TestCase):
    def admit_act(self,roles,declared,n):
        return Act("act","root","plant",verb="ADMIT",roles=roles,
                   declared_o=declared,data={"n":n})
    def test_member_first(self):
        k=genesis()
        v=k.apply(self.admit_act({"s":"root","o":"plant","m":VOID,"member":"bob","boundary_owner":"root"},1,1))
        self.assertTrue(v.accepted,v)
        v=k.apply(self.admit_act({"s":"root","o":"plant","m":VOID,"member":"bob","boundary_owner":"root"},0,2))
        self.assertFalse(v.accepted); self.assertEqual(v.code,500)
    def test_boundary_owner_fallback_and_generic_principal_refuses(self):
        k=genesis()
        v=k.apply(self.admit_act({"s":"root","o":"plant","m":VOID,"boundary_owner":"bob"},1,3))  # ADMIT O=1
        self.assertTrue(v.accepted,v)
        a=self.admit_act({"s":"root","o":"plant","m":VOID},1,4); a.data["principal"]="bob"
        v=k.apply(a); self.assertFalse(v.accepted); self.assertEqual(v.code,500)
class G3(unittest.TestCase):
    def test_self_post_net_zero_gross_recorded(self):
        k=genesis(); before=len(k.history)
        v=k.apply(post("plant","plant",25))
        self.assertTrue(v.accepted,v); self.assertIn("self-post",v.clause)
        self.assertEqual(k.balance("plant","plant","credit"),0)
        self.assertEqual(len(k.history),before+1)  # gross act recorded
    def test_normal_overdraw_and_reserve_self_still_refuse(self):
        k=genesis()
        assert k.apply(Act("admit","root","plant",data={"member":"alice","member_consent":True})).accepted
        v=k.apply(post("plant","alice",1)); self.assertFalse(v.accepted); self.assertEqual(v.code,703)
        v=k.apply(post("plant","plant",1,kind="reserve")); self.assertFalse(v.accepted); self.assertEqual(v.code,703)
if __name__=="__main__": unittest.main()
