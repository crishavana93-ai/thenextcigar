import re,json,subprocess,html
from PIL import Image
DPI=300; S=DPI/72
def words(p):
    h=open(f'r7/src/b{p}.html').read()
    return [(float(a),float(b),float(c),float(d),html.unescape(w)) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',h)]
def render(p):
    f=f'r7/src/hi{p}.png'
    import os
    if not os.path.exists(f): subprocess.run(['pdftoppm','-r',str(DPI),'-png','-singlefile','-f',str(p),'-l',str(p),'r7/src/stg_ar2025.pdf',f[:-4]],check=True)
    return Image.open(f)
def find(W,phrase,y0,y1):
    toks=phrase.split(); n=len(toks)
    ws=[w for w in W if y0<=w[1]<=y1]
    norm=lambda s: re.sub(r'[^a-z0-9]','',s.lower())
    for i in range(len(ws)-n+1):
        if all(norm(ws[i+k][4])==norm(toks[k]) for k in range(n)): return ws[i:i+n]
    raise Exception('not found: '+phrase)
def rects(ws):
    lines={}
    for w in ws:
        key=round(w[1]/3)
        k=next((k for k in lines if abs(k-key)<=2),key)
        lines.setdefault(k,[]).append(w)
    return [(min(w[0] for w in L),min(w[1] for w in L),max(w[2] for w in L),max(w[3] for w in L)) for L in lines.values()]
OUT={}
def crop(name,p,x0,y0,x1,y1,hls):
    W=words(p); im=render(p)
    c=im.crop((int(x0*S),int(y0*S),int(x1*S),int(y1*S))); c.save(f'r7/shots/{name}.png')
    groups=[]
    for ph in hls:
        rr=[]
        for (a,b,cc,d) in rects(find(W,ph,y0,y1)):
            rr.append([round((a-1-x0)/(x1-x0)*100,2),round((b-0.5-y0)/(y1-y0)*100,2),round((cc-a+2)/(x1-x0)*100,2),round((d-b+1)/(y1-y0)*100,2)])
        groups.append(rr)
    OUT[name]={'w':c.size[0],'h':c.size[1],'hl':groups}
def dump(): 
    json.dump(OUT,open('r7/shots/crops.json','w'),indent=0)
crop('stg',143,645,552,888,571,["General Cigar Co, Inc.","100%"])
dump()
