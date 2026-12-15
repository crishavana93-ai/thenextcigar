const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [dir,t] of [['r1',0.15],['r2',0.15]]){const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+dir+'/source.html');await p.waitForTimeout(1500);
await p.evaluate(t=>{render(t);const c=document.getElementById('cap');c.innerHTML='';c.style.display='none';},t);
await p.screenshot({path:dir+'/cover_fixed.jpg',type:'jpeg',quality:92});await p.close();}
await b.close();})();
