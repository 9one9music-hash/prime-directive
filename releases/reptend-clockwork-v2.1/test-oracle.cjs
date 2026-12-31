/* Optional development test: node test-oracle.cjs, with Playwright installed. */
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL}=require('node:url');
const fs=require('node:fs');
const primes=[7,17,19,23,29,47,59,61,97,109,113,131,149,167,179,181,193,223,229,233];
const names=['Empathy','Equality','Compassion','Gratitude','Wu Wei','Satori','Love','Harmony','Infinity','Unity','Awareness','Curiosity','Discovery','Creativity','Wisdom','Responsibility','Stewardship','Transformation','Co-Creation','Renewal'];
const isPrime=n=>n>1&&Array.from({length:Math.floor(Math.sqrt(n))-1},(_,i)=>i+2).every(d=>n%d!==0);
function exact(p){let rem=1, d='',seen=new Set();while(rem&&!seen.has(rem)){seen.add(rem);d+=Math.floor(rem*10/p);rem=rem*10%p;}return d;}
assert.deepEqual(Array.from({length:232},(_,i)=>i+2).filter(n=>isPrime(n)&&n!==2&&n!==5&&exact(n).length===n-1),primes);
for(const p of [...primes,257]){const d=exact(p);assert.equal(d.length,p-1);assert([...d.slice(0,d.length/2)].every((v,i)=>+v + +d[i+d.length/2]===9));}
assert.equal(exact(239).length,7);
(async()=>{
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROMIUM_PATH||'/usr/bin/chromium',args:['--no-sandbox']});
const context=await browser.newContext({offline:true,viewport:{width:390,height:844},reducedMotion:'reduce',acceptDownloads:true});
const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
const external=[];page.on('request',r=>{if(/^https?:/.test(r.url()))external.push(r.url());});
await page.goto(pathToFileURL(path.join(__dirname,'prime_directive_oracle.html')).href);
await page.locator('#audio-toggle').click(); // mute
async function roll(vals){await page.evaluate(values=>{let i=0;Math.random=()=>values[i++]??0.01;},vals);await page.locator('#roll-btn').click();}
const face=(n,max=20)=>(n-.5)/max;
for(let i=0;i<20;i++){
 await roll([face(i+1),face((i+1)%20+1)]);
 assert.match(await page.locator('#die-title-a').textContent(),new RegExp(names[i]));
 assert.match(await page.locator('#die-sub-a').textContent(),new RegExp('p = '+primes[i]+' ·'));
 assert.equal(await page.locator('.midy-pass').count(),2);
}
await roll([face(17),face(17),face(3)]);
assert.equal(await page.locator('.prime-card').count(),3);
assert.match(await page.locator('#convergence-banner').textContent(),/Golden bonus D20/);
await roll([face(17),face(17),face(3),face(4),face(5)]);
assert.equal(await page.locator('.prime-card').count(),5);
assert.match(await page.locator('#convergence-banner').textContent(),/UAP encounter/);
await roll([face(17),face(17),face(3),face(4),face(5)]);
assert.equal(await page.locator('.prime-card').count(),6);
assert.match(await page.locator('.prime-card').last().textContent(),/257 · Transcendence/);
assert.equal(await page.locator('.midy-pass').count(),6);
await roll([face(17),face(17),face(3)]);
assert.equal(await page.locator('.prime-card').count(),3);
await page.locator('#mode-d8').click();
await roll([face(8,8),face(2,8),face(8,8),face(8,8),face(7,8)]);
assert.equal(await page.locator('#die-title-a').textContent(),'Equality');
assert.equal(await page.locator('#die-title-b').textContent(),'Love');
assert.match(await page.locator('#reroll-banner').textContent(),/Genesis trigger ×2/);
const dlPromise=page.waitForEvent('download');await page.locator('#export-log-btn').click();const dl=await dlPromise;
const log=JSON.parse(fs.readFileSync(await dl.path(),'utf8'));assert.equal(log[0].mode,'2xD8');assert(log.some(x=>x.transcendence));
const htmlPromise=page.waitForEvent('download');await page.locator('#download-html-btn').click();const html=await htmlPromise;const source=fs.readFileSync(await html.path(),'utf8');assert(source.includes('Copyright (c) 2026 Sydardta'));assert(!source.includes('2xD8 · [2, 7]'));
assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),true);
assert.deepEqual(errors,[]);assert.deepEqual(external,[]);
await page.screenshot({path:'/workspace/scratch/ac4d56698079/oracle-mobile-test.png',fullPage:false});
await page.locator('#clear-log-btn').click();assert.equal(await page.locator('#log-count').textContent(),'0');
await browser.close();console.log('PASS: canonical 20 primes, 257, Midy, 20 mappings, doubles/UAP/transcendence, D8 rerolls, JSON and clean HTML downloads, clear, mobile width, offline/no network/no page errors.');
})().catch(e=>{console.error(e);process.exit(1)});
