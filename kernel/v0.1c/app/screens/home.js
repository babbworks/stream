// Home: every board and sub-board, and what waits for the owner.
SERVICE_LABELS.home='Home';
{const status=serviceStatus;serviceStatus=id=>id==='home'?'Derived from the logs · grants nothing':status(id)}
async function chooseBoard(name){await api('/api/station/board',{board:name});serviceBoard=name;writeHash();window.dispatchEvent(new Event('boardchange'));renderEntries()}
async function boardTree(){
  const rows=(await api('/api/writer/boards/tree',{})).boards||[],known=new Set(rows.map(r=>r.board)),out=[];
  const under=(parent,depth)=>{for(const r of rows)if((known.has(r.parent)?r.parent:null)===parent){out.push({...r,depth});under(r.board,depth+1)}};
  under(null,0);return out;
}
function boardButtons(rows,done){return rows.map(r=>{const b=el('button',`${r.board===serviceBoard?'● ':'○ '}${r.board}${r.parent&&r.log===r.board?' · own log':''}`);b.type='button';b.className='action';b.style.cssText=`display:block;margin-left:${r.depth*1.4}rem`;b.onclick=()=>{done?.();chooseBoard(r.board)};return b})}
RENDER.home=async function(node){
  const hint=t=>{const p=el('p',t);p.className='hint';return p};
  node.replaceChildren(hint('Loading boards…'));
  try{
    const rows=await boardTree();
    const waiting=(await api('/api/writer/boards/awaiting',{})).boards||[];
    const items=waiting.flatMap(b=>(b.items||[]).map(i=>[b.name,i]));
    node.replaceChildren(el('h3','Boards'),...boardButtons(rows),el('h3','Awaiting me'),
      ...(items.length?items.map(([name])=>{const b=el('button',`A return waits for review on ${name}`);b.className='action';b.style.display='block';b.onclick=async()=>{await chooseBoard(name);setTab('review')};return b}):[hint('Nothing is waiting for your review.')]));
  }catch(e){node.replaceChildren(hint(e.message))}
};
