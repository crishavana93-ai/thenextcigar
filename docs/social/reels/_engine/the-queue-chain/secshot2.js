const {chromium}=require('playwright');
(async()=>{
 const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1100,height:1400},deviceScaleFactor:3});
 await p.goto('file://'+process.cwd()+'/src/sec8k_dec.htm',{waitUntil:'domcontentloaded'});
 await p.waitForTimeout(600);
 const box=await p.evaluate(()=>{
   const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
   let top=null,bot=null;
   while(true){const n=w.nextNode(); if(!n) break;
     const t=n.textContent||'';
     if(t.includes('Completes Acquisition')&&!top) top=n.parentElement.getBoundingClientRect();
     if(t.includes('valued at approximately')) bot=n.parentElement.getBoundingClientRect();
   }
   if(!top) return null;
   const b2=bot||top;
   return {x:0,y:Math.max(0,top.top-16),width:1100,height:(b2.bottom-top.top)+32};
 });
 if(box){ await p.screenshot({path:'doc/sec8k_dec.png', clip:box}); console.log('ok',Math.round(box.width)+'x'+Math.round(box.height)); }
 else console.log('MISS');
 await b.close();})();
