"""Independent adversarial observations of PR137; outputs are not spec verdicts."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import lifecycle as lc

ROOT = Path(__file__).resolve().parents[2]

def fresh():
    k = lc.Kernel()
    k.initiate('r', None, 'p', 10, 'daily', 'serves', 'owner', 'owner')
    return k

def attacks():
    out = {}
    k = fresh(); out['child_without_grant'] = lc.run(lambda:k.initiate('r/c','r','p',9,'daily','serves','other','stranger'))
    k = fresh(); out['grant_by_stranger'] = lc.run(lambda:k.make_grant('g','stranger','stranger','r','close',1,9))
    k = fresh(); out['close_accept_without_offer'] = lc.run(lambda:k.close('r','owner','accept'))
    k = fresh(); out['offer_by_stranger'] = lc.run(lambda:k.close('r','stranger','offer'))
    k = fresh(); out['act_without_grant'] = lc.run(lambda:k.act('act','r','stranger'))
    k = fresh(); out['grant_omitted_scope'] = lc.run(lambda:k.make_grant('g','owner','x','r','act',1,9))
    k = fresh(); k.make_grant('g','owner','x','r','force-close',1,9); out['force_untyped_reason'] = lc.run(lambda:k.close('r','x','force','g',reason='anything'))
    return out

def main():
    with (ROOT/'design/verb-table/verb-table-v1.csv').open() as f:
        table = {int(r['c']):r for r in csv.DictReader(f)}
    mapping = {op:{'coordinate': c, 'reported': name, 'table':table[c]['v1_name'], 'phase':phase,
                   'coordinate_name_matches': table[c]['v1_name']==name}
               for op,(c,name,phase) in lc.MAP.items()}
    scenarios = {}
    for name in ('S1','S2','S3'):
        scenarios[name] = {}
        for mode in (True,False):
            k, steps = lc.scenario(name,mode)
            scenarios[name]['centre' if mode else 'annotation'] = {'steps':steps, 'digest':k.digest()}
    print(json.dumps({'scenarios':scenarios, 'probes':lc.probes(), 'mapping':mapping,
                      'attacks':attacks(), 'unmappable':lc.UNMAPPABLE}, indent=2, sort_keys=True))
if __name__ == '__main__': main()
