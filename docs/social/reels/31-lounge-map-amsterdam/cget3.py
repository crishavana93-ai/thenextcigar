import json,urllib.parse,urllib.request,time,re
UA='TNC-reel/1.0 (https://thenextcigar.com; contact@thenextcigar.com)'
def api(p,tries=2):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for k in range(tries):
        try:
            r=urllib.request.Request(u,headers={'User-Agent':UA})
            d=json.load(urllib.request.urlopen(r,timeout=30))
            if 'query' in d: return d
        except Exception: pass
        time.sleep(4)
    return None
for key,q in [("hr_new","Hoge Raad Korte Voorhout"),("night","Amsterdam gracht nacht verlichting")]:
    s=api({'action':'query','format':'json','list':'search','srsearch':q,'srnamespace':'6','srlimit':'6'})
    if not s: print(key,'FAIL'); continue
    t=[h['title'] for h in s['query']['search']]
    if not t: print(key,'no hits'); continue
    i=api({'action':'query','format':'json','prop':'imageinfo','iiprop':'url|extmetadata|size','iiurlwidth':'2200','titles':'|'.join(t)})
    if not i: print(key,'INFO FAIL'); continue
    print(f'== {key}')
    for p in i['query']['pages'].values():
        ii=p.get('imageinfo',[{}])[0]; md=ii.get('extmetadata',{})
        desc=re.sub('<[^>]+>','',md.get('ImageDescription',{}).get('value','')).strip()[:80]
        print(f"   [{md.get('LicenseShortName',{}).get('value','?'):13}] {ii.get('width')}x{ii.get('height')} {p['title'][5:48]}")
        if desc: print(f"       {desc}")
