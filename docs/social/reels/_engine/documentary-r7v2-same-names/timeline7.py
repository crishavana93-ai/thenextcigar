import json
T=json.load(open('vo/timing.json')); LEAD=0.7
W=[[a+LEAD,b+LEAD,w,l] for (a,b,w,l) in T['words']]
S={int(k):v[0]+LEAD for k,v in T['starts'].items()}
def w(line,word,after=0):
    for x in W:
        if x[3]==line and x[0]>=after and x[2].lower().strip('.,:?—%').startswith(word.lower()): return x[0]
    raise Exception((line,word))
VO_END=T['vo_end']+LEAD; ENDT=round(VO_END+0.12,3); TOTAL=round(ENDT+3.2,2)
sh=[]
def add(t0,t1,bg,els=None,**kw): sh.append(dict(t0=round(t0,3),t1=round(t1,3),bg=bg,els=els or [],**kw))
# L0 hook: poster
add(0,S[1]-0.05,'solid',[['poster',-1,'push']])
# L1 who-owns: havana photo + ownership slot; then STG card at "Its own annual report"
t_ar=w(1,'Its')
add(S[1]-0.05,t_ar-0.12,'img:photos/havana_capitolio.jpg',[['slot_own',w(1,'In',after=S[1]+1.0)-0.1,'']],win=True)
add(t_ar-0.12,S[2]-0.05,'solid',[['c_stg',t_ar,'']])
# L2 one man
add(S[2]-0.05,S[3]-0.05,'ember',[['k_man',S[2],'slam']],win=True)
# L3 exile: map Cuba->US
add(S[3]-0.05,S[4]-0.05,'map:m_cu',wipe=True)
# L4 registrations: punch_top + 1912 card
add(S[4]-0.05,S[5]-0.05,'solid',[['c_punch',S[4],''],['c_1912',w(4,'ended')-0.2,'']],win=True)
# L5 $700k quote
add(S[5]-0.05,S[6]-0.05,'img:photos/ybor_day.jpg',[['q_ca',S[5],'']],win=True)
# L6 1973 transfer: tampa factory + assignment card
add(S[6]-0.05,S[7]-0.05,'img:photos/tampa_factory.jpg',[['c_a73',S[6]+0.2,'']],win=True)
# L7 1997: assign_1997 then 10-K at "Its filing"
t_f=w(7,'Its')
add(S[7]-0.05,t_f-0.12,'img:photos/ybor_night.jpg',[['c_a97',S[7]+0.1,'']],win=True)
add(t_f-0.12,S[8]-0.05,'solid',[['c_10k',t_f,'']])
# L8 timeline over Copenhagen
add(S[8]-0.05,S[9]-0.05,'img:photos/nyhavn_houses.jpg',[['tl',S[8],'']],wipe=True,tl=[S[8]+0.1,w(8,'In',after=S[8]+2.5),w(8,'merged')-0.3])
# L9 owner card then map full at "In Havana"
t_h=w(9,'In',after=S[9]+3.0)
add(S[9]-0.05,t_h-0.12,'solid',[['c_owner',S[9],'']],win=True)
add(t_h-0.12,S[10]-0.05,'map:m_full',wipe=True)
# L10 same names
add(S[10]-0.05,ENDT,'ember',[['k_two',S[10],'slam']])
add(ENDT,TOTAL+1,'solid')
CH=[];cur=[]
KEY=['Cuba','Denmark','America','Habanos','General','Cigar','Scandinavian','Tobacco','Danish','annual','report','one','man','Fernando','Palicio','nationalised','1912','company','seven','hundred','thousand','dollars','Villazon','Tampa','July','1973','January','1997','purchase','price','acquisition','ninety-one','million','Swedish','Match','2000','2010','merged','owner','both','Same','Two','owners','paper','trail']
for i,x in enumerate(W):
    k=any(x[2].strip('.,:?—%$').lower().startswith(kw.lower()) for kw in KEY)
    cur.append([x[0],x[1],x[2],k]); endp=x[2][-1] in '.,?:'; ng=(W[i+1][0]-x[1]) if i+1<len(W) else 9
    if len(cur)>=4 or endp or ng>0.3: CH.append(cur);cur=[]
if cur:CH.append(cur)
SRC=[[0,S[1]-0.05,'Sources: USPTO; SEC; STG Annual Report 2025 · Photo: James E. Scholz, CC BY-SA 4.0'],
 [S[1]-0.05,t_ar-0.12,'Sources: habanos.com; STG Annual Report 2025 · Photo: Yulka-lucia, Wikimedia Commons, CC BY-SA 4.0'],
 [t_ar-0.12,S[2]-0.05,'Source: STG Annual Report 2025, group companies (p.143)'],
 [S[2]-0.05,S[3]-0.05,'Source: USPTO TSDR records · Cigar Aficionado, Jan/Feb 2018'],
 [S[3]-0.05,S[4]-0.05,'Source: Cigar Aficionado, Jan/Feb 2018 — after the mass nationalisation'],
 [S[4]-0.05,S[5]-0.05,'Source: USPTO TSDR, Reg. 833576 & 836999; Reg. 86340 (1912) · generated 16 Dec 2026'],
 [S[5]-0.05,S[6]-0.05,'Source: Cigar Aficionado, Jan/Feb 2018 · Photo: MatthewHoobin, CC0'],
 [S[6]-0.05,S[7]-0.05,'Source: USPTO assignment records, Reel/Frame 244/0764 · Photo: James E. Scholz, CC BY-SA 4.0'],
 [S[7]-0.05,t_f-0.12,'Source: USPTO assignment records, Reel/Frame 1555/0988 · Photo: MatthewHoobin, CC BY-SA 4.0'],
 [t_f-0.12,S[8]-0.05,'Source: General Cigar Holdings 10-K, SEC, filed 27 Feb 1998, Note 3'],
 [S[8]-0.05,S[9]-0.05,'Sources: Swedish Match 20-F (SEC); STG Annual Report 2025 · Photo: Nyhavn — Chad Kainz, CC BY 2.0'],
 [S[9]-0.05,t_h-0.12,'Source: USPTO TSDR, current owner · generated 16 Dec 2026'],
 [t_h-0.12,S[10]-0.05,'Sources: habanos.com; USPTO TSDR'],
 [S[10]-0.05,ENDT,'Information, not advertising · sources in the caption'],
 [ENDT,TOTAL+1,'Sources in the caption']]
json.dump(dict(SHOTS=sh,CH=CH,SRC=SRC,TOTAL=TOTAL,ENDT=ENDT),open('timeline.json','w'),ensure_ascii=False)
print('TOTAL',TOTAL,'ENDT',ENDT)
for s in sh: print(round(s['t0'],2),round(s['t1']-s['t0'],2),s['bg'],[e[0] for e in s['els']])
