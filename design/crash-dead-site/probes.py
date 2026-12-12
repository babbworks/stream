#!/usr/bin/env python3
"""Crash / dead-site disposition probes. Proposal only, no kernel change.
Regenerate: python3 design/crash-dead-site/probes.py
Writes probes.csv beside this script."""
import argparse, csv, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"kernel/v0.1c/cli")); sys.path.insert(0,str(ROOT/"kernel/v0.1c/wire")); sys.path.insert(0,str(ROOT/"kernel/v0.1c/kernel"))
import stream
def fact(c,roles,carry,rec,phase="instant",extras=None,links=None):
 e={"rec":rec}; e.update(extras or {})
 f={"c":c,"phase":phase,"est":False,"roles":roles,"carry":carry,"extras":e}
 if links:f["links"]=links
 return f
class Log:
 def __init__(self):
  args=argparse.Namespace(log="crash",root="owner",clock="ntp",time_unit="1s",tz="UTC",time=None,policy_document=None)
  p=stream.prepare_genesis(args);self.data,self.policy=p["data"],p["policy"]
  self.owner=self.reg("1.0.rec")
 def reg(self,path):return stream.w.read_log(self.data)[2].index(path)
 def cur(self):return stream.w.read_log(self.data)[1][-1]["pos"]
 def back(self,t):return self.cur()+1-t
 def add(self,f,advance=True):
  try:
   items,_,_=stream.w.read_log(self.data)
   upd=self.data+stream.w.encode([{"control":"segment","prev":items[-1]["chain"]},{"entry":[f]},{"control":"seal"}])
   status,kernel=stream.replay_kernel(upd,self.policy)
   if status["status"]!="complete":return None,{"outcome":"unavailable","code":"","reason":str(status)}
   pos=stream.w.read_log(upd)[1][-1]["pos"];v=kernel.verdicts[pos]
   if advance:self.data=upd
   return pos,{"outcome":"accepted" if v.accepted else "refused","code":v.code,"reason":v.reason}
  except Exception as e:return None,{"outcome":f"exception:{type(e).__name__}","code":getattr(e,"code",""),"reason":str(e)}
 def peek(self,f):return self.add(f,advance=False)
rows=[]
def rec(name,out,note=""):rows.append({"probe":name,**out,"note":note});print(name,out)
# absent o in, all frame/class cubes
for c,kind in ((0,5),(32,7),(64,5),(96,7)):
 for phase in ("instant","begin","sample"):
  L=Log();ex={"src":{"reg":L.owner}} if c>=64 else None
  rec(f"absent-o-in-c{c}-{phase}",L.peek(fact(c,"s",{"s":{"new":True,"kind":kind}},{"reg":L.owner},phase=phase,extras=ex))[1])
# funded book/unit
def funded():
 L=Log();pos,out=L.add(fact(6,"sokm",{"s":{"new":True,"kind":11},"o":{"new":True,"kind":4},"k":{"new":True,"kind":6},"m":{"steps":100000}},{"reg":L.owner},extras={"step":2}))
 assert out["outcome"]=="accepted",out
 return L,L.reg(f"{pos}.0.o"),L.reg(f"{pos}.0.k")
# pending to shapes
for name,roles,carryfn in [
 ("pending-to-no-km","so",lambda b,u:{"s":{"reg":b},"o":{"new":True,"kind":4}}),
 ("pending-to-m-no-k","som",lambda b,u:{"s":{"reg":b},"o":{"new":True,"kind":4},"m":{"steps":10}}),
 ("pending-to-k-no-m","sok",lambda b,u:{"s":{"reg":b},"o":{"new":True,"kind":4},"k":{"reg":u}})]:
 L,book,unit=funded();pos,out=L.add(fact(22,roles,carryfn(book,unit),{"reg":L.owner}));rec(name+"-create",out)
 if pos:
  pb=L.reg(f"{pos}.0.o")
  for phase in ("instant","sample"):
   rec(name+f"-settle-{phase}",L.peek(fact(6,"sokm",{"s":{"reg":book},"o":{"reg":pb},"k":{"reg":unit},"m":{"steps":10}},{"reg":L.owner},phase=phase,links=[{"kind":"cites","back":L.back(pos)}]))[1])
# controls: posting absent roles, q=0, no rec
L,book,unit=funded()
rec("posting-roles-s",L.peek(fact(6,"s",{"s":{"reg":book}},{"reg":L.owner}))[1])
rec("posting-q0",L.peek(fact(6,"sokm",{"s":{"reg":book},"o":{"new":True,"kind":4},"k":{"reg":unit},"m":{"steps":0}},{"reg":L.owner}))[1],"710 wire-shadow check")
f=fact(0,"so",{"s":{"new":True,"kind":5},"o":{"new":True,"kind":1}},{"reg":L.owner});del f["extras"]["rec"]
rec("fact-no-rec-403",L.peek(f)[1])
# undo-is dead site vs undo-in reachable
L=Log();p1,_=L.add(fact(2,"sokm",{"s":{"new":True,"kind":5},"o":{"new":True,"kind":5},"k":{"reg":2},"m":{"str":"x"}},{"reg":L.owner}))
s,o=L.reg(f"{p1}.0.s"),L.reg(f"{p1}.0.o")
p2,_=L.add(fact(2,"sokm",{"s":{"reg":s},"o":{"reg":o},"k":{"reg":2},"m":{"str":"y"}},{"reg":L.owner}))
L.add(fact(3,"sokm",{"s":{"reg":s},"o":{"reg":o},"k":{"reg":2},"m":{"str":"y"}},{"reg":L.owner},links=[{"kind":"cites","back":L.back(p2)}]))
rec("undo-is-after-withdraw-dead704",L.peek(fact(3,"sokm",{"s":{"reg":s},"o":{"reg":o},"k":{"reg":2},"m":{"str":"x"}},{"reg":L.owner},links=[{"kind":"cites","back":L.back(p1)}]))[1],"accepted = dead site")
with open(Path(__file__).parent/"probes.csv","w",newline="") as fh:
 w=csv.DictWriter(fh,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
print(len(rows),"probes")
