const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:1400},deviceScaleFactor:2});
for(const s of ['72292496','72249663']){
 await p.goto('https://tsdr.uspto.gov/statusview/sn'+s,{waitUntil:'networkidle',timeout:60000}).catch(()=>{});await p.waitForTimeout(1500);
 const rows=await p.evaluate(()=>{const out=[];document.querySelectorAll('.row, tr, div').forEach(e=>{const t=e.innerText||'';if(t.length<140&&/(Registration Date:|Registrant:|Owner Name:|Status Descriptor:|US Registration Number:)/.test(t)&&e.children.length<6){const r=e.getBoundingClientRect();out.push([t.replace(/\s+/g,' ').trim(),Math.round(r.x),Math.round(r.y+scrollY),Math.round(r.width),Math.round(r.height)])}});return out});
 console.log(s,JSON.stringify(rows.slice(0,25)));
 await p.screenshot({path:`shots/tsdr_${s}_full.png`,fullPage:true});
}
await b.close();})();
