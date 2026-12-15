const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/source.html');await p.waitForTimeout(1200);
await p.evaluate(()=>{render(4.6);document.getElementById('cap').style.display='none';});
await p.screenshot({path:'cover.jpg',type:'jpeg',quality:92});await b.close();})();
