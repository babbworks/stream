const $=s=>document.querySelector(s);
const configs={hand:{limit:120},mixed:{limit:604800},handoffs:{limit:86400}};
let allActors=[],current=null,shown=100,requestId=0;
const number=n=>Number(n).toLocaleString();
function duration(n){const hours=Math.floor(n/3600),minutes=Math.floor(n%3600/60),seconds=n%60;if(hours)return `${number(n)} s (${hours}h ${minutes}m ${seconds}s)`;if(minutes)return `${number(n)} s (${minutes}m ${seconds}s)`;return `${number(n)} s`}
function time(t){return new Date(t*1000).toISOString().replace('T',' ').replace('.000Z',' UTC')}
function offset(t){return `${number(t-current.epoch)} s`}
function showStatus(message){$('#result-status').textContent=message}
async function load(resetActors=false){
 const dataset=$('#dataset').value,config=configs[dataset],start=Number($('#start').value),end=Number($('#end').value),actor=$('#actor').value;
 if(!Number.isInteger(start)||!Number.isInteger(end)||start<0||end<=start||end>config.limit){showStatus(`Choose a whole-second window between 0 and ${number(config.limit)}, with end after start.`);$('#result-content').hidden=true;return}
 const ticket=++requestId;shown=100;showStatus('Replaying the fixed log and calculating…');$('#result-content').hidden=true;
 const query=new URLSearchParams({dataset,start:String(start),end:String(end)});if(actor)query.set('actor',actor);
 try{const response=await fetch('/api/bundy?'+query,{cache:'no-store'});if(!response.ok)throw Error('The projection could not calculate this selection (HTTP '+response.status+').');const result=await response.json();if(ticket!==requestId)return;current=result;
  if(resetActors){allActors=[...new Set([...result.intervals,...result.open_spans].map(x=>x.actor))].sort();$('#actor').innerHTML='<option value="">All actors</option>';for(const a of allActors){const option=document.createElement('option');option.value=a;option.textContent=a;$('#actor').append(option)}}
  render();showStatus('');$('#result-content').hidden=false;
 }catch(error){if(ticket===requestId)showStatus(error.message)}
}
function render(){
 $('#run-time').textContent=duration(current.run_time);$('#actor-time').textContent=duration(current.actor_time);$('#wall').textContent=duration(current.wall_coverage);$('#peak').textContent=number(current.peak_concurrency);$('#open-count').textContent=number(current.open_spans.length);
 const rows=[...current.intervals.map(x=>({...x,status:'Completed'})),...current.open_spans.map(x=>({...x,status:'Open'}))].sort((a,b)=>a.start-b.start||a.begin-b.begin);
 const omitted=current.excluded.length;$('#excluded').textContent=omitted?`${omitted} item(s) excluded because the experiment could not derive an eligible interval. See calculation basis for details.`:'No items were excluded by this projection.';
 $('#basis').textContent=JSON.stringify({basis:current.basis,excluded:current.excluded},null,2);
 renderTimeline(rows);renderTable(rows);
}
function renderTimeline(rows){
 const root=$('#timeline');root.replaceChildren();const lo=current.basis.window[0],hi=current.basis.window[1],span=hi-lo;
 if(!rows.length){const p=document.createElement('p');p.className='timeline-empty';p.textContent='No intervals or open spans match this window and actor.';root.append(p);return}
 const axis=document.createElement('div');axis.className='timeline-axis';for(const t of [lo,Math.floor((lo+hi)/2),hi]){const s=document.createElement('span');s.textContent=offset(t);axis.append(s)}root.append(axis);
 const byActor=new Map();for(const row of rows){if(!byActor.has(row.actor))byActor.set(row.actor,[]);byActor.get(row.actor).push(row)}
 for(const [actor,intervals] of byActor){const line=document.createElement('div');line.className='timeline-row';const name=document.createElement('span');name.className='timeline-name';name.title=actor;name.textContent=actor;const track=document.createElement('div');track.className='track';
  for(const x of intervals){const start=Math.max(lo,x.start),end=Math.min(hi,x.status==='Open'?current.basis.evaluation:x.finish);if(end<=start)continue;const bar=document.createElement('button');bar.type='button';bar.className='bar'+(x.status==='Open'?' open':'');bar.style.left=`${(start-lo)/span*100}%`;bar.style.width=`${(end-start)/span*100}%`;const label=`${actor}: ${x.status.toLowerCase()}, position ${x.begin}${x.end?' to '+x.end:''}`;bar.title=label;bar.setAttribute('aria-label',label);bar.onclick=()=>focusRow(x.begin,rows);track.append(bar)}line.append(name,track);root.append(line)}
}
function renderTable(rows){const tbody=$('#evidence');tbody.replaceChildren();for(const x of rows.slice(0,shown)){const tr=document.createElement('tr');tr.id=`position-${x.begin}`;const values=[x.actor,x.subject,x.status,`${time(x.start)} (${offset(x.start)})`,x.status==='Open'?`as of ${time(current.basis.evaluation)}`:`${time(x.finish)} (${offset(x.finish)})`,x.status==='Open'?duration(x.age)+' age':duration(x.finish-x.start),`${x.begin} → ${x.end??'open'}`];values.forEach((v,i)=>{const td=document.createElement('td');td.textContent=v;if(i===2)td.className=x.status==='Open'?'status-open':'status-completed';tr.append(td)});tbody.append(tr)}$('#row-count').textContent=`${number(rows.length)} matching interval${rows.length===1?'':'s'}`;$('#more').hidden=shown>=rows.length;$('#more').onclick=()=>{shown+=100;renderTable(rows)}}
function focusRow(begin,rows){const i=rows.findIndex(x=>x.begin===begin);if(i>=shown){shown=Math.ceil((i+1)/100)*100;renderTable(rows)}const row=document.getElementById(`position-${begin}`);if(row){row.scrollIntoView({behavior:'smooth',block:'center'});row.classList.add('highlight');setTimeout(()=>row.classList.remove('highlight'),2500)}}
$('#filters').addEventListener('submit',e=>{e.preventDefault();load(false)});
$('#dataset').addEventListener('change',()=>{const limit=configs[$('#dataset').value].limit;$('#start').value=0;$('#end').value=limit;$('#start').max=limit-1;$('#end').max=limit;$('#actor').innerHTML='<option value="">All actors</option>';load(true)});
$('#reset').onclick=()=>{const limit=configs[$('#dataset').value].limit;$('#start').value=0;$('#end').value=limit;$('#actor').value='';load(false)};
load(true);
