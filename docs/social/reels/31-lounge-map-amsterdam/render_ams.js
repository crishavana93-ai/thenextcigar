const { chromium } = require('playwright'); const fs=require('fs');
const F0=+process.argv[2], F1=+process.argv[3], FPS=30;
const PLAN=JSON.parse(fs.readFileSync('plan.json'));
(async()=>{
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
  p.on('pageerror',e=>console.log('PAGEERROR',e.message));
  await p.goto('file://'+process.cwd()+'/overlay_ams.html');
  await p.waitForTimeout(800);
  await p.evaluate(o=>window.setPlan(o), PLAN);
  // decode every image the cut touches before the first frame
  const urls=new Set();
  for(const s of PLAN.shots){ if(s.img) urls.add(s.img); if(s.doc&&s.doc.img) urls.add(s.doc.img); }
  await p.evaluate(async(list)=>{
    await Promise.all(list.map(u=>new Promise(r=>{const i=new Image();i.onload=i.onerror=()=>r();i.src=u;})));
  },[...urls]);
  console.log('preloaded',urls.size,'images');
  if(!fs.existsSync('ov_ams')) fs.mkdirSync('ov_ams');
  for(let f=F0;f<F1;f++){
    await p.evaluate(t=>render(t), f/FPS);
    await p.screenshot({path:`ov_ams/f${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});
    if(f%300===0) console.log('f',f,'/',F1);
  }
  await b.close(); console.log('done',F0,'-',F1);
})();
