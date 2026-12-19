/* Test compact fact modes independently of browser and network. */
'use strict';
const fs=require('fs'), vm=require('vm'), assert=require('assert');
const html=fs.readFileSync('kernel/v0.1c/app/index.html','utf8');
const start=html.indexOf('function stringValue('),end=html.indexOf('function renderEntries()',start);
assert(start>=0&&end>start);
class Element{constructor(){this.children=[]}append(...items){this.children.push(...items)}replaceChildren(...items){this.children=items}setAttribute(){}}
const el=(tag,text)=>Object.assign(new Element(),{textContent:text}), piece=(text,title,entry,value,cls)=>({text,title,value,cls,children:[],setAttribute(){},append(...items){this.children.push(...items)}});
const ctx={el,piece,mode:'plain'};vm.createContext(ctx);vm.runInContext(html.slice(start,end),ctx);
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
const index=new Element();ctx.$=id=>id==='feature-index'?index:null;ctx.currentData={entries:[{position:2,verdict:{accepted:true}},{position:8,verdict:{accepted:false}}],view:[{...fact,pos:2},{...fact,pos:8,c:98,relation:'is',phase:'sample'}]};ctx.renderIndex();assert(index.children.some(x=>x.textContent==='◇ pending 1'));assert(index.children.some(x=>x.textContent==='× refused 1'));assert(index.children.some(x=>x.textContent==='∎ resource bit 1'));
console.log('Human, stamp, plain, slots, portrait and interlaced treatments retain decoded values');
/* Replay-derived values must reach the page as text, never through innerHTML. */
{const src=fs.readFileSync('kernel/v0.1c/app/index.html','utf8');
 const bad=[...src.matchAll(/innerHTML\s*=\s*`([^`]*)`/g)].filter(m=>m[1].includes('${'));
 assert.equal(bad.length,0,'innerHTML template interpolates a value');
 assert(!/innerHTML\s*=\s*[^`\s]/.test(src),'innerHTML assigned from a non-literal');
 console.log('No interpolated innerHTML');}
