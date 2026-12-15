const { chromium } = require('playwright'); const fs=require('fs');
const [a,b]=process.argv.slice(2).map(Number);
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/'+process.argv[4]);await p.waitForTimeout(1000);
fs.mkdirSync(process.argv[5],{recursive:true});
for(let f=a;f<b;f++){await p.evaluate((t)=>render(t),f/30);await p.screenshot({path:`${process.argv[5]}/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:92});}
await br.close();})();
