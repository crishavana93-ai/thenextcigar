import json,urllib.parse,urllib.request,time,re
UA='TNC-reel/1.0 (https://thenextcigar.com; contact@thenextcigar.com)'
def api(p,tries=3):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for k in range(tries):
        try:
            r=urllib.request.Request(u,headers={'User-Agent':UA})
            d=json.load(urllib.request.urlopen(r,timeout=30))
            if 'query' in d: return d
        except Exception: pass
        time.sleep(4*(k+1))
    return None
Q=[("hogeraad","Hoge Raad der Nederlanden gebouw Den Haag"),
   ("rokin","Rokin Amsterdam"),
   ("dam","Dam Amsterdam plein"),
   ("terras","Amsterdam terras"),
   ("gracht","Amsterdam gracht avond"),
   ("straat","Amsterdam straat regen"),
   ("vanbaerle","Van Baerlestraat Amsterdam")]
out={}
for key,q in Q:
    s=api({'action':'query','format':'json','list':'search','srsearch':q,'srnamespace':'6','srlimit':'7'})
    time.sleep(2)
    if not s: print(key,'SEARCH FAIL'); continue
    t=[h['title'] for h in s['query']['search']]
    if not t: continue
    i=api({'action':'query','format':'json','prop':'imageinfo','iiprop':'url|extmetadata|size','iiurlwidth':'1500','titles':'|'.join(t)})
    time.sleep(2)
    if not i: print(key,'INFO FAIL'); continue
    rows=[]
    for p in i['query']['pages'].values():
        ii=p.get('imageinfo',[{}])[0]; md=ii.get('extmetadata',{})
        rows.append({'title':p['title'],'lic':md.get('LicenseShortName',{}).get('value','?'),
          'artist':re.sub('<[^>]+>','',md.get('Artist',{}).get('value','?')).strip()[:60],
          'w':ii.get('width'),'h':ii.get('height'),'url':ii.get('thumburl'),'page':ii.get('descriptionurl')})
    out[key]=rows
    print(f'== {key}')
    for r in rows: print(f"   [{r['lic']:16}] {r['w']}x{r['h']} {r['title'][5:58]} | {r['artist'][:35]}")
json.dump(out,open('commons_candidates.json','w'))
print('TOTAL', sum(len(v) for v in out.values()))
