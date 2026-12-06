"""MAKE observations into scoped WW, with explicit historical/live provenance (NA-366).

No cross-repository imports, invented approvals, background scheduler or legacy-log migration.
"""
from __future__ import annotations
from services.layout import REPO_ROOT, NEWS_ROOT
from contextlib import contextmanager
import fcntl,hashlib,json,os,subprocess,sys,tempfile
from datetime import datetime,timezone
from pathlib import Path

from services.news_researcher import harness as h

def digest(v):return hashlib.sha256(h.encoded(v)).hexdigest()
def read(p):return json.loads(Path(p).read_text())
def save(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 fd,name=tempfile.mkstemp(prefix='.'+p.name,dir=p.parent)
 try:
  with os.fdopen(fd,'wb') as f:f.write(h.encoded(v));f.flush();os.fsync(f.fileno())
  os.replace(name,p)
 finally:
  if Path(name).exists():Path(name).unlink()
def now():return datetime.now(timezone.utc).isoformat()
def project_run(run,mode,actor="agent:codex"):
 if mode not in ('live','reconstructed','simulation'):raise ValueError('Explicit observation mode is required')
 run=Path(run).resolve();state=h.status(run);m=read(run/'run.json');journal=[json.loads(s) for s in (run/'events.jsonl').read_text().splitlines()]
 if state['closed']:h.check_report(run/'report.json',dispatch_path=run/'input/dispatch.json')
 if state['ledger_head']!=journal[-1]['sha256']:raise ValueError('Journal changed during projection; retry')
 d=m['dispatch'];pin=m['dispatch_sha256'];reserved={};phases={};out=[]
 for e in journal:
  p=e['payload'];typ=e['type'];task=p.get('task');kind='administrative';category='administrative';extra={}
  if typ=='reserved':
   reserved[p['key']]=p;task=p['task'];kind='activity-started';category='observation';extra={'activity':pin+':'+p['key'],'request':p.get('request'),'resources_reserved':p['resources']}
  elif typ=='action-finished':
   original=reserved[p['key']];task=original['task'];kind='activity-finished';category='observation';extra={'activity':pin+':'+p['key'],'status':p['status'],'usage':p['actual'],'usage_basis':{'queries':'reported','pages':'reported','minutes':'estimated'},'artifacts':p['artifacts']}
  elif typ=='checkpoint':
   task=p['task'];kind='state-change';category='observation';extra={'before':phases.get(task,'pending'),'after':p['stop_reason'] or 'checkpoint','coverage':p['coverage'],'defects':p['defects']};phases[task]=extra['after']
  elif typ=='closed':kind='state-change';category='observation';extra={'before':'running','after':p.get('status','closed')}
  data={'contract':'ww-source-observation/v1','kind':kind,'mode':mode,'dispatch':d,'dispatch_sha256':pin,'task':task,'journal_event_sha256':e['sha256'],'source_sequence':e['seq'],**extra}
  out.append({'producer':'make-harness/v1','source_event':pin+':'+e['sha256'],'type':'make.'+typ,'object':d+('/'+task if task else ''),'actor':actor,'occurred_at':e['time'],'category':'derived' if mode=='simulation' else category,'data':data})
 # An immutable frozen composition is an attributed source snapshot, not a changed live company definition.
 dp=read(run/'input/dispatch.json');composition={'scope':dp['scope'],'window':dp['window'],'budget':dp['budget'],'questions':[q['id'] for q in dp['questions']],'tasks':[t['key'] for t in dp['work_packages']]}
 out.append({'producer':'make-harness/v1','source_event':pin+':frozen-composition','type':'make.frozen-composition','object':d,'actor':actor,'occurred_at':journal[0]['time'],'category':'derived' if mode=='simulation' else 'observation','data':{'contract':'ww-source-observation/v1','kind':'snapshot-change','mode':mode,'before':{},'after':composition,'dispatch':d,'dispatch_sha256':pin}})
 return {'contract':'make-operations-projection/v1','dispatch':d,'dispatch_sha256':pin,'mode':mode,'head':journal[-1]['sha256'],'observations':out,'live_timing':mode=='live','closed':bool(state['closed']),'usage':state['usage'],'tasks':list(m['tasks']),'phases':phases}

def provider(cfg,data):
 c=cfg['operations'];args=[*c['command'],'--store',c['store'],'--scope-json',json.dumps(c['scope']),'request','--input','-']
 p=subprocess.run(args,input=json.dumps(data),text=True,capture_output=True,timeout=cfg.get('timeout',20),env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
 if p.returncode:raise ValueError('WW refused operation: '+p.stdout[-600:]+p.stderr[-200:])
 return json.loads(p.stdout)
def effect(cfg,folder,op,payload,key):
 f=folder/'effects'/(hashlib.sha256(key.encode()).hexdigest()+'.json')
 if f.exists():plan=read(f)
 else:
  plan=provider(cfg,{'command':'plan','operation':op,'payload':payload,'key':key});save(f,plan)
 return provider(cfg,{'command':'apply','plan':plan})
def pin(obj):return {k:obj[k] for k in ('id','revision','sha256')}
def ww(cfg,args):
 c=cfg['tools'];env={**os.environ,'WW_BASE':c['base'],'PYTHONDONTWRITEBYTECODE':'1','TZ':'UTC'}
 for k in ('WARRIOR_PROFILE','WORKWARRIOR_BASE','TASKRC','TASKDATA','TIMEWARRIORDB'):env.pop(k,None)
 p=subprocess.run([*c['command'],'--profile',c['profile'],*args],capture_output=True,text=True,env=env,timeout=cfg.get('timeout',20))
 if p.returncode:raise ValueError('WW resource command failed: '+p.stderr[-400:]+p.stdout[-400:])
 return p.stdout

def mirror_resources(cfg,folder,projection,state):
 if 'tools' not in cfg:return
 d=projection['dispatch'];tag='abc_'+projection['dispatch_sha256'][:20];tools=cfg['tools'];profile=Path(tools['base'])/'profiles'/tools['profile'];journal=profile/'journals'/'research.txt'
 for task in projection['tasks']:
  key=tag+'_'+task.replace('-','_');existing=json.loads(ww(cfg,['task','rc.verbose=nothing','+'+key,'export']))
  if not existing:
   ww(cfg,['task','rc.confirmation=no','rc.verbose=nothing','add','Research '+d+' '+task+' ('+projection['mode']+')','project:make.research','+'+tag,'+'+key,'origin:'+projection['mode'],'dispatch:'+d,'taskkey:'+task])
   existing=json.loads(ww(cfg,['task','rc.verbose=nothing','+'+key,'export']))
  if len(existing)!=1:raise ValueError('Task mirror identity is ambiguous')
  identity=existing[0]['uuid'];state.setdefault('tasks',{})[task]=identity
  if task in projection['phases'] and existing[0]['status']=='pending':ww(cfg,['task','rc.confirmation=no','rc.verbose=nothing',identity,'done'])
 if projection['mode']=='live':
  events=projection['observations'];starts={e['data']['activity']:e for e in events if e['data']['kind']=='activity-started'};ends={e['data']['activity'] for e in events if e['data']['kind']=='activity-finished'};open_actions=[e for k,e in starts.items() if k not in ends]
  if len(open_actions)>1:raise ValueError('One timing profile cannot time concurrent source actions; use distinct actor profiles')
  current=json.loads(ww(cfg,['time','export']));active=[x for x in current if not x.get('end')]
  desired=('make:'+d+':'+open_actions[0]['data']['activity'].split(':')[-1]) if open_actions else None
  if active:
   tags=active[0].get('tags',[])
   if desired not in tags:
    if 'make-dispatch:'+d not in tags:raise ValueError('Refuse to stop another work item’s active timer')
    ww(cfg,['time','stop'])
    active=[]
  if desired and not active:ww(cfg,['time','start',desired,'make-dispatch:'+d,'make-task:'+open_actions[0]['data']['task']])
 # Sparse, meaningful summaries only. Reconciliation checks journal marker before repeating a write.
 for e in projection['observations']:
  if e['type'] not in ('make.checkpoint','make.closed'):continue
  marker='ABC_EVENT_'+e['data']['journal_event_sha256'];old=journal.read_text() if journal.exists() else ''
  if marker not in old:
   text=f"{d} {e['object']} {e['data'].get('after','checkpoint')}. Mode={projection['mode']}; occurred={e['occurred_at']}; recorded now. {marker}. Native evidence and approvals remain with MAKE."
   ww(cfg,['journal','write',text,'--project','make.research'])

def sync(run,cfg,mode,apply=False):
 projection=project_run(run,mode,actor=cfg.get("actor","agent:codex"))
 if mode=='simulation' and apply:raise ValueError('Simulation is an offline projection; never apply it to the real operational store')
 result={'dispatch':projection['dispatch'],'observations':len(projection['observations']),'head':projection['head'],'mode':mode,'applied':apply}
 if not apply:return result
 root=Path(run).resolve()/'telemetry';root.mkdir(exist_ok=True)
 lockroot=Path(cfg.get('coordination_root',str(root)));lockroot.mkdir(parents=True,exist_ok=True)
 with (lockroot/'.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX);f=root/'state.json';state=read(f) if f.exists() else {'mode':mode,'config_sha256':digest(cfg),'receipts':{}}
  if state['mode']!=mode or state['config_sha256']!=digest(cfg):raise ValueError('Telemetry mode/config changed; reconcile explicitly')
  if mode=='live' and projection['closed'] and not state.get('enrolled'):raise ValueError('Cannot enroll completed work as live execution')
  save(f,state)
  # Live ownership is bound to an actual previously delivered ABC/WW assignment.
  if mode=='live' and not state.get('attempt'):
   binding=read(Path(run).parent/'operations-binding.json')
   if binding['dispatch_sha256']!=projection['dispatch_sha256']:raise ValueError('Operational binding changed')
   obj=provider(cfg,{'command':'get','identity':binding['assignment']})
   receipt=effect(cfg,root,'start',{'assignment':pin(obj),'actor':cfg.get('actor','agent:codex'),'provider':cfg.get('provider','supervised-native-harness')},projection['dispatch']+':live-start')
   state.update(attempt=receipt['primary'],assignment=binding['assignment'],enrolled=True);save(f,state)
  for e in projection['observations']:
   key=e['source_event']
   if key in state['receipts']:continue
   receipt=effect(cfg,root,'observe',e,'observe:'+key);state['receipts'][key]=receipt['primary'];save(f,state)
  mirror_resources(cfg,root,projection,state)
  if mode=='live':
   obj=provider(cfg,{'command':'get','identity':state['attempt']})
   if obj['data']['state']=='active':
    if projection['closed']:
     report=Path(run)/'report.json';r=effect(cfg,root,'finish',{'attempt':pin(obj),'status':'succeeded','summary':'Sealed partial research return. Findings, digest, Join and publication remain separately reviewable.','artifacts':[{'name':'research-report','uri':report.resolve().as_uri(),'sha256':h.sha(report),'bytes':report.stat().st_size}],'usage':[{'unit':'search_queries','quantity':projection['usage']['queries'],'basis':'reported','source':'native harness declarations'},{'unit':'pages','quantity':projection['usage']['pages'],'basis':'reported','source':'native harness declarations'},{'unit':'seconds','quantity':projection['usage']['minutes']*60,'basis':'estimated','source':'estimated effort charges; timing export retained separately'}]},projection['dispatch']+':live-finish');state['return']=r['primary']
    else:effect(cfg,root,'heartbeat',{'attempt':pin(obj),'note':'Harness head '+projection['head']},projection['dispatch']+':heartbeat:'+projection['head'])
  state.update(head=projection['head'],last_synced_at=now());save(f,state);save(root/'projection.json',projection)
  pending=root/'pending.json'
  if pending.exists():pending.unlink()
 return {**result,'attempt':state.get('attempt'),'tasks':state.get('tasks',{})}

def report(cfg,out,*,apply=False):
 if not apply:return {'out':str(out),'applied':False}
 out=Path(out).resolve()
 if out.exists():raise ValueError('Use a new report output; preserve prior derivations')
 out.mkdir(parents=True)
 cutoff=now();results={}
 for name in ['burroughs','baldwin','frick','bundy','board','felt','grant','dey','cooper','hollerith','pacioli']:
  params={'as_of':cutoff};method={'baldwin':'source-snapshot-deltas/v1','frick':'source-state-transitions/v1','bundy':'source-activity-intervals/v1','board':'source-open-activities/v1'}.get(name)
  if method:params['method']=method
  value=provider(cfg,{'command':'lens','identity':name,'parameters':params});save(out/(name+'.json'),value);results[name]={'method':value['method'],'sha256':digest(value),'selected':value['meta']['selected_events']}
 save(out/'manifest.json',{'contract':'make-telemetry-report/v1','recorded_at':cutoff,'lenses':results,'limits':['Read derivations do not approve facts or alter recipes.','Observed intervals include waiting; estimated effort is a distinct measure.','Late imports do not become historical recorded knowledge.']})
 return {'out':str(out),'lenses':len(results),'applied':True}

def add_parser(nouns):
 p=nouns.add_parser('telemetry',help='Explicit WW observation/task/journal/timing bridge');v=p.add_subparsers(dest='telemetry_action',required=True)
 s=v.add_parser('sync');s.add_argument('run');s.add_argument('--mode',choices=['live','reconstructed','simulation'],required=True);s.add_argument('--connections',required=True)
 r=v.add_parser('report');r.add_argument('--connections',required=True);r.add_argument('--out',required=True)
 for x in v.choices.values():x.add_argument('--apply',action='store_true');x.set_defaults(func=command)
def command(args):
 try:
  cfg=read(args.connections)
  result=sync(args.run,cfg,args.mode,apply=args.apply) if args.telemetry_action=='sync' else report(cfg,args.out,apply=args.apply)
  print(json.dumps(result,indent=2));return 0
 except (ValueError,OSError,KeyError,subprocess.SubprocessError) as exc:print(json.dumps({'error':str(exc)}));return 2

def after_native_command(run):
 path=os.environ.get('NA_OPERATIONS_CONNECTION')
 if not path:return None
 try:return sync(run,read(path),'live',apply=True)
 except (ValueError,OSError,KeyError,subprocess.SubprocessError) as exc:
  # The source action already committed. Preserve a visible retry queue, never ask the caller to repeat research.
  save(Path(run)/'telemetry/pending.json',{'at':now(),'error':str(exc),'recovery':'news-researcher telemetry sync RUN --mode live --connections CONFIG --apply; do not repeat the source action'})
  return {'status':'pending-reconciliation','error':str(exc)}
