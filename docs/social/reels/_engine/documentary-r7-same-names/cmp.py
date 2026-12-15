import sys,subprocess,numpy as np
from PIL import Image
mp4,frdir,idxs=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')]
for i in idxs:
    raw=subprocess.run(['ffmpeg','-v','error','-i',mp4,'-vf',f'select=eq(n\\,{i})','-vsync','0','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.uint8).reshape(1920,1080,3).astype(int)
    b=np.asarray(Image.open(f'{frdir}/f{i:05d}.jpg').convert('RGB')).astype(int)
    print(i,round(np.abs(a-b).mean(),2))
