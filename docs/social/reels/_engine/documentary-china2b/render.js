const { chromium } = require('playwright'); const fs=require('fs');
const TL=JSON.parse(fs.readFileSync('timeline.json'));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file:///tmp/claude-0/-home-claude/9e82aa2e-8e54-555f-ba5c-eec351929c28/scratchpad/china2b/overlay.html');await p.waitForTimeout(900);
await p.evaluate((o)=>{SHOTS=o.SHOTS;CH=o.CH;SRC=o.SRC;TOTAL=o.TOTAL;ENDT=o.ENDT;},TL);
for(let f=0;f<2511;f++){await p.evaluate((t)=>render(t),f/30);await p.screenshot({path:`ov/f${String(f).padStart(5,'0')}.png`,omitBackground:true});if(f%600==0)console.log('f',f);}
await b.close();})();