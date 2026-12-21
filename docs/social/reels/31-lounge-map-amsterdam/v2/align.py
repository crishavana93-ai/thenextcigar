import re,json,subprocess,difflib,sys,numpy as np
from faster_whisper import WhisperModel
txt, wav, out = sys.argv[1], sys.argv[2], sys.argv[3]
lines=[l.strip() for l in open(txt).read().split('\n') if l.strip()]
m=WhisperModel('small.en',device='cpu',compute_type='int8')
pcm=subprocess.run(['ffmpeg','-v','error','-i',wav,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout
segs,_=m.transcribe(np.frombuffer(pcm,np.float32),word_timestamps=True,language='en')
ww=[(w.start,w.end,w.word.strip()) for s in segs for w in s.words]
sw=[];li=[]
for i,l in enumerate(lines):
    for t in l.split(): sw.append(t); li.append(i)
n=lambda x: re.sub(r'[^a-z0-9]','',x.lower())
sm=difflib.SequenceMatcher(None,[n(x) for x in sw],[n(x[2]) for x in ww],autojunk=False); mp={}
for b in sm.get_matching_blocks():
    for k in range(b.size): mp[b.a+k]=b.b+k
res=[None]*len(sw)
for j in range(len(sw)):
    if j in mp: s,e,_=ww[mp[j]]; res[j]=[round(s,3),round(e,3),sw[j],li[j]]
for j in range(len(sw)):
    if res[j] is None:
        p=next((res[q] for q in range(j-1,-1,-1) if res[q]),None); nx=next((res[q] for q in range(j+1,len(sw)) if res[q]),None)
        s=p[1] if p else 0; e=nx[0] if nx else s+0.4
        res[j]=[round(s,3),round(max(s+0.05,e-0.02),3),sw[j],li[j]]
# --- repair the known Whisper number-collapse fault: runs of near-zero-width words
TINY=0.08
i=0; repaired=0
while i<len(res):
    if res[i][1]-res[i][0] < TINY:
        j=i
        while j<len(res) and res[j][1]-res[j][0] < TINY: j+=1
        lo = res[i-1][1] if i>0 else 0.0
        hi = res[j][0] if j<len(res) else res[-1][1]
        span = hi-lo
        if span > 0.12 and j>i:
            step=span/(j-i)
            for k in range(i,j):
                res[k][0]=round(lo+step*(k-i),3); res[k][1]=round(lo+step*(k-i+1)-0.01,3)
            repaired += j-i
        i=j
    else: i+=1
# order / overlap audit
bad=sum(1 for k in range(1,len(res)) if res[k][0] < res[k-1][0]-1e-6)
ovl=sum(1 for k in range(1,len(res)) if res[k][0] < res[k-1][1]-1e-6)
st={}
for i in range(len(lines)):
    ws=[r for r in res if r[3]==i]; st[str(i)]=[ws[0][0],round(ws[-1][1]-ws[0][0],3)]
json.dump({'starts':st,'vo_end':res[-1][1],'words':res},open(out,'w'),ensure_ascii=False)
print(f"{out}: {len(lines)} lines, {len(sw)} words, matched {len(mp)}, repaired {repaired} collapsed, out-of-order {bad}, overlaps {ovl}, ends {res[-1][1]}s")
