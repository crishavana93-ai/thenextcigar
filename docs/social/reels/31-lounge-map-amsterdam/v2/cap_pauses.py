import numpy as np, wave, sys
src, dst, CAP = sys.argv[1], sys.argv[2], float(sys.argv[3])
w=wave.open(src); sr=w.getframerate()
a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
hop=256; n=len(a)//hop
rms=np.array([np.sqrt((a[i*hop:(i+1)*hop]**2).mean()+1e-12) for i in range(n)])
sil=20*np.log10(rms+1e-12) < -38
keep=np.ones(n,bool); capped=0; saved=0.0
i=0
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]: j+=1
        dur=(j-i)*hop/sr
        if dur>CAP:
            k=int(CAP*sr/hop)
            keep[i+k:j]=False; capped+=1; saved+=dur-CAP
        i=j
    else: i+=1
mask=np.repeat(keep, hop)[:len(a)]
if len(mask)<len(a): mask=np.concatenate([mask,np.ones(len(a)-len(mask),bool)])
out=a[mask]
ww=wave.open(dst,'w'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(sr)
ww.writeframes((out*32767).astype(np.int16).tobytes()); ww.close()
print(f"{src}: capped {capped} pauses at {CAP}s, saved {saved:.2f}s -> {len(out)/sr:.2f}s")
