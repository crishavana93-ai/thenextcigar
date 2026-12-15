const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1400},deviceScaleFactor:2});
async function box(txt){return await p.evaluate((txt)=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){if(n.textContent.includes(txt)){const r=n.parentElement.getBoundingClientRect();return {x:r.x,y:r.y+window.scrollY,w:r.width,h:r.height}}}return null},txt)}
await p.goto('https://tsdr.uspto.gov/statusview/sn73047485',{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(2500);
for(const t of ['Application Filing Date','The registration has been renewed','AUSA PREMIUM','FOURTH RENEWAL','ROMEO Y JULIETA']){console.log('status',t,JSON.stringify(await box(t)))}
await p.goto('https://tsdr.uspto.gov/assignments/sn73047485',{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(2500);
for(const t of ['LANKERING','RAMIREZ, ESTHER','Jun. 23, 1977','Apr. 01, 1977','AUSA PREMIUM']){console.log('assign',t,JSON.stringify(await box(t)))}
await b.close();})();
