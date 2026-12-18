import json
T=json.load(open('vo/timing.json')); W=T['words']; S={int(k):v[0] for k,v in T['starts'].items()}
def w(line,word,after=0):
    for x in W:
        if x[3]==line and x[0]>=after and x[2].lower().strip('.,:?').startswith(word.lower()): return x[0]
    raise Exception((line,word))
VO_END=T['vo_end']; ENDT=w(11,'Comment')-0.12; TOTAL=round(VO_END+1.9,2)
sh=[]
def add(t0,t1,bg,els=None,**kw): sh.append(dict(t0=round(t0,3),t1=round(t1,3),bg=bg,els=els or [],**kw))
P=w(0,'In')-0.1
add(0,P,'solid',[['poster',-1,'']])
add(P,w(0,'On')-0.08,'ember',[['cnt130',P,'']],win=True)
add(w(0,'On')-0.08,S[1]-0.05,'ember',[['cnt130',P,''],['st_purpose',w(0,'On'),'stamp']])
add(S[1]-0.05,S[2]-0.05,'solid',[['k_who',S[1],'slam']],wipe=True)
add(S[2]-0.05,w(2,'A')-0.12,'map:mhg',win=True)
add(w(2,'A')-0.12,S[3]-0.05,'solid',[['slot_sw',w(2,'A')-0.05,'']],wipe=True)
add(S[3]-0.05,w(3,'eleven')-0.15,'solid',[['c_time1',S[3],'']],win=True)
add(w(3,'eleven')-0.15,S[4]-0.05,'solid',[['c_time2',w(3,'eleven')-0.1,'']],wipe=True)
add(S[4]-0.05,w(4,'and')-0.1,'img:assets/zino-rothschild-cellar-1984.png',[['lab_zino',S[4]+0.2,''],['cred_zino',S[4]+0.2,'']],win=True)
add(w(4,'and')-0.1,S[5]-0.05,'img:assets/zino-rothschild-cellar-1984.png',[['q_tv',w(4,'and'),'']])
add(S[5]-0.05,S[6]-0.05,'solid',[['q_cuba',S[5],'']],wipe=True)
add(S[6]-0.05,S[7]-0.05,'solid',[['r_contract',S[6],'']],win=True)
add(S[7]-0.05,w(7,'Trademark')-0.1,'solid',[['k_paper',S[7],'slam']],wipe=True)
add(w(7,'Trademark')-0.1,w(7,'A',after=S[7]+2)-0.12,'solid',[['tl',w(7,'Trademark')-0.05,'']],win=True,tl=[w(7,'Trademark'),None,None])
add(w(7,'A',after=S[7]+2)-0.12,w(7,'And')-0.12,'solid',[['c_tm83',w(7,'A',after=S[7]+2)-0.05,'']],win=True)
add(w(7,'And')-0.12,S[8]-0.05,'solid',[['c_tm89',w(7,'And')-0.05,'']],wipe=True)
add(S[8]-0.05,S[9]-0.05,'solid',[['r_press',S[8],'']],win=True)
add(S[9]-0.05,S[10]-0.05,'solid',[['chain',S[9],'']],wipe=True,ch=[w(9,'Cuba')-0.05,w(9,'A')-0.05,w(9,'both')-0.05])
add(S[10]-0.05,ENDT,'solid',[['nophoto',S[10],''],['st_noph',S[10]+0.5,'stamp']],win=True)
add(ENDT,TOTAL+1,'solid')
CH=[];cur=[]
KEY=['130','thousand','burned','purpose','owned','Havana','Swiss','Geneva','eleven','million','seventy','1987','French','television','quality','name','contracts','1970','1983','1989','August','registration','December','1991','Cuba','photograph','FILE','TIME','hundred','thirty','fire','paper','fresh','fight','third']
for i,x in enumerate(W):
    k=any(x[2].strip('.,:?%').startswith(kw) for kw in KEY)
    cur.append([x[0],x[1],x[2],k]); endp=x[2][-1] in '.,?:'; ng=(W[i+1][0]-x[1]) if i+1<len(W) else 9
    if len(cur)>=4 or endp or ng>0.3: CH.append(cur);cur=[]
if cur:CH.append(cur)
SRC=[[0,P,'The Next Cigar · sources in the caption'],
 [P,S[1]-0.05,'Source: Cigar Aficionado, autumn 1993 · accounts differ on the exact year'],
 [S[1]-0.05,S[2]-0.05,'Sources in the caption'],
 [S[2]-0.05,w(2,'A')-0.12,'Sources: Cigar Aficionado 1993; company history'],
 [w(2,'A')-0.12,S[3]-0.05,'Press photo pending · Oettinger Davidoff media page'],
 [S[3]-0.05,S[4]-0.05,'Source: TIME, 9 April 1990 (archive)'],
 [S[4]-0.05,w(4,'and')-0.1,'Photo: Claude Richardet, CC BY-SA 4.0 (1984)'],
 [w(4,'and')-0.1,S[5]-0.05,'Source: Cigar Aficionado, autumn 1993'],
 [S[5]-0.05,S[6]-0.05,'Source: Cigar Aficionado, autumn 1993 (Cubatabaco officials)'],
 [S[6]-0.05,S[7]-0.05,'Source: Cigar Aficionado, autumn 1993'],
 [S[7]-0.05,w(7,'A',after=S[7]+2)-0.12,'Source: company history · Oettinger, 1970'],
 [w(7,'A',after=S[7]+2)-0.12,w(7,'And')-0.12,'Source: State Patent Bureau of Lithuania, record RL 3073'],
 [w(7,'And')-0.12,S[8]-0.05,'Source: State Patent Bureau of Lithuania, record RL 3078'],
 [S[8]-0.05,S[9]-0.05,'Source: December 1991 press release, quoted in Cigar Aficionado 1993'],
 [S[9]-0.05,S[10]-0.05,'Sources in the caption'],
 [S[10]-0.05,ENDT,'We searched press archives and photo agencies, Dec 2026'],
 [ENDT,TOTAL+1,'Sources in the caption']]
json.dump(dict(SHOTS=sh,CH=CH,SRC=SRC,TOTAL=TOTAL,ENDT=round(ENDT,3)),open('timeline.json','w'),ensure_ascii=False)
print('shots',len(sh),'TOTAL',TOTAL,'ENDT',round(ENDT,2))
for s in sh: print(round(s['t0'],2),round(s['t1']-s['t0'],2),s['bg'],[e[0] for e in s['els']])
