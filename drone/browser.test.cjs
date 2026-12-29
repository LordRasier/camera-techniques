const assert=require('node:assert/strict'),{chromium}=require('playwright'),{pathToFileURL}=require('url'),path=require('path'),fs=require('fs');
async function check(){
 const url=path.resolve(__dirname,'../demo/overlook.html');assert.ok(fs.existsSync(url),'Missing drone lab');
 const browser=await chromium.launch({channel:'chrome',args:['--enable-unsafe-swiftshader']});
 try{
 const p=await browser.newPage({offline:true,reducedMotion:'reduce',viewport:{width:1344,height:864}});
 const issues=[];p.on('pageerror',e=>issues.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))issues.push(r.url())});
 await p.goto(pathToFileURL(url).href);await p.waitForFunction(()=>window.overlook?.ready,null,{timeout:8000});
 for(const id of [37,38]){
 await p.click('[data-id="'+id+'"]');
 for(let t of [.12,1.45,2.26,3.04,4.75,5.94,6.84,7.96,9.55,10.82,11.77,13.85]){
 const a=await p.evaluate(t=>{overlook.seek(t);return overlook.pose()},t);
 const b=require('./motion.cjs').frame(t,id).view;
 assert.ok(Math.hypot(...b.p.map((x,k)=>a.p[k]-x))<.0001,id+' '+t)
 }}
 await p.click('[data-mode="sky"]');await p.click('[data-mode="eyes"]');
 await p.waitForFunction(()=>overlook.pose().heroAlpha<.001,null,{timeout:8000});
 await p.click('[data-mode="sky"]');await p.waitForFunction(()=>overlook.pose().droneAlpha<.001,null,{timeout:8000});
 await p.click('[data-mode="auto"]');
 for(const size of [[390,844],[1430,790]]){await p.setViewportSize({width:size[0],height:size[1]});assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth+1))}
 assert.deepEqual(issues,[]);console.log('PASS 24 exact camera poses, live override, rapid re-entry, responsive offline browser')
 }finally{await browser.close()}
}
async function gallery(){
 const browser=await chromium.launch({channel:'chrome'});
 try{
 const p=await browser.newPage({offline:true,reducedMotion:'reduce',viewport:{width:1536,height:850}});
 const issues=[];p.on('pageerror',e=>issues.push(e.message));p.on('request',r=>{if(/^https?:/.test(r.url()))issues.push(r.url())});
 await p.goto(pathToFileURL(path.resolve(__dirname,'../demo/index.html')).href);
 assert.equal(await p.locator('#list button').count(),38);
 await p.click('#item37');await p.click('#compare');
 await p.waitForFunction(()=>document.querySelector('#a').readyState>1&&document.querySelector('#b').readyState>1);
 assert.equal(await p.inputValue('#other'),'38');
 const go=async x=>{await p.evaluate(x=>{let r=document.getElementById('seek');r.value=x;r.dispatchEvent(new Event('input'))},x);await p.waitForFunction(()=>[...document.querySelectorAll('video')].every(v=>!v.seeking&&v.readyState>=2))};
 await go(3.15);await go(12.5);
 assert.ok((await p.locator('video').evaluateAll(v=>v.map(o=>o.currentTime))).every(t=>Math.abs(t-12.5)<.02));
 await p.selectOption('#other','5');await go(7.5);
 assert.ok(await p.evaluate(()=>Math.abs(document.querySelector('#b').currentTime-3)<.02));
 await p.click('#compare');await p.click('#item38');await p.click('#next');
 assert.equal(await p.getAttribute('#a','data-id'),'1');assert.deepEqual(issues,[]);
 console.log('PASS offline player, studies 37/38, dual seek, mixed lengths, wrap');
 }finally{await browser.close()}
}
check().then(gallery).catch(e=>{console.error(e);process.exitCode=1});
