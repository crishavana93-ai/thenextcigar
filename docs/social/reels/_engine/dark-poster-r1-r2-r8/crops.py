import re,json,subprocess,html
from PIL import Image
DPI=300; S=DPI/72
def words(p):
    h=open(f'src/b{p}.html').read()
    return [(float(a),float(b),float(c),float(d),html.unescape(w)) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)</word>',h)]
def render(p):
    f=f'src/hi{p}.png'
    import os
    if not os.path.exists(f): subprocess.run(['pdftoppm','-r',str(DPI),'-png','-singlefile','-f',str(p),'-l',str(p),'src/church.pdf',f[:-4]],check=True)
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
    c=im.crop((int(x0*S),int(y0*S),int(x1*S),int(y1*S))); c.save(f'r1/shots/{name}.png')
    groups=[]
    for ph in hls:
        rr=[]
        for (a,b,cc,d) in rects(find(W,ph,y0,y1)):
            rr.append([round((a-1-x0)/(x1-x0)*100,2),round((b-0.5-y0)/(y1-y0)*100,2),round((cc-a+2)/(x1-x0)*100,2),round((d-b+1)/(y1-y0)*100,2)])
        groups.append(rr)
    OUT[name]={'w':c.size[0],'h':c.size[1],'hl':groups}
crop('cA',84,34,376,362,430.6,["given a box of Castro's favorite cigars with instructions to treat them with lethal-poison."])
crop('cB',84,34,420.9,362,451.0,["contaminated with a botulinum toxin so potent that a person would die after putting one in his mouth."])
crop('cC',84,34,450,362,493,["ready on October 7, 1960;","delivered to an unidentified person on February 13, 1961.","The record does not disclose whether an attempt was made to pass the cigars to Castro."])
crop('cT',1,40,38,355,400,["ALLEGED ASSASSINATION PLOTS","INVOLVING FOREIGN LEADERS"])
crop('cD',83,34,271.4,362,312.6,["TSD impregnated a box of cigars with a chemical which produced temporary disorientation,"])
crop('cE',83,34,301.9,362,333.3,["a plan to destroy Castro's image as \"The Beard\" by dusting his shoes with thallium salts,","depilatory that would cause his beard to fall out."])
crop('cF',264,32,383,358,424.6,["did not advance beyond the laboratory phase."])
crop('cP',84,34,40,362,100,[])
json.dump(OUT,open('r1/shots/crops.json','w'),indent=0)
for k,v in OUT.items(): print(k,v['w'],v['h'],len(v['hl']),[len(g) for g in v['hl']])
