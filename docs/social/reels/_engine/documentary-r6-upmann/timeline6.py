import json,sys
V=sys.argv[1]
T=json.load(open(f'vo/timing_{V}.json')); LEAD=0.7
W=[[a+LEAD,b+LEAD,w,l] for (a,b,w,l) in T['words']]
S={int(k):v[0]+LEAD for k,v in T['starts'].items()}
def w(line,word,after=0):
    for x in W:
        if x[3]==line and x[0]>=after and x[2].lower().strip('.,:?—%“”"').startswith(word.lower()): return x[0]
    raise Exception((line,word))
VO_END=T['vo_end']+LEAD; ENDT=round(VO_END+0.12,3); TOTAL=round(ENDT+3.2,2)
sh=[]
def add(t0,t1,bg,els=None,**kw): sh.append(dict(t0=round(t0,3),t1=round(t1,3),bg=bg,els=els or [],**kw))
add(0,S[1]-0.05,'solid',[['poster',-1,'push']])
add(S[1]-0.05,S[2]-0.05,'img:photos/factory_1910_crop.jpg',[['slot_found',S[1]+0.3,'']],win=True)
add(S[2]-0.05,S[3]-0.05,'solid',[['c_tsdr',S[2],'']],win=True)
t_own=S[3]+4.2
add(S[3]-0.05,t_own-0.12,'img:photos/fortlauderdale_aerial.jpg',[['slot_tusa',S[3]+0.2,'']],win=True)
add(t_own-0.12,S[4]-0.05,'solid',[['c_owner',t_own,'']])
add(S[4]-0.05,S[5]-0.05,'ember',[['k_never',S[4]+0.3,'slam']],win=True)
add(S[5]-0.05,S[6]-0.05,'solid',[['q_turm',S[5],'']],win=True)
add(S[6]-0.05,S[7]-0.05,'map:m_dr',[['st_cut',S[6]+0.8,'stamp']],wipe=True)
add(S[7]-0.05,S[8]-0.05,'map:m_hn',[['st_first',S[7]+1.0,'stamp']],wipe=True)
add(S[8]-0.05,S[9]-0.05,'solid',[['rec_gibb',S[8],'']],win=True)
add(S[9]-0.05,ENDT,'ember',[['k_end',S[9]+0.2,'slam']])
add(ENDT,TOTAL+1,'solid')
CH=[];cur=[]
KEY=['oldest','owner','name','1844','Havana','banker','Habanos','America','1912','trademark','Tabacalera','Altadis','never','said','halfwheel','Turmeric','Capital','equity','ruling','families','sanctions','cut','factory','first','record','Honduras','Dominican','April','chief','whisky','unnamed','unannounced','hundred','eighty-two','businesses','file']
for i,x in enumerate(W):
    k=any(x[2].strip('.,:?—%“”"').lower().startswith(kw.lower()) for kw in KEY)
    cur.append([x[0],x[1],x[2],k]); endp=x[2][-1] in '.,?:'; ng=(W[i+1][0]-x[1]) if i+1<len(W) else 9
    if len(cur)>=4 or endp or ng>0.3: CH.append(cur);cur=[]
if cur:CH.append(cur)
SRC=[[0,S[1]-0.05,'Sources: USPTO TSDR; halfwheel · Portrait c. 1850, public domain'],
 [S[1]-0.05,S[2]-0.05,'Source: Habanos S.A. brand history · Photo: the Havana factory, 1910 — William Gill, public domain'],
 [S[2]-0.05,S[3]-0.05,'Source: USPTO TSDR, Reg. 89,518 · generated 16 Dec 2026'],
 [S[3]-0.05,t_own-0.12,'Sources: halfwheel; company announcements · Photo: Fort Lauderdale — Yanjipy, Wikimedia Commons, CC BY-SA 4.0'],
 [t_own-0.12,S[4]-0.05,'Source: USPTO TSDR, current owner · generated 16 Dec 2026'],
 [S[4]-0.05,S[5]-0.05,'Source: halfwheel, 19 Oct 2026 — “Tabacalera USA has not publicly announced it”'],
 [S[5]-0.05,S[6]-0.05,'Source: halfwheel, 14 Apr 2026 & 27 Feb 2026 · attributed reporting, unconfirmed by the company'],
 [S[6]-0.05,S[7]-0.05,'Sources: halfwheel, Dec 2025; cigar-coop/El Confidencial, May 2026 (OFAC provisional licences)'],
 [S[7]-0.05,S[8]-0.05,'Source: Nicotine Insider, 19 May 2026 — US premium cigar imports'],
 [S[8]-0.05,S[9]-0.05,'Source: halfwheel, 14 Apr 2026'],
 [S[9]-0.05,ENDT,'Information, not advertising · sources in the caption'],
 [ENDT,TOTAL+1,'Sources in the caption']]
json.dump(dict(SHOTS=sh,CH=CH,SRC=SRC,TOTAL=TOTAL,ENDT=ENDT),open(f'timeline_{V}.json','w'),ensure_ascii=False)
print(V,'TOTAL',TOTAL,'ENDT',ENDT)
for s in sh: print(round(s['t0'],2),round(s['t1']-s['t0'],2),s['bg'],[e[0] for e in s['els']])
