# Synthesised SFX bed for round-6 reels (no third-party audio). Usage: python3 sfx6.py name
import json,sys,numpy as np,wave
exec(open('sfx.py').read().split("name=sys.argv[1]")[0])
name=sys.argv[1]; d=json.load(open(name+'.timeline.json'))
N=int((d['total']+0.5)*SR); out=np.zeros(N)
def add(sig,at):
    i=int(at*SR); j=min(N,i+len(sig)); out[i:j]+=sig[:j-i]
for s in d['scenes']:
    k=s.get('sfx','whoosh'); a=s['a']
    if k=='none': continue
    if a>0: add(whoosh()*0.7,max(0,a-0.18))
    if k=='paper': add(paper(),a+0.1)
    if k=='stamp': add(stamp(),a+s.get('stampAt',0.25)+0.15)
    if k=='tick1': add(tick()*2,a+0.1)
    if k=='tick':
        for q in np.arange(0.15,1.3,0.08): add(tick(),a+q)
peak=np.max(np.abs(out)) or 1; out=out/peak*0.7
pcm=(out*32767).astype('<i2')
w=wave.open(name+'.sfx.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
print('sfx ok',name)
