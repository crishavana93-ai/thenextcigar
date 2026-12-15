# Synthesised SFX (no third-party audio): whoosh, paper, stamp, tick. Usage: python3 sfx.py name
import json,sys,numpy as np,wave
SR=48000
rng=np.random.default_rng(7)
def env(n,a,d):
    t=np.arange(n)/SR; return np.minimum(1,t/a)*np.exp(-np.maximum(0,t-a)/d)
def lp(x,alpha):
    y=np.zeros_like(x);acc=0.0
    for i in range(len(x)): acc+=alpha*(x[i]-acc); y[i]=acc
    return y
def whoosh():
    n=int(.45*SR); x=rng.standard_normal(n)
    # sweep: varying lowpass via mixing two filtered versions
    a=lp(x,0.02); b=lp(x,0.25)
    k=np.linspace(0,1,n); y=a*(1-k)+b*k*0.6
    e=np.sin(np.pi*np.linspace(0,1,n))**2
    return y*e*0.5
def paper():
    n=int(.35*SR); x=rng.standard_normal(n)
    y=x-lp(x,0.15)  # highpass
    crackle=(rng.random(n)<0.004)*rng.standard_normal(n)*3
    y=(y*0.25+crackle)*env(n,0.01,0.12)
    return y*0.35
def stamp():
    n=int(.5*SR); t=np.arange(n)/SR
    thud=np.sin(2*np.pi*(90*t-40*t*t))*np.exp(-t/0.09)
    click=rng.standard_normal(n)*np.exp(-t/0.008)*0.6
    return (thud*0.9+click)*0.8
def tick():
    n=int(.04*SR); t=np.arange(n)/SR
    return np.sin(2*np.pi*2200*t)*np.exp(-t/0.006)*0.25
name=sys.argv[1]; d=json.load(open(name+'.timeline.json'))
N=int((d['total']+0.5)*SR); out=np.zeros(N)
def add(sig,at):
    i=int(at*SR); j=min(N,i+len(sig)); out[i:j]+=sig[:j-i]
for s in d['scenes']:
    k=s.get('sfx','whoosh'); a=s['a']
    if k=='none': continue
    if a>0: add(whoosh()*0.7,max(0,a-0.18))
    if k=='paper': add(paper(),a+0.1)
    if k=='stamp': add(stamp(),a+(s.get('stampAt',0.25))+0.15 if s.get('stamp') else a+0.15)
    if k=='tick':
        for q in np.arange(0.2,1.6,0.08): add(tick(),a+q)
peak=np.max(np.abs(out)) or 1; out=out/peak*0.7
pcm=(np.repeat(out[:,None],2,axis=1)*32767).astype('<i2')
w=wave.open(name+'.sfx.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print('ok',name,d['total'])
