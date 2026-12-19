import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from stream_kernel.kernel import *
from stream_kernel.kernel import RELATIONS, coord_of

def genesis():
    k=Kernel(); d={"horizon":"standing-with-review","reason_relation":"serves","purpose":"p","pace":"slow","suspension_mode":"holding","owner":"root","horizon_deadline":OPEN,"units":{"work":"text","credit":"unit","material":"kg","delivery":"unit","post":"text","x":"unit","cash":"usd","hours":"h","unit":"unit","thing":"unit","seed:item":"item","parcel":"unit"},"owner_grant":{"actions":{OPEN},"scope":Scope(OPEN,OPEN,"plant",OPEN,OPEN),"placement":OPEN}}
    v=k.apply(Act("genesis","root","plant",data=d)); assert v.accepted,v; return k

def roles_for(c):
    rel=RELATIONS[coord_of(c).r]; r={"s":"root","o":"plant","k":"work"}
    if rel=="to": r["m"]={"type":"quantity","value":5}
    elif rel=="is": r["m"]={"type":"text","value":"x"}
    elif rel=="may": r.update({"m":OPEN,"for":"root" if coord_of(c).o==0 else "bob"})
    else: r["m"]={"type":"void"}
    if coord_of(c).f==1: r["src"]="root"
    return r

def stratum_for(c): return Stratum.REPORTED if coord_of(c).f else Stratum.ENACTED
SECONDARY=[c for c in range(128) if coord_of(c).secondary]

class Secondary32(unittest.TestCase):
    def test_all_32_positive_and_direct_refusal(self):
        self.assertEqual(len(SECONDARY),32)
        for c in SECONDARY:
            with self.subTest(c=c,verb=VERBS[c]):
                k=genesis()
                direct=k.apply(Act("act","root","plant",verb=c,stratum=stratum_for(c),roles=roles_for(c)))
                self.assertFalse(direct.accepted); self.assertEqual(direct.code,600)
                ante=Act("act","root","plant",verb=c-1,stratum=stratum_for(c),roles=roles_for(c-1))
                v=k.apply(ante); self.assertTrue(v.accepted,(VERBS[c-1],v))
                dig=act_digest(k.history[-1])
                sec=Act("act","root","plant",verb=c,stratum=stratum_for(c),roles=roles_for(c),cites=(dig,),data={"secondary_cite":dig})
                v=k.apply(sec); self.assertTrue(v.accepted,(VERBS[c],v))
                # single-use: distinct repeat citing same antecedent refuses 602
                sec2=Act("act","root","plant",verb=c,stratum=stratum_for(c),roles=roles_for(c),cites=(dig,),data={"secondary_cite":dig,"note":"again"})
                v=k.apply(sec2)
                if stratum_for(c)==Stratum.ENACTED:
                    self.assertFalse(v.accepted); self.assertEqual(v.code,602)
                else: self.assertTrue(v.accepted,v)  # reported record-only, unconsumed
    def test_wrong_pair_unresolved_role_phase_sample(self):
        k=genesis(); ante=Act("act","root","plant",verb="DECLARE",roles=roles_for(18)); assert k.apply(ante).accepted
        dig=act_digest(k.history[-1])
        # wrong twin: UNNEST cites DECLARE
        v=k.apply(Act("act","root","plant",verb="UNNEST",roles=roles_for(17),cites=(dig,),data={"secondary_cite":dig}))
        self.assertEqual(v.code,601)
        v=k.apply(Act("act","root","plant",verb="RETRACT",roles=roles_for(19),cites=("0"*64,),data={"secondary_cite":"0"*64}))
        self.assertEqual(v.code,603)
        r=roles_for(19); r["s"]="other"
        v=k.apply(Act("act","root","plant",verb="RETRACT",roles=r,cites=(dig,),data={"secondary_cite":dig}))
        self.assertEqual(v.code,601)
        v=k.apply(Act("act","root","plant",verb="RETRACT",phase=Phase.BEGIN,roles=roles_for(19),cites=(dig,),data={"secondary_cite":dig}))
        self.assertTrue(v.accepted,v)
        v=k.apply(Act("act","root","plant",verb="RETRACT",phase=Phase.END,roles=roles_for(19),cites=(dig,),data={"secondary_cite":dig}))
        self.assertTrue(v.accepted,v)
        # sample after consumption: antecedent not live, refuses 601
        # (holes fix 2026-12-18; sample cites live pending only, 2.8)
        v=k.apply(Act("act","root","plant",verb="RETRACT",phase=Phase.SAMPLE,roles=roles_for(19),cites=(dig,),data={"secondary_cite":dig}))
        self.assertEqual(v.code,601)
        v=k.apply(Act("act","root","plant",verb="RETRACT",roles=roles_for(19),cites=(dig,),data={"secondary_cite":dig}))
        self.assertEqual(v.code,602)
    def test_begin_end_pairing_and_stranger(self):
        k=genesis()
        ante=Act("act","root","plant",verb="AGREE",phase=Phase.BEGIN,roles=roles_for(122))
        # AGREE is F1 reported; use enacted DECLARE begin instead
        ante=Act("act","root","plant",verb="DECLARE",phase=Phase.BEGIN,roles=roles_for(18),data={"key":"job1"})
        assert k.apply(ante).accepted; dig=act_digest(k.history[-1])
        v=k.apply(Act("act","root","plant",verb="RETRACT",phase=Phase.END,roles=roles_for(19),cites=(dig,),data={"secondary_cite":dig}))
        self.assertEqual(v.code,603)
        v=k.apply(Act("act","mallory","plant",verb="RETRACT",phase=Phase.BEGIN,roles=roles_for(19),cites=(dig,),data={"secondary_cite":dig}))
        self.assertEqual(v.code,702)
        v=k.apply(Act("act","root","plant",verb="RETRACT",phase=Phase.BEGIN,roles=roles_for(19),cites=(dig,),data={"secondary_cite":dig}))
        self.assertTrue(v.accepted,v)
        v=k.apply(Act("act","root","plant",verb="RETRACT",phase=Phase.END,roles=roles_for(19),cites=(dig,),data={"secondary_cite":dig}))
        self.assertTrue(v.accepted,v)
    def test_to_quantity_and_books_unchanged(self):
        k=genesis(); ante=Act("act","root","plant",verb="RESERVE",roles=roles_for(22)); assert k.apply(ante).accepted
        dig=act_digest(k.history[-1]); r=roles_for(23); r["m"]={"type":"quantity","value":9}
        v=k.apply(Act("act","root","plant",verb="BUDGET",roles=r,cites=(dig,),data={"secondary_cite":dig}))
        self.assertEqual(v.code,601)
        v=k.apply(Act("act","root","plant",verb="BUDGET",roles=roles_for(23),cites=(dig,),data={"secondary_cite":dig}))
        self.assertTrue(v.accepted,v); self.assertEqual(k.boards["plant"].books,{})
if __name__=="__main__": unittest.main()
