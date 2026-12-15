import numpy as np,subprocess,sys
raw=subprocess.check_output(['ffmpeg','-v','error','-i','vo_raw.mp3','-f','f32le','-ac','1','-ar','48000','-'])
x=np.frombuffer(raw,np.float32).copy(); sr=48000; hop=480
e=np.array([np.sqrt(np.mean(x[i:i+hop]**2)+1e-12) for i in range(0,len(x)-hop,hop)])
db=20*np.log10(e); sil=db<-42
# find runs
runs=[];i=0
while i<len(sil):
    if sil[i]:
        j=i
        while j<len(sil) and sil[j]: j+=1
        runs.append((i,j)); i=j
    else: i+=1
MAX=float(sys.argv[1]); keep=[];cur=0
for a,b in runs:
    d=(b-a)*hop/sr
    if d>MAX:
        cut0=a*hop+int(MAX/2*sr); cut1=b*hop-int(MAX/2*sr)
        keep.append(x[cur:cut0]); cur=cut1
print('pauses>MAX',sum(1 for a,b in runs if (b-a)*hop/sr>MAX), [round((b-a)*hop/sr,2) for a,b in runs if (b-a)*hop/sr>0.25])
keep.append(x[cur:]); y=np.concatenate(keep)
y.astype(np.float32).tofile('vo/tight.f32'); print(len(y)/sr)
