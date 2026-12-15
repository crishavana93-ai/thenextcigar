import re,json,numpy as np,subprocess,difflib
from faster_whisper import WhisperModel
L={'01':"Cuba took the Romeo y Julieta factory. In America, the name went another way.",
'02':"Havana, 1903. José “Pepín” Rodríguez buys a cigar brand that dates itself to 1875.",
'03':"In 1946, Winston Churchill visits Cuba. A cigar size will later carry his name.",
'04':"In 1960, the Cuban state takes over the factory.",
'05':"But in the U.S., a trademark is filed in 1975. In 1977, Wally Frank Ltd., a New York pipe-and-tobacco company, takes it over.",
'06':"Cigar Aficionado reports Frank also bought the exiled Rodríguez family's trademarks.",
'07':"From there, the name passes from owner to owner. From 1978, the non-Cuban cigars were made in the Dominican Republic.",
'08':"In 2020, the U.S. business and half of Habanos, Cuba's cigar exporter, are sold in two deals, to investors reported to be the same.",
'09':"By 2025, the trade site halfwheel reports, the two sides had split. The foreign half of Habanos is tied up in sanctions and courts.",
'10':"And that 1975 U.S. trademark? Renewed last month, on the 8th of November.",
'11':"Same name. Two owners. An embargo in between.",
'12':"Follow for who owns the next one."}
T=json.load(open('timing.json'))
m=WhisperModel('small.en',device='cpu',compute_type='int8')
out=[]
for i,a,b in T:
    pcm=subprocess.run(['ffmpeg','-v','error','-i',f'U{i}.wav','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    audio=np.frombuffer(pcm,np.float32)
    segs,_=m.transcribe(audio,word_timestamps=True,language='en')
    ww=[(w.start,w.end,w.word.strip()) for s in segs for w in s.words]
    sw=L[i].split()
    # map: distribute script words over whisper words by proportional index
    norm=lambda x: re.sub(r'[^a-z0-9]','',x.lower().replace('é','e').replace('í','i'))
    A=[norm(x) for x in sw]; Bw=[norm(x[2]) for x in ww]
    Bw=['ltd' if x=='limited' else x for x in Bw]
    sm=difflib.SequenceMatcher(None,A,Bw,autojunk=False)
    mp={}
    for blk in sm.get_matching_blocks():
        for d in range(blk.size): mp[blk.a+d]=blk.b+d
    res=[None]*len(sw)
    for j,w in enumerate(sw):
        if j in mp: s_,e_,_=ww[mp[j]]; res[j]=[round(a+s_,2),round(a+e_,2),w]
    for j in range(len(sw)):
        if res[j] is None:
            prev=next((res[q] for q in range(j-1,-1,-1) if res[q]),None); nxt=next((res[q] for q in range(j+1,len(sw)) if res[q]),None)
            st=prev[1] if prev else a; en=nxt[0] if nxt else (st+0.4)
            res[j]=[round(st,2),round(max(st+0.05,en),2),sw[j]]
    # ensure monotonic
    for j in range(1,len(res)):
        if res[j][0]<res[j-1][0]: res[j][0]=res[j-1][0]
    out.append(res); print(i,len(sw),len(ww),' '.join(x[2] for x in ww))
json.dump(out,open('words.json','w'),ensure_ascii=False)
