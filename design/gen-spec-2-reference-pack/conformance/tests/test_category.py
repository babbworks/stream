import csv, itertools, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from stream_kernel.category import *
A=Axes(Persistence.STOCK,Sign.DEBIT,Claim.HELD)
L=Axes(Persistence.STOCK,Sign.CREDIT,Claim.OWED)
E=Axes(Persistence.STOCK,Sign.CREDIT,Claim.RESIDUAL)
I=lambda op=True: Axes(Persistence.FLOW,Sign.CREDIT,Claim.IN,op)
X=lambda op=True: Axes(Persistence.FLOW,Sign.DEBIT,Claim.OUT,op)
class T(unittest.TestCase):
 def test_five_derived(self):
  self.assertEqual([category_of(a) for a in (A,L,E,I(),X())],
   ["asset","liability","equity","income","expense"])
 def test_illegal_axes_refuse(self):
  with self.assertRaises(Refusal):
   category_of(Axes(Persistence.FLOW,Sign.DEBIT,Claim.HELD))
 def test_contra_named(self):
  self.assertEqual(category_of(Axes(Persistence.STOCK,Sign.CREDIT,Claim.HELD)),"contra_asset")
 def test_pair_counts_28(self):
  cats=[X(True),X(False),I(True),I(False),A,L,E]
  from collections import Counter
  c=Counter(pair_class(a,b) for a,b in itertools.combinations_with_replacement(cats,2))
  self.assertEqual(c,{"exchange":14,"closing":4,"barter-netting":4,"reclassification":6})
 def test_codes_match_crosswalk(self):
  cats={"op_expense":X(True),"nonop_expense":X(False),"op_income":I(True),
        "nonop_income":I(False),"asset":A,"liability":L,"equity":E}
  rows=list(csv.DictReader(open("/home/hatch/workspace/your_files/signature-census-pairs-lab/data/pairs-crosswalk.csv")))
  checked=0
  for r in rows:
   if r["from_layer"]!="workbook28" or "-" in r["from_id"]: continue
   names=r["relation"].split(" (")[0].split(" / ")
   code=pair_code(cats[names[0]],cats[names[1]])
   expect=None if r["to_id"]=="UNMAPPED" else r["to_id"]
   self.assertEqual(code,expect,r); checked+=1
  self.assertEqual(checked,28)
 def ledger(self,mode="enforced"):
  led=Ledger(mode)
  for n,ax in [("cash",A),("loan",L),("capital",E),("sales",I()),("rent",X())]:
   led.define(Kind(n,"EUR",ax))
  led.define(Kind("samples","count",None))
  return led
 def test_equation_and_birth(self):
  led=self.ledger(); self.assertEqual(led.books,{})
  led.post("ops",[("cash",1000),("capital",-1000)])  # books born
  led.post("ops",[("cash",300),("sales",-300)])
  led.post("ops",[("rent",120),("cash",-120)])
  ok,uncat=led.seal("ops"); self.assertTrue(ok); self.assertEqual(uncat,0)
 def test_uncategorized_conservation_only(self):
  led=self.ledger(); led.post("lab",[("samples",5),("samples",-5)])
  ok,uncat=led.seal("lab"); self.assertTrue(ok)
  with self.assertRaises(Refusal): led.post("lab",[("samples",5),("cash",-5)])
 def test_unbalanced_refuses(self):
  led=self.ledger()
  with self.assertRaises(Refusal): led.post("ops",[("cash",10),("capital",-9)])
 def test_closing_flow_to_equity(self):
  led=self.ledger(); led.post("ops",[("cash",1000),("capital",-1000)])
  led.post("ops",[("cash",300),("sales",-300)]); led.post("ops",[("rent",120),("cash",-120)])
  led.close_flows("ops","capital")
  self.assertEqual(led.books[("ops","sales")],0); self.assertEqual(led.books[("ops","rent")],0)
  self.assertEqual(led.books[("ops","capital")],-1180); self.assertTrue(led.seal("ops")[0])
 def test_sign_anomaly_named(self):
  led=self.ledger(); led.post("ops",[("rent",50),("cash",-50)])
  self.assertTrue(any("sign-anomaly" in w and "cash" in w for w in led.warnings))
 def test_modes(self):
  # absent: no category pair check, equation not enforced at seal
  led=self.ledger("absent"); led.post("ops",[("cash",10),("sales",-10)])
  self.assertEqual(led.seal("ops")[0],True)
  led2=self.ledger("reported"); led2.books[("ops","cash")]=7  # tamper fold
  self.assertFalse(led2.seal("ops")[0]); self.assertTrue(led2.warnings)
  led3=self.ledger("enforced"); led3.books[("ops","cash")]=7
  with self.assertRaises(Refusal): led3.seal("ops")
 def test_operating_undeclared_refuses_code(self):
  with self.assertRaises(Refusal): pair_code(I(None),A)
if __name__=="__main__": unittest.main()
