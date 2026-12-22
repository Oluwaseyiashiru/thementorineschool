"""python3 build.py P|L -> k/out_<ratio>.mp4. Order: presenter clip, narrated scenes, presenter, scenes, presenter, end card."""
import json,subprocess,sys,wave,numpy as np
R=sys.argv[1]; D=json.load(open('k/vo/d.json')); W,H=(1080,1920) if R=='P' else (1920,1080)
ff=lambda *a: subprocess.run(['ffmpeg','-y','-loglevel','error',*map(str,a)],check=True)
enc=['-r',24,'-c:v','libx264','-preset','veryfast','-crf',18,'-pix_fmt','yuv420p','-c:a','pcm_s16le','-ar',48000,'-ac',2]
order=[('c',0,4.4),('v',0),('v',1),('c',6.3,8.5),('v',2),('v',3),('v',4),('v',5),('c',8.55,10),('v',6)]
segs=[]; T=0
for n,s in enumerate(order):
    o=f'k/seg{R}{n}.mov'
    if s[0]=='c':
        d=s[2]-s[1]; fit=f'[0:v]scale={W}:{H}:flags=lanczos[v]' if R=='P' else f'[0:v]scale=-2:1080:flags=lanczos[p];[1:v][p]overlay=(W-w)/2:0[v]'
        ff('-ss',s[1],'-t',d,'-i','vid/src.mp4','-loop',1,'-t',d,'-i','k/bgL.jpg','-filter_complex',fit+f';[0:a]loudnorm=I=-16:TP=-2,aresample=48000,afade=t=in:d=0.03,afade=t=out:st={d-.06}:d=0.06[a]','-map','[v]','-map','[a]','-t',d,*enc,o)
    else:
        v=s[1]; d=round((D[v]+(2.2 if v==6 else .5))*24)/24
        ff('-framerate',24,'-i',f'k/seq/{R}{v}/%04d.jpg','-i',f'k/vo/{v}.wav','-filter_complex','[1:a]adelay=150:all=1,apad[a]','-map','0:v','-map','[a]','-t',d,*enc,o)
    print(n,s,round(T,2)); T+=d; segs.append(o)
open(f'k/l{R}.txt','w').write(''.join(f"file '{x[2:]}'\n" for x in segs))
ff('-f','concat','-safe',0,'-i',f'k/l{R}.txt','-c','copy',f'k/cat{R}.mov')
# original music-box bed, no samples
sr=48000; t=np.arange(int(sr*T))/sr; x=np.zeros_like(t); hz=lambda n:440*2**((n-69)/12)
ch=[[60,64,67,72],[57,60,64,69],[65,69,72,77],[67,71,74,79]]
for k in range(int(T/.375)):
    a=int(k*.375*sr); u=t[:min(sr,len(t)-a)]; c=ch[(k//8)%4]; f=hz(c[[0,2,3,1,2,3,1,2][k%8]]+12)
    x[a:a+len(u)]+=np.exp(-u*5)*(np.sin(2*np.pi*f*u)+.3*np.sin(2*np.pi*f*3*u)*np.exp(-u*9))
    if k%8==0:
        v=t[:min(3*sr,len(t)-a)]; x[a:a+len(v)]+=sum(np.sin(2*np.pi*hz(n-12)*v) for n in c)*.22*np.minimum(1,v/.5)*np.minimum(1,(3-v)/.8).clip(0)
x=x/abs(x).max()*.8*np.minimum(1,(T-t)/1.5)
with wave.open(f'k/mus{R}.wav','wb') as w: w.setparams((1,2,sr,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes())
ff('-i',f'k/cat{R}.mov','-i',f'k/mus{R}.wav','-filter_complex','[0:a]asplit[s][k];[1:a]volume=0.3[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=400[d];[s][d]amix=2:normalize=0,loudnorm=I=-15:TP=-1.5,aresample=48000[a]','-map','0:v','-map','[a]','-c:v','libx264','-preset','medium','-crf',21,'-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',f'k/out_{R}.mp4')
print('total',round(T,2))
