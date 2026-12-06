#!/usr/bin/env python3
"""Assert hand-derived expectations independently of the generator."""
import sys
from decimal import Decimal
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'reader/python'))
from stream01b.logfile import LogFile
p=Path(__file__).parent/'cases/answer-key/case.stream'
r,results=LogFile(p).reader()
assert len(results)==15 and all(x.accepted for x in results)
t0=1767225600
for begin,end,start,finish,actor in [(4,11,10,70,'actor:human'),(6,13,40,100,'actor:agent'),(8,10,50,60,'actor:tool')]:
 b,e=r.items[begin],r.items[end]
 assert (int(b.time)-t0,int(e.time)-t0,b.actor,e.actor,e.target)==(start,finish,actor,actor,begin)
assert (int(r.items[12].time)-t0,r.items[12].state)==(80,'live')
assert r.items[3].target==2 and r.items[3].time-r.items[2].time==10
assert r.books['auth'][('book:funds','unit:credit')]==Decimal(7)
assert r.books['auth'][('book:spent','unit:credit')]==Decimal(3)
# Independent second-by-second oracle for this finite integer-time fixture.
intervals=[(10,70),(40,100),(50,60)]
active=[sum(a<=t<b for a,b in intervals) for t in range(120)]
assert sum(active)==130 and sum(n>0 for n in active)==90 and max(active)==3
print('PASS: 15 accepted entries, 3 linked intervals, 1 open, 10-second queue wait, balances and hand-worked totals')
