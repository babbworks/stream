import pathlib, shutil, subprocess, sys, tempfile
SRC=pathlib.Path(__file__).parent
MUTANTS=[
 ("equation-sign","rhs=tot[\"liability\"]+tot[\"equity\"]+tot[\"income\"]-tot[\"expense\"]",
  "rhs=tot[\"liability\"]+tot[\"equity\"]-tot[\"income\"]-tot[\"expense\"]"),
 ("closing-as-exchange","return \"closing\" if stock","return \"exchange\" if stock"),
 ("flow-flow-same","return \"barter-netting\" if a.sign!=b.sign","return \"barter-netting\" if a.sign==b.sign"),
 ("unbalanced-allowed","if any(v!=0 for v in by_unit.values()):","if False:"),
 ("contra-asset-is-asset","(Persistence.STOCK,Sign.CREDIT,Claim.HELD):\"contra_asset\"",
  "(Persistence.STOCK,Sign.CREDIT,Claim.HELD):\"asset\""),
 ("seal-never-refuses","if not ok and self.mode==\"enforced\":","if False:"),
]
killed=0
for name,old,new in MUTANTS:
 with tempfile.TemporaryDirectory() as d:
  dst=pathlib.Path(d)/"lab"; shutil.copytree(SRC,dst,ignore=shutil.ignore_patterns("__pycache__"))
  p=dst/"stream_kernel/category.py"; t=p.read_text()
  assert old in t,name; p.write_text(t.replace(old,new))
  # fix absolute sys.path in tests to mutant copy
  tp=dst/"tests/test_category.py"; tp.write_text(tp.read_text().replace(str(SRC),str(dst)))
  r=subprocess.run([sys.executable,"-m","unittest","discover","tests"],cwd=dst,capture_output=True,text=True)
  dead=r.returncode!=0; killed+=dead; print(name,"KILLED" if dead else "SURVIVED")
print(f"{killed}/{len(MUTANTS)} mutants killed")
