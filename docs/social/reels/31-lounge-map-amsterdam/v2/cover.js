const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/cover.html');
const jobs=[
 {out:'r1/cover_r1.jpg',img:'r1/photos/rokin.jpg',part:'PART ONE',
  h:'Why is <em>every</em> bar in Amsterdam closed to a cigar?',
  s:'The reason is not the one you\u2019d guess.'},
 {out:'r2/cover_r2.jpg',img:'r2/photos/canal_houses.jpg',part:'PART TWO',
  h:'So what <em>does</em> Dutch law actually allow?',
  s:'Two clauses. Most people get both wrong.'}];
for(const j of jobs){
  await p.evaluate(k=>{document.getElementById('ph').src=k.img;document.getElementById('part').textContent=k.part;
    document.getElementById('h').innerHTML=k.h;document.getElementById('s').textContent=k.s;},j);
  await p.waitForTimeout(700);
  await p.screenshot({path:j.out,type:'jpeg',quality:94});
  console.log(j.out);}
await b.close();})();
