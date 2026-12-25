"""python3 build.py <voice folder> <work folder> <out.mp4>
Opens on the cover for one second. Needs playwright (node) and ffmpeg. Line timing must match T in ad.html: each line starts 0.2 s into its scene."""
import json, os, subprocess, sys, wave
import numpy as np
V, W, OUT = sys.argv[1:4]; KEEP = range(12); H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(W, exist_ok=True)
wav = {i: next(p for e in ('.wav', '.mp3') if os.path.exists(p := f'{V}/{i}{e}')) for i in KEEP}
dur = lambda f: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout)
json.dump({str(i): dur(f) for i, f in wav.items()}, open(f'{W}/d.json', 'w'))
COVER = f'{H}/../christmas-day-cover.jpg'; subprocess.run(['node', f'{H}/shoot.js', f'{W}/d.json', COVER, 'cover'], check=True)
ps = [subprocess.Popen(['node', f'{H}/shoot.js', f'{W}/d.json', f'{W}/seq', str(k), '4'], stdout=subprocess.PIPE, text=True) for k in range(4)]
log = [p.communicate()[0] for p in ps]; assert not any(p.returncode for p in ps) and 'ERROR' not in ''.join(log), log
I = json.loads(log[0]); assert len(os.listdir(f'{W}/seq')) == I['N'], 'missing or old frames: use an empty work folder'
C = 1; T = [v + C for v in I['T']]; end = I['end'] + C  # the cover comes first, so every app shows it as the thumbnail
sr = 48000; t = np.arange(int(sr * end)) / sr; x = np.zeros_like(t); hz = lambda n: 440 * 2 ** ((n - 69) / 12); rng = np.random.default_rng(3); B = 60 / 104 / 2
ch = [[48, 52, 55, 60], [45, 48, 52, 57], [41, 45, 48, 53], [43, 47, 50, 55]]
def add(at, n, f):
    a = int(at * sr); u = t[:min(int(n * sr), len(t) - a)]
    if len(u): x[a:a + len(u)] += f(u)
for k in range(int(end / B)):   # an original bed: celeste notes, sleigh bells on every beat, a warm low note (no carol is quoted)
    c = ch[(k // 8) % 4]; f = hz(c[[0, 2, 1, 3, 2, 3, 1, 2][k % 8]] + 24)
    add(k * B, .9, lambda u: .5 * np.exp(-u * 6) * (np.sin(2 * np.pi * f * u) + .3 * np.sin(8 * np.pi * f * u) * np.exp(-u * 14)))
    if k % 2 == 0: add(k * B, .16, lambda u: (.16 if k % 4 == 0 else .10) * np.exp(-u * 26) * sum(np.sin(2 * np.pi * h * u) for h in (5200, 6350, 7480, 8890)) / 2)
    if k % 8 in (0, 4): g = hz(c[0] - 12); add(k * B, 1.1, lambda u: .6 * np.exp(-u * 2.5) * np.sin(2 * np.pi * g * u) * np.minimum(1, u / .02))
x = x / abs(x).max() * .8 * np.minimum(1, (end - t) / 1.2)
with wave.open(f'{W}/m.wav', 'wb') as w: w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes((x * 32767).astype('<i2').tobytes())
st = 'aformat=sample_rates=48000:channel_layouts=stereo'; n = len(KEEP)
fc = ''.join(f'[{j+1}:a]{st},adelay={int((T[i]+.2)*1000)}:all=1[v{j}];' for j, i in enumerate(KEEP)) + ''.join(f'[v{j}]' for j in range(n))
fc += f'amix={n}:normalize=0,apad=whole_dur={end},asplit[s][k];[0:a]{st},volume=.28[m];[m][k]sidechaincompress=threshold=.03:ratio=5:attack=20:release=400[d];[s][d]amix=2:normalize=0,loudnorm=I=-14.5:TP=-1.5,aresample=48000,atrim=0:{end}[a]'
ff = ['ffmpeg', '-v', 'error', '-y']
subprocess.run([*ff, '-i', f'{W}/m.wav', *sum((['-i', wav[i]] for i in KEEP), []), '-filter_complex', fc, '-map', '[a]', f'{W}/a.wav'], check=True)
vid = ['-loop', '1', '-framerate', '30', '-t', str(C), '-i', COVER, '-framerate', '30', '-i', f'{W}/seq/%05d.jpg']; join = ['-filter_complex', '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]']; enc = ['-c:v', 'libx264', '-preset', 'medium', '-b:v', str(min(3000, int(6.6 * 8000 / end - 160))) + 'k', '-pix_fmt', 'yuv420p', '-passlogfile', f'{W}/p']  # stays under 7 MB for WhatsApp and Drive
subprocess.run([*ff, *vid, *join, *enc, '-pass', '1', '-an', '-f', 'null', '-'], check=True)
subprocess.run([*ff, *vid, '-i', f'{W}/a.wav', *join, '-map', '2:a', *enc, '-pass', '2', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT], check=True)
print('total', round(end, 2), [round(v, 2) for v in T])
