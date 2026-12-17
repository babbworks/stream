"""Read PR113's original pricing proxies without supplying missing legal facts."""
import json, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import f1_run as prior

def main():
    corpus, pricing, hashes = prior.load_codex()
    result = {'pinned_hashes':hashes, 'scenarios':{}}
    for scenario,(fn,boards) in prior.SCENARIOS.items():
        entries = corpus.__dict__[fn]()
        forms = {}
        for form in prior.FORMS:
            built = corpus.build(form, boards, entries)
            rows = []
            for position,(name,raw) in enumerate(zip(built['act_names'],built['hex']),1):
                e=pricing.decode(bytes.fromhex(raw))
                kind,why=prior.TRANSLATION[e.op]
                rows.append({'position':position,'name':name,'operation':e.op,'board':e.board,
                             'status':'unmodelled','reason':'surrogate opcode; no decoded 128 coordinate, role bindings, or complete authority grant; '+why,
                             'frame':e.frame,'fields':e.fields,'prior_projection':kind})
            forms[form]={'entries':len(rows),'bytes':built['bytes'],'author_steps_proxy':built['author_steps_proxy'],
                         'accepted':0,'refused':0,'unmodelled':len(rows),'rows':rows}
        result['scenarios'][scenario]=forms
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=='__main__': main()
