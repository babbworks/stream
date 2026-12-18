import subprocess, pathlib
p=pathlib.Path("stream_kernel/category_kernel.py"); orig=p.read_text()
mutants=[
 ("authority skipped","if bad: return bad","if False: return bad"),
 ("pair not computed","cls = pair_class(ka.axes, kb.axes)","cls = 'exchange'"),
 ("seal always ok","return Verdict.refuse(712, e.clause, str(e))\n        return Verdict.ok","return Verdict.ok('mutant')\n        return Verdict.ok"),
 ("illegal axes allowed","try: category_of(axes)","try: pass # category_of(axes)"),
]
killed=0
for name,a,b in mutants:
    if a not in orig: print(name,"NOT FOUND"); continue
    p.write_text(orig.replace(a,b,1))
    r=subprocess.run(["python3","-m","unittest","tests.test_category_kernel"],capture_output=True,text=True)
    ok=r.returncode!=0; killed+=ok; print(name,"KILLED" if ok else "SURVIVED")
p.write_text(orig); print(f"{killed}/{len(mutants)} mutants killed")
