import json,re
R=open('../ryj/build/source.html').read()
css=R.split('<style>')[1].split('</style>')[0]
js=R.split('const TOTAL=79.4;')[1].split('</script>')[0]
J=json.load(open('r1/shots/crops.json'))
W=json.load(open('vo/w1.json'))
CH=[];cur=[]
for s,e,w in W:
    cur.append([s,e,w])
    if len(cur)>=4 or re.search(r'[.,?:]$',w): CH.append(cur);cur=[]
if cur: CH.append(cur)
END=69.8; TOTAL=END+4.6
css+='''
#st{background:#1E2A44!important}html,body{background:#1E2A44!important}
.hlw{position:absolute;inset:0;pointer-events:none}
.hl{position:absolute;background:rgba(227,162,59,.55);mix-blend-mode:multiply;width:0}
.clipc .wb span{font-size:21px}
.kick{position:absolute;left:0;right:0;text-align:center;font-size:44px;letter-spacing:.18em;color:var(--mus);opacity:0}
.tl{position:absolute;left:90px;right:90px}
.tl .it{display:flex;align-items:center;gap:26px;background:var(--cream);border:5px solid var(--ink);box-shadow:10px 10px 0 var(--ink);padding:18px 26px 12px;margin-bottom:34px;opacity:0}
.tl .it b{font-family:'Abril';font-weight:400;font-size:52px;color:var(--red);white-space:nowrap;line-height:1}
.tl .it span{font-size:40px;letter-spacing:.04em;line-height:1.02}
.wm{position:absolute;left:-20px;right:-20px;text-align:center;font-family:'Abril';color:rgba(241,230,207,.07);line-height:.8;z-index:0;white-space:nowrap}
.scene .clipc{transform-origin:50% 50%}
.redact{display:inline-block;background:var(--ink);color:var(--ink);padding:0 10px}
'''
def card(cid,crop,top,url,lab,left=36,right=36,extra=''):
    c=J[crop]; spans=''
    for gi,g in enumerate(c['hl']):
        for x,y,w,h in g:
            spans+=f'<i class="hl" data-g="{cid}:{gi}" data-w="{w}" style="left:{x}%;top:{y}%;height:{h}%"></i>'
    return (f'<div class="clipc" id="{cid}" style="top:{top}px;left:{left}px;right:{right}px{extra}"><div class="wb"><i></i><i></i><i></i><span>{url}</span></div>'
            f'<div style="position:relative;padding:16px 22px 24px;background:#fff"><img class="doc" src="shots/{crop}.png" style="padding:0;display:block;width:100%"><div class="hlw" style="left:22px;right:22px;top:16px;bottom:24px">{spans}</div></div>'
            + (f'<div class="lab">{lab}</div>' if lab else '') + '</div>')
U='intelligence.senate.gov &middot; Report 94-465'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div id="st">
<div class="scene" id="s1"><div class="docbg"></div><div class="wm" style="top:1270px;font-size:420px">1960</div>
 <div class="kick" id="kk" style="top:590px">US SENATE REPORT &middot; 1975</div>
 <div class="q" id="h1" style="top:670px;font-size:88px">THE CIA POISONED</div>
 <div class="q r" id="h2" style="top:830px;font-size:88px">CASTRO&rsquo;S CIGARS</div>
 {card('d0','cA',1090,U,'PAGE 73')}</div>
<div class="scene" id="s2"><div class="docbg"></div><div class="wm" style="top:1250px;font-size:420px">1975</div>
 {card('d1','cT',560,U,'',260,260)}
 <div class="stamp" id="st75" style="left:700px;top:1240px;width:280px;height:280px;font-size:92px">1975<small>NOT A RUMOUR</small></div></div>
<div class="scene" id="s3"><div class="docbg"></div><div class="wm" style="top:1300px;font-size:640px">73</div>
 <div class="banner" id="bt" style="top:610px">BOTULINUM TOXIN</div>
 {card('d2','cB',860,U,'PAGE 73')}
 <div class="q r" id="die" style="top:1220px;font-size:64px">ONE IN THE MOUTH<br>WOULD KILL</div></div>
<div class="scene" id="s4"><div class="docbg"></div><div class="wm" style="top:1400px;font-size:420px">1961</div>
 <div class="tl" style="top:560px"><div class="it" id="t1"><b>16 AUG 1960</b><span>A CIA official is handed the box</span></div><div class="it" id="t2"><b>7 OCT 1960</b><span>The cigars are ready</span></div><div class="it" id="t3"><b>13 FEB 1961</b><span>Delivered to an unidentified person</span></div></div>
 {card('d3','cC',1170,U,'PAGE 73')}</div>
<div class="scene" id="s5"><div class="docbg" style="background:#B8322A"></div><div class="wm" style="top:810px;font-size:900px">?</div>
 <div class="q" id="ol1" style="top:770px;font-size:84px">THE POISON WASN&rsquo;T</div>
 <div class="q r" id="ol2" style="top:940px;font-size:84px">THE STRANGEST IDEA</div></div>
<div class="scene" id="s6"><div class="docbg"></div><div class="wm" style="top:1250px;font-size:640px">72</div>
 <div class="banner" id="b60" style="top:590px">1960 &middot; BEFORE A SPEECH</div>
 {card('d4','cD',800,U,'PAGE 72')}
 <div class="q r" id="dis" style="top:1240px;font-size:66px">CIGARS TO<br>DISORIENT HIM</div></div>
<div class="scene" id="s7"><div class="docbg"></div><div class="wm" style="top:1250px;font-size:640px">72</div>
 <div class="banner" id="bb" style="top:590px">PLAN: &ldquo;THE BEARD&rdquo;</div>
 {card('d5','cE',800,U,'PAGE 72')}
 <div class="stamp" id="stT" style="left:620px;top:1180px;width:320px;height:320px;font-size:70px">THALLIUM<small>SALTS IN HIS SHOES</small></div></div>
<div class="scene" id="s8"><div class="docbg"></div><div class="wm" style="top:1300px;font-size:520px">255</div>
 <div class="q" id="rq" style="top:560px;font-size:72px">DID THEY REACH HIM?</div>
 {card('d6','cC',790,U,'PAGE 73')}
 {card('d7','cF',1190,U,'FINDINGS &middot; PAGE 255')}</div>
<div class="scene" id="s9"><div class="docbg"></div><div class="wm" style="top:1240px;font-size:640px">73</div>
 <div class="stamp" id="st90" style="left:400px;top:560px;width:300px;height:300px;font-size:120px">90<small>CASTRO, 1926&ndash;2016</small></div>
 <div class="q" id="pub" style="top:970px;font-size:76px">THE REPORT IS PUBLIC</div>
 <div class="q r" id="p73" style="top:1140px;font-size:96px">PAGE 73</div></div>
<div id="end"><div class="h" style="font-size:124px">Read page 73.</div><div class="s" style="top:890px">Follow for the next file.</div><div class="l" style="top:1120px">LINK IN BIO</div><div class="d" style="top:1220px">Information, not advertising. We don&rsquo;t sell tobacco. Voice made with AI (ElevenLabs). Documents: US Senate Select Committee on Intelligence Activities, &ldquo;Alleged Assassination Plots Involving Foreign Leaders&rdquo;, Report 94-465 (20 Nov 1975), pp. 72, 73, 255. US government work, public domain.</div></div>
<div id="brand"><b>The Next Cigar</b> &middot; The File</div>
<div id="cap"></div><div id="src"></div>
<div class="frame"></div><div class="paper"></div>
</div>
<script>
const CH={json.dumps(CH,ensure_ascii=False)};const TOTAL={TOTAL};
'''
js=js.replace(re.search(r'const KEYW=\[.*?\];',js).group(0),'const KEYW=["1960","1961","1975","73","CIA","CIA\'s","Castro","Castro\'s","botulinum","thallium","laboratory","Senate","ninety","poison"];')
S="Source: US Senate, Report 94-465 (1975)"
SRC=[[0,7.7,S+", p. 73"],[7.7,14.7,S+", title page"],[14.7,22.7,S+", p. 73"],[22.7,37.6,S+", p. 73"],[37.6,40.5,S+", p. 72"],[40.5,48.9,S+", p. 72"],[48.9,54.9,S+", p. 72"],[54.9,63.9,S+", pp. 73, 255"],[63.9,END,S+", p. 73"]]
js=re.sub(r'const SRC=\[.*?\];','const SRC='+json.dumps(SRC,ensure_ascii=False)+';',js,flags=re.S)
SC=[["s1",-1,7.7,1,1,0,0,[["kk",-0.5,""],["h1",-0.5,"slam"],["h2",-0.5,"slam"],["d0",-0.5,""]]],
["s2",7.7,14.7,1,1,0,0,[["d1",7.85,""],["st75",10.1,"stamp"]]],
["s3",14.7,22.7,1,1,0,0,[["bt",15.0,"slam"],["d2",15.3,""],["die",20.4,"slam"]]],
["s4",22.7,37.6,1,1,0,0,[["t1",22.9,""],["t2",27.8,""],["t3",31.4,""],["d3",29.0,""]]],
["s5",37.6,40.5,1,1,0,0,[["ol1",37.8,"slam"],["ol2",38.6,"slam"]]],
["s6",40.5,48.9,1,1,0,0,[["b60",40.7,"slam"],["d4",41.0,""],["dis",46.4,"slam"]]],
["s7",48.9,54.9,1,1,0,0,[["bb",49.1,"slam"],["d5",49.4,""],["stT",51.6,"stamp"]]],
["s8",54.9,63.9,1,1,0,0,[["rq",55.1,"slam"],["d6",55.6,""],["d7",59.4,""]]],
["s9",63.9,END,1,1,0,0,[["st90",64.4,"stamp"],["pub",66.4,"slam"],["p73",68.8,"slam"]]]]
js=re.sub(r'const SC=\[.*?\];\nfunction render','const SC='+json.dumps(SC)+';\nfunction render',js,flags=re.S)
js=re.sub(r'caption\(t,[0-9.]+\);','caption(t,'+str(END)+');',js)
js=re.sub(r"\$\('end'\)\.style\.opacity=E\(\(t-[0-9.]+\)/\.35\);","$('end').style.opacity=E((t-"+str(END)+")/.35);",js)
js=js.replace("const d=$('dl'),r=$('dr');if(d){","const d=null,r=null;if(d){")
HL={"d0:0":0.4,"d2:0":16.4,"d3:0":29.2,"d3:1":34.6,"d6:2":57.5,"d6:0":55.8,"d6:1":56.0,"d4:0":42.2,"d5:0":49.9,"d5:1":52.9,"d7:0":61.3,"d1:0":8.3,"d1:1":8.7}
js=js.replace("function render(t){","const HL="+json.dumps(HL)+";\nfunction hl(t){document.querySelectorAll('.hl').forEach(e=>{const t0=HL[e.dataset.g];const p=t0==null?0:E((t-t0)/.6);e.style.width=(parseFloat(e.dataset.w)*p)+'%';});}\nfunction render(t){hl(t);SC.forEach(([id,a,b])=>{const e=$(id);const p=Math.max(0,Math.min(1,(t-a)/(b-a)));e.style.transform=`scale(${1+0.045*p})`;});",1)
open('r1/source.html','w').write(html+js+'</script></body></html>')
print('TOTAL',TOTAL,len(CH))
