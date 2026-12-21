import json
T=json.load(open('vo/timing_E1.json'))
W=T['words']; ST=T['starts']; VO=T['vo_end']
TAIL=1.30                      # end card hold after the last word
TOTAL=round(VO+TAIL,2)

def anchor(ln, word, nth=0):
    hits=[a for a,b,w,l in W if l==ln and w.strip('.,:;?"\u201c\u201d').lower()==word.lower()]
    return hits[nth] if len(hits)>nth else None
def lstart(i): return ST[str(i)][0]
def lend(i):   return round(ST[str(i)][0]+ST[str(i)][1],3)

PH={'rokin':'photos/rokin.jpg','dam':'photos/dam.jpg',
    'vb':'photos/vanbaerle.jpg','vb2':'photos/vanbaerle2.jpg',
    'church':'photos/church_canal.jpg','chouses':'photos/canal_houses.jpg',
    'brick':'photos/brick_facade.jpg','white':'photos/white_houses.jpg',
    'cwhite':'photos/canal_white.jpg','ctrees':'photos/canal_trees.jpg',
    'ncanal':'photos/night_canal.jpg','nlit':'photos/night_lit.jpg',
    'nbridge':'photos/night_bridge.jpg',
    'roofs':'photos/roofs_dusk.jpg'}
# photo credit travels with the image, never with the legal source
CREDIT={
 'photos/rokin.jpg':'Photo: Rokin, Amsterdam \u2014 Dietmar Rabich, Wikimedia Commons, CC BY-SA 4.0',
 'photos/dam.jpg':'Photo: Dam square \u2014 C messier, Wikimedia Commons, CC BY-SA 4.0',
 'photos/vanbaerle.jpg':'Photo: Van Baerlestraat \u2014 Steven Lek, CC BY-SA 4.0',
 'photos/vanbaerle2.jpg':'Photo: Van Baerlestraat trams \u2014 Thawt Hawthje, CC BY 2.0',
 'photos/church_canal.jpg':'Photo: Mattia Sacco, Pexels',
 'photos/canal_houses.jpg':'Photo: Volker Meyer, Pexels',
 'photos/brick_facade.jpg':'Photo: Esther, Pexels',
 'photos/white_houses.jpg':'Photo: Viktor Mogilat, Pexels',
 'photos/canal_white.jpg':'Photo: \u00d6mer G\u00fclen, Pexels',
 'photos/canal_trees.jpg':'Photo: NENAD MARIC, Pexels',
 'photos/night_canal.jpg':'Photo: Luca Volpe Productions, Pexels',
 'photos/night_lit.jpg':'Photo: Gabriel Guita, Pexels',
 'photos/night_bridge.jpg':'Photo: Kai Pro, Pexels',
 'photos/roofs_dusk.jpg':'Photo: mark coenraads, Pexels',
}
SRC={
 'nvwa':'Source: NVWA, rookverbod (consulted 20 December 2026)',
 'wet':'Source: Tabaks- en rookwarenwet, article 1',
 'stb':'Source: Staatsblad 2021, 25 \u00b7 Tabaks- en rookwarenbesluit, version in force 29-01-2021 to 30-06-2021',
 'hr':'Source: Hoge Raad, 27 September 2019, ECLI:NL:HR:2019:1449 \u00b7 Staatsblad 2021, 25, nota van toelichting',
 'bes':'Source: Tabaks- en rookwarenbesluit, article 6.2 \u00b7 Tabaks- en rookwarenwet, article 10',
 'ven':'Checked on each venue\u2019s own website, 20 December 2026',
 'ter':'Source: NVWA, roken op een terras',
 'end':'Information, not advertising \u00b7 sources in the caption',
}
NIGHT={'photos/night_canal.jpg','photos/night_lit.jpg','photos/night_bridge.jpg','photos/roofs_dusk.jpg'}
S=[]
def add(t0,t1,**kw):
    kw['t0']=round(t0,3); kw['t1']=round(t1,3)
    img=kw.get('img')
    if img in NIGHT: kw['dark']=0
    if img and img in CREDIT:
        base=kw.get('src','')
        kw['src']=(base+' \u00b7 ' if base else '')+CREDIT[img]
    S.append(kw)

# ---- L0 title
add(0, lstart(1), img=PH['rokin'], z=1.08,
    kick='The Lounge Map &middot; No. 4', huge='Amsterdam.',
    sub='A city with no indoor cigar lounge left.', top=1120, src=SRC['nvwa'])
# ---- L1 the regulator's list
a=anchor(1,'beside') or lstart(1)+1.2
add(lstart(1), a, img=PH['rokin'], z=1.14, dark=1, top=1000, src=SRC['nvwa'],
    law={'t':'Where the ban applies','b':'The smoking ban covers the <em>indoor spaces</em> of hospitality venues.','f':'NVWA, the national regulator'})
add(a, lend(1)+0.12, img=PH['church'], z=1.18, dark=1, top=1000, src=SRC['nvwa'],
    law={'t':'Where the ban applies','b':'Caf\u00e9s &middot; restaurants &middot; hotels &middot; <em>coffeeshops</em> &middot; shisha lounges','nl':'\u201ehorecagelegenheden, zoals caf\u00e9s, restaurants, hotels, coffeeshops en sishalounges\u201d','f':'NVWA, rookverbod'})
# ---- L2 the contrast
a=anchor(2,'One') or lstart(2)+1.8
add(lstart(2), a, img=PH['church'], z=1.10, dark=1, top=1180, src=SRC['wet'],
    pair={'cols':[{'h':'With tobacco','v':'Caught.'}]})
add(a, lend(2)+0.10, img=PH['chouses'], z=1.16, dark=1, top=1180, src=SRC['wet'],
    pair={'no':1,'cols':[{'h':'With tobacco','v':'Caught.'},{'h':'Without tobacco','v':'Not.'}]})
# ---- L3 what the ban covers
a=anchor(3,'herbal'); b=anchor(3,'Opium')
a=a or lstart(3)+3.0; b=b or a+2.5
add(lstart(3), a, img=PH['chouses'], z=1.12, dark=1, top=1020, src=SRC['wet'],
    law={'t':'What the ban is written around','b':'Tobacco products &middot; vapes &middot; <em>oral nicotine</em>','f':'Tabaks- en rookwarenwet, article 1'})
add(a, b, img=PH['brick'], z=1.18, dark=1, top=1020, src=SRC['wet'],
    law={'t':'What the ban is written around','b':'A herbal joint is <em>not on the list.</em>','nl':'\u201eKruidenrookproducten \u2026 vallen niet onder het rookverbod\u201d','f':'Staatsblad 2021, 25, nota van toelichting'})
add(b, lend(3)+0.12, img=PH['brick'], z=1.22, dark=1, top=1080, src=SRC['wet'],
    law={'t':'But','b':'The Opium Act and the house rules <em>still apply.</em>','f':'The smoking ban is not the only rule in the room'})
# ---- L4 same room
a=anchor(4,'Legal') or lstart(4)+1.0
add(lstart(4), a, img=PH['white'], z=1.26, dark=1, top=1240, src=SRC['wet'], big='Same room.')
add(a, lend(4)+0.10, img=PH['white'], z=1.32, dark=1, top=1160, src=SRC['wet'],
    big='Same room.<br>Legal or illegal.', sub='It depends what you packed.')
# ---- L5 pivot
add(lstart(5), lend(5)+0.10, top=1280, src='', big='Now the cigar.')
# ---- L6 the provision
a=anchor(6,'Tobacco'); b=anchor(6,'room',1) or anchor(6,'a',2)
a=a or lstart(6)+2.0; b=b or a+5.0
add(lstart(6), a, img=PH['vb'], z=1.10, dark=1, top=1200, src=SRC['stb'], big='There was a smoking room.')
add(a, b, top=620, src=SRC['stb'],
    doc={'img':'doc/rookruimtes.png','chrome':'Staatsblad 2021, No. 25','top':620,
         'tag':'The decree that removed it \u2014 its own title','hl':[1.4,22.8,96.2,71.4],'at':0.7})
add(b, lend(6)+0.12, img=PH['vb'], z=1.16, dark=1, top=980, src=SRC['stb'],
    law={'t':'Article 6.2, first paragraph, under b','b':'A room that can be closed off, <em>designated for smoking tobacco products</em>, and marked as such.','nl':'\u201ein afsluitbare, voor het roken van tabaksproducten aangewezen en als zodanig aangeduide ruimten\u201d','f':'Text in force 29 Jan 2021 to 30 June 2021'})
# ---- L7 the 2019 ruling
a=anchor(7,'Supreme'); b=anchor(7,'Banned')
a=a or lstart(7)+2.0; b=b or a+4.0
add(lstart(7), a, img=PH['dam'], z=1.14, dark=1, top=1200, src=SRC['hr'], big='For bars and restaurants<br>it was already gone.')
add(a, b, img=PH['dam'], z=1.20, dark=1, top=960, src=SRC['hr'],
    law={'t':'Hoge Raad &middot; 27 September 2019','b':'The exemption was held <em>unlawful and non-binding</em> for hospitality venues.','nl':'\u201eonrechtmatig en onverbindend\u201d','f':'ECLI:NL:HR:2019:1449'})
add(b, lend(7)+0.12, img=PH['roofs'], z=1.26, dark=1, top=1220, src=SRC['hr'],
    big='Banned from that day.', sub='The State\u2019s own words: <b>\u201eper die dag verboden\u201d</b>')
# ---- L8 the deletion
a=anchor(8,'first') or lstart(8)+1.4
add(lstart(8), a, top=640, src=SRC['stb'],
    doc={'img':'doc/vervalt_b.png','chrome':'Staatsblad 2021, No. 25 &middot; Article I','top':640,
         'tag':'\u201eIn het eerste lid vervalt onderdeel b\u201d','hl':[1.3,37.4,98.7,62.8],'at':0.5})
add(a, lend(8)+0.12, top=720, src=SRC['stb'],
    doc={'img':'doc/inwerking.png','chrome':'Staatsblad 2021, No. 25 &middot; Article II','top':720,
         'tag':'In force 1 July 2021','hl':[1.4,28.9,63.0,47.6],'at':0.45})
# ---- L9 what is left
a=anchor(9,'And') or lstart(9)+3.0
add(lstart(9), a, img=PH['vb2'], z=1.10, dark=1, top=1180, src=SRC['bes'],
    pair={'cols':[{'h':'What is left','v':'Rooms the law shields from intrusion into private life.'}]})
add(a, lend(9)+0.12, img=PH['vb2'], z=1.16, dark=1, top=1180, src=SRC['bes'],
    pair={'cols':[{'h':'What is left','v':'Rooms the law shields from intrusion into private life.'},{'h':'And','v':'The open air.'}]})
# ---- L10 no exception
a=anchor(10,'A',0); b=anchor(10,'who')
a=a or lstart(10)+3.5; b=b or a+3.0
add(lstart(10), a, img=PH['cwhite'], z=1.12, dark=1, top=1060, src=SRC['bes'],
    law={'t':'No exception is written for','b':'a cigar shop &middot; a tobacconist &middot; <em>a private club</em>','f':'Tabaks- en rookwarenbesluit, \u00a7 6'})
add(a, b, img=PH['cwhite'], z=1.18, dark=1, top=1040, src=SRC['bes'],
    law={'t':'A private club turns on','b':'What its building is <em>used for</em>.','f':'Tabaks- en rookwarenwet, article 10(1)(b)'})
add(b, lend(10)+0.12, img=PH['white'], z=1.24, dark=1, top=1000, src=SRC['bes'],
    law={'t':'A private club turns on','b':'Who works there &mdash; <em>volunteers included</em> &mdash; and whether it serves drink.','f':'Article 10(1)(c) and (e); \u201ewerkgever\u201d includes volunteers'})
# ---- L11 the three shops
rows=[['01','Hajenius'],['02','Cigaragua'],['03','The Cuban franchise store']]
a=anchor(11,'Hajenius'); b=anchor(11,'Cigaragua'); c=anchor(11,'Cuban')
a=a or lstart(11)+0.8; b=b or a+1.2; c=c or b+1.2
add(lstart(11), a, img=PH['ctrees'], z=1.10, dark=1, top=1260, src=SRC['ven'], big='We checked.')
add(a, b, img=PH['ctrees'], z=1.14, dark=1, top=1160, src=SRC['ven'], list={'rows':rows,'n':1})
add(b, c, img=PH['church'], z=1.18, dark=1, top=1100, src=SRC['ven'], list={'rows':rows,'n':2})
add(c, lend(11)+0.12, img=PH['roofs'], z=1.22, dark=1, top=1040, src=SRC['ven'], list={'rows':rows,'n':3})
# ---- L12 the finding
add(lstart(12), lend(12)+0.12, img=PH['nlit'], z=1.20, dark=1, top=1140, src=SRC['ven'],
    big='Not one advertises<br>an indoor lounge.', chip='ON THEIR OWN WEBSITES')
# ---- L13 the terrace rule
a=anchor(13,'terrace'); b=anchor(13,'Roof')
a=a or lstart(13)+2.0; b=b or a+3.5
add(lstart(13), a, img=PH['ncanal'], z=1.12, top=1240, src=SRC['ter'], big='Which leaves<br>the open air.')
add(a, b, img=PH['ncanal'], z=1.18, dark=1, top=1040, src=SRC['ter'],
    law={'t':'And a terrace only counts if','b':'<em>one whole side is open.</em>','f':'NVWA, roken op een terras'})
add(b, lend(13)+0.12, img=PH['nbridge'], z=1.24, dark=1, top=1000, src=SRC['ter'],
    law={'t':'Roof it and glass it in','b':'and it is a veranda \u2014 <em>the ban follows you inside.</em>','nl':'\u201edaar mag nooit worden gerookt\u201d','f':'NVWA, roken op een terras'})
# ---- L14 close
add(lstart(14), TOTAL, img=PH['nbridge'], z=1.14, dark=1, top=1120, src=SRC['end'],
    big='The Amsterdam map<br>comes back with<br>no lounge on it.',
    url='thenextcigar.com/lounge/map/amsterdam', sub='Comment <b>FILE</b> for the sources.')


# ---- subdivide long shots so a new visual lands at least every ~2.6s
MAXSHOT=2.6
out=[]
import math,copy
for s in S:
    dur=s['t1']-s['t0']
    if dur<=MAXSHOT: out.append(s); continue
    n=math.ceil(dur/MAXSHOT); step=dur/n
    for k in range(n):
        p=copy.deepcopy(s)
        p['t0']=round(s['t0']+k*step,3); p['t1']=round(s['t0']+(k+1)*step,3)
        p['z']=round(p.get('z',1.05)+0.07*k,3)
        # a law card holds its Dutch quote back for the later beat
        if p.get('law') and p['law'].get('nl') and k==0: p['law']=dict(p['law']); p['law'].pop('nl')
        if p.get('doc') and k>0: p['doc']=dict(p['doc']); p['doc']['at']=0.0
        if k>0: p['_sub']=k
        out.append(p)
S=out

# ---- gap stitch: no holes, no overlaps (the Part One blackout lesson)
S.sort(key=lambda s:s['t0'])
S[0]['t0']=0.0
for i in range(1,len(S)): S[i]['t0']=S[i-1]['t1']
S[-1]['t1']=TOTAL
S=[s for s in S if s['t1']-s['t0']>0.01]
for i in range(1,len(S)): S[i]['t0']=S[i-1]['t1']
json.dump({'shots':S,'total':TOTAL},open('plan.json','w'),ensure_ascii=False)
d=[round(s['t1']-s['t0'],2) for s in S]
print(f'shots {len(S)}  total {TOTAL}s  avg {sum(d)/len(d):.2f}s  min {min(d)}  max {max(d)}')
print('over 2.5s:', sum(1 for x in d if x>2.5), '| over 3.0s:', sum(1 for x in d if x>3.0))
gaps=[(S[i-1]['t1'],S[i]['t0']) for i in range(1,len(S)) if abs(S[i]['t0']-S[i-1]['t1'])>1e-6]
print('coverage gaps:', len(gaps))
