const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/r8/source.html');await p.waitForTimeout(1500);
await p.evaluate(()=>{render(4.4);const c=document.getElementById('cap');c.innerHTML='';c.style.display='none';});
await p.screenshot({path:'r8/cover.jpg',type:'jpeg',quality:92});await b.close();})();
