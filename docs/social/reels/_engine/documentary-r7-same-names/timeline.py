import json
T=json.load(open('vo/timing.json')); W=T['words']; S={int(k):v[0] for k,v in T['starts'].items()}
def w(line,word,after=0):
    for x in W:
        if x[3]==line and x[0]>=after and x[2].lower().strip('.,:').startswith(word.lower()): return x[0]
    raise Exception((line,word))
VO_END=T['vo_end']; ENDT=w(9,'Which')-0.1; TOTAL=round(VO_END+1.9,2)
sh=[]
def add(t0,t1,bg,els=None,**kw): sh.append(dict(t0=round(t0,3),t1=round(t1,3),bg=bg,els=els or [],**kw))
P=w(0,'In')-0.1
add(0,P,'solid',[['poster',-1,'']])
add(P,S[1]-0.05,'solid',[['two',P,'']],win=True,two=[w(0,'Cuba')-0.2,w(0,'United')-0.1])
add(S[1]-0.05,S[2]-0.05,'v:havana:2',[['k_names',S[1],'slam']],wipe=True)
add(S[2]-0.05,w(2,'Fernando')-0.15,'v:havana:6',win=True)
add(w(2,'Fernando')-0.15,S[3]-0.05,'img:photo/hav_blur.jpg',[['namec',w(2,'Fernando')-0.1,'']],wipe=True)
add(S[3]-0.05,w(3,'registered')-0.1,'solid',[['r_punch',S[3],'']],win=True)
add(w(3,'registered')-0.1,S[4]-0.05,'solid',[['r_hoyo',w(3,'registered'),'']],wipe=True)
add(S[4]-0.05,w(4,'Villazon')-0.1,'solid',[['r_asg',S[4],'']],win=True)
add(w(4,'Villazon')-0.1,w(4,'The')-0.1,'map:m1')
add(w(4,'The')-0.1,S[5]-0.05,'solid',[['q_ca',w(4,'The'),'']],wipe=True)
add(S[5]-0.05,w(5,'Its')-0.1,'solid',[['tl',S[5],'']],win=True,tl=[S[5]+0.2,None,None,None])
add(w(5,'Its')-0.1,w(5,'purchase')-0.1,'solid',[['r_sec',w(5,'Its'),'']],wipe=True)
add(w(5,'purchase')-0.1,S[6]-0.05,'solid',[['cnt91',w(5,'purchase')-0.1,'slam']],win=True)
add(S[6]-0.05,S[7]-0.05,'solid',[['tl',S[6],'']],win=True,tl=[S[6]-0.4,w(6,'control')-0.2,w(6,'rest')-0.2,w(6,'2010')-0.2])
add(S[7]-0.05,w(7,'lists')-0.1,'map:m4',win=True)
add(w(7,'lists')-0.1,S[8]-0.05,'solid',[['c_stg',w(7,'lists'),''],['st100',w(7,'hundred'),'stamp']],wipe=True)
add(S[8]-0.05,S[9]-0.05,'solid',[['r_own',S[8],'']],win=True)
add(S[9]-0.05,ENDT,'v:havana:0',[['k_same',S[9],'slam']],wipe=True)
add(ENDT,TOTAL+1,'solid')
CH=[];cur=[]
KEY=['Punch','Hoyo','Monterrey','Palicio','Fernando','1967','1973','1997','2000','2005','2010','2025','Villazon','Tampa','General','Habanos','Danish','Denmark','STG','ninety-one','hundred','seven','SEC','Swedish','Scandinavian','live','owner']
for i,x in enumerate(W):
    k=any(x[2].strip('.,:%').startswith(kw) for kw in KEY)
    cur.append([x[0],x[1],x[2],k]); endp=x[2][-1] in '.,?:'; ng=(W[i+1][0]-x[1]) if i+1<len(W) else 9
    if len(cur)>=4 or endp or ng>0.3: CH.append(cur);cur=[]
if cur:CH.append(cur)
SRC=[[0,S[1]-0.05,'Sources: Habanos S.A.; STG Annual Report 2025'],
 [S[1]-0.05,S[3]-0.05,'Sources: USPTO; Cigar Aficionado (2018) · Footage & photo: Pexels'],
 [S[3]-0.05,S[4]-0.05,'Source: USPTO TSDR, Reg. Nos. 833576 and 836999'],
 [S[4]-0.05,w(4,'The')-0.1,'Source: USPTO assignment records (recorded 30 Nov 1973)'],
 [w(4,'The')-0.1,S[5]-0.05,'Source: Cigar Aficionado, "What\'s in a Brand Name" (2018)'],
 [S[5]-0.05,S[6]-0.05,'Source: General Cigar Holdings 10-K, fiscal 1997 (SEC)'],
 [S[6]-0.05,S[7]-0.05,'Sources: Swedish Match 20-F (2005); STG'],
 [S[7]-0.05,S[8]-0.05,'Source: STG Annual Report 2025, p. 143'],
 [S[8]-0.05,S[9]-0.05,'Source: USPTO TSDR, checked 14 Dec 2026'],
 [S[9]-0.05,ENDT,'Sources in the caption · Footage: Pexels']]
json.dump(dict(SHOTS=sh,CH=CH,SRC=SRC,TOTAL=TOTAL,ENDT=ENDT),open('timeline.json','w'),ensure_ascii=False)
print('shots',len(sh),'TOTAL',TOTAL,'ENDT',round(ENDT,2))
for s in sh: print(round(s['t0'],2),round(s['t1']-s['t0'],2),s['bg'],[e[0] for e in s['els']])
