import json,urllib.parse,urllib.request,time,re,os
UA='TNC-reel/1.0 (https://thenextcigar.com; contact@thenextcigar.com)'
def api(p,tries=4):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for k in range(tries):
        try:
            r=urllib.request.Request(u,headers={'User-Agent':UA})
            d=json.load(urllib.request.urlopen(r,timeout=30))
            if 'query' in d: return d
        except Exception: pass
        time.sleep(5*(k+1))
    return None
cand=json.load(open('commons_candidates.json'))
# retry the two that failed + add targeted ones
for key,q in [("hogeraad","Hoge Raad gebouw"),("dam","Dam Amsterdam"),("rokin_night","Rokin Amsterdam nacht"),("nvwa","Rijksoverheid gebouw Den Haag ministerie")]:
    s=api({'action':'query','format':'json','list':'search','srsearch':q,'srnamespace':'6','srlimit':'6'})
    time.sleep(3)
    if not s: print(key,'FAIL'); continue
    t=[h['title'] for h in s['query']['search']]
    if not t: print(key,'no hits'); continue
    i=api({'action':'query','format':'json','prop':'imageinfo','iiprop':'url|extmetadata|size','iiurlwidth':'1500','titles':'|'.join(t)})
    time.sleep(3)
    if not i: print(key,'INFO FAIL'); continue
    rows=[]
    for p in i['query']['pages'].values():
        ii=p.get('imageinfo',[{}])[0]; md=ii.get('extmetadata',{})
        rows.append({'title':p['title'],'lic':md.get('LicenseShortName',{}).get('value','?'),
          'artist':re.sub('<[^>]+>','',md.get('Artist',{}).get('value','?')).strip()[:60],
          'w':ii.get('width'),'h':ii.get('height'),'url':ii.get('thumburl'),'page':ii.get('descriptionurl')})
    cand[key]=rows
    print(f'== {key}')
    for r in rows: print(f"   [{r['lic']:16}] {r['w']}x{r['h']} {r['title'][5:58]}")
json.dump(cand,open('commons_candidates.json','w'))
