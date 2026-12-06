#!/usr/bin/env python3
"""Separate replay probes; no invalid records are appended to the main case."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'reader/python'))
from stream01b import writer
from stream01b.logfile import LogFile
path=Path(__file__).parent/'cases/answer-key/case.stream'
base={'R':'is','D':0,'M':0,'rec':'actor:machine','s':'thing:c0000-machine','o':'activity','k':'text','m':'monitor','stored':{'F':0,'S':0,'O':0}}
r,_=LogFile(path).reader()
missing=r.submit(writer.line_of(dict(base,phase='end',cites=9999)))
assert not missing.accepted and missing.code==603
r,_=LogFile(path).reader()
retired=r.submit(writer.line_of(dict(base,phase='instant',retire=12,reason='cancelled')))
assert retired.accepted and r.items[12].state=='retired'
print('PASS: an end citing a missing begin is refused (603); an authorized retire closes the open item')
