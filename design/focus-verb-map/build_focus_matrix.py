import csv, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
labels=json.loads((ROOT/'kernel/v0.1c2/seed/a1/label_sources.json').read_text())
verbs=labels['verbs']; stem_names=labels['stems']
families=[
 ('F01','People / agents','person, including the recorder, actor, employee, partner, or “me”'),
 ('F02','Groups / organizations','group, partnership, company, department, or other collective'),
 ('F03','Machines / systems','physical machine, software service, sensor, or automated system'),
 ('F04','Things / resources / accounts','physical item, resource, stock, or account/book'),
 ('F05','Places / scopes / boundaries','place, location, boundary, or a scope that contains/governs'),
 ('F06','Information / documents / evidence','document, record, text, measurement, source, or evidence'),
 ('F07','Claims / ideas / concerns','assertion, proposal, idea, condition, problem, or concern'),
 ('F08','Events / activities / undertakings','activity, task, event, project, company-as-undertaking'),
 ('F09','Time spans / horizons','period, interval, validity range, deadline, or forecast horizon'),
]
# Codes: D direct candidate; C conditional on a complementary operand/type; H open semantic hypothesis; N no generic fit.
# These are research judgments about discoverability, not normative type signatures.
grid={
'F01':{
'in':('C','s:member; needs an o:boundary','person/principal kind','A person can be represented as member, but in is a relation, not a bare person record.'),
'is':('D','s:bearer, o:property, k:value-kind, m:typed-value','record-class identity','Strong general assertion/attribute shape; property identity and value typing still need explicit construction.'),
'may':('D','s:holder, o:governed-target, k:actions, optional m:limit','principal identity','A person may be the holder/actor; authority is over a target and actions, not a property of the person alone.'),
'to':('N','s:source-book, o:destination-book, k:unit, m:positive-quantity','book/account identities','A person is not itself a quantitative posting endpoint under current semantics.'),
},
'F02':{
'in':('D','s:member or o:boundary','principal or boundary identity','Partnership/member composition is a natural candidate; principal identity and boundary identity are distinct roles.'),
'is':('D','s:bearer, o:property, k:value-kind, m:typed-value','record-class identity','Can state attributes or claims about the collective; does not define collective governance.'),
'may':('C','s:principal holder or o:governed-target','principal or governed identity','Collective decisions need an explicit principal and decision rule; membership alone grants no inherited authority.'),
'to':('C','s/o:books, k:unit, m:quantity','book/account identity','Possible only through declared books/accounts; no automatic mapping from organization to a book.'),
},
'F03':{
'in':('D','s:resource member, o:boundary; optional m:location','resource or boundary kind','Location/containment fits; resource single-place guard applies to establishing membership.'),
'is':('D','s:bearer, o:property, k:value-kind, m:typed-value','resource or record identity','Status and observations fit the assertion shape; source and reported/enacted status remain separate.'),
'may':('C','s:principal holder or o:governed-target','principal or governed identity','A machine as permission holder requires principal representation; otherwise it may be the governed target.'),
'to':('C','s/o:books, k:unit, m:quantity','book/account identity','A reading or throughput is not a transfer; a quantitative posting requires books, a unit, and positive quantity.'),
},
'F04':{
'in':('D','s:member/resource or o:boundary; optional m:location','resource/record kind','Membership/location candidate; only resource-class objects trigger one-place constraint.'),
'is':('D','s:bearer, o:property, k:value-kind, m:typed-value','resource or record identity','Can record state/properties; a label is a property value, not identity.'),
'may':('C','o:governed-target; s only if a principal','principal or governed identity','An account/resource may be governed, but an ordinary resource is not automatically a grantor.'),
'to':('D*','s/o:books, k:unit, m:positive-quantity','book identity','Direct only for a book/account focus with a declared unit and sufficient/issuer conditions; not generic resources.'),
},
'F05':{
'in':('D','o:boundary; s may be an enclosed member','boundary kind','Core containment role; membership and location may be distinct constructions.'),
'is':('D','s:bearer or o:property','record-class identity','Can assert properties about a place/scope; it does not automatically change membership.'),
'may':('D','o:governed scope; s must be a principal holder','boundary/target identity','A scope can be the target of authority; target checks do not make the scope a grantor.'),
'to':('N','no generic place role','—','The current to relation posts a quantity between books; it is not generic movement or routing.'),
},
'F06':{
'in':('C','s:member or m:location; needs a boundary','record/resource kind','A document can be located/contained, but record-class vs resource-class must be chosen.'),
'is':('D','s:bearer, o:property, m:text/value; links for evidence','record/resource identity','Strong claim/value/text path; evidence relationships require the specified links and targets.'),
'may':('C','o:governed-target; s only if principal','record/target identity','Permissions can govern access/recording of a document, but text itself does not confer permission.'),
'to':('N','no generic information-transfer role','—','A quantitative posting is not document transfer or content movement.'),
},
'F07':{
'in':('C','o:scope/boundary; optional s:member','record-class identity','A concern may be situated in a scope; the scope must be named.'),
'is':('D','s:bearer, o:property, m:typed claim/value','record-class identity','Current general-purpose route for recording claims, ideas, conditions, and concerns.'),
'may':('C','o:target of permission; s:principal holder','principal or governed identity','A permission can govern actions addressing a concern, but the concern is not itself permission.'),
'to':('H','not current telos semantics','—','Intent-as-directed-purpose is a research hypothesis; current to means quantitative transfer.'),
},
'F08':{
'in':('C','s:member or o:enclosing boundary','record-class identity','Activities can be placed in an undertaking or scope; explicit enclosure is required.'),
'is':('D','s:bearer, o:property, m:status/assertion','record-class identity','Can state an event/task status or descriptive claim; lifecycle semantics need phase/link rules.'),
'may':('C','o:governed-target; s:principal holder','principal or governed identity','Authority can govern activity, but activity identity is not automatically a principal.'),
'to':('C','s/o:books, unit and quantity','book/account identity','Can encode a quantitative effect attributable to an activity, not the activity’s purpose by itself.'),
},
'F09':{
'in':('N','no generic temporal-containment relation','—','The in relation is member/boundary/location, not general temporal containment.'),
'is':('C','time property/value or anchor on log','kernel time property or typed value','Time anchors are special is entries on the log; intervals and horizon text have distinct shapes.'),
'may':('C','valid from/until or m limit; permission still names target/actions','grant metadata','Validity windows constrain grants; they do not make all time spans first-class identities.'),
'to':('N','no generic temporal-purpose role','—','Neither time assignment nor duration is the core quantitative-transfer meaning of to.'),
},
}
roles={'in':'s=member(ref); o=boundary(ref); k=member-kind(ref); m=location(ref)',
'is':'s=bearer(ref); o=property(ref); k=value-kind(ref); m=typed-value',
'may':'s=holder(ref); o=governed-target(ref); k=action-list; m=optional-limit',
'to':'s=from-book(ref); o=to-book(ref); k=unit(ref); m=positive-quantity(steps)'}
# Small research-design lookup sheet (36 family × relation combinations).
with (OUT/'focus_relations.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['compatibility_id','family_id','focus_family','relation','fit_code','candidate_focus_role','candidate_identity_class','first_pass_reason','spec_role_signature','evidence_status','basis'])
 for fid,label,_ in families:
  for rel in ('in','is','may','to'):
   code,role,cls,reason=grid[fid][rel]
   w.writerow([f'{fid}-{rel}',fid,label,rel,code,role,cls,reason,roles[rel],'hypothesis pending scenario probes','v0.1c §2.6, §5, §7-8, §13.2-13.8; role semantics must be independently tested'])
# Position inventory: exact table label and coordinates, with no semantic signature implied.
with (OUT/'positions.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['position','verb_label','F','S','M','O','R','relation','D','stem_key','stem_label','position_semantic_status','source'])
 rels=('in','is','may','to')
 for c in range(128):
  F=(c>>6)&1;S=(c>>5)&1;M=(c>>4)&1;O=(c>>3)&1;R=(c>>1)&3;D=c&1
  verb=verbs.get(str(c));verb=verb if verb is not None else '(unlabeled position)'
  key=f'{F},{S},{R}';stem=stem_names.get(key,'(unlabeled stem)')
  status='seed label only; per-verb argument signature not defined'
  w.writerow([c,verb,F,S,M,O,R,rels[R],D,key,stem,status,'kernel/v0.1c2/seed/a1/label_sources.json; axes per spec §5'])
# 1152 relation-level intersections joined with position coordinates and explicit derivation cautions.
with (OUT/'focus_positions.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['pair_id','family_id','focus_family','position','verb_label','relation','fit_code','candidate_focus_role','F_reported','S_resource_subject','M_pending','O_other_owned_subject','D_undo','stem_label','phase_interpretation','positional_constraint','evidence_status'])
 for fid,label,_ in families:
  for c in range(128):
   F=(c>>6)&1;S=(c>>5)&1;M=(c>>4)&1;O=(c>>3)&1;R=(c>>1)&3;D=c&1
   rel=('in','is','may','to')[R];code,role,cls,reason=grid[fid][rel]
   if D: phase='continuation/undo only: must cite an eligible live entry; phase follows continuation rules'
   else: phase='instant/begin/sample structurally possible; end requires its matching begin with same c'
   constraints=[]
   if F: constraints.append('reported F=1 requires src; source is a principal reference')
   if S: constraints.append('subject must derive resource class; class is fixed at birth')
   else: constraints.append('subject must derive record class')
   if O: constraints.append('O=1 only if actor does not own subject; derived, never selected directly')
   else: constraints.append('O=0 only if actor owns subject; derived, never selected directly')
   if M: constraints.append('M=1 is the pending posture/effect; relation still needs its operands; relation still needs its operands')
   if D: constraints.append('D=1 requires eligible cited continuation/undo, not a fresh standalone focus')
   w.writerow([f'{fid}-C{c:03d}',fid,label,c,verbs.get(str(c)) or '(unlabeled position)',rel,code,role,F,S,M,O,D,stem_names.get(f'{F},{S},{R}','(unlabeled stem)'),phase,'; '.join(constraints),'relation-level research candidate only; exact verb/focus signature not established'])
# Questions specific to this mapping; avoid presenting the general inquiry tree as resolved.
questions=[
('FVM-Q01','Can each focus family be represented as an identity with a stable kind/class, or is it sometimes only a value/property?','Cross-cutting','Open'),
('FVM-Q02','For each relation, which operand role can the selected focus occupy without selecting a second user-authored focus?','Cross-cutting','Open'),
('FVM-Q03','Which verb labels correspond to genuine position-level kernel distinctions, and which are only mnemonic labels?','Position semantics','Open'),
('FVM-Q04','Which phase forms are meaningful for this focus and relation: instant, begin, sample, or end; and when does M mark a pending item?','Phase','Open'),
('FVM-Q05','When does a focus need a source principal, a separate actor, or an explicit for grant?','Authority / evidence','Open'),
('FVM-Q06','How should a focus establish record-class versus resource-class, given that S is derived and class is fixed at birth?','Identity / class','Open'),
('FVM-Q07','When is a selected account/book a legitimate to endpoint, and what unit, step, issuer, and authority facts are required?','Effects / quantities','Open'),
('FVM-Q08','Can a machine or service be a principal for may, or should it only be the governed target?','Authority / agency','Open'),
('FVM-Q09','How do label identity, asserted property/value, and commentary remain distinct for documents and claims?','Representation','Open'),
('FVM-Q10','How should time horizons and activity intervals map to phase, anchors, valid windows, horizon metadata, and ordinary facts?','Time','Open'),
('FVM-Q11','For D=1 and continuations, how can the interface show that a selected focus must match an existing live subject and cited position?','Continuation','Open'),
('FVM-Q12','Which candidate combinations should be rejected, hidden, or shown as unsupported, and which need profile-level rules beyond kernel acceptance?','Reader / profiles','Open'),
('FVM-Q13','How does a use-limited grant interact with `under`, target authority, and log-write authority when different grants cover each?','Authority / evidence','Open'),
]
with (OUT/'questions.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['question_id','question','branch','status']);w.writerows(questions)
# Workbook set index; workbook will be generated from the CSV sources.
with (OUT/'index.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['id','file','sheet_name','title','description','owner','source','generated_by','updated','rows'])
 for row in [
  ('questions','questions.csv','Questions','Focus and verb questions','Open research questions specific to the focus-position compatibility study','research team','focus-verb-map.md','manual source CSV','2026-12-11'),
  ('focus_relations','focus_relations.csv','Focus relations','Focus × relation candidates','First-pass candidate role and relation fit across nine navigation families','research team','spec/versions/v0.1c.md §2.6; focus-verb-map.md','manual source CSV','2026-12-11'),
  ('positions','positions.csv','Positions','128 position index','Generated join of v0.1c coordinates and current mnemonic verb/stem labels; names are not signatures','research team','kernel/v0.1c2/seed/a1/label_sources.json; spec §5','build_focus_matrix.py','2026-12-11'),
  ('focus_positions','focus_positions.csv','Focus positions','1,152 candidate pairs','Cartesian join of nine focus families with 128 positions, preserving derived-bit and phase cautions','research team','focus_relations.csv; positions.csv; spec §5-8, §13','build_focus_matrix.py','2026-12-11'),
  ('seed_kind_probes','seed_kind_probes.csv','Seed kind probes','Kernel replay probes','Nine candidate seed-kind one-focus is assertions replayed over the fictional Reader fixture','research team','kernel/v0.1c/examples/make_reader_study.py; run_seed_kind_probe.py','run_seed_kind_probe.py','2026-12-11'),
  ('relation_scenario_probes','relation_scenario_probes.csv','Relation probes','Sole owner × partnership probes','Relation-grounded accepted and refused traces over one-root and two-root GENESIS setups','research team','spec/versions/v0.1c.md §§2,5-8,13; run_relation_probes.py','run_relation_probes.py','2026-12-11'),
  ('deep_relation_probes','deep_relation_probes.csv','Deep relation probes','Deep sole-owner × partnership probes','Reported source, boundary permission, bounded grant chain, pending transfers and continuations','research team','spec/versions/v0.1c.md §§2,5-8,13; run_deep_relation_probes.py','run_deep_relation_probes.py','2026-12-11'),
 ]: w.writerow([*row,''])
