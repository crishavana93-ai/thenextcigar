import json
T=json.load(open('vo/timing.json')); W=T['words']; S={int(k):v[0] for k,v in T['starts'].items()}
def w(line,word,after=0):
    for x in W:
        if x[3]==line and x[0]>=after and x[2].lower().strip('.,:?—').startswith(word.lower()): return x[0]
    raise Exception((line,word))
VO_END=T['vo_end']; ENDT=round(VO_END+0.12,3); TOTAL=round(ENDT+3.5,2)
sh=[]
def add(t0,t1,bg,els=None,**kw): sh.append(dict(t0=round(t0,3),t1=round(t1,3),bg=bg,els=els or [],**kw))
add(0,S[1]-0.05,'solid',[['poster',-1,'push']])
add(S[1]-0.05,w(1,'for')-0.1,'img:photos/waldshut_town.jpg',[['c_aT',S[1],'']],win=True)
add(w(1,'for')-0.1,S[2]-0.05,'map:mde3',wipe=True)
add(S[2]-0.05,w(2,'The',after=S[2]+4)-0.12,'img:photos/reichstag.jpg',[['cntS',S[2],''],['cntP',w(2,'Profit'),''],['c_aS',w(2,'Profit')+0.3,'']],win=True)
add(w(2,'The',after=S[2]+4)-0.12,S[3]-0.05,'img:photos/reichstag.jpg',[['c_aB',w(2,'The',after=S[2]+4)-0.05,'']])
add(S[3]-0.05,w(3,'On')-0.1,'solid',[['c_aD',S[3],'']],win=True)
add(w(3,'On')-0.1,S[4]-0.05,'img:photos/waldshut_rhine.jpg',[['st_halt',w(3,'On')+0.15,'stamp']])
add(S[4]-0.05,S[5]-0.05,'map:mde',[['r_court',S[4]+0.3,'']],wipe=True)
add(S[5]-0.05,S[6]-0.05,'img:photos/waldshut_rhine.jpg',[['q_admin',S[5],'']],win=True)
add(S[6]-0.05,w(6,'EU')-0.1,'ember',[['k_cause',S[6],'slam']],win=True)
add(w(6,'EU')-0.1,S[7]-0.05,'img:photos/eu_flags.jpg',[['slot_chen',w(6,'EU'),'']])
add(S[7]-0.05,S[8]-0.05,'img:photos/eu_flags.jpg',[['tl',S[7],'']],wipe=True,tl=[S[7]+0.1,w(7,'EU'),w(7,'His')])
add(S[8]-0.05,w(8,'Habanos')-0.12,'img:photos/havana_capitolio.jpg',[['cnt28',S[8],'']],win=True)
add(w(8,'Habanos')-0.12,w(9,'Next')-0.1,'img:photos/havana_capitolio.jpg',[['chain',w(8,'Habanos')-0.05,'']],ch=[w(8,'Habanos'),w(8,'monopoly')+0.4,w(9,'Half')])
add(w(9,'Next')-0.1,S[10]-0.05,'img:photos/waldshut_town.jpg',[['st_date',w(9,'Next')+0.1,'stamp']],win=True)
add(S[10]-0.05,ENDT,'solid',[['k_follow',S[10],'slam']])
add(ENDT,TOTAL+1,'solid')
CH=[];cur=[]
KEY=['money','cigars','insolvency','court','5th','Avenue','exclusive','importer','sixty','seven','thirteen','million','threat','existence','twenty-ninth','May','fourth','September','deliveries','stopped','first','November','inability','pay','broke','cash','stock','frozen','sole','sanctions','Chen','Zhi','Charged','October','EU','July','audit','denies','twenty-eight','Habanos','monopoly','Cuban','state','twentieth','January','creditors','notices','administrator']
for i,x in enumerate(W):
    k=any(x[2].strip('.,:?—%').lower().startswith(kw.lower()) for kw in KEY)
    cur.append([x[0],x[1],x[2],k]); endp=x[2][-1] in '.,?:'; ng=(W[i+1][0]-x[1]) if i+1<len(W) else 9
    if len(cur)>=4 or endp or ng>0.3: CH.append(cur);cur=[]
if cur:CH.append(cur)
SRC=[[0,S[1]-0.05,"Source: administrator's statement, 3 Nov 2026, via halfwheel and cigars-connect"],
 [S[1]-0.05,S[2]-0.05,'Source: audit report 2025 · Photo: Leah Raatz / Tourist-Info Waldshut-Tiengen, CC BY-SA 4.0'],
 [S[2]-0.05,S[3]-0.05,'Source: audit report 2025 · Bundestag lobby register · Photo: ireas, CC BY-SA 4.0'],
 [S[3]-0.05,w(3,'On')-0.1,'Source: audit report 2025, section 4.2'],
 [w(3,'On')-0.1,S[4]-0.05,'Sources: finews, 14 Sep 2026; halfwheel · Photo: Tourist-Info Waldshut-Tiengen, CC BY-SA 4.0'],
 [S[4]-0.05,S[5]-0.05,'Source: Amtsgericht Waldshut-Tiengen, 4 IN 194/26 · insolvenzbekanntmachungen.de'],
 [S[5]-0.05,S[6]-0.05,"Source: administrator's statement, 3 Nov 2026, via cigars-connect · Photo: Tourist-Info W-T, CC BY-SA 4.0"],
 [S[6]-0.05,S[7]-0.05,"Source: the administrator's letter, via halfwheel · Photo: Amio Cajander, CC BY-SA 2.0"],
 [S[7]-0.05,S[8]-0.05,'Sources: DOJ & US Treasury, 14 Oct 2025; Reg. (EU) 2026/1895 · Photo: Amio Cajander, CC BY-SA 2.0'],
 [S[8]-0.05,w(9,'Next')-0.1,'Sources: halfwheel; Tobacco Reporter · trade-press analysis · Photo: Yulka-lucia, CC BY-SA 4.0'],
 [w(9,'Next')-0.1,ENDT,'Source: court notice 4 IN 194/26 · Photo: Leah Raatz / Tourist-Info W-T, CC BY-SA 4.0'],
 [ENDT,TOTAL+1,'Sources in the caption']]
json.dump(dict(SHOTS=sh,CH=CH,SRC=SRC,TOTAL=TOTAL,ENDT=ENDT),open('timeline.json','w'),ensure_ascii=False)
print('shots',len(sh),'TOTAL',TOTAL,'ENDT',ENDT)
for s in sh: print(round(s['t0'],2),round(s['t1']-s['t0'],2),s['bg'],[e[0] for e in s['els']])
