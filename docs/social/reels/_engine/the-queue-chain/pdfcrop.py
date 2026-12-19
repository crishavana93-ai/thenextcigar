import re, sys, unicodedata, json
from xml.etree import ElementTree as ET
import cv2, numpy as np

DPI=300.0; SC=DPI/72.0
NS={'x':'http://www.w3.org/1999/xhtml'}

LIG={'\ufb00':'ff','\ufb01':'fi','\ufb02':'fl','\ufb03':'ffi','\ufb04':'ffl',
     '\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"','\u2013':'-','\u2014':'-','\u00a0':' '}
def norm(s):
    for k,v in LIG.items(): s=s.replace(k,v)
    s=unicodedata.normalize('NFKD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    return s

def load(xmlpath):
    root=ET.parse(xmlpath).getroot()
    pages=[]
    for pg in root.iter('{http://www.w3.org/1999/xhtml}page'):
        words=[]
        for w in pg.iter('{http://www.w3.org/1999/xhtml}word'):
            words.append(dict(t=norm(w.text or ''),
                              x0=float(w.get('xMin')),y0=float(w.get('yMin')),
                              x1=float(w.get('xMax')),y1=float(w.get('yMax'))))
        pages.append(words)
    return pages

def find(words, phrase):
    """match phrase across words, tolerating soft hyphens at line ends"""
    ph=re.sub(r'\s+','',norm(phrase)).lower()
    flat=''; idx=[]
    for i,w in enumerate(words):
        t=w['t']
        core=t[:-1] if t.endswith('-') else t      # drop hyphen joining a broken word
        for ch in core.lower():
            flat+=ch; idx.append(i)
    p=flat.find(ph)
    if p<0: return None
    return idx[p], idx[p+len(ph)-1]

def lines_of(words, tol=3.0):
    """cluster words into text lines by vertical centre"""
    ws=sorted(words,key=lambda w:((w['y0']+w['y1'])/2, w['x0']))
    out=[]; cur=[]; cy=None
    for w in ws:
        c=(w['y0']+w['y1'])/2
        if cy is None or abs(c-cy)<=tol:
            cur.append(w); cy=c if cy is None else (cy*(len(cur)-1)+c)/len(cur)
        else:
            out.append(cur); cur=[w]; cy=c
    if cur: out.append(cur)
    return out

def crop(page_png, words, phrase, out, pad_x=18, context=0, label=None):
    r=find(words,phrase)
    if not r:
        print(f"  MISS  {phrase[:60]}"); return None
    a,b=r
    sel=words[a:b+1]
    L=lines_of(words)
    # which line indices does the match touch?
    touched=[i for i,ln in enumerate(L) if any(w in sel for w in ln)]
    if not touched:
        print(f"  MISS(line)  {phrase[:50]}"); return None
    lo=max(0,min(touched)-context); hi=min(len(L)-1,max(touched)+context)
    band=[w for i in range(lo,hi+1) for w in L[i]]
    x0=min(w['x0'] for w in band); x1=max(w['x1'] for w in band)
    ytop=min(w['y0'] for w in L[lo]); ybot=max(w['y1'] for w in L[hi])
    # expand vertically into the gap, half-way to the neighbouring line
    up = (ytop - max(w['y1'] for w in L[lo-1]))/2 if lo>0 else 6
    dn = (min(w['y0'] for w in L[hi+1]) - ybot)/2 if hi<len(L)-1 else 6
    ytop-=max(2,min(up,9)); ybot+=max(2,min(dn,9))
    img=cv2.imread(page_png)
    X0=max(0,int(x0*SC)-pad_x); Y0=max(0,int(ytop*SC))
    X1=min(img.shape[1],int(x1*SC)+pad_x); Y1=min(img.shape[0],int(ybot*SC))
    sub=img[Y0:Y1, X0:X1]
    cv2.imwrite(out,sub)
    hx0=(min(w['x0'] for w in sel)*SC-X0)/(X1-X0)*100
    hx1=(max(w['x1'] for w in sel)*SC-X0)/(X1-X0)*100
    hy0=(min(w['y0'] for w in sel)*SC-Y0)/(Y1-Y0)*100
    hy1=(max(w['y1'] for w in sel)*SC-Y0)/(Y1-Y0)*100
    print(f"  ok    {out:22s} {X1-X0}x{Y1-Y0}  lines {lo}-{hi}")
    return dict(file=out,w=X1-X0,h=Y1-Y0,hl=[round(hx0,1),round(hy0,1),round(hx1,1),round(hy1,1)],
                phrase=phrase,label=label)
