// The station's top navigation: a board switcher and sections, in place of the
// one Writer menu and the log picker.
(()=>{
  const menus=document.querySelector('.top .menus');
  for(const id of ['writer-menu','log-menu','active-name']){const n=$(id);if(n)n.hidden=true}
  const style=el('style','.menu[hidden],#active-name[hidden]{display:none}.menu-body button[disabled]{opacity:.45;cursor:default}');document.head.append(style);
  // [label, screen id, or null while it is not built]
  const SECTIONS=[
    ['Log',[['Entries','writer'],['Notes','logger'],['Filing','filing'],['Publishing','publishing'],['Tracking','tracking']]],
    ['Work',[['Questions','questions'],['Question bank',null],['Services',null],['Contracts',null],['Dispatch','dispatch'],['Returns','returns'],['Review','review']]],
    ['Jobs',[['All jobs',null],['New job',null],['Assignments',null],['Time',null],['Money',null]]],
    ['Records',[['People, places, things',null],['Profile types',null],['Participants and routing',null]]],
    ['Devices',[['Paired devices',null],['What each shows',null],['Sync',null]]],
    ['⋯',[['Registry','registry'],['All logs and discovery','boards']]]];
  const menu=(title)=>{const d=document.createElement('details');d.className='menu';const s=document.createElement('summary');s.textContent=title;const body=el('div');body.className='menu-body';d.append(s,body);d.addEventListener('toggle',()=>{if(d.open)for(const o of menus.querySelectorAll('details.menu'))if(o!==d)o.open=false});menus.append(d);return[d,s,body]};
  const [boardMenu,boardName,boardBody]=menu('Board');
  const name=()=>boardName.textContent=serviceBoard+' ▾';
  boardMenu.addEventListener('toggle',async()=>{if(!boardMenu.open)return;boardBody.replaceChildren(el('p','Loading…'));try{boardBody.replaceChildren(...boardButtons(await boardTree(),()=>boardMenu.open=false))}catch(e){boardBody.replaceChildren(el('p',e.message))}});
  window.addEventListener('boardchange',name);
  const item=(body,label,id,owner)=>{const b=el('button',label);b.type='button';if(id){b.dataset.writerTab=id;b.onclick=()=>{owner.open=false;setTab(id)}}else{b.disabled=true;b.title='Not built yet'}body.append(b)};
  const home=el('button','Home');home.type='button';home.className='action';home.dataset.writerTab='home';home.onclick=()=>setTab('home');menus.append(home);
  for(const [title,items] of SECTIONS){const [d,,body]=menu(title);for(const [label,id] of items)item(body,label,id,d)}
  name();
  // open on Home unless the address already says where
  const at=new URLSearchParams(location.hash.slice(1));
  if(at.get('t'))readHash(),name(),renderEntries();else setTab('home');
})();
