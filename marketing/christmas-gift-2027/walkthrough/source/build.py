"""python3 build.py <voice folder> <work folder> <out.mp4> [sound]      "sound" keeps the filmed frames and only redoes the audio
Opens on the cover for one second. Films the live gift page's own files, adds her voice and an original music-box bed. Needs playwright (node) and ffmpeg.
Line timing must match T in ad.html: each line starts 0.2 s into its scene."""
import json, os, subprocess, sys, wave
import numpy as np
V, W, OUT = sys.argv[1:4]; SOUND = sys.argv[4:] == ['sound']; H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(W, exist_ok=True)
wav = [next(p for e in ('.wav', '.mp3') if os.path.exists(p := f'{V}/{i}{e}')) for i in range(11)]
dur = lambda f: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout)
D = {str(i): dur(f) for i, f in enumerate(wav)}; json.dump(D, open(f'{W}/d.json', 'w'))
if not SOUND:
    ps = [subprocess.Popen(['node', f'{H}/shoot.js', f'{W}/d.json', f'{W}/seq', str(k), '4'], stdout=subprocess.PIPE, text=True) for k in range(4)]
    log = [p.communicate()[0] for p in ps]; assert not any(p.returncode for p in ps) and 'ERROR' not in ''.join(log), log
    open(f'{W}/i.json', 'w').write(log[0])
I = json.load(open(f'{W}/i.json')); T, end = I['T'], I['end']; assert len([f for f in os.listdir(f'{W}/seq') if f.endswith('.jpg')]) == I['N'], 'missing frames'
C = 1; T = [v + C for v in T]; end += C  # the cover comes first, so every app shows it as the thumbnail
sr = 48000; t = np.arange(int(sr * end)) / sr; x = np.zeros_like(t); hz = lambda n: 440 * 2 ** ((n - 69) / 12); ch = [[60, 64, 67, 72], [57, 60, 64, 69], [65, 69, 72, 77], [67, 71, 74, 79]]
for k in range(int(end / .375)):
    a = int(k * .375 * sr); u = t[:min(sr, len(t) - a)]; c = ch[(k // 8) % 4]; f = hz(c[[0, 2, 3, 1, 2, 3, 1, 2][k % 8]] + 12)
    x[a:a + len(u)] += np.exp(-u * 5) * (np.sin(2 * np.pi * f * u) + .3 * np.sin(6 * np.pi * f * u) * np.exp(-u * 9))
    if k % 8 == 0: v = t[:min(3 * sr, len(t) - a)]; x[a:a + len(v)] += sum(np.sin(2 * np.pi * hz(n - 12) * v) for n in c) * .22 * np.minimum(1, v / .5) * np.minimum(1, (3 - v) / .8).clip(0)
x = x / abs(x).max() * .8 * np.minimum(1, (end - t) / 1.5)
with wave.open(f'{W}/m.wav', 'wb') as w: w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes((x * 32767).astype('<i2').tobytes())
st = 'aformat=sample_rates=48000:channel_layouts=stereo'
fc = ''.join(f'[{i+1}:a]{st},adelay={int((T[i]+.2)*1000)}:all=1[v{i}];' for i in range(11)) + ''.join(f'[v{i}]' for i in range(11))
fc += f'amix=11:normalize=0,apad=whole_dur={end},asplit[s][k];[0:a]{st},volume=.3[m];[m][k]sidechaincompress=threshold=.03:ratio=5:attack=20:release=400[d];[s][d]amix=2:normalize=0,loudnorm=I=-14.5:TP=-1.5,aresample=48000,atrim=0:{end}[a]'
ff = ['ffmpeg', '-v', 'error', '-y']
subprocess.run([*ff, '-i', f'{W}/m.wav', *sum((['-i', f] for f in wav), []), '-filter_complex', fc, '-map', '[a]', f'{W}/a.wav'], check=True)
vid = ['-loop', '1', '-framerate', '30', '-t', str(C), '-i', f'{H}/../christmas-gift-walkthrough-cover.jpg', '-framerate', '30', '-i', f'{W}/seq/%05d.jpg']; join = ['-filter_complex', '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]']; enc = ['-c:v', 'libx264', '-preset', 'medium', '-b:v', str(min(3000, int(6.6 * 8000 / end - 160))) + 'k', '-pix_fmt', 'yuv420p', '-passlogfile', f'{W}/p']  # stays under 7 MB for WhatsApp and Drive
subprocess.run([*ff, *vid, *join, *enc, '-pass', '1', '-an', '-f', 'null', '-'], check=True)
subprocess.run([*ff, *vid, '-i', f'{W}/a.wav', *join, '-map', '2:a', *enc, '-pass', '2', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT], check=True)
print('total', round(end, 2), [round(v, 2) for v in T])
