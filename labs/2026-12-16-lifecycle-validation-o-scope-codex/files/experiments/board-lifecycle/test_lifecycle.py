
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from lifecycle import scenario, probes, Kernel, run
def test_scenarios():
    for s in ('S1','S2','S3'):
        k,out=scenario(s)
        assert all(v=='accepted' for _,v in out), (s,out)
def test_probes():
    p=probes()
    assert p['force-close-scoped']=='accepted'
    assert p['offer-does-not-close']=='accepted'
    for k,v in p.items():
        if k not in ('force-close-scoped','offer-does-not-close','rival-merge-unmappable'):
            assert v.startswith('refused'), (k,v)
def test_annotation_accepts_expiry():
    k,_=scenario('S1',centre=False); k.clock=31
    assert run(lambda:k.act('act','root/machining','operator'))=='accepted'
    k,_=scenario('S1',centre=True); k.clock=31
    assert run(lambda:k.act('act','root/machining','operator')).startswith('refused')
if __name__=='__main__':
    test_scenarios(); test_probes(); test_annotation_accepts_expiry(); print('3 tests passed')
