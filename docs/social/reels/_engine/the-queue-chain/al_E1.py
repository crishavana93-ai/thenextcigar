import re,json,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
lines=[l.strip() for l in open('VO_E1.txt').read().split('\n') if l.strip()]
lines=[re.sub(r'^\d+\.\s*','',l) for l in lines]
print(len(lines))
m=WhisperModel('small.en',device='cpu',compute_type='int8')
pcm=subprocess.run(['ffmpeg','-v','error','-i','vo/vo_full_E1.wav','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout
segs,_=m.transcribe(np.frombuffer(pcm,np.float32),word_timestamps=True,language='en')
ww=[(w.start,w.end,w.word.strip()) for s in segs for w in s.words]
print(' '.join(w[2] for w in ww))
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
st={}
for i in range(len(lines)):
    ws=[r for r in res if r[3]==i]; st[str(i)]=[ws[0][0],round(ws[-1][1]-ws[0][0],3)]
print('matched',len(mp),'/',len(sw)); print(st)
json.dump({'starts':st,'vo_end':res[-1][1],'words':res},open('vo/timing_E1.json','w'),ensure_ascii=False)
