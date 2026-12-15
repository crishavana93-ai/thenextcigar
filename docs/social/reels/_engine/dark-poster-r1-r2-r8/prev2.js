const {chromium}=require('playwright');const ts=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+process.argv[3]);await p.waitForTimeout(1200);
for(const t of ts){await p.evaluate(t=>render(t),t);await p.screenshot({path:`pv_${process.argv[3]}_${t}.jpg`,type:'jpeg',quality:85});}
await b.close();})();
