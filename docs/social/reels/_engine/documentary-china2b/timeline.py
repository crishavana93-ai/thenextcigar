import json
T=json.load(open('vo/timing.json')); W=T['words']; S={int(k):v[0] for k,v in T['starts'].items()}
def w(line,word,after=0):
    for x in W:
        if x[3]==line and x[0]>=after and x[2].lower().strip('.,').startswith(word.lower()): return x[0]
    raise Exception((line,word))
VO_END=T['vo_end']; ENDT=w(11,'and',S[11]+3)-0.1; TOTAL=round(VO_END+1.6,2)
sh=[]
def add(t0,t1,bg,els=None,**kw): sh.append(dict(t0=round(t0,3),t1=round(t1,3),bg=bg,els=els or [],**kw))
P=w(0,'Since')-0.1
add(0,P,'solid',[['poster',-1,'']])
add(P,S[1]-0.05,'v:beijing:2',[['held',P+0.05,'slam']],wipe=True)
add(S[1]-0.05,w(1,'According'),'solid',[['slot',S[1],'']],win=True)
add(w(1,'According'),w(1,'owns'),'solid',[['q_hw1',w(1,'According'),'']])
add(w(1,'owns'),w(1,'Allied'),'map:m1')
add(w(1,'Allied'),S[2]-0.05,'img:img/mad1.jpg',[['cnt571',w(1,'Allied'),'slam']],wipe=True)
add(S[2]-0.05,S[3]-0.05,'v:havana:6',[['own',S[2],'']],win=True)
add(S[3]-0.05,w(3,'company'),'solid',[['own',S[3]-0.6,'']],split=True)
add(w(3,'company'),S[4]-0.05,'map:m2',wipe=True)
add(S[4]-0.05,S[5]-0.05,'v:beijing:6',[['kick',S[4],'slam']],win=True)
add(S[5]-0.05,w(5,'announces'),'v:gavel:0',[['c_doj0',S[5]+0.05,'']])
add(w(5,'announces'),w(5,'bitcoin'),'solid',[['c_doj1',w(5,'announces')+0.05,'']])
add(w(5,'bitcoin'),S[6]-0.05,'v:hk:2',[['cnt15',w(5,'bitcoin'),'slam']],wipe=True)
add(S[6]-0.05,w(6,'He'),'solid',[['c_doj2',S[6],'']],win=True)
add(w(6,'He'),w(6,'his'),'solid',[['c_doj3',w(6,'He'),'']])
add(w(6,'his'),S[7]-0.05,'solid',[['c_star',w(6,'his'),'']],wipe=True)
add(S[7]-0.05,w(7,'UK'),'solid',[['c_ofac',S[7],'']],win=True)
add(w(7,'UK'),S[8]-0.05,'v:london:6',[['st_uk',w(7,'UK'),'stamp']],wipe=True)
add(S[8]-0.05,w(8,'sends'),'img:img/pp1.jpg',[['st_jan',S[8]+0.3,'stamp']],win=True)
add(w(8,'sends'),S[9]-0.05,'map:m3')
add(S[9]-0.05,w(9,'prosecutors'),'v:beijing:2')
add(w(9,'prosecutors'),S[10]-0.05,'solid',[['c_ag',w(9,'prosecutors'),'']],wipe=True)
add(S[10]-0.05,w(10,'throws'),'v:carib:3',[['lbl_bvi',w(10,'British'),'']],win=True)
add(w(10,'throws'),w(10,'New'),'solid',[['q_hw2',w(10,'throws'),'']])
add(w(10,'New'),S[11]-0.05,'v:gavel:5',[['court',w(10,'New'),'slam']],wipe=True)
add(S[11]-0.05,w(11,'The',S[11]+1),'v:havana:9',[['quarter',S[11],'slam']],win=True)
add(w(11,'The',S[11]+1),ENDT,'v:beijing:8',[['held',w(11,'custody'),'slam']])
add(ENDT,TOTAL+1,'solid')
# captions
CH=[];cur=[]
KEY=['2025','2026','$15','15','Chen','Zhi','57.1','half','quarter','China','baseless','innocent','Treasury','UK','halfwheel','Allied','Habanos','Cuban','Virgin','court','death','January','July','October']
for i,x in enumerate(W):
    k=any(x[2].strip('.,%').startswith(kw) for kw in KEY)
    cur.append([x[0],x[1],x[2],k]); endp=x[2][-1] in '.,?'; ng=(W[i+1][0]-x[1]) if i+1<len(W) else 9
    if len(cur)>=4 or endp or ng>0.3: CH.append(cur);cur=[]
if cur:CH.append(cur)
SRC=[[0,S[1]-0.05,'Sources: halfwheel (Sep 2026); Global Initiative (Jan 2026)'],
 [S[1]-0.05,S[4]-0.05,'Sources: halfwheel (Sep & Nov 2026); Reuters (Feb 2025); Habanos S.A.'],
 [S[4]-0.05,S[6]-0.05,'Source: US Department of Justice (EDNY), 14 Oct 2025 · Footage: Pexels'],
 [S[6]-0.05,w(6,'his'),'Source: US Department of Justice (EDNY), 14 Oct 2025'],
 [w(6,'his'),S[7]-0.05,'Source: AFP via The Star, 12 Nov 2025'],
 [S[7]-0.05,S[8]-0.05,'Sources: US Treasury (OFAC) and UK Government, 14 Oct 2025 · Footage: Pexels'],
 [S[8]-0.05,S[9]-0.05,'Sources: OCCRP; Global Initiative (Jan 2026) · Photo: Pexels'],
 [S[9]-0.05,S[10]-0.05,'Source: AGBrief citing Caixin, 29 Jul 2026 · Footage: Pexels'],
 [S[10]-0.05,S[11]-0.05,'Sources: halfwheel (Nov 2026); Comsure (Dec 2026) · Footage: Pexels'],
 [S[11]-0.05,ENDT,'Sources in the caption · Footage: Pexels']]
json.dump(dict(SHOTS=sh,CH=CH,SRC=SRC,TOTAL=TOTAL,ENDT=ENDT),open('timeline.json','w'),ensure_ascii=False)
print('shots',len(sh),'TOTAL',TOTAL,'ENDT',round(ENDT,2))
for s in sh: print(round(s['t0'],2),round(s['t1']-s['t0'],2),s['bg'])
