import json,subprocess,numpy as np,re,difflib
from faster_whisper import WhisperModel
O='../china2/vo/'
src=['vo/N0.wav','vo/N1.wav',O+'T06.wav',O+'T07.wav','vo/N2.wav',O+'T01.wav',O+'T03.wav',O+'T04.wav',O+'T08.wav',O+'T09.wav','vo/N3.wav',O+'T11.wav']
txt=["This man holds more than a quarter of the company that sells Cuban cigars to the world. Since January, he's been in custody in China.",
"His name is Chen Zhi, chairman of Cambodia's Prince Group. According to the trade site halfwheel, through a chain of companies, he owns 57.1 percent of the Allied Cigar group.",
"Allied's group owns half of Habanos S.A. The Cuban state owns the other half.",
"Fifty-seven point one percent of half: an indirect stake of more than a quarter in the company that sells Cuban cigars around the world.",
"So how did he end up there?",
"October 2025. The US Justice Department announces the largest forfeiture case in its history, over bitcoin then worth about fifteen billion dollars.",
"Prosecutors accuse him of running forced-labour scam compounds. He is presumed innocent, and his company calls the allegations baseless.",
"The same day, the US Treasury and the UK sanction him.",
"In January 2026, Cambodia arrests him and sends him to China.",
"In July, Chinese media report that prosecutors have added a charge that can carry the death penalty.",
"And in October, a judge in the British Virgin Islands throws out the bid to liquidate thirty companies linked to him. New filings are still pending.",
"An indirect stake of more than a quarter of Cuba's cigar company. The man who holds it is in custody in China. And the legal fight is not over."]
d=lambda f: float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
gap={0:.35,1:.3,2:.3,3:.45,4:.25,5:.3,6:.3,7:.35,8:.3,9:.35,10:.4}
cur=0.08;st={}
for i,f in enumerate(src):
    du=d(f);st[str(i)]=[round(cur,3),round(du,3)];cur+=du+gap.get(i,0)
ins=[];fl=[]
for i,f in enumerate(src): ins+=['-i',f];fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=mono,adelay={int(st[str(i)][0]*1000)}[a{i}]')
fl.append(''.join(f'[a{i}]' for i in range(len(src)))+f'amix=inputs={len(src)}:normalize=0[o]')
subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',';'.join(fl),'-map','[o]','vo/vo_full.wav'],check=True)
m=WhisperModel('small.en',device='cpu',compute_type='int8');n=lambda t: re.sub(r'[^a-z0-9]','',t.lower())
W=[]
for i,f in enumerate(src):
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','1','-ar','16000','-'])
    ww=[x for s in m.transcribe(np.frombuffer(raw,np.float32),word_timestamps=True,language='en')[0] for x in s.words]
    sw=txt[i].split();tm=[None]*len(sw)
    for a,b,k in difflib.SequenceMatcher(None,[n(x.word) for x in ww],[n(t) for t in sw],autojunk=False).get_matching_blocks():
        for j in range(k): tm[b+j]=(ww[a+j].start,ww[a+j].end)
    for j in range(len(sw)):
        if tm[j] is None:
            p=next((tm[q][1] for q in range(j-1,-1,-1) if tm[q]),0);nx=next((tm[q][0] for q in range(j+1,len(sw)) if tm[q]),st[str(i)][1])
            tm[j]=(p,max(p+.05,nx-.02))
    W+=[[round(st[str(i)][0]+a,3),round(st[str(i)][0]+b,3),t,i] for (a,b),t in zip(tm,sw)]
json.dump({'starts':st,'vo_end':st['11'][0]+st['11'][1],'words':W},open('vo/timing.json','w'),ensure_ascii=False)
