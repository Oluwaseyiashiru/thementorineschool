"""python3 build.py <work folder> <out.mp4> [sound]      "sound" keeps the filmed frames and only redoes the audio
Opens on the cover (made by shoot.js) for C seconds, films call.html, then adds her voice (voice/0.mp3 to 10.mp3), the ringtone and call sounds, and original piano."""
import json, os, subprocess, sys, wave
import numpy as np
W, OUT = sys.argv[1:3]; SOUND = sys.argv[3:] == ['sound']; H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(W, exist_ok=True); sr = 48000
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'loudnorm=I=-16:TP=-2', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
V = [pcm(f'{H}/voice/{i}.mp3') for i in range(11)]; json.dump([len(v) / sr for v in V], open(f'{W}/d.json', 'w'))
if not SOUND:
    subprocess.run(['node', f'{H}/shoot.js', f'{W}/d.json', f'{H}/../christmas-gift-call-cover.jpg', 'cover'], check=True)
    ps = [subprocess.Popen(['node', f'{H}/shoot.js', f'{W}/d.json', f'{W}/seq', str(k), '4'], stdout=subprocess.PIPE, text=True) for k in range(4)]
    log = [p.communicate()[0] for p in ps]; assert not any(p.returncode for p in ps), log
    open(f'{W}/i.json', 'w').write(log[0])
I = json.load(open(f'{W}/i.json')); T, end = I['T'], I['END']; assert len(os.listdir(f'{W}/seq')) == I['N'], 'missing frames'
C = 1; T = [v + C for v in T]; end += C; COVER = f'{H}/../christmas-gift-call-cover.jpg'  # the cover is the first second, so every app shows it as the thumbnail
n = int(sr * end); say, mus, fx = np.zeros(n), np.zeros(n), np.zeros(n); rng = np.random.default_rng(3); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(b, at, s):
    a = int(at * sr); s = s[:max(0, n - a)]; b[a:a + len(s)] += s
for a, v in zip(T, V): put(say, a, v)
t = np.arange(sr) / sr; noise = rng.standard_normal(sr); L = np.arange(4 * sr) / sr; beat = 60 / 84
pno = lambda m, d=2.2: np.minimum(1, L * 200) * np.exp(-L * d) * (np.sin(2 * np.pi * hz(m) * L) + .35 * np.sin(4 * np.pi * hz(m) * L) * np.exp(-L * 3) + .12 * np.sin(6 * np.pi * hz(m) * L) * np.exp(-L * 6))
kick = np.exp(-t * 14) * np.sin(2 * np.pi * (50 * t + 4 * (1 - np.exp(-t * 28)))); CH = [[57, 64, 69, 72], [53, 60, 69, 72], [60, 64, 67, 76], [55, 62, 67, 71]]
for k in range(int((end - 3.2) / beat * 2)):  # the piano starts when the call is answered
    at = C + 1.45 + k * beat / 2; b, s = k // 8, k % 8; c = CH[b % 4]; put(mus, at, pno(c[[0, 1, 2, 3, 2, 1, 2, 1][s]]) * .4)
    if s == 0: put(mus, at, pno(c[0] - 12, 1.2) * .6)
    if b > 1 and s % 4 == 0: put(mus, at, kick * .5)
mus *= np.clip((end - np.arange(n) / sr) / 1.6, 0, 1)
r = np.arange(int(.95 * sr)) / sr; bell = lambda m, u: np.exp(-u * 9) * (np.sin(2 * np.pi * hz(m) * u) + .3 * np.sin(4 * np.pi * hz(m) * u))
ring = sum(np.where(r >= o, bell(m, np.maximum(0, r - o)), 0) for o, m in zip(np.arange(7) * .12, [76, 81, 83, 88, 83, 81, 88]))
SND = {'ring': ring * .8, 'tap': np.exp(-t * 40) * np.sin(2 * np.pi * 900 * t) * .6, 'pop': np.exp(-t * 30) * np.sin(2 * np.pi * (420 * t + 14 * t)) * .5, 'flip': np.exp(-t * 16) * np.minimum(1, t * 40) * np.diff(noise, prepend=0) * .35,
       'mail': np.where(t < .11, bell(79, t), bell(84, np.maximum(0, t - .11))) * .6, 'end': np.where(t % .28 < .16, np.sin(2 * np.pi * 440 * t), 0) * (t < .75) * .4}
for name, at in I['FX']: put(fx, C + at, SND[name])
env = np.convolve(np.abs(say), np.ones(9600) / 9600, 'same'); duck = 1 - .62 * np.clip(env / .03, 0, 1)
x = say + .2 * mus / abs(mus).max() * duck + .4 * fx; x = x / abs(x).max() * .9
with wave.open(f'{W}/a.wav', 'wb') as w: w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes((x * 32767).astype('<i2').tobytes())
ff = ['ffmpeg', '-v', 'error', '-y']; vid = ['-loop', '1', '-framerate', '30', '-t', str(C), '-i', COVER, '-framerate', '30', '-i', f'{W}/seq/%05d.jpg']; join = ['-filter_complex', '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]']
enc = ['-c:v', 'libx264', '-preset', 'medium', '-b:v', str(min(3000, int(6.6 * 8000 / end - 135))) + 'k', '-pix_fmt', 'yuv420p', '-passlogfile', f'{W}/p']  # stays under 7 MB for WhatsApp and Drive
subprocess.run([*ff, *vid, *join, *enc, '-pass', '1', '-an', '-f', 'null', '-'], check=True)
subprocess.run([*ff, *vid, '-i', f'{W}/a.wav', *join, '-map', '2:a', *enc, '-pass', '2', '-af', 'loudnorm=I=-14.5:TP=-1.5,aresample=48000', '-ac', '2', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', OUT], check=True)
print('total', round(end, 2), [round(v, 2) for v in T])
