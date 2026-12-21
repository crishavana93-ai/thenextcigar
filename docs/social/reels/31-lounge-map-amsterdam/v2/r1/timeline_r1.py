import json
T=json.load(open('vo/timing.json')); W=T['words']; ST=T['starts']; VO=T['vo_end']
TAIL=1.40
TOTAL=round(VO+TAIL,2)
def anchor(ln, word, nth=0):
    hits=[a for a,b,w,l in W if l==ln and w.strip('.,:;?"\u201c\u201d\u2014').lower()==word.lower()]
    return hits[nth] if len(hits)>nth else None
def ls(i): return ST[str(i)][0]
def le(i): return round(ST[str(i)][0]+ST[str(i)][1],3)

PH={k:f'photos/{v}.jpg' for k,v in {
 'rokin':'rokin','dam':'dam','vb':'vanbaerle','vb2':'vanbaerle2','church':'church_canal',
 'chouses':'canal_houses','brick':'brick_facade','white':'white_houses','cwhite':'canal_white',
 'ctrees':'canal_trees','ncanal':'night_canal','nlit':'night_lit','nbridge':'night_bridge',
 'roofs':'roofs_dusk'}.items()}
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
 'photos/roofs_dusk.jpg':'Photo: mark coenraads, Pexels'}
NIGHT={'photos/night_canal.jpg','photos/night_lit.jpg','photos/night_bridge.jpg','photos/roofs_dusk.jpg'}
LEGAL={
 'nvwa':'Source: NVWA, rookverbod (nvwa.nl/onderwerpen/roken-en-tabak/rookverbod), consulted 21 December 2026',
 'wet':'Source: Tabaks- en rookwarenwet, article 1',
 'stb':'Source: Staatsblad 2021, 25 \u00b7 Tabaks- en rookwarenbesluit, version in force 29-01-2021 to 30-06-2021',
 'hr':'Source: Hoge Raad, 27 September 2019, ECLI:NL:HR:2019:1449 (Staat/CAN)',
 'stc':'Source: Staatscourant 2020, 33138, 22 June 2020',
 'bes':'Source: Tabaks- en rookwarenbesluit, article 6.2',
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
a=anchor(0,'indoor') or ls(0)+2.2
add(0, a, img=PH['rokin'], z=1.08, dark=1, top=1120, src=LEGAL['nvwa'],
    scrim=1, badge='Amsterdam', big='A cigar in your bag.', sub='And nowhere public to light it.')
add(a, le(0)+0.10, img=PH['chouses'], z=1.10, dark=1, top=960, src=LEGAL['nvwa'],
    kick='Where the ban applies', law={'t':'Indoor hospitality','b':'Bars \u00b7 cafes \u00b7 hotels \u00b7 coffeeshops \u00b7 shisha lounges',
    'nl':'\u201ehorecagelegenheden, zoals caf\u00e9s, restaurants, hotels, coffeeshops en sishalounges\u201d','f':'NVWA, rookverbod'})
# L1
add(ls(1), le(1)+0.12, img=PH['church'], z=1.10, dark=1, top=1240, src=LEGAL['nvwa'],
    scrim=1, big='The reason isn\u2019t<br>the one you\u2019d guess.')
# L2
add(ls(2), le(2)+0.10, img=PH['cwhite'], z=1.09, dark=1, top=1200, src=LEGAL['nvwa'],
    scrim=1, big='Start with the<br>coffeeshops.')
# L3
a=anchor(3,'regulator') or ls(3)+0.8
add(ls(3), a, img=PH['ctrees'], z=1.10, dark=1, top=1240, src=LEGAL['nvwa'], scrim=1, big='They aren\u2019t.')
add(a, le(3)+0.12, img=PH['brick'], z=1.10, dark=1, top=960, src=LEGAL['nvwa'],
    kick='Listed with the rest', list={'rows':[['01','Cafes'],['02','Restaurants'],['03','Hotels'],['04','Coffeeshops'],['05','Shisha lounges']],'n':5})
# L4 the paradox
a=anchor(4,'caught') or ls(4)+2.0
add(ls(4), a, img=PH['white'], z=1.12, dark=1, top=1160, src=LEGAL['wet'], scrim=1, big='Same room.')
add(a, le(4)+0.12, img=PH['white'], z=1.18, dark=1, top=1000, src=LEGAL['wet'],
    pair={'cols':[{'h':'With tobacco','v':'Caught<br>by the ban'},{'h':'Without tobacco','v':'Not<br>caught'}]})
# L5 scope
add(ls(5), le(5)+0.12, img=PH['white'], z=1.14, dark=1, top=1060, src=LEGAL['wet'],
    kick='What the ban covers', law={'t':'Tobacco \u00b7 vapes \u00b7 oral nicotine','b':'Not smoke as such',
    'nl':'\u201ehet verbod tabaksproducten te roken \u2026 de damp van elektronische sigaretten \u2026 nicotineproducten zonder tabak\u201d','f':'Tabaks- en rookwarenwet, article 1'})
# L6 the smoking room + document
a=anchor(6,'room',1) or ls(6)+1.4
add(ls(6), a, img=PH['vb'], z=1.10, dark=1, top=1200, src=LEGAL['stb'], scrim=1, big='There was a way out.')
add(a, le(6)+0.12, img=PH['vb'], z=1.16, dark=1, top=940, src=LEGAL['stb'],
    doc={'img':'doc/rookruimtes.png','hl':[1.4,22.8,96.2,71.4],'top':900,
         'chrome':'Staatsblad 2021, No. 25','tag':'The decree that removed it'})
# L7 the court
a=anchor(7,'unlawful') or ls(7)+2.4
add(ls(7), a, img=PH['dam'], z=1.10, dark=1, top=1200, src=LEGAL['hr'], scrim=1, big='Then, 2019.')
add(a, le(7)+0.12, img=PH['dam'], z=1.17, dark=1, top=1020, src=LEGAL['hr'],
    law={'t':'Hoge Raad \u00b7 27 September 2019','b':'The exemption held unlawful and non-binding',
    'nl':'\u201eUitzondering rookverbod voor rookruimtes in horeca-inrichtingen; onverbindend?\u201d','f':'ECLI:NL:HR:2019:1449'})
# L8 the State's notice
add(ls(8), le(8)+0.12, img=PH['ncanal'], z=1.10, dark=1, top=1140, src=LEGAL['stc'],
    big='Banned from that day.', sub='\u201eAls gevolg hiervan zijn deze rookruimtes per direct verboden\u201d')
# L9 April
add(ls(9), le(9)+0.12, img=PH['vb2'], z=1.12, dark=1, top=1200, src=LEGAL['stc'],
    scrim=1, chip='Until 1 April 2020')
# L10 deletion
a=ls(10)+0.34*(le(10)-ls(10))
add(ls(10), a, img=PH['roofs'], z=1.08, top=1200, src=LEGAL['stb'], scrim=1, big='Less than two years later\u2026')
add(a, le(10)+0.12, img=PH['roofs'], z=1.14, top=920, src=LEGAL['stb'],
    doc={'img':'doc/vervalt_b.png','hl':[1.3,37.4,98.7,62.8],'top':880,
         'chrome':'Staatsblad 2021, No. 25 \u00b7 article I(H)(2)','tag':'The line, deleted'})
# L11 close
a=anchor(11,'Private') or ls(11)+1.6
add(ls(11), a, img=PH['nbridge'], z=1.08, top=1160, src=LEGAL['bes'], scrim=1, big='What\u2019s left is<br>two short clauses.')
add(a, TOTAL, img=PH['nbridge'], z=1.14, top=980, src=LEGAL['end'],
    pair={'cols':[{'h':'Clause one','v':'Private<br>space'},{'h':'Clause two','v':'The<br>open air'}],'no':1},
    url='THENEXTCIGAR.COM/LOUNGE/MAP/AMSTERDAM', chip='Comment FILE for the sources')

# stitch first so gap-filling cannot create an over-long shot, then subdivide
S.sort(key=lambda x:x['t0']); S[0]['t0']=0.0
for i in range(1,len(S)): S[i]['t0']=S[i-1]['t1']
S[-1]['t1']=TOTAL
MAX=2.6; out=[]
for s_ in S:
    d=s_['t1']-s_['t0']
    if d<=MAX: out.append(s_); continue
    k=int(d//MAX)+1
    step=d/k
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
print(f"shots {len(S)}  total {TOTAL}s  avg {sum(ds)/len(ds):.2f}s  max {max(ds):.2f}s  over 3.0s: {sum(1 for d in ds if d>3.0)}")
import collections
c=collections.Counter((s.get('img') or (s.get('doc') or {}).get('img') or 'none').split('/')[-1] for s in S)
print('distinct visuals', len(c), '| worst reuse', max(c.values()))
