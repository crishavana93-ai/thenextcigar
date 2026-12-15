import re,json,subprocess,difflib,numpy as np,sys
from faster_whisper import WhisperModel
wav,txt,out=sys.argv[1:4]
m=WhisperModel('small.en',device='cpu',compute_type='int8')
pcm=subprocess.run(['ffmpeg','-v','error','-i',wav,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout
segs,_=m.transcribe(np.frombuffer(pcm,np.float32),word_timestamps=True,language='en')
ww=[(w.start,w.end,w.word.strip()) for s in segs for w in s.words]
sw=open(txt).read().split()
norm=lambda x: re.sub(r'[^a-z0-9]','',x.lower().replace('á','a'))
A=[norm(x) for x in sw]; Bw=[norm(x[2]) for x in ww]
sm=difflib.SequenceMatcher(None,A,Bw,autojunk=False); mp={}
for blk in sm.get_matching_blocks():
    for k in range(blk.size): mp[blk.a+k]=blk.b+k
res=[None]*len(sw)
for j in range(len(sw)):
    if j in mp: s,e,_=ww[mp[j]]; res[j]=[round(s,2),round(e,2),sw[j]]
for j in range(len(sw)):
    if res[j] is None:
        prev=next((res[q] for q in range(j-1,-1,-1) if res[q]),None); nxt=next((res[q] for q in range(j+1,len(sw)) if res[q]),None)
        st=prev[1] if prev else 0; en=nxt[0] if nxt else st+0.4
        res[j]=[round(st,2),round(max(st+0.05,en),2),sw[j]]
json.dump(res,open(out,'w'),ensure_ascii=False)
print(len(sw),'words, matched',len(mp))
print(' '.join(f'{w[2]}@{w[0]}' for w in res))
