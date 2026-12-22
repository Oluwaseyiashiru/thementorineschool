"""python3 fin.py: pick takes (voice/pick.json, default 1), trim, set her pace, level -> k/vo/*.wav + d.json, rj/her-voice/*.wav"""
import json,os,re,subprocess
L=json.load(open('voice/lines.json')); P=json.load(open('voice/pick.json')) if os.path.exists('voice/pick.json') else {}
D={}; dur=lambda f: float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
TARGET=14.5 # letters a second in her own clip, measured below
syl=lambda s: len(re.sub('[^a-z]','',s.lower()))
ref="Worked hard in twenty twenty-six and still no remote job? It's not you, it's scattered learning. You need a roadmap and community. Claim the Mentorine School's Christmas gift."
TARGET=syl(ref)/(8.86-.19); print('her pace',round(TARGET,1),'letters/s')
for k,t in L.items():
    s=f"voice/t{P.get(k,1)}_{k}.wav"; q=f'voice/q_{k}.wav'
    trim='silenceremove=start_periods=1:start_threshold=-42dB'+(':start_silence=0.12' if k in('8','d4') else '')+',areverse,silenceremove=start_periods=1:start_threshold=-42dB,areverse'
    subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-af',trim,q],check=True)
    r=syl(t)/dur(q); x=min(1.18,max(.94,TARGET*.97/r)); o=f'k/vo/{k}.wav' if k.isdigit() else f'rj/her-voice/{k}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',q,'-af',f'atempo={x:.3f},loudnorm=I=-16:TP=-2,aresample=48000,apad=pad_dur=0.05','-ac','1',o],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',o,'-ac','1','-ar','16000',f'voice/a_{k}.wav'],check=True)
    d=dur(o); print(k,'raw',round(r,1),'x',round(x,2),'->',round(syl(t)/d,1),'l/s',round(d,2),'s')
    if k.isdigit(): D[k]=d
json.dump(D,open('k/vo/d.json','w'))
