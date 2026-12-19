import json, sys, math
V='E1'
T=json.load(open('vo/timing_E1.json')); LEAD=0.7
W=[[a+LEAD,b+LEAD,w,l] for (a,b,w,l) in T['words']]
S={int(k): v[0]+LEAD for k,v in T['starts'].items()}
ENDT=round(T['vo_end']+LEAD+0.12,3)
TOTAL=round(ENDT+2.8,2)
NL=max(S)+1
MAXSHOT=1.25

LINKS=[
 dict(yr='1920s',     nm='The Cuban Electric Company', sub='Havana &middot; the national grid'),
 dict(yr='1960',      nm='Seized',                     sub='Nationalised by the Cuban government'),
 dict(yr='the owner', nm='Ebasco Industries',          sub='Parent of the claimant since before the seizure'),
 dict(yr='1969',      nm='Boise Cascade',              sub='Acquires Ebasco Industries'),
 dict(yr='2003',      nm='OfficeMax',                  sub='Boise Cascade buys OfficeMax for $1.1bn'),
 dict(yr='2013',      nm='Office Depot',               sub='Merges with OfficeMax'),
 dict(yr='2025',      nm='Atlas Holdings',             sub='Agreed 22 Sep 2025 &middot; completed 10 Dec 2025 &middot; about $1bn'),
 dict(yr='July 2026', nm='$803,000,000',               sub='Cuban Electric Co. v. Uni&oacute;n El&eacute;ctrica &middot; $267.6m, trebled', hot=True),
]
ROWS=[
 dict(rk='1st',      amt='$267,568,413.62', who='Cuban Electric Company', hi=True),
 dict(rk='2nd',      amt='$130,679,758.02', who='International Telephone &amp; Telegraph'),
 dict(rk='3rd',      amt='$108,975,062.13', who='North American Sugar Industries'),
 dict(rk='',         amt='$9,179,700.88',   who='Havana Docks &mdash; won its Supreme Court round, May 2026; case continues'),
 dict(rk='smallest', amt='$1.00',           who='Sara W. Fishman', last=True),
]
CR={c['label']:c for c in json.load(open('doc/crops.json'))}
def D(label,tag,wb,top=430):
    c=CR[label]; hl=c.get('hl')
    return dict(src=c['file'],hls=([hl] if hl else []),tag=tag,wb=wb,top=top)
SCOT='supremecourt.gov &middot; Exxon Mobil v. Corporaci\u00f3n Cimex, 609 U.S. 108, 111 (2026)'
SEC ='sec.gov &middot; The ODP Corporation &middot; Form 8-K, 10 December 2025'

BG=['img:photos/hav_galiano.jpg','img:photos/hav_presidents.jpg','img:photos/hav_bruzon.jpg',
    'img:photos/sugar_mill.jpg','img:photos/hav_granamerica.jpg','img:photos/hav_willies.jpg',
    'img:photos/sugar_ref.jpg','img:photos/hav_rosita.jpg']
FRAME=[(1.06,0,0,-26),(1.30,-200,140,30),(1.16,170,-110,-34),(1.44,40,210,26),
       (1.22,-140,-160,36),(1.58,200,110,-30),(1.12,-60,190,40),(1.36,140,-190,-24)]

sh=[]
def add(t0,t1,bg,**kw): sh.append(dict(t0=round(t0,3),t1=round(t1,3),bg=bg,els=[],**kw))

TOKEN=dict(a='$267,568,413.62', b='CERTIFIED 1970 \u00b7 NEVER PAID', top=258)

# per spoken line: what the beat is
# ('chain', focus_index) | ('chainspan', first, last) | ('ledger', n_rows) | others
def beats_for(ln, n):
    if ln==1:  return [('token_reg',None)]*n
    if ln==2:  return [('stamp',None)]*n
    if ln==3:  return [('chain',0),('chain',1)][:max(1,n)] + [('chain',1)]*max(0,n-2)
    if ln==4:  return [('chain',2),('chain',3)] + [('chain',3)]*max(0,n-2)
    if ln==5:  return [('chain',4),('chain',5)] + [('chain',5)]*max(0,n-2)
    if ln==6:  # alternate the card with the fact that makes it strange
               return [('chain5push',None) if i%2 else ('chain',5) for i in range(n)]
    if ln==7:  return [('chain',6)]*(n-1) + [('doc_sec',None)]
    if ln==8:  return [('chain',7)]*n
    if ln==9:  return [('quote',None)]*n
    if ln==10: return [('ledger',min(4,i+2)) for i in range(n)]
    if ln==11: return [('ledger',5)]*n
    return [(None,None)]*n

COVER_END=4.6
hook_end=S[1]-0.05
add(0,min(COVER_END,hook_end),'solid'); sh[-1]['els']=[['poster',-1,'poster']]
# rest of the hook: the Castro line from the opinion
if hook_end-COVER_END>0.5:
    nh=max(1,math.ceil((hook_end-COVER_END)/MAXSHOT))
    for k in range(nh):
        a=COVER_END+(hook_end-COVER_END)*k/nh; b=COVER_END+(hook_end-COVER_END)*(k+1)/nh
        fr=FRAME[k%len(FRAME)]
        add(a,b,BG[k%len(BG)],z=fr[0],dx=fr[1],dy=fr[2],pan=fr[3],win=(k==0),
            doc=D('castro2','609 U.S. 108, 111 (2026)',SCOT,470)|{'at':round(a,3)})

for ln in range(1,NL):
    t0=S[ln]-0.05
    t1=(S[ln+1]-0.05) if (ln+1) in S else ENDT
    dur=t1-t0; n=max(1,math.ceil(dur/MAXSHOT))
    bts=beats_for(ln,n)
    for k in range(n):
        a=t0+dur*k/n; b=t0+dur*(k+1)/n
        fr=FRAME[(ln*3+k)%len(FRAME)]
        kw=dict(z=fr[0],dx=fr[1],dy=fr[2],pan=fr[3])
        if k==0: kw['win']=True
        kind,arg=bts[k] if k<len(bts) else (None,None)
        if kind=='chain5push':
            kw['chain']=dict(links=LINKS[:6],focus=5,at=round(a,3),push=True)
            kw['token']=dict(a='OWNS 88%',b='OF THE CLAIMANT \u00b7 ODP 10-K',top=258,at=round(a,3))
        elif kind=='chain':
            kw['chain']=dict(links=LINKS[:arg+1],focus=arg,at=round(a,3))
            kw['token']=dict(TOKEN,at=round(t0,3)) if arg<7 else None
            if kw['token'] is None: del kw['token']
        elif kind=='token_reg':
            toks=[dict(a='8,821',b='CLAIMS FILED',top=300),
                  dict(a='5,913',b='CERTIFIED AWARDS',top=300),
                  dict(a='$1,902,202,284.95',b='PRINCIPAL',top=300)]
            kw['token']=dict(toks[min(k,2)],at=round(a,3))
        elif kind=='stamp':
            kw['stamp']=dict(a='AMOUNT OF FUND: $0',b='NOTHING HAS EVER BEEN PAID',top=560,at=round(t0,3))
        elif kind=='doc_sec':
            kw['chain']=dict(links=LINKS[:7],focus=6,at=round(t0,3))
            kw['doc']=D('sec8k_dec','Completed 10 December 2025',SEC,980)|{'at':round(a,3)}
        elif kind=='quote':
            kw['quote']=dict(q='&ldquo;These claims are a veto,<br>not a nuisance.&rdquo;',
                             by='Davy Karkason, founding attorney, Transnational Matters PLLC &middot; Bloomberg, 11 September 2026',
                             top=500,at=round(t0,3))
        elif kind=='ledger':
            kw['ledger']=dict(rows=ROWS[:arg],top=150,at=round(t0,3))
        add(a,b,BG[(ln*2+k)%len(BG)],**kw)

add(ENDT,TOTAL+1,'solid')

CH=[];cur=[]
KEY=['Castro','Yankee','property','Supreme','Court','eight','thousand','five','certified','billion',
     'zero','paid','largest','Cuban','Electric','Ebasco','Boise','Cascade','OfficeMax','Office','Depot',
     'private','equity','billion','sued','electricity','eight','hundred','three','million','veto','nuisance',
     'Marriott','Starwood','dock','thirty-first','cruise','dollar','sixty-six','moving','queue']
for i,x in enumerate(W):
    k=any(x[2].strip('.,:?\u2014%\u201c\u201d"\'').lower().startswith(q.lower()) for q in KEY)
    cur.append([x[0],x[1],x[2],k])
    if len(cur)>=4 or x[2][-1] in '.,?:' or ((W[i+1][0]-x[1]) if i+1<len(W) else 9)>0.3:
        CH.append(cur);cur=[]
if cur: CH.append(cur)

def ls(n): return S[n]-0.05 if n in S else ENDT
SRC=[
 [0,ls(1),'Sources: U.S. Supreme Court, Exxon Mobil v. Corporaci\u00f3n Cimex, 609 U.S. 108 (2026) \u00b7 Photo: Galiano Street, Havana (public domain)'],
 [ls(1),ls(3),'Source: justice.gov/fcsc/claims-against-cuba \u2014 Program Overview, opened 18 Dec 2026'],
 [ls(3),ls(7),'Sources: FCSC Decision CU-4122, 19 Aug 1970 (A&FP held 87.75% of Cuban Electric) \u00b7 ODP Corporation 10-K: owns 88% of a subsidiary that formerly owned assets in Cuba \u00b7 Photos: Havana, public domain'],
 [ls(7),ls(9),'Sources: SEC Form 8-K, The ODP Corporation, completed 10 Dec 2025 \u00b7 Cuban Electric Co. v. Uni\u00f3n El\u00e9ctrica, No. 1:26-cv-02675 (D.D.C., filed 29 July 2026)'],
 [ls(9),ls(10),'Quoted in Bloomberg, 11 September 2026'],
 [ls(10),ls(11),'Sources: FCSC Cuba Claims Program list of claims, justice.gov \u00b7 Havana Docks Corp. v. Royal Caribbean Cruises, 608 U.S. 235 (21 May 2026) \u2014 vacated and remanded'],
 [ls(11),ENDT,'All figures from the FCSC Cuba Claims Program list of claims (justice.gov) \u00b7 ranks per the Commission\u2019s Ten Highest Certifications of Loss'],
 [ENDT,TOTAL+1,'Sources in the caption'],
]
json.dump(dict(SHOTS=sh,CH=CH,SRC=SRC,TOTAL=TOTAL,ENDT=ENDT),open('timeline_E1.json','w'),ensure_ascii=False)
content=sh[1:-1]
print(f"E1 TOTAL {TOTAL}s frames {int(TOTAL*30)} shots {len(sh)} longest {max(s['t1']-s['t0'] for s in content):.2f}s avg {sum(s['t1']-s['t0'] for s in content)/len(content):.2f}s")
print(f"   chain {sum(1 for s in content if 'chain' in s)}  ledger {sum(1 for s in content if 'ledger' in s)}  doc {sum(1 for s in content if 'doc' in s)}  token {sum(1 for s in content if 'token' in s)}")
