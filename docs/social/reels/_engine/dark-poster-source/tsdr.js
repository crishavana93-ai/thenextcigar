const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:1400},deviceScaleFactor:2});
for(const [u,n] of [['https://tsdr.uspto.gov/statusview/sn73047485','status'],['https://tsdr.uspto.gov/assignments/sn73047485','assign']]){
 try{await p.goto(u,{waitUntil:'networkidle',timeout:60000});await p.waitForTimeout(3000);
 await p.screenshot({path:`shots/${n}_full.png`,fullPage:true});
 require('fs').writeFileSync(`shots/${n}.txt`,await p.evaluate(()=>document.body.innerText));console.log(n,'ok');}catch(e){console.log(n,'ERR',e.message)}}
await b.close();})();
