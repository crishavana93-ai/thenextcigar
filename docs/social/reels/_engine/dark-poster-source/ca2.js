const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1600},deviceScaleFactor:3});
await p.goto('https://www.cigaraficionado.com/article/what-s-in-a-brand-name',{waitUntil:'domcontentloaded',timeout:60000});await p.waitForTimeout(5000);
const el=await p.evaluateHandle(()=>{const x=[...document.querySelectorAll('p')].find(x=>/went to Spain/.test(x.innerText));x.style.width='520px';x.style.fontSize='24px';x.style.lineHeight='1.45';x.style.background='#fff';x.style.padding='10px';x.scrollIntoView({block:'center'});return x});
await p.waitForTimeout(800);await el.asElement().screenshot({path:'shots/ca_para.png'});
const h=await p.evaluateHandle(()=>{const x=[...document.querySelectorAll('*')].find(x=>x.children.length<3&&/By Gregory Mottola/.test(x.innerText||''));x.scrollIntoView({block:'center'});return x});
await p.waitForTimeout(500);try{await h.asElement().screenshot({path:'shots/ca_by.png'})}catch(e){console.log(e.message)}
await b.close();})();
