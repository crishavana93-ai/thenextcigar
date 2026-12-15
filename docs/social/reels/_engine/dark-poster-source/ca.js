const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1600},deviceScaleFactor:2});
await p.goto('https://www.cigaraficionado.com/article/what-s-in-a-brand-name',{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(5000);
const txt=await p.evaluate(()=>document.body.innerText);require('fs').writeFileSync('shots/ca.txt',txt);
const r=await p.evaluate(()=>{const ps=[...document.querySelectorAll('p')];const hit=ps.filter(x=>/Wally Frank/.test(x.innerText));return hit.map(x=>{x.scrollIntoView();const r=x.getBoundingClientRect();return [x.innerText.slice(0,300),r.y+window.scrollY,r.height,r.x,r.width]})});
console.log(JSON.stringify(r,null,1));await b.close();})();
