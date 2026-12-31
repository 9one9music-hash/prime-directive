/* Run with Node.js, no dependencies. Tests the actual inline engine via a minimal DOM stub. */
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict'), path=require('node:path');
const html=fs.readFileSync(path.join(__dirname,'prime_directive_oracle.html'),'utf8');
const script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
function elem(){return {children:[],textContent:'',appendChild(x){this.children.push(x)},set innerHTML(v){this._html=v;this.children=[]},get innerHTML(){return this._html||''},style:{},classList:{add(){},remove(){},toggle(){}},addEventListener(){},setAttribute(){},getContext(){return {}},click(){}};}
const elements={};const data={};
const math=Object.create(Math);
const context={console,Math:math,document:{documentElement:{outerHTML:html},getElementById:id=>elements[id]??=elem(),createElement:()=>elem()},window:{addEventListener(){},matchMedia(){return{matches:true}}},localStorage:{getItem:k=>data[k],setItem:(k,v)=>data[k]=v,removeItem:k=>delete data[k]},setTimeout:()=>0,clearTimeout(){},Date,JSON,Set,Blob,URL};
context.globalThis=context;
const injected=script.replace(/\}\)\(\);\s*$/, 'globalThis.oracleTest={PRIMES_DECK,TRANSCENDENCE_CARD,computeReptend,computeMidy,castOracle,rollD8Genesis,setMode:m=>{currentMode=m},setAudio:s=>{audioEnabled=s}}; })();');
vm.runInNewContext(injected,context);
const O=context.oracleTest;O.setAudio(false);
const expected=[7,17,19,23,29,47,59,61,97,109,113,131,149,167,179,181,193,223,229,233];
assert.deepEqual(Array.from(O.PRIMES_DECK,x=>x.p),expected);
function prime(n){return n>1&&Array.from({length:Math.floor(Math.sqrt(n))-1},(_,i)=>i+2).every(d=>n%d!==0);}
assert.deepEqual(Array.from({length:232},(_,i)=>i+2).filter(p=>p!==2&&p!==5&&prime(p)&&O.computeReptend(p).length===p-1),expected);
for(const p of [...expected,257]){let d=O.computeReptend(p);assert.equal(d.length,p-1);assert(O.computeMidy(d).valid);}
assert.equal(O.computeReptend(239).length,7);
const getFace=(n,max=20)=>(n-.5)/max;
function roll(vals){let i=0;math.random=()=>vals[i++]??.01;O.castOracle();}
for(let a=1;a<=20;a++)for(let b=1;b<=20;b++){
 roll([getFace(a),getFace(b),.1,.25,.35]);
 assert.equal(elements['die-title-a'].textContent,O.PRIMES_DECK[a-1].name);
 assert.equal(elements['die-title-b'].textContent,O.PRIMES_DECK[b-1].name);
}
roll([getFace(1),getFace(2)]);
roll([getFace(17),getFace(17),getFace(3)]);assert.equal(elements['cards-grid'].children.length,3);
roll([getFace(17),getFace(17),getFace(3),getFace(4),getFace(5)]);assert.equal(elements['cards-grid'].children.length,5);assert.match(elements['convergence-banner'].textContent,/UAP encounter/);
roll([getFace(17),getFace(17),getFace(3),getFace(4),getFace(5)]);assert.equal(elements['cards-grid'].children.length,6);assert.match(elements['cards-grid'].children[5].innerHTML,/257 · Transcendence/);
roll([getFace(17),getFace(17),getFace(3)]);assert.equal(elements['cards-grid'].children.length,3);
O.setMode('d8');roll([getFace(8,8),getFace(2,8),getFace(8,8),getFace(8,8),getFace(7,8)]);
assert.equal(elements['die-title-a'].textContent,'Equality');assert.equal(elements['die-title-b'].textContent,'Love');assert.match(elements['reroll-banner'].textContent,/Genesis trigger ×2/);
const log=JSON.parse(data.prime_directive_oracle_v2_1_log);assert.equal(log.length,100);assert.equal(log[0].mode,'2xD8');assert(log.some(e=>e.transcendence));
assert(!/<(?:script|link|img)\b[^>]+(?:src|href)=["']https?:/i.test(html));
console.log('PASS: all 20 prime periods/Midy; 257; 400 ordered D20 pairings, doubles and UAP/Transcendence; two Genesis reroll chains; history persistence and cap; no external asset URLs. DOM stub, not a real browser.');
