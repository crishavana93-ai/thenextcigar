import json,re
R=open('../ryj/build/source.html').read()
css=R.split('<style>')[1].split('</style>')[0]
js=R.split('const TOTAL=79.4;')[1].split('</script>')[0]
W=json.load(open('vo/w2.json'))
# merge spelled numbers into digits for captions; drop brand names from captions
MERGE=[("nine hundred and ninety-seven cigars.","997 CIGARS."),("two hundred and twenty-six thousand euros.","€226,000."),
       ("six hundred and thirty-seven thousand","637,000"),("two hundred.","200."),("a thousand","1,000")]
toks=[list(w) for w in W]
out=[];i=0
while i<len(toks):
    hit=False
    for src,dst in MERGE:
        n=len(src.split())
        if ' '.join(t[2] for t in toks[i:i+n]).lower()==src:
            out.append([toks[i][0],toks[i+n-1][1],dst]); i+=n; hit=True; break
    if hit: continue
    out.append(toks[i]); i+=1
DROP={'Cohiba,','Montecristo','and','Partagás.','such','as'}
# drop only the brand list "such as Cohiba, Montecristo and Partagás."
clean=[];k=0
while k<len(out):
    if out[k][2]=='such' and k+5<len(out) and out[k+2][2]=='Cohiba,':
        clean.append([out[k][0],out[k+5][1],'…']); k+=6; continue
    clean.append(out[k]); k+=1
CH=[];cur=[]
for s,e,w in clean:
    cur.append([s,e,w])
    if len(cur)>=4 or re.search(r'[.,?:…]$',w): CH.append(cur);cur=[]
if cur: CH.append(cur)
END=78.2; TOTAL=END+4.6
css+='''
#st{background:#1E2A44!important}html,body{background:#1E2A44!important}
.kick{position:absolute;left:0;right:0;text-align:center;font-size:44px;letter-spacing:.18em;color:var(--mus);opacity:0}
.wm{position:absolute;left:-20px;right:-20px;text-align:center;font-family:'Abril';color:rgba(241,230,207,.07);line-height:.8;white-space:nowrap}
.cnt{position:absolute;left:0;right:0;text-align:center;font-family:'Abril';color:var(--cream);opacity:0;line-height:1}
.cnt small{display:block;font-family:'Bebas';font-size:40px;letter-spacing:.16em;color:var(--mus);margin-top:14px}
.map{position:absolute;left:0;top:560px;width:1080px;height:900px}
.map svg{width:1080px;height:900px;overflow:visible}
.rt{fill:none;stroke:var(--mus);stroke-width:8;stroke-linecap:round}
.dot{fill:var(--cream);stroke:var(--ink);stroke-width:4}
.ml{font-family:'Bebas';font-size:44px;fill:var(--cream);letter-spacing:.06em}
.ml.r{fill:var(--mus)}
.brd{stroke:rgba(241,230,207,.45);stroke-width:4;stroke-dasharray:14 12}
.bars{position:absolute;left:110px;right:110px;opacity:0}
.bars .b{height:110px;margin-bottom:34px;border:5px solid var(--ink);box-shadow:10px 10px 0 var(--ink);display:flex;align-items:center;padding:0 22px;font-size:46px;letter-spacing:.04em;color:var(--cream);width:0;box-sizing:border-box;white-space:nowrap;overflow:visible}
.bars .b b{font-family:'Abril';font-weight:400;font-size:62px;margin-right:18px}
'''
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div id="st">
<div class="scene" id="s1"><img class="bg" src="img/cnp_og.jpg" style="object-position:72% 50%;filter:grayscale(.3) contrast(1.05) brightness(.55)"><div class="shade" style="height:1920px;background:linear-gradient(180deg,rgba(20,16,12,.85),rgba(20,16,12,.35) 55%,rgba(20,16,12,.75))"></div>
 <div class="kick" id="kk" style="top:560px">SPAIN &middot; FRENCH BORDER &middot; SEPT 2026</div>
 <div class="cnt" id="c997" style="top:650px;font-size:300px" data-from="0" data-to="997" data-t0="-2" data-t1="-1">997<small>CIGARS &middot; ONE SUITCASE</small></div>
 <div class="q r" id="h2" style="top:1170px;font-size:84px">ONE BUS</div></div>
<div class="scene" id="s2"><div class="docbg"></div>
 <div class="kick" id="mk" style="top:520px">MURCIA &rarr; PARIS</div>
 <div class="map"><svg viewBox="0 0 1080 900">
  <line class="brd" x1="80" y1="300" x2="1000" y2="250"/>
  <text class="ml" x="840" y="215" style="font-size:34px;opacity:.7">FRANCE</text><text class="ml" x="840" y="350" style="font-size:34px;opacity:.7">SPAIN</text>
  <path id="route" class="rt" d="M300,800 C420,640 600,520 700,290 C730,200 640,120 560,40" pathLength="1" style="stroke-dasharray:1 1;stroke-dashoffset:1"/>
  <circle class="dot" cx="300" cy="800" r="18"/><text class="ml" x="330" y="815">MURCIA</text>
  <circle class="dot" id="lj" cx="700" cy="290" r="26" style="fill:var(--red)"/><text class="ml r" x="736" y="300">LA JONQUERA</text>
  <circle class="dot" cx="560" cy="40" r="18"/><text class="ml" x="590" y="52">PARIS</text>
 </svg></div>
 <div class="q r" id="chk" style="top:1270px;font-size:60px">ROUTINE IMMIGRATION CHECK</div></div>
<div class="scene" id="s3"><div class="docbg"></div><div class="wm" style="top:1200px;font-size:520px">40</div>
 <div class="q" id="f1" style="top:560px;font-size:78px">40 BUNDLES</div>
 <div class="q" id="f2" style="top:760px;font-size:78px">NO BOXES</div>
 <div class="q r" id="f3" style="top:960px;font-size:78px">NO GUARANTEE SEALS</div></div>
<div class="scene" id="s4"><div class="docbg"></div>
 <div class="kick" id="vk" style="top:560px">INITIAL POLICE ESTIMATE</div>
 <div class="cnt" id="c226" style="top:660px;font-size:170px" data-from="0" data-to="226714" data-t0="27.6" data-t1="29.9" data-pre="&euro;">&euro;226,714<small>AT LEGAL-MARKET PRICES</small></div>
 <div class="case" id="lbl" style="top:1080px;text-align:center"><h3 style="font-size:52px">LABELS: HAVANA BRAND NAMES</h3><p style="margin-top:10px;font-size:36px">Brands asked to check if they are real</p></div></div>
<div class="scene" id="s5"><div class="docbg"></div>
 <div class="memo" id="mm" style="top:640px"><div class="m1">POLIC&Iacute;A NACIONAL &middot; LA JONQUERA</div><div class="m2">SUSPECTED SMUGGLING</div><div class="m3">Passenger arrested and taken before a judge.</div></div></div>
<div class="scene" id="s6"><div class="docbg"></div>
 <div class="kick" id="ek" style="top:520px">EU EXCISE DIRECTIVE 2020/262 &middot; ART. 32</div>
 <div class="case" id="law" style="top:610px"><h3 style="font-size:46px">PERSONAL USE OR NOT?</h3><p style="margin-top:12px;font-size:36px">Above a country&rsquo;s guide level counts as evidence the goods may be commercial. For cigars, the level can&rsquo;t be set <u id="u200">below 200</u>.</p></div>
 <div class="bars" id="bars" style="top:1060px"><div class="b" id="b1" style="background:var(--cream);color:var(--ink);position:relative" data-w="20"><b>200</b><span style="position:absolute;left:calc(100% + 26px);color:var(--cream)">MINIMUM GUIDE LEVEL</span></div><div class="b" id="b2" style="background:var(--red)" data-w="100"><b>997</b>THIS SUITCASE</div></div>
 <div class="stamp" id="x5" style="left:700px;top:1330px;width:270px;height:270px;font-size:110px">&times;5<small>ALMOST</small></div></div>
<div class="scene" id="s7"><div class="docbg"></div>
 <div class="q" id="rf" style="top:520px;font-size:84px">REAL OR FAKE?</div>
 <div class="memo" id="ys" style="top:760px"><div class="m1">POLIC&Iacute;A NACIONAL &middot; LA JONQUERA &middot; 2026 FIGURES</div><div class="m2" style="font-size:58px">&ldquo;1,000 counterfeit cigars&rdquo;</div><div class="m3">One arrest. Published December 2026.</div></div>
 <div class="stamp" id="unc" style="left:640px;top:1130px;width:320px;height:320px;font-size:62px">SAME CASE?<small>NOT CONFIRMED</small></div></div>
<div class="scene" id="s8"><div class="docbg"></div>
 <div class="kick" id="jk" style="top:540px">JULY 2026 &middot; MISLATA, VALENCIA &middot; ONE HOME</div>
 <div class="cnt" id="c637" style="top:640px;font-size:190px" data-from="0" data-to="637646" data-t0="68.6" data-t1="71.4">637,646<small>CIGAR BANDS SEIZED</small></div>
 <div class="banner" id="cc" style="top:1060px">COUNTERFEIT-CIGAR CASE</div></div>
<div class="scene" id="s9"><div class="docbg"></div>
 <div class="q" id="p1" style="top:720px;font-size:88px">REAL OR FAKE?</div>
 <div class="q r" id="p2" style="top:900px;font-size:76px">WE&rsquo;LL SHOW YOU</div></div>
<div id="end"><div class="h" style="font-size:120px">Real or fake?</div><div class="s" style="top:800px">Follow for the verdict.</div><div class="l" style="top:1030px">LINK IN BIO</div><div class="d" style="top:1220px">Information, not advertising. We don&rsquo;t sell tobacco. Voice made with AI (ElevenLabs). Photo: Polic&iacute;a Nacional (CNP). Sources: Diari de Tarragona (30 Sep 2026); El Debate, El Gerió/ACN (14 Dec 2026); Council Directive (EU) 2020/262, Art. 32; Spanish Interior Ministry (11 Jul 2026).</div></div>
<div id="brand"><b>The Next Cigar</b> &middot; The File</div>
<div id="cap"></div><div id="src"></div>
<div class="frame"></div><div class="paper"></div>
</div>
<script>
const CH={json.dumps(CH,ensure_ascii=False)};const TOTAL={TOTAL};
'''
js=js.replace(re.search(r'const KEYW=\[.*?\];',js).group(0),'const KEYW=["997","€226,000","637,000","200","1,000","La","Jonquera","Murcia","Paris","EU","September","December","July","real?","counterfeit"];')
SRC=[[0,7.8,"Photo: Policía Nacional (CNP) · Source: Diari de Tarragona, 30 Sep 2026"],[7.8,14.8,"Source: Diari de Tarragona, 30 Sep 2026"],[14.8,20.8,"Source: Diari de Tarragona, 30 Sep 2026"],
[20.8,31.1,"Source: Diari de Tarragona, 30 Sep 2026 (initial estimate)"],[31.1,35.9,"Source: Diari de Tarragona, 30 Sep 2026"],[35.9,51.6,"Source: Council Directive (EU) 2020/262, Art. 32(3)(a)"],
[51.6,65.9,"Sources: El Debate; El Gerió/ACN (14 Dec 2026)"],[65.9,74.9,"Source: Spanish Interior Ministry, 11 Jul 2026"],[74.9,END,"Sources: CNP; Diari de Tarragona; ACN"]]
js=re.sub(r'const SRC=\[.*?\];','const SRC='+json.dumps(SRC,ensure_ascii=False)+';',js,flags=re.S)
SC=[["s1",-1,7.8,1.12,1.04,0,0,[["kk",-0.5,""],["c997",-0.5,"slam"],["h2",-0.5,"slam"]]],
["s2",7.8,14.8,1,1,0,0,[["mk",7.9,""],["chk",12.6,"slam"]]],
["s3",14.8,20.8,1,1,0,0,[["f1",14.9,"slam"],["f2",17.9,"slam"],["f3",19.15,"slam"]]],
["s4",20.8,31.1,1,1,0,0,[["lbl",21.0,""],["vk",26.2,""],["c226",27.5,"slam"]]],
["s5",31.1,35.9,1,1,0,0,[["mm",31.3,""]]],
["s6",35.9,51.6,1,1,0,0,[["ek",36.1,""],["law",37.4,""],["bars",45.6,""],["x5",49.6,"stamp"]]],
["s7",51.6,65.9,1,1,0,0,[["rf",51.7,"slam"],["ys",55.9,""],["unc",63.6,"stamp"]]],
["s8",65.9,74.9,1,1,0,0,[["jk",66.1,""],["c637",68.5,"slam"],["cc",72.6,"slam"]]],
["s9",74.9,END,1,1,0,0,[["p1",75.0,"slam"],["p2",76.9,"slam"]]]]
js=re.sub(r'const SC=\[.*?\];\nfunction render','const SC='+json.dumps(SC)+';\nfunction render',js,flags=re.S)
js=re.sub(r'caption\(t,[0-9.]+\);','caption(t,'+str(END)+');',js)
js=re.sub(r"\$\('end'\)\.style\.opacity=E\(\(t-[0-9.]+\)/\.35\);","$('end').style.opacity=E((t-"+str(END)+")/.35);",js)
js=js.replace("const d=$('dl'),r=$('dr');if(d){","const d=null,r=null;if(d){")
extra='''
function fx(t){
 document.querySelectorAll('.cnt').forEach(e=>{const a=+e.dataset.t0,b=+e.dataset.t1,to=+e.dataset.to;const p=E((t-a)/(b-a));const v=Math.round(to*p);const sm=e.querySelector('small').outerHTML;e.innerHTML=(e.dataset.pre||'')+v.toLocaleString('en-US')+sm;});
 const r=document.getElementById('route');if(r){const p=E((t-8.6)/3.2);r.style.strokeDashoffset=1-p;}
 const u=document.getElementById('u200');if(u){u.style.backgroundSize=(100*E((t-47.0)/.6))+'% 100%';}
 [['b1',45.8],['b2',47.0]].forEach(([id,t0])=>{const e=document.getElementById(id);const p=E((t-t0)/.9);e.style.width=(+e.dataset.w*p)+'%';});
 SC.forEach(([id,a,b])=>{const e=$(id);const p=Math.max(0,Math.min(1,(t-a)/(b-a)));e.style.transform=`scale(${1+0.04*p})`;});
}
'''
js=js.replace("function render(t){",extra+"function render(t){fx(t);",1)
open('r2/source.html','w').write(html+js+'</script></body></html>')
print('TOTAL',TOTAL,len(CH)); print([' '.join(w[2] for w in c) for c in CH][:12])
