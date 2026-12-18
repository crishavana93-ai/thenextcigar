const { chromium } = require('playwright'); const fs=require('fs');
const V=process.argv[2], F0=+process.argv[3], F1=+process.argv[4], FPS=30;
const TL=JSON.parse(fs.readFileSync('timeline_'+V+'.json'));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/overlayA_'+V.toLowerCase()+'.html');
await p.addStyleTag({content:'body{background:#0B0A09 !important}'});await p.waitForTimeout(900);
await p.evaluate((o)=>{SHOTS=o.SHOTS;CH=o.CH;SRC=o.SRC;TOTAL=o.TOTAL;ENDT=o.ENDT;},TL);
const dir='ov_'+V.toLowerCase();
for(let f=F0;f<F1;f++){await p.evaluate((t)=>render(t),f/FPS);await p.screenshot({path:dir+`/f${String(f).padStart(5,'0')}.png`});if(f%300==0)console.log(V,'f',f);}
await b.close();})();
