import json,urllib.parse,urllib.request,time,re,os
UA='TNC-reel/1.0 (https://thenextcigar.com; contact@thenextcigar.com)'
def api(p,tries=4):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for k in range(tries):
        try:
            r=urllib.request.Request(u,headers={'User-Agent':UA})
            d=json.load(urllib.request.urlopen(r,timeout=40))
            if 'query' in d: return d
        except Exception: pass
        time.sleep(5*(k+1))
    return None
WANT={
 'hogeraad_a':'File:Het gebouw van de Hoge Raad aan het Plein in Den Haag.jpg',
 'hogeraad_b':"File:Gebouw Hoge Raad - 's-Gravenhage - 20089720 - RCE.jpg",
 'hogeraad_c':'File:Hoge raad gebouw lange voorhout.jpg',
 'rokin':'File:Amsterdam (NL), Rokin -- 2015 -- 7238.jpg',
 'vanbaerle':'File:Van Baerlestraat Amsterdam 2017.jpg',
 'vanbaerle2':'File:Amsterdam Van Baerlestraat Trams (26428318360).jpg',
 'dam':'File:Dam Amsterdam 7308.jpg',
 'terras':'File:Terras Amsterdam Spui juni 2021.jpg',
}
titles=list(WANT.values())
inf=api({'action':'query','format':'json','prop':'imageinfo','iiprop':'url|extmetadata|size',
         'iiurlwidth':'2200','titles':'|'.join(titles)})
bytitle={}
for p in inf['query']['pages'].values():
    if 'imageinfo' not in p: print('MISSING:',p.get('title')); continue
    bytitle[p['title']]=p['imageinfo'][0]
man={}
for key,t in WANT.items():
    ii=bytitle.get(t)
    if not ii: print(key,'-- not found'); continue
    md=ii.get('extmetadata',{})
    lic=md.get('LicenseShortName',{}).get('value','?')
    art=re.sub('<[^>]+>','',md.get('Artist',{}).get('value','?')).strip()
    desc=re.sub('<[^>]+>','',md.get('ImageDescription',{}).get('value','')).strip()[:160]
    url=ii.get('thumburl') or ii.get('url')
    fn=f'photos/{key}.jpg'
    try:
        r=urllib.request.Request(url,headers={'User-Agent':UA})
        open(fn,'wb').write(urllib.request.urlopen(r,timeout=90).read())
        sz=os.path.getsize(fn)
        man[key]={'file':fn,'title':t,'lic':lic,'artist':art,'desc':desc,'page':ii.get('descriptionurl'),'bytes':sz,'w':ii.get('thumbwidth')}
        print(f'OK  {key:12} {sz//1024:5}KB  [{lic}]  {art[:40]}')
        print(f'    desc: {desc[:110]}')
    except Exception as e:
        print('DL FAIL',key,e)
    time.sleep(2)
json.dump(man,open('photos/MANIFEST.json','w'),indent=1)
print('\nmanifest:',len(man),'files')
