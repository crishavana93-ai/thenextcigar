const { chromium } = require('playwright'); const fs=require('fs');
const TL=JSON.parse(fs.readFileSync('timeline.json'));
const F0=+process.argv[2], F1=+process.argv[3], FPS=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/overlay23.html');await p.addStyleTag({content:'body{background:#0B0A09 !important}'});await p.waitForTimeout(900);
await p.evaluate((o)=>{SHOTS=o.SHOTS;CH=o.CH;SRC=o.SRC;TOTAL=o.TOTAL;ENDT=o.ENDT;},TL);
for(let f=F0;f<F1;f++){await p.evaluate((t)=>render(t),f/FPS);await p.screenshot({path:`ov/f${String(f).padStart(5,'0')}.png`,omitBackground:false});if(f%300==0)console.log('f',f);}
await b.close();})();
