/* Test compact fact modes independently of browser and network. */
'use strict';
const fs=require('fs'), vm=require('vm'), assert=require('assert');
const html=fs.readFileSync('kernel/v0.1c/app/index.html','utf8');
const start=html.indexOf('function stringValue('),end=html.indexOf('function renderEntries()',start);
assert(start>=0&&end>start);
class Element{constructor(){this.children=[]}append(...items){this.children.push(...items)}replaceChildren(...items){this.children=items}setAttribute(){}}
const el=(tag,text)=>Object.assign(new Element(),{textContent:text}), piece=(text,title,entry,value,cls)=>({text,title,value,cls,children:[],setAttribute(){},append(...items){this.children.push(...items)}});
const ctx={el,piece,mode:'plain',document:{addEventListener(){},querySelectorAll:()=>[],body:{},activeElement:null},MutationObserver:class{observe(){}},history:{replaceState(){}},location:{hash:''},URLSearchParams};vm.createContext(ctx);vm.runInContext(html.slice(start,end),ctx);
const entry={position:2},raw={slots:{s:{reg:13},m:{int:42}},extras:{rec:{reg:14}}};
const fact={c:22,relation:'to',phase:'instant',s:'boundary:r13',m:'42',rec:'principal:r14'};
let line=ctx.renderFact(entry,fact,raw);
assert.equal(line.children[0].text,'to instant');assert.equal(line.children[1].text,'S:boundary:r13');assert.equal(line.children[2].text,'M:42');assert.equal(line.children[3].text,'⊛principal:r14');
ctx.mode='slots';line=ctx.renderFact(entry,fact,raw);assert.equal(line.children[0].text,'F0 S0 M1 O0 R:to D0 · instant');
ctx.mode='portrait';line=ctx.renderFact(entry,fact,raw);assert.equal(line.children[0].text,'⠖');assert.equal(line.children[0].value.cell,22);assert.match(line.children[0].value.note,/not the complete encoded entry/);
ctx.mode='raised';line=ctx.renderFact(entry,fact,raw);assert.equal(line.children[0].text,'→');assert.equal(line.children[0].children[0].textContent,'◇');assert.deepEqual(JSON.parse(JSON.stringify(line.children[0].value.active_axes)),[{axis:'M',mark:'◇'}]);
ctx.mode='layered';line=ctx.renderFact(entry,fact,raw);assert.match(line.children[0].cls,/layered/);
ctx.mode='human';line=ctx.renderFact(entry,fact,raw);assert.match(line.children[0].textContent,/Pending movement/);assert.equal(line.children[1].text,'ᵐ42');assert.equal(line.children[4].text,'ˢboundary:r13');
ctx.mode='stamp';line=ctx.renderFact(entry,fact,raw);assert.equal(line.children[0].text,'⠖→◇?');assert.match(line.children[0].value.note,/not classify/);
const refused={position:8,verdict:{accepted:false,code:500}};assert.match(ctx.humanReading(refused,{...fact,c:98,relation:'is',phase:'sample'},raw),/^Refused · Reported/);
const stamp=ctx.stampParts(refused,{...fact,c:98,relation:'is'});assert.deepEqual(Array.from(stamp,x=>x.name),['coordinate 98','is','reported bit','resource bit','refused']);assert.equal(stamp.at(-1).glyph,'×');assert(!ctx.humanReading(entry,fact,raw).includes('money'));
const index=new Element();ctx.$=id=>id==='feature-index'?index:null;ctx.currentData={entries:[{position:2,verdict:{accepted:true}},{position:8,verdict:{accepted:false,code:500}}],view:[{...fact,pos:2},{...fact,pos:8,c:98,relation:'is',phase:'sample'}]};ctx.renderIndex();
const chips=index.children.flatMap(row=>row.children.map(x=>x.textContent));assert(chips.includes('◇ pending 1'));assert(chips.includes('× refused 1'));assert(chips.includes('∎ resource bit 1'));assert(chips.includes('refused 500 1'),'verdict chips');
/* include and exclude change the rows and the counts */
vm.runInContext('this.testLogDims = logDims; this.testFstate = fstate',ctx);
const dims=ctx.testLogDims(),entries=ctx.currentData.entries;ctx.testFstate.log={verdict:{'refused 500':'in'}};assert.deepEqual(entries.filter(e=>ctx.passes(e,dims,'log')).map(e=>e.position),[8]);ctx.testFstate.log={verdict:{'refused 500':'out'}};assert.deepEqual(entries.filter(e=>ctx.passes(e,dims,'log')).map(e=>e.position),[2]);ctx.testFstate.log={};assert.equal(entries.filter(e=>ctx.passes(e,dims,'log')).length,2);
console.log('Index is an include/exclude filter with live counts');
/* Replay-derived values must reach the page as text, never through innerHTML. */
{const src=fs.readFileSync('kernel/v0.1c/app/index.html','utf8');
 const bad=[...src.matchAll(/innerHTML\s*=\s*`([^`]*)`/g)].filter(m=>m[1].includes('${'));
 assert.equal(bad.length,0,'innerHTML template interpolates a value');
 assert(!/innerHTML\s*=\s*[^`\s]/.test(src),'innerHTML assigned from a non-literal');
 console.log('No interpolated innerHTML');}

/* Board header line: one derived line, every field available in the expansion. */
{const st={board:'babb-work',acts:5,refusals:1,questions:2,notes:1,verify:{ok:true,head:'sha256:abcdef0123456789abcdef'},authentication:{'label-only':4,'unverified-import':1},declared_kinds:['facet-assertion','note'],cas_orphans:[]};
 const nat={owner:'morgen',members:['morgen','ada'],purpose:'work',horizon:'2027',pace:'weekly'};
 const line=ctx.boardLineText(st,nat);
 for(const part of ['babb-work','chain ok','5 acts','1 refusals','2 questions','1 notes','owner morgen','2 members','purpose work','horizon 2027','pace weekly','2 kinds'])assert(line.includes(part),part);
 assert(line.startsWith('derived · '),'the derived label must survive truncation');assert(!line.includes('\n'));
 const broken=ctx.boardLineText({...st,verify:{ok:false,head:null}},null);assert(broken.includes('chain BROKEN')&&broken.includes('owner —'));
 const names=ctx.boardFields(st,nat).map(x=>x[0]);for(const n of ['Chain','Owner','Members','Declared kinds','Authentication'])assert(names.includes(n),n);
 console.log('Board header folds every field and flags a broken chain');}

/* A registry declaration is not an app provider connection. */
{const missing=ctx.serviceStatus('publishing');assert.match(missing,/unmapped/);
 vm.runInContext(`serviceDeclarations={'service/dispatch':{status:'available',operations:[{name:'assign',status:'available',bridge:'bridge/dispatch-assign/1'}],notes:'reported'}}`,ctx);
 const declared=ctx.serviceStatus('dispatch');assert.match(declared,/App connection: unmapped/);vm.runInContext('providerConfigured=true',ctx);const connected=ctx.serviceStatus('dispatch');assert.match(connected,/App connection: partial/);assert.match(connected,/provider declaration: available/);assert.match(connected,/bridge\/dispatch-assign\/1/);
 const seam=new Element();ctx.renderServiceSeam(seam,'dispatch');assert.match(seam.children[0].textContent,/not connected/);assert.match(seam.children[1].textContent,/Configure the Assemble provider/);
 console.log('Declared service does not imply a connected app');}
