import json,re
R=open('../ryj/build/source.html').read()
css=R.split('<style>')[1].split('</style>')[0]
js=R.split('const TOTAL=79.4;')[1].split('</script>')[0]
J=json.load(open('r8/shots/crops.json'))
W=json.load(open('vo/w8.json'))
MERGE=[("sixty point seven million euros.","€60.7 MILLION."),("thirteen point two million.","€13.2 MILLION."),
       ("nineteen and a half percent","19.5%"),("twenty-eight and a half percent","28.5%"),
       ("the twentieth of january.","20 JANUARY."),("the fourth of september,","4 SEPTEMBER,"),("the first of november,","1 NOVEMBER,"),
       ("habanos,","Habanos S.A.,")]
toks=[list(w) for w in W];out=[];i=0
while i<len(toks):
    hit=False
    for src,dst in MERGE:
        n=len(src.split())
        if ' '.join(t[2] for t in toks[i:i+n]).lower()==src:
            out.append([toks[i][0],toks[i+n-1][1],dst]); i+=n; hit=True; break
    if hit: continue
    out.append(toks[i]); i+=1
CH=[];cur=[]
for s,e,w in out:
    cur.append([s,e,w])
    if len(cur)>=4 or re.search(r'[.,?:]$',w): CH.append(cur);cur=[]
if cur: CH.append(cur)
END=85.3; TOTAL=END+4.6
css+='''
#st{background:#1E2A44!important}html,body{background:#1E2A44!important}
.hlw{position:absolute;inset:0;pointer-events:none}
.hl{position:absolute;background:rgba(227,162,59,.55);mix-blend-mode:multiply;width:0}
.kick{position:absolute;left:0;right:0;text-align:center;font-size:44px;letter-spacing:.18em;color:var(--mus);opacity:0}
.tl{position:absolute;left:90px;right:90px}
.tl .it{display:flex;align-items:center;gap:26px;background:var(--cream);border:5px solid var(--ink);box-shadow:10px 10px 0 var(--ink);padding:18px 26px 12px;margin-bottom:34px;opacity:0}
.tl .it b{font-family:'Abril';font-weight:400;font-size:50px;color:var(--red);white-space:nowrap;line-height:1}
.tl .it span{font-size:40px;letter-spacing:.04em;line-height:1.02}
.wm{position:absolute;left:-20px;right:-20px;text-align:center;font-family:'Abril';color:rgba(241,230,207,.07);line-height:.8;z-index:0;white-space:nowrap}
.cnt{position:absolute;left:0;right:0;text-align:center;font-family:'Abril';color:var(--cream);opacity:0;line-height:1}
.cnt small{display:block;font-family:'Bebas';font-size:40px;letter-spacing:.16em;color:var(--mus);margin-top:12px}
.own{position:absolute;left:90px;right:90px;height:150px;display:flex;border:5px solid var(--ink);box-shadow:12px 12px 0 var(--ink);opacity:0}
.own .a{width:50%;background:var(--cream);color:var(--ink);display:flex;align-items:center;justify-content:center;font-size:44px;letter-spacing:.04em;text-align:center;line-height:1}
.own .b{width:50%;background:var(--red);color:var(--cream);position:relative;display:flex;align-items:center;justify-content:center;font-size:44px;letter-spacing:.04em;text-align:center;line-height:1;border-left:5px solid var(--ink)}
.own .c{position:absolute;left:0;bottom:-74px;height:58px;width:0;background:var(--mus);border:4px solid var(--ink);color:var(--ink);font-size:34px;letter-spacing:.04em;display:flex;align-items:center;padding-left:12px;white-space:nowrap;overflow:hidden}
'''
def card(cid,crop,top,url,lab,left=36,right=36):
    c=J[crop]; spans=''
    for gi,g in enumerate(c['hl']):
        for x,y,w,h in g:
            spans+=f'<i class="hl" data-g="{cid}:{gi}" data-w="{w}" style="left:{x}%;top:{y}%;height:{h}%"></i>'
    return (f'<div class="clipc" id="{cid}" style="top:{top}px;left:{left}px;right:{right}px"><div class="wb"><i></i><i></i><i></i><span>{url}</span></div>'
            f'<div style="position:relative;padding:16px 22px 24px;background:#fff"><img class="doc" src="shots/{crop}.png" style="padding:0;display:block;width:100%"><div class="hlw" style="left:22px;right:22px;top:16px;bottom:24px">{spans}</div></div>'
            + (f'<div class="lab">{lab}</div>' if lab else '') + '</div>')
U='lobbyregister.bundestag.de &middot; 5th Avenue audit report 2025'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div id="st">
<div class="scene" id="s1"><div class="docbg"></div><div class="wm" style="top:1300px;font-size:520px">2026</div>
 <div class="kick" id="kk" style="top:560px">GERMANY&rsquo;S IMPORTER OF HAVANA CIGARS</div>
 <div class="q" id="h1" style="top:650px;font-size:84px">29 MAY &middot; CLEAN AUDIT</div>
 <div class="q r" id="h2" style="top:820px;font-size:84px">9 SEPT &middot; INSOLVENCY COURT</div>
 {card('d0','aU',1110,U,'AUDIT OPINION')}</div>
<div class="scene" id="s2"><div class="docbg"></div><div class="wm" style="top:1320px;font-size:520px">DE&middot;AT&middot;PL</div>
 <div class="kick" id="k2" style="top:540px">EXCLUSIVE IMPORTER</div>
 <div class="banner" id="bn2" style="top:610px;font-size:58px">GERMANY &middot; AUSTRIA &middot; POLAND</div>
 {card('d1','aT',800,U,'COVER PAGE',150,150)}
 <div class="kick" id="k2b" style="top:1290px;font-size:36px">PUBLISHED IN THE BUNDESTAG&rsquo;S LOBBY REGISTER</div></div>
<div class="scene" id="s3"><div class="docbg"></div>
 {card('d2','aS',540,U,'LINE 1 &middot; SALES')}
 <div class="cnt" id="c60" style="top:740px;font-size:118px" data-to="60684851" data-t0="13.4" data-t1="15.6" data-pre="&euro;">&euro;60,684,851<small>SALES 2025</small></div>
 {card('d3','aP',1000,U,'LINE 12 &middot; NET PROFIT')}
 <div class="cnt" id="c13" style="top:1200px;font-size:118px" data-to="13183512" data-t0="16.8" data-t1="18.8" data-pre="&euro;">&euro;13,183,512<small>NET PROFIT 2025</small></div></div>
<div class="scene" id="s4"><div class="docbg"></div><div class="wm" style="top:1330px;font-size:520px">MAY</div>
 {card('d4','aU',510,U,'UNQUALIFIED OPINION')}
 {card('d5','aB',740,U,'MANAGEMENT REPORT')}
 <div class="case" id="cs4" style="top:1120px"><h3>MANAGEMENT, MAY 2026</h3><p style="margin:10px 0 0;font-size:34px;line-height:1.25;max-width:640px">&ldquo;No threat to the company&rsquo;s existence.&rdquo; Biggest risk: its main supplier. Plan for 2026: <b>+19.5% sales</b>.</p></div>
 <div class="stamp" id="sg" style="left:790px;top:1060px;width:220px;height:220px;font-size:54px">29 MAY<small>SIGNED</small></div></div>
<div class="scene" id="s5"><div class="docbg"></div><div class="wm" style="top:1330px;font-size:520px">2026</div>
 <div class="tl" style="top:540px"><div class="it" id="a1"><b>4 SEP</b><span>Deliveries stop</span></div><div class="it" id="a2"><b>9 SEP</b><span>Court appoints a provisional administrator</span></div><div class="it" id="a3"><b>1 NOV</b><span>Insolvency proceedings opened</span></div></div>
 <div class="memo" id="mm" style="top:1080px"><div class="m1">AMTSGERICHT WALDSHUT-TIENGEN &middot; 4 IN 194/26</div><div class="m2" style="font-size:56px">&raquo;wegen Zahlungsunf&auml;higkeit&laquo;</div><div class="m3">For inability to pay. Court notice, 1 Nov 2026.</div></div></div>
<div class="scene" id="s6"><div class="docbg"></div>
 <div class="q" id="qt" style="top:600px;font-size:76px">&ldquo;NOT BECAUSE IT CANNOT PAY, BUT BECAUSE IT IS NOT ALLOWED TO.&rdquo;</div>
 <div class="kick" id="k6" style="top:960px;font-size:36px">THE INSOLVENCY ADMINISTRATOR &middot; 3 NOV 2026</div>
 <div class="stamp" id="fz" style="left:390px;top:1110px;width:300px;height:300px;font-size:76px">ASSETS<small>FROZEN</small></div></div>
<div class="scene" id="s7"><div class="docbg" style="background:#B8322A"></div><div class="wm" style="top:900px;font-size:700px">EU</div>
 <div class="banner" id="bn7" style="top:560px;font-size:50px;background:var(--ink)">ADMINISTRATOR: EU SANCTIONS &lsquo;SOLE&rsquo; CAUSE</div>
 <div class="q" id="cz" style="top:780px;font-size:130px">CHEN ZHI</div>
 <div class="q" id="mi" style="top:1010px;font-size:56px;background:var(--ink);color:var(--cream)">MINORITY INDIRECT OWNER</div></div>
<div class="scene" id="s8"><div class="docbg"></div>
 <div class="case" id="c8" style="top:520px"><h3>CHEN ZHI</h3><p style="margin:10px 0 0;font-size:34px;line-height:1.25">Charged in the US with wire-fraud and money-laundering conspiracy (indictment unsealed Oct 2025).</p></div>
 <div class="tl" style="top:860px"><div class="it" id="b1"><b>14 OCT 2025</b><span>US &amp; UK sanctions</span></div><div class="it" id="b2"><b>29 MAY 2026</b><span>Clean audit</span></div><div class="it" id="b3"><b>30 JUL 2026</b><span>EU sanctions</span></div></div>
 <div class="stamp" id="dn" style="left:640px;top:1300px;width:300px;height:300px;font-size:60px">DENIES<small>THE ALLEGATIONS</small></div></div>
<div class="scene" id="s9"><div class="docbg"></div>
 <div class="kick" id="k9" style="top:520px">WHO OWNS HABANOS S.A.?</div>
 <div class="own" id="own" style="top:610px"><div class="a">CUBAN STATE<br>50%</div><div class="b">ALLIED CIGAR<br>50%<div class="c" id="ownc"></div></div></div>
 <div class="kick" id="ownl" style="top:850px;left:480px;right:60px;text-align:left;font-size:34px;letter-spacing:.08em">&uarr; CHEN ZHI &asymp;57.1% OF ALLIED (INDIRECT)</div>
 <div class="q r" id="pc" style="top:960px;font-size:96px">&asymp;28.5% OF HABANOS S.A.</div>
 <div class="kick" id="k9b" style="top:1150px;font-size:34px">INDIRECTLY &middot; TRADE-PRESS ANALYSIS OF FILINGS</div>
 <div class="q" id="ex" style="top:1270px;font-size:56px">EXPORTS CUBA&rsquo;S CIGARS</div></div>
<div class="scene" id="s10"><div class="docbg"></div><div class="wm" style="top:1330px;font-size:520px">2027</div>
 <div class="kick" id="nk" style="top:560px">NEXT DATE</div>
 <div class="q" id="dt" style="top:640px;font-size:150px">20 JAN 2027</div>
 <div class="q" id="cm" style="top:920px;font-size:52px">CREDITORS&rsquo; MEETING &middot; WALDSHUT-TIENGEN</div>
 <div class="q r" id="fw" style="top:1110px;font-size:56px">WE&rsquo;LL FOLLOW THE COURT NOTICES</div></div>
<div id="end"><div class="h" style="font-size:116px">Comment FILE</div><div class="s" style="top:860px">The Monday File: the business of cigars, free every Monday.</div><div class="l" style="top:1080px">OR: LINK IN BIO</div><div class="d" style="top:1220px">Information, not advertising. We don&rsquo;t sell tobacco. Voice made with AI (ElevenLabs). Documents: 5th Avenue audit report 2025 (Lobbyregister des Deutschen Bundestages); Amtsgericht Waldshut-Tiengen 4 IN 194/26. Sources in caption.</div></div>
<div id="brand"><b>The Next Cigar</b> &middot; The File</div>
<div id="cap"></div><div id="src"></div>
<div class="frame"></div><div class="paper"></div>
</div>
<script>
const CH={json.dumps(CH,ensure_ascii=False)};const TOTAL={TOTAL};
'''
js=js.replace(re.search(r'const KEYW=\[.*?\];',js).group(0),'const KEYW=["May,","September,","€60.7","€13.2","unqualified","19.5%","1","4","November,","SEPTEMBER,","NOVEMBER,","pay.","EU","Chen","Zhi","28.5%","20","JANUARY.","frozen","denies"];')
SRC=[[0,6.6,"Sources: 5th Avenue audit report 2025; Amtsgericht Waldshut-Tiengen, 4 IN 194/26"],
[6.6,12.8,"Source: audit report 2025, Lobbyregister des Deutschen Bundestages"],
[12.8,19.6,"Source: audit report 2025, profit and loss statement"],
[19.6,33.0,"Source: audit report 2025 (Auren GmbH), signed 29 May 2026"],
[33.0,42.5,"Sources: halfwheel; finews (Sep 2026); court notices 4 IN 194/26 (9 Sep, 1 Nov 2026)"],
[42.5,48.0,"Source: insolvency administrator's statement, 3 Nov 2026, via Cigars Connect"],
[48.0,55.1,"Sources: halfwheel; zigarren.zone (Nov 2026)"],
[55.1,69.6,"Sources: US DOJ & Treasury, UK gov (14 Oct 2025); EU Reg. 2026/1895 (30 Jul 2026); Tobacco Reporter"],
[69.6,78.4,"Sources: halfwheel (Nov 2026); Realtid (22 Oct 2026)"],
[78.4,END,"Source: court notice 4 IN 194/26, 1 Nov 2026"]]
js=re.sub(r'const SRC=\[.*?\];','const SRC='+json.dumps(SRC,ensure_ascii=False)+';',js,flags=re.S)
SC=[["s1",-1,6.6,1,1,0,0,[["kk",-0.5,""],["h1",-0.5,"slam"],["d0",-0.5,""],["h2",3.3,"slam"]]],
["s2",6.6,12.8,1,1,0,0,[["k2",6.8,""],["d1",7.2,""],["k2b",9.0,""],["bn2",10.6,"slam"]]],
["s3",12.8,19.6,1,1,0,0,[["d2",12.9,""],["c60",13.4,"slam"],["d3",16.6,""],["c13",16.8,"slam"]]],
["s4",19.6,33.0,1,1,0,0,[["d4",19.7,""],["d5",22.9,""],["cs4",24.0,""],["sg",31.4,"stamp"]]],
["s5",33.0,42.5,1,1,0,0,[["a1",33.2,""],["a2",34.6,""],["a3",36.6,""],["mm",40.3,""]]],
["s6",42.5,48.0,1,1,0,0,[["qt",42.7,"slam"],["k6",43.4,""],["fz",46.0,"stamp"]]],
["s7",48.0,55.1,1,1,0,0,[["bn7",48.4,"slam"],["cz",51.2,"slam"],["mi",52.5,"slam"]]],
["s8",55.1,69.6,1,1,0,0,[["c8",55.4,""],["b1",58.6,""],["b2",61.2,""],["b3",63.5,""],["dn",67.9,"stamp"]]],
["s9",69.6,78.4,1,1,0,0,[["k9",69.8,""],["own",70.0,""],["ownl",72.4,""],["pc",73.3,"slam"],["k9b",73.9,""],["ex",76.4,"slam"]]],
["s10",78.4,END,1,1,0,0,[["nk",78.6,""],["dt",79.7,"slam"],["cm",81.4,"slam"],["fw",82.9,"slam"]]]]
js=re.sub(r'const SC=\[.*?\];\nfunction render','const SC='+json.dumps(SC)+';\nfunction render',js,flags=re.S)
js=re.sub(r'caption\(t,[0-9.]+\);','caption(t,'+str(END)+');',js)
js=re.sub(r"\$\('end'\)\.style\.opacity=E\(\(t-[0-9.]+\)/\.35\);","$('end').style.opacity=E((t-"+str(END)+")/.35);",js)
js=js.replace("const d=$('dl'),r=$('dr');if(d){","const d=null,r=null;if(d){")
HL={"d0:0":0.3,"d1:0":7.4,"d1:1":7.6,"d2:0":13.6,"d3:0":17.0,"d4:0":20.9,"d5:0":23.5,"d5:1":29.2}
extra='''
const HL=%s;
function fx(t){
 document.querySelectorAll('.hl').forEach(e=>{const t0=HL[e.dataset.g];const p=t0==null?0:E((t-t0)/.6);e.style.width=(parseFloat(e.dataset.w)*p)+'%%';});
 document.querySelectorAll('.cnt').forEach(e=>{const a=+e.dataset.t0,b=+e.dataset.t1,to=+e.dataset.to;const p=E((t-a)/(b-a));const v=Math.round(to*p);const sm=e.querySelector('small').outerHTML;e.innerHTML=(e.dataset.pre||'')+v.toLocaleString('en-US')+sm;});
 const c=document.getElementById('ownc');if(c){c.style.width=(57.1*E((t-72.2)/.9))+'%%';}
 SC.forEach(([id,a,b])=>{const e=$(id);const p=Math.max(0,Math.min(1,(t-a)/(b-a)));e.style.transform=`scale(${1+0.045*p})`;});
}
''' % json.dumps(HL)
js=js.replace("function render(t){",extra+"function render(t){fx(t);",1)
open('r8/source.html','w').write(html+js+'</script></body></html>')
print('TOTAL',TOTAL,len(CH)); print([' '.join(w[2] for w in c) for c in CH])
