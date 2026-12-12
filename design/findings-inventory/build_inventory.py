#!/usr/bin/env python3
"""Build amendment-basis inventory from findings register + pending PR snapshot.
Standing: analysis basis only; no finding is adopted or amended by this script."""
import csv, collections, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[2]
HERE=pathlib.Path(__file__).resolve().parent
# batch: A kernel safety B authority C frame fence D phase/derivation
# E naming/signatures (end) F measured baselines G parked/outside/dataset
BATCH={}
def put(batch, ids):
    for i in ids: BATCH[i]=batch
put('F',[2,9,10,17,18,26,27,28,31,48,52,54,55])
put('C',[1,8,51,57,62])
put('D',[6,13,37])
put('E',[7,12,20,35,38,45,49,50,53,61,63])
put('G',[14,15,16,29,30,32,33,34]+list(range(39,45))+list(range(64,74)))
put('A',[11,19,21,22,36,46,47,58])
put('B',[3,4,5,23,24,25,56,59,60])
put('A',[74,75,76]); put('C',[77,78,79,80,81]); put('F',[82,91,102]); put('G',[97,98,99,100,101]); put('A',[83,84,85,90]); put('D',[86,88,89,92,93,94,95,96]); put('B',[87])
assert set(BATCH)==set(range(1,103)), sorted(set(range(1,103))-set(BATCH))
# pending source-qualified: (pr, claimed id) -> batch
PENDING_BATCH={
 (80,74):'A',(80,75):'A',(80,76):'A',
 (81,71):'C',(81,72):'C',(81,73):'C',(81,74):'C',(81,75):'C',
 (82,76):'F',(82,77):'A',(82,78):'A',(82,79):'A',(82,80):'D',(82,81):'B',(82,82):'D',(82,83):'D',(82,84):'A',
 (83,85):'F',(83,86):'D',(83,87):'D',(83,88):'D',(83,89):'D',(83,90):'D'}
CLUSTER={
 1:'obs-balance-fence',8:'outside-identity',51:'fence-grants-reserves',57:'fence-partitions',62:'one-place-partition',
 3:'authority-amend',23:'authority-amend',4:'authority-validity',25:'authority-validity',5:'authority-uses',24:'authority-uses',
 56:'authority-reach',59:'context-authority',60:'deference-pending',
 21:'crash-absent-role',47:'crash-absent-role',22:'dead-shadowed-sites',19:'dead-shadowed-sites',
 36:'signature-enforcement',46:'one-place-guard',58:'compound-item-identity',11:'refusal-taxonomy',
 6:'o-derivation',13:'phase-vocabulary',37:'phase-pairing',
 7:'verb-naming',12:'verb-naming',38:'verb-naming',49:'verb-naming',53:'verb-naming',63:'verb-naming',
 20:'verb-table-gate',35:'verb-signatures',45:'verb-signatures',50:'verb-signatures',61:'verb-signatures',
 14:'dataset',30:'dataset',32:'dataset',33:'dataset',34:'dataset',15:'trace-contact',29:'replay-probes',
 16:'views-trait-parked',74:'crash-disposition',75:'crash-absent-role',76:'dead-shadowed-sites',77:'fence-grants',78:'fence-reserves',79:'records-promotion',80:'fence-bookkeeping',81:'reported-births',82:'wire-time-evidence',83:'header-check',84:'seal-completeness',85:'encoding-canonicality',86:'anchor-shape',87:'authority-validity',88:'cadence-context',89:'anchor-reversal-reader',90:'wire-settling-tests',91:'phase-pairing-evidence',92:'phase-state-effect',93:'phase-pending',94:'phase-identity-terminal',95:'compound-item-identity',96:'phase-options',97:'synthesis-outside',98:'register-id-normalization',99:'synthesis-outside',100:'synthesis-outside',101:'register-id-normalization',102:'findings-inventory'}
PENDING_CLUSTER={(80,74):'crash-disposition',(80,75):'crash-absent-role',(80,76):'dead-shadowed-sites',
 (81,71):'fence-grants',(81,72):'fence-reserves',(81,73):'records-promotion',(81,74):'fence-bookkeeping',(81,75):'reported-births',
 (82,76):'wire-time-evidence',(82,77):'header-check',(82,78):'seal-completeness',(82,79):'encoding-canonicality',
 (82,80):'anchor-shape',(82,81):'authority-validity',(82,82):'cadence-context',(82,83):'anchor-reversal-reader',(82,84):'wire-settling-tests',
 (83,85):'phase-pairing-evidence',(83,86):'phase-state-effect',(83,87):'phase-pending',(83,88):'phase-identity-terminal',
 (83,89):'compound-item-identity',(83,90):'phase-options'}
BATCH_META={
 'A':('kernel safety','Fix/document/refuse; status quo only where defence-in-depth is explicit','Crash never acceptable: uniform refusal before guards/effects; document or remove dead sites; bounds enforced at decode','High before freeze; code+vectors reversible, wire-format choices less so','v0.1c §13 replay/guards; wire header/seal/bounds; refusal codes'),
 'B':('authority','Implement spec, revise spec to kernel, or defer explicitly before freeze','Creation guards re-run on amend; reach/deference/context either implemented with lifecycle or removed/deferred in spec; uses/validity lattice pinned','Medium: grant semantics in existing logs constrain change','v0.1c §13 authority/grants/validity/uses; d-055 reach'),
 'C':('frame fence','Partition everything / tag-and-filter / refuse reported effects / documented status quo','Tag-and-filter grants/reserves/used by frame; records sole crossing, same s/o/k, one promotion; obs balances unguarded but labelled/separated','Medium-high: reported entries already in logs; filter is additive','v0.1c §13.8 frame partitions; records link; books/reserves/grants'),
 'D':('phase and derivation','Status quo / minimal tightening / phase annotation / two-axis item state','Two-axis modality x lifecycle with tightening refusals; sample never transitions; settlement instant-only; O spec reading kept, effect-location Reader annotation','Medium: item-state model change, vectors PPV-01..24 pin it','v0.1c §13.2 derivation, §13.5 phase/pairing d-054, §13.8 frame'),
 'E':('naming and signatures (end)','Attempt 1 / attempt 2 base / hybrid per contested row; signatures semantic-only or kernel-enforced','Attempt 2 draft base, contested judged row-by-row at affirmation end; signatures semantic discipline first, kernel tightening only by amendment decision','Names reversible until affirmation; signatures constrain writers','Verb Table v1 inclusion v0.1c or v0.1d; §13 derivation/signatures'),
 'F':('measured baselines','Record as evidence; no amendment unless a later decision cites it','No spec change; cite as baseline in amendment rationale and regression vectors','Fully reversible (record only)','Evidence for §13, atlas, dataset, verb table'),
 'G':('parked, outside, dataset','Park / queue probe / promote through owner gate','Keep parked first-class; outside ideas propose, owner disposes; dataset gaps before sector/view claims','Fully reversible while parked','Outside-comparisons register; dataset; Reader/views; freeze list')}
def cluster_for(batch,kind):
    return {'F':'measured-baseline','G':'parked-outside-dataset','E':'verb-naming-signatures'}.get(batch,'general-'+batch.lower())
rows=[]
main=list(csv.DictReader(open(ROOT/'design/registers/findings.csv')))
for r in main:
    n=int(r['id'].split('-')[1]); batch=BATCH[n]
    rows.append((r['id'],'main',r,batch,CLUSTER.get(n,cluster_for(batch,r['kind']))))
for r in csv.DictReader(open(HERE/'pending-findings.csv')):
    key=(int(r['pending_pr']),int(r['claimed_id'].split('-')[1]))
    rows.append((f"PR{key[0]}:{r['claimed_id']}",f"pending PR #{key[0]} (claimed id, renumber on merge)",r,PENDING_BATCH[key],PENDING_CLUSTER[key]))
out=[]
for fid,merge_state,r,batch,cluster in rows:
    name,options,recommendation,reversibility,sections=BATCH_META[batch]
    decision='yes' if r['status'] in ('open','staged') and batch not in ('F',) else ('later (parked)' if r['status']=='parked' else 'no')
    if batch=='E' and r['status']!='done': decision='yes — at affirmation end'
    out.append({
      'finding_id':fid,'merge_state':merge_state,'register_status':r['status'],'kind':r['kind'],
      'batch':batch,'batch_name':name,'dedup_cluster':cluster,
      'evidence_source':r['source'],'finding_summary':r['finding'],
      'options':options,'recommendation':recommendation,
      'settling_vector_or_next_check':r['next_check'],'reversibility':reversibility,
      'spec_sections':sections,'owner_gate':r['owner_gate'],'owner_decision_needed':decision,
      'dependencies':'same dedup_cluster rows; batch sequence A-B-C-D, E last, F evidence, G parked'})
fields=list(out[0])
with open(HERE/'inventory.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(out)
print('rows',len(out))
print('by batch',dict(sorted(collections.Counter(x['batch'] for x in out).items())))
print('by status',dict(collections.Counter(x['register_status'] for x in out)))
print('by merge_state',dict(collections.Counter(x['merge_state'].split(' (')[0] for x in out)))
print('decisions',dict(collections.Counter(x['owner_decision_needed'] for x in out)))
print('clusters',len(set(x['dedup_cluster'] for x in out)))
