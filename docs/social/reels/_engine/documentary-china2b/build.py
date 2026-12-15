import json, math, os, subprocess, sys
D=os.getcwd(); FPS=30
TL=json.load(open('timeline.json')); SH=TL['SHOTS']; TOTAL=TL['TOTAL']; NF=int(math.ceil(TOTAL*FPS))
if '--skip-frames' not in sys.argv:
    os.makedirs('ov',exist_ok=True)
    js=f"""const {{ chromium }} = require('playwright'); const fs=require('fs');
const TL=JSON.parse(fs.readFileSync('timeline.json'));
(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}},deviceScaleFactor:1}});
await p.goto('file://{D}/overlay.html');await p.waitForTimeout(900);
await p.evaluate((o)=>{{SHOTS=o.SHOTS;CH=o.CH;SRC=o.SRC;TOTAL=o.TOTAL;ENDT=o.ENDT;}},TL);
for(let f=0;f<{NF};f++){{await p.evaluate((t)=>render(t),f/{FPS});await p.screenshot({{path:`ov/f${{String(f).padStart(5,'0')}}.png`,omitBackground:true}});if(f%600==0)console.log('f',f);}}
await b.close();}})();"""
    open('render.js','w').write(js); subprocess.run(['node','render.js'],check=True)
# video segments
segs=[s for s in SH if s['bg'].startswith('v:')]
inputs=['-f','lavfi','-i',f'color=c=0x121110:s=1080x1920:d={TOTAL}:r={FPS}']; fl=[]; chain='[0:v]'
for i,s in enumerate(segs):
    _,f,off=s['bg'].split(':'); off=float(off); d=s['t1']-s['t0']
    inputs+=['-i',f'vid/{f}.mp4']
    fl.append(f"[{i+1}:v]fps={FPS},trim={off:.3f}:{off+d+0.05:.3f},setpts=PTS-STARTPTS+{s['t0']:.3f}/TB,scale=1080:1320:force_original_aspect_ratio=increase,crop=1080:1320,setsar=1[g{i}]")
    fl.append(f"{chain}[g{i}]overlay=0:300:enable='between(t,{s['t0']:.3f},{s['t1']:.3f})'[c{i}]"); chain=f'[c{i}]'
oi=len(segs)+1; inputs+=['-framerate',str(FPS),'-i','ov/f%05d.png']; ai=oi+1; inputs+=['-i','mix.wav']
fl.append(f"{chain}[{oi}:v]overlay=0:0[cm]"); fl.append("[cm]eq=contrast=1.03:saturation=0.95,noise=alls=4:allf=t,format=yuv420p[vo]")
# audio mix: VO + clock bed + score from the cigar part
S5=0.2
subprocess.run(['ffmpeg','-y','-v','error','-i','vo/vo_full.wav','-i','../press/v2/sfx/clock.mp3','-i','../press/v2/sfx/score1.mp3','-filter_complex',
 f"[1:a]atrim=0:{TOTAL},volume=0.09,afade=t=in:d=1,afade=t=out:st={TOTAL-2.5:.2f}:d=2.5[clk];[2:a]aloop=loop=2:size=2e6,atrim=0:{TOTAL-S5:.2f},volume=0.42,afade=t=in:d=2,afade=t=out:st={TOTAL-S5-2.6:.2f}:d=2.4,adelay={int(S5*1000)}|{int(S5*1000)}[mus];[0:a]highpass=f=70,acompressor=threshold=-18dB:ratio=3,asplit=2[v1][v2];[mus][v1]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[md];[v2][clk][md]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur={TOTAL},loudnorm=I=-14:TP=-1.5:LRA=11[o]",
 '-map','[o]','-t',str(TOTAL),'-ar','48000','mix.wav'],check=True)
subprocess.run(['ffmpeg','-y','-v','error']+inputs+['-filter_complex',';'.join(fl),'-map','[vo]','-map',f'{ai}:a','-c:v','libx264','-crf','23','-preset','medium','-c:a','aac','-b:a','192k','-t',str(TOTAL),'-movflags','+faststart','Who Really Owns Cuban Cigars.mp4'],check=True)
print('DONE',TOTAL)
