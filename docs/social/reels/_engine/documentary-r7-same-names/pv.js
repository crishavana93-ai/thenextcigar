const { chromium } = require('playwright'); const fs=require('fs');
const TL=JSON.parse(fs.readFileSync('timeline.json'));
const ts=process.argv.slice(2).map(Number);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/overlay.html');await p.waitForTimeout(900);
await p.evaluate((o)=>{SHOTS=o.SHOTS;CH=o.CH;SRC=o.SRC;TOTAL=o.TOTAL;ENDT=o.ENDT;},TL);
for(const t of ts){await p.evaluate((t)=>render(t),t);await p.screenshot({path:`pv/t${t.toFixed(1)}.png`});}
await b.close();})();
