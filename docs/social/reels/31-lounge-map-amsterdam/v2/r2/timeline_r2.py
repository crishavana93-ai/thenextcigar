import json
T=json.load(open('vo/timing.json')); W=T['words']; ST=T['starts']; VO=T['vo_end']
TOTAL=round(VO+2.80,2)
def anchor(ln,word,nth=0):
    h=[a for a,b,w,l in W if l==ln and w.strip('.,:;?"\u201c\u201d\u2014').lower()==word.lower()]
    return h[nth] if len(h)>nth else None
def ls(i): return ST[str(i)][0]
def le(i): return round(ST[str(i)][0]+ST[str(i)][1],3)
def mid(i,f): return ls(i)+f*(le(i)-ls(i))

PH={k:f'photos/{v}.jpg' for k,v in {'rokin':'rokin','dam':'dam','vb':'vanbaerle','vb2':'vanbaerle2',
 'church':'church_canal','chouses':'canal_houses','brick':'brick_facade','white':'white_houses',
 'cwhite':'canal_white','ctrees':'canal_trees','ncanal':'night_canal','nlit':'night_lit',
 'nbridge':'night_bridge','roofs':'roofs_dusk'}.items()}
CREDIT={'photos/rokin.jpg':'Photo: Rokin, Amsterdam \u2014 Dietmar Rabich, Wikimedia Commons, CC BY-SA 4.0',
 'photos/dam.jpg':'Photo: Dam square \u2014 C messier, Wikimedia Commons, CC BY-SA 4.0',
 'photos/vanbaerle.jpg':'Photo: Van Baerlestraat \u2014 Steven Lek, CC BY-SA 4.0',
 'photos/vanbaerle2.jpg':'Photo: Van Baerlestraat trams \u2014 Thawt Hawthje, CC BY 2.0',
 'photos/church_canal.jpg':'Photo: Mattia Sacco, Pexels','photos/canal_houses.jpg':'Photo: Volker Meyer, Pexels',
 'photos/brick_facade.jpg':'Photo: Esther, Pexels','photos/white_houses.jpg':'Photo: Viktor Mogilat, Pexels',
 'photos/canal_white.jpg':'Photo: \u00d6mer G\u00fclen, Pexels','photos/canal_trees.jpg':'Photo: NENAD MARIC, Pexels',
 'photos/night_canal.jpg':'Photo: Luca Volpe Productions, Pexels','photos/night_lit.jpg':'Photo: Gabriel Guita, Pexels',
 'photos/night_bridge.jpg':'Photo: Kai Pro, Pexels','photos/roofs_dusk.jpg':'Photo: mark coenraads, Pexels'}
NIGHT={'photos/night_canal.jpg','photos/night_lit.jpg','photos/night_bridge.jpg','photos/roofs_dusk.jpg'}
L={'bes':'Source: Tabaks- en rookwarenbesluit, article 6.2(1), wetten.overheid.nl/BWBR0037160/2026-07-01',
   'nvwa':'Source: NVWA, rookverbod (nvwa.nl/onderwerpen/roken-en-tabak/rookverbod), consulted 21 December 2026',
   'ter':'Source: NVWA, \u201eRoken en vapen op terrassen: wat mag wel en wat niet?\u201d, consulted 21 December 2026',
   'wet':'Source: Tabaks- en rookwarenwet, article 10(1)(e)',
   'fine':'Source: Tabaks- en rookwarenwet article 11b and bijlage, categorie D',
   'end':'Information, not advertising \u00b7 sources in the caption'}
S=[]
def add(t0,t1,**kw):
    kw['t0']=round(t0,3); kw['t1']=round(t1,3)
    img=kw.get('img')
    if img in NIGHT: kw['dark']=0
    if img and img in CREDIT:
        b=kw.get('src',''); kw['src']=(b+' \u00b7 ' if b else '')+CREDIT[img]
    S.append(kw)

# L0 hook
a=anchor(0,'Two') or mid(0,0.55)
add(0,a,img=PH['chouses'],z=1.08,dark=1,top=1120,src=L['bes'],scrim=1,
    badge='Amsterdam',big='So what <i>is</i> allowed?',sub='Two clauses. Most people get both wrong.')
add(a,le(0)+0.10,img=PH['chouses'],z=1.16,dark=1,top=1000,src=L['bes'],scrim=1,
    kick='What the law exempts',pair={'cols':[{'h':'Clause A','v':'Private<br>space'},{'h':'Clause B','v':'The<br>open air'}]})
# L1 private space
a=anchor(1,'law') or mid(1,0.42)
add(ls(1),a,img=PH['white'],z=1.09,dark=1,top=1180,src=L['bes'],scrim=1,big='Your own<br>four walls.')
add(a,le(1)+0.12,img=PH['white'],z=1.16,dark=1,top=1000,src=L['bes'],
    kick='Article 6.2(1)(a)',law={'t':'Private space','b':'The owner sets the smoking policy',
    'nl':'\u201ein ruimten waar geen inbreuk mag worden gemaakt op de persoonlijke levenssfeer\u201d','f':'Tabaks- en rookwarenbesluit, art. 6.2(1)(a)'})
# L2 sole trader
a=anchor(2,'regulator') or mid(2,0.55)
add(ls(2),a,img=PH['brick'],z=1.09,dark=1,top=1200,src=L['nvwa'],scrim=1,big='One person.<br>No staff.')
add(a,le(2)+0.12,img=PH['brick'],z=1.15,dark=1,top=1020,src=L['nvwa'],
    kick='The regulator, verbatim',law={'t':'Sole traders without staff','b':'Counted as private space',
    'nl':'\u201eHet rookverbod geldt niet in priv\u00e9ruimtes, zoals woningen \u2026 Dit geldt ook voor eenmanszaken zonder personeel.\u201d','f':'NVWA, rookverbod'})
# L3 the drink
add(ls(3),le(3)+0.12,img=PH['rokin'],z=1.12,dark=1,top=1000,src=L['wet'],scrim=1,
    kick='Where it stops',pair={'cols':[{'h':'No service','v':'Private<br>space'},{'h':'Serves a drink','v':'Hospitality'}],'no':1})
# L4 open air
a=anchor(4,'open',0) or mid(4,0.5)
add(ls(4),a,img=PH['ctrees'],z=1.08,top=1180,src=L['bes'],scrim=1,big='And the open air.')
add(a,le(4)+0.12,img=PH['ctrees'],z=1.15,top=1200,src=L['bes'],scrim=1,
    big='But \u201copen\u201d is<br>a legal term.')
# L5 one side
add(ls(5),le(5)+0.12,img=PH['cwhite'],z=1.10,dark=1,top=1020,src=L['ter'],
    kick='Test one',law={'t':'One side completely open','b':'Not screened by planters or anything else',
    'nl':'\u201eHet terras is aan minstens \u00e9\u00e9n kant volledig open\u201d','f':'NVWA, terrassen'})
# L6 the roof
a=anchor(6,'nothing') or mid(6,0.5)
add(ls(6),a,img=PH['roofs'],z=1.08,top=1200,src=L['ter'],scrim=1,big='That side can be<br>the roof.')
add(a,le(6)+0.12,img=PH['roofs'],z=1.14,top=1020,src=L['ter'],
    kick='Test two',law={'t':'Nothing stretched over it','b':'No awning. No parasol.',
    'nl':'\u201eDe open kant mag de bovenkant zijn, maar deze mag dan niet worden afgeschermd met een luifel of parasol.\u201d','f':'NVWA, terrassen'})
# L7 conservatory
a=anchor(7,'conservatory') or mid(7,0.62)
add(ls(7),a,img=PH['nlit'],z=1.08,top=1000,src=L['ter'],
    kick='Glass in the sides for winter',pair={'cols':[{'h':'You think','v':'A<br>terrace'},{'h':'The law says','v':'A<br>conservatory'}],'no':1})
add(a,le(7)+0.12,img=PH['nlit'],z=1.15,top=1020,src=L['ter'],
    kick='The actual test',law={'t':'A fixed structure that can be closed','b':'Not whether it is closed today',
    'nl':'\u201eer is geen sprake van een buitenterras als er een vaste constructie is die afgesloten kan worden \u2026 Dit wordt gezien als een serre of veranda.\u201d','f':'NVWA, terrassen'})
# L8 never
add(ls(8),le(8)+0.12,img=PH['ncanal'],z=1.10,top=1140,src=L['ter'],
    big='Never. Not even<br>with the roof open.',sub='\u201eDaar mag nooit gerookt worden, ook niet als de bovenzijde (tijdelijk) open is.\u201d')
# L9 the fine
a=anchor(9,'lands',1) or mid(9,0.5)
add(ls(9),a,img=PH['dam'],z=1.09,dark=1,top=1200,src=L['fine'],scrim=1,big='The fine isn\u2019t yours.')
add(a,le(9)+0.12,img=PH['dam'],z=1.16,dark=1,top=1180,src=L['fine'],scrim=1,big='It\u2019s the venue\u2019s.')
# L10 600
add(ls(10),le(10)+0.12,img=PH['vb'],z=1.12,dark=1,top=1140,src=L['fine'],scrim=1,
    big='\u20ac600 to start.',chip='And more if it happens again')
# L11 close
a=anchor(11,'not') or mid(11,0.68)
add(ls(11),a,img=PH['nbridge'],z=1.08,top=1180,src=L['fine'],big='Which is why the<br>answer is the same.')
add(a,TOTAL,img=PH['nbridge'],z=1.15,top=1120,src=L['end'],
    big='Not here.',url='THENEXTCIGAR.COM/LOUNGE/MAP/AMSTERDAM',chip='Comment FILE for the sources')

S.sort(key=lambda x:x['t0']); S[0]['t0']=0.0
for i in range(1,len(S)): S[i]['t0']=S[i-1]['t1']
S[-1]['t1']=TOTAL
MAX=2.6; out=[]
for s_ in S:
    d=s_['t1']-s_['t0']
    if d<=MAX: out.append(s_); continue
    k=int(d//MAX)+1; step=d/k
    for i in range(k):
        c=dict(s_); c['t0']=round(s_['t0']+step*i,3); c['t1']=round(s_['t0']+step*(i+1),3)
        c['z']=round(s_.get('z',1.05)+0.07*i,3)
        if i==0 and c.get('law'): c['law']={**c['law']}; c['law'].pop('nl',None)
        out.append(c)
S=[x for x in out if x['t1']-x['t0']>0.01]
for i in range(1,len(S)): S[i]['t0']=S[i-1]['t1']
S[-1]['t1']=TOTAL
json.dump({'shots':S,'total':TOTAL},open('plan.json','w'),ensure_ascii=False)
ds=[s['t1']-s['t0'] for s in S]
import collections
pos=collections.defaultdict(list)
for i,s in enumerate(S): pos[(s.get('img') or '?').split('/')[-1]].append(i)
bad=[k for k,v in pos.items() if (max(v)-min(v)+1)!=len(v)]
print(f"shots {len(S)}  total {TOTAL}s  avg {sum(ds)/len(ds):.2f}s  max {max(ds):.2f}s")
print(f"distinct {len(pos)} | worst {max(len(v) for v in pos.values())} | scattered {bad or 'none'}")
