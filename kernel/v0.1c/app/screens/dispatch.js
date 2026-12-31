// Dispatch as a form. Loaded only when a station serves the app: it signs.
RENDER.dispatch=async function(node){
  const board=serviceBoard,hint=t=>{const p=el('p',t);p.className='hint';return p};
  const call=(op,body={})=>api('/api/assemble/call',{path:'/api/'+op,body:{board,...body}});
  const form=el('div'),result=hint(''),list=el('div'),head=boardField();
  const select=(title,values)=>{const s=document.createElement('select'),l=el('label',title);for(const [v,t] of values){const o=el('option',t);o.value=v;s.append(o)}l.append(s);form.append(l);return s};
  form.className='compose';node.replaceChildren(head,hint('Loading questions…'));
  try{
    const rows=(await api('/api/questions/list',{board})).questions||[];
    const texts=await Promise.all(rows.map(async q=>{const r=await api('/api/questions/read',{board,digest:q.digest});return (r.question||r).text||q.digest.slice(0,19)}));
    const textOf=new Map(rows.map((q,i)=>[q.digest,texts[i]]));
    const question=select('Question',rows.map((q,i)=>[q.digest,texts[i]]));
    const agent=select('To',[['claude','claude'],['codex','codex'],['muse','muse']]);
    const send=el('button','Dispatch');send.className='action';form.append(send,result);
    const draw=async()=>{const r=await call('dispatch/list');list.replaceChildren();
      if(!r.items){list.append(hint(r.reason||'Dispatches unavailable'));return}
      if(!r.items.length)list.append(hint('Nothing dispatched on '+board+' yet'));
      for(const d of r.items){const c=d.capture||{};list.append(el('p',`${d.position} · to ${d.agent} · ${d.status} · ${textOf.get(c.digest||c)||c.text||''}`))}};
    send.onclick=async()=>{send.disabled=true;result.textContent='Sending…';const q=rows.find(r=>r.digest===question.value);
      try{const r=await call('dispatch/assign',{capture_digest:q.digest,agent:agent.value,topic:q.topic||'stream',sensitivity:q.sensitivity||'private'});
        result.textContent=r.status==='accepted'?'Dispatched to '+agent.value:`${r.status} · ${r.reason||''}`;await draw()}
      catch(e){result.textContent=e.message}send.disabled=false};
    node.replaceChildren(head,rows.length?form:hint('No questions on '+board+' yet. Capture one under Questions.'),list);await draw();
  }catch(e){node.replaceChildren(head,hint(e.message))}
};
