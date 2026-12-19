"""KIND-01 Codex audit divergence vectors (2026-12-19)."""
import copy, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import Act, Phase, Scope, Stratum, OPEN, act_digest, acts_conflict, canonical_order
from stream_kernel.category_kernel import CategoryKernel
import second_kernel

def genesis(units=None):
    k=CategoryKernel(); d={"horizon":"standing-review","reason_relation":"serves","purpose":"p","pace":"slow","suspension_mode":"holding","owner":"root","horizon_deadline":OPEN,"units":units or {},"owner_grant":{"actions":{OPEN},"scope":Scope(OPEN,OPEN,"plant",OPEN,OPEN),"placement":OPEN}}
    v=k.apply(Act("genesis","root","plant",data=d)); assert v.accepted, v; return k

class Audit(unittest.TestCase):
    def test1_opening_redefinition_refuses(self):
        k=genesis({"cash":"usd"})
        v=k.apply(Act("define_kind","root","plant",data={"name":"cash","unit":"eur","axes":None}))
        self.assertEqual(v.code,712); self.assertEqual(k.boards["plant"].units["cash"],"usd")
    def test2_canonical_declaration_before_use(self):
        k=genesis(); assert k.define_kind("plant","novel","unit",None).accepted
        v=k.apply(Act("act","root","plant",verb="DECLARE",roles={"s":"root","o":"plant","k":"novel","m":{"type":"text","value":"0"}}))
        self.assertTrue(v.accepted,v)
        self.assertTrue(acts_conflict(k.history[1],k.history[2]))
        order=canonical_order(k.history)
        self.assertEqual([a.kind for a in order],["genesis","define_kind","act"])
        k2=CategoryKernel()
        self.assertEqual([k2.apply(copy.deepcopy(a)).accepted for a in order],[True,True,True])
    def test3_define_kind_unrelated_ghost_refuses(self):
        k=genesis()
        v=k.apply(Act("define_kind","root","plant",roles={"k":"ghost"},data={"name":"new","unit":"unit","axes":None}))
        self.assertEqual(v.code,712)
    def test4_second_kernel_generic_712(self):
        for phase,stratum in [("instant","enacted"),("sample","enacted")]:
            k=second_kernel.K()
            assert k.apply({"kind":"genesis","actor":"alice","board":"root","data":{"owner":"alice","units":{},"grants":[{"holder":"alice","actions":["explicit_open"],"scope":"explicit_open"}]}})[0]
            v=k.apply({"kind":"act","actor":"alice","board":"root","phase":phase,"stratum":stratum,"k":"ghost","s":"alice","o":"root","m":{"type":"text","value":"0"},"data":{"verb":"DECLARE","owner":"alice"}})
            self.assertEqual(v[2],712,(phase,v))
    def test5_facet_binding(self):
        k=genesis({"capture":"text","facet-assertion":"text"})
        v=k.apply(Act("act","root","plant",verb="NOTE",stratum=Stratum.REPORTED,roles={"s":"root","o":"plant","k":"capture","m":{"type":"text","value":"x"},"src":"root"}))
        self.assertTrue(v.accepted,v); dig=act_digest(k.history[-1])
        for subj,cites in [("ghost",(dig,)),("ghost",()),(dig,())]:
            v=k.apply(Act("act","root","plant",verb="NOTE",stratum=Stratum.REPORTED,cites=cites,roles={"s":subj,"o":"plant","k":"facet-assertion","m":{"type":"text","value":"topic:x"},"src":"root"}))
            self.assertEqual(v.code,712,(subj,cites,v))
        v=k.apply(Act("act","root","plant",verb="NOTE",stratum=Stratum.REPORTED,cites=(dig,),roles={"s":dig,"o":"plant","k":"facet-assertion","m":{"type":"text","value":"topic:x"},"src":"root"}))
        self.assertTrue(v.accepted,v)
if __name__=="__main__": unittest.main()
