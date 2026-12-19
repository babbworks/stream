import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import Act, Scope, OPEN
from stream_kernel.category import Axes, Persistence as P, Sign as S, Claim as C
from stream_kernel.category_kernel import CategoryKernel

def genesis(mode="enforced"):
    k = CategoryKernel(mode=mode)
    d = {"horizon":"standing-review","reason_relation":"serves","purpose":"books",
         "pace":"per-shift","suspension_mode":"holding","owner":"root",
         "horizon_deadline":OPEN,"units":{"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed:item":"item","parcel":"unit"},
         "owner_grant":{"actions":{OPEN},"scope":Scope(OPEN,OPEN,"plant",OPEN,OPEN),"placement":OPEN}}
    v = k.apply(Act("genesis","root","plant",data=d)); assert v.accepted, v
    k.define_kind("plant","cash","EUR",Axes(P.STOCK,S.DEBIT,C.HELD))
    k.define_kind("plant","sales","EUR",Axes(P.FLOW,S.CREDIT,C.IN,operating=True))
    k.define_kind("plant","rent","EUR",Axes(P.FLOW,S.DEBIT,C.OUT,operating=True))
    k.define_kind("plant","equity","EUR",Axes(P.STOCK,S.CREDIT,C.RESIDUAL))
    k.define_kind("plant","samples","count",None)
    return k

class CategoryWiring(unittest.TestCase):
    def test_exchange_pair_computed_and_equation(self):
        k=genesis(); v=k.post_pair("root","plant","plant",[("cash",100),("sales",-100)])
        self.assertTrue(v.accepted,v); self.assertEqual(k.pairs[-1][2],"exchange")
        self.assertEqual(k.pairs[-1][3],"0100")
        self.assertTrue(k.seal_equation("plant","plant").accepted)
    def test_barter_and_reclassification(self):
        k=genesis(); k.post_pair("root","plant","plant",[("rent",30),("sales",-30)])
        self.assertEqual(k.pairs[-1][2],"barter-netting"); self.assertEqual(k.pairs[-1][3],"1110")
    def test_closing_codeless(self):
        k=genesis(); k.post_pair("root","plant","plant",[("cash",100),("sales",-100)])
        v=k.post_pair("root","plant","plant",[("sales",100),("equity",-100)])
        self.assertTrue(v.accepted,v); self.assertEqual(k.pairs[-1][2],"closing")
        self.assertIsNone(k.pairs[-1][3])
    def test_uncategorized_conservation_only(self):
        k=genesis(); v=k.post_pair("root","plant","plant",[("samples",5),("samples",-5)])
        self.assertTrue(v.accepted,v)
    def test_illegal_axes_refuse_define(self):
        k=genesis(); v=k.define_kind("plant","bad","EUR",Axes(P.STOCK,S.DEBIT,C.IN))
        self.assertFalse(v.accepted)
    def test_unbalanced_refuses_no_commit(self):
        k=genesis(); v=k.post_pair("root","plant","plant",[("cash",100),("sales",-90)])
        self.assertFalse(v.accepted); self.assertEqual(k.balance("plant","plant","cash"),0)
    def test_stranger_no_grant_refuses(self):
        k=genesis(); v=k.post_pair("stranger","plant","plant",[("cash",1),("sales",-1)])
        self.assertFalse(v.accepted)
    def test_absent_mode_skips_pair(self):
        k=genesis(mode="absent"); v=k.post_pair("root","plant","plant",[("cash",1),("sales",-1)])
        self.assertTrue(v.accepted,v); self.assertEqual(k.pairs,[])
    def test_equation_break_enforced_seal_refuses(self):
        k=genesis()
        # direct fold tamper simulates uncategorized leak into categorized books
        k.boards["plant"].books[("plant","cash")]=50
        self.assertFalse(k.seal_equation("plant","plant").accepted)
    def test_reported_mode_warns_not_refuses(self):
        k=genesis(mode="reported"); k.boards["plant"].books[("plant","cash")]=50
        self.assertTrue(k.seal_equation("plant","plant").accepted)
        self.assertTrue(any("equation" in w for w in k.warnings))

if __name__=="__main__": unittest.main()
