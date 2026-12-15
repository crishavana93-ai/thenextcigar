import re,json,subprocess,html
from PIL import Image
DPI=300; S=DPI/72
def words(p):
    h=open(f'r8/src/b{p}.html').read()
    return [(float(a),float(b),float(c),float(d),html.unescape(w)) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',h)]
def render(p):
    f=f'r8/src/hi{p}.png'
    import os
    if not os.path.exists(f): subprocess.run(['pdftoppm','-r',str(DPI),'-png','-singlefile','-f',str(p),'-l',str(p),'r8/src/audit.pdf',f[:-4]],check=True)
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
    c=im.crop((int(x0*S),int(y0*S),int(x1*S),int(y1*S))); c.save(f'r8/shots/{name}.png')
    groups=[]
    for ph in hls:
        rr=[]
        for (a,b,cc,d) in rects(find(W,ph,y0,y1)):
            rr.append([round((a-1-x0)/(x1-x0)*100,2),round((b-0.5-y0)/(y1-y0)*100,2),round((cc-a+2)/(x1-x0)*100,2),round((d-b+1)/(y1-y0)*100,2)])
        groups.append(rr)
    OUT[name]={'w':c.size[0],'h':c.size[1],'hl':groups}
def dump(): 
    json.dump(OUT,open('r8/shots/crops.json','w'),indent=0)
    for k,v in OUT.items(): print(k,v['w'],v['h'],[len(g) for g in v['hl']])
crop('aT',1,90,557,500,688,["Prüfung des Jahresabschlusses zum 31. Dezember 2025","5TH AVENUE PRODUCTS TRADING-GMBH"])
crop('aS',24,62,225.5,462,238.5,["60.684.851"])
crop('aP',24,62,460.5,462,474,["13.183.512"])
crop('aU',5,80,399,460,416,["uneingeschränkte Bestätigungsvermerk"])
crop('aB',7,40,395,560,490,["keine Bestandsge- fährdung gesehen.","Umsatzwachstum von 19,5"])
crop('aD',16,100,476,470,513,["am 29.05.2026 beendet."])
dump()
