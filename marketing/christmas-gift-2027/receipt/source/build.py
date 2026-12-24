"""python3 build.py <work folder> <out.mp4> [sound]      "sound" keeps the filmed frames and only redoes the audio
Opens on the cover (made by shoot.js) for C seconds, films receipt.html, then adds her voice (voice/0.mp3 to 10.mp3), printer and stamp sounds, and an original beat."""
import json, os, subprocess, sys, wave
import numpy as np
W, OUT = sys.argv[1:3]; SOUND = sys.argv[3:] == ['sound']; H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(W, exist_ok=True); sr = 48000
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'loudnorm=I=-16:TP=-2', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
V = [pcm(f'{H}/voice/{i}.mp3') for i in range(11)]; json.dump([len(v) / sr for v in V], open(f'{W}/d.json', 'w'))
if not SOUND:
    subprocess.run(['node', f'{H}/shoot.js', f'{W}/d.json', f'{H}/../christmas-gift-receipt-cover.jpg', 'cover'], check=True)
    ps = [subprocess.Popen(['node', f'{H}/shoot.js', f'{W}/d.json', f'{W}/seq', str(k), '4'], stdout=subprocess.PIPE, text=True) for k in range(4)]
    log = [p.communicate()[0] for p in ps]; assert not any(p.returncode for p in ps), log
    open(f'{W}/i.json', 'w').write(log[0])
I = json.load(open(f'{W}/i.json')); T, end = I['T'], I['END']; assert len(os.listdir(f'{W}/seq')) == I['N'], 'missing frames'
C = 1; T = [v + C for v in T]; end += C; COVER = f'{H}/../christmas-gift-receipt-cover.jpg'  # the cover is the first second, so every app shows it as the thumbnail
n = int(sr * end); say, mus, fx = np.zeros(n), np.zeros(n), np.zeros(n); rng = np.random.default_rng(3); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(b, at, s):
    a = int(at * sr); s = s[:max(0, n - a)]; b[a:a + len(s)] += s
for a, v in zip(T, V): put(say, a, v)
t = np.arange(sr) / sr; noise = rng.standard_normal(sr); kick = np.exp(-t * 13) * np.sin(2 * np.pi * (50 * t + 5 * (1 - np.exp(-t * 28))))
clap = np.exp(-t * 28) * np.diff(noise, prepend=0) * .5; hat = np.exp(-t * 90) * np.diff(noise, prepend=0); step = 60 / 98 / 4
org = lambda m, d: np.minimum(1, t * 90) * np.exp(-t * d) * (np.sin(2 * np.pi * hz(m) * t) + .4 * np.sin(4 * np.pi * hz(m) * t))
CH = [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]]; LEAD = {0: 2, 3: 1, 5: 2, 8: 0, 10: 1, 13: 2}
for k in range(int(end / step)):
    b, s = k // 16, k % 16; c = CH[b % 4]
    if s in (0, 7, 10): put(mus, k * step, kick * .9); put(mus, k * step, org(c[0] - 24, 5) * .5)
    if s in (4, 12): put(mus, k * step, clap * .3)
    if s in (2, 6, 14): [put(mus, k * step, org(m, 9) * .2) for m in c]
    if s in LEAD and b % 2: put(mus, k * step, org(c[LEAD[s]] + 12, 10) * .3)
    if s % 2 == 0: put(mus, k * step, hat * .05)
mus *= np.clip((end - np.arange(n) / sr) / 1.6, 0, 1)
f = t[:int(sr * I['FEED'])]; feed = (.5 + .5 * np.sign(np.sin(2 * np.pi * 29 * f))) * (.5 * np.sin(2 * np.pi * 410 * f) + .3 * np.sin(2 * np.pi * 1230 * f) + .35 * np.diff(noise[:len(f)], prepend=0)) * np.minimum(1, np.minimum(f, f[::-1]) * 60) * .16
SND = {'feed': feed, 'stamp': kick * 1.3 + np.exp(-t * 55) * noise * .3, 'tear': np.exp(-t * 7) * np.minimum(1, t * 25) * np.diff(noise, prepend=0) * .35}
for name, at in I['FX']: put(fx, C + at, SND[name])
env = np.convolve(np.abs(say), np.ones(9600) / 9600, 'same'); duck = 1 - .62 * np.clip(env / .03, 0, 1)
x = say + .2 * mus / abs(mus).max() * duck + .4 * fx; x = x / abs(x).max() * .9
with wave.open(f'{W}/a.wav', 'wb') as w: w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes((x * 32767).astype('<i2').tobytes())
ff = ['ffmpeg', '-v', 'error', '-y']; vid = ['-loop', '1', '-framerate', '30', '-t', str(C), '-i', COVER, '-framerate', '30', '-i', f'{W}/seq/%05d.jpg']; join = ['-filter_complex', '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]']
enc = ['-c:v', 'libx264', '-preset', 'medium', '-b:v', str(min(3000, int(6.6 * 8000 / end - 135))) + 'k', '-pix_fmt', 'yuv420p', '-passlogfile', f'{W}/p']  # stays under 7 MB for WhatsApp and Drive
subprocess.run([*ff, *vid, *join, *enc, '-pass', '1', '-an', '-f', 'null', '-'], check=True)
subprocess.run([*ff, *vid, '-i', f'{W}/a.wav', *join, '-map', '2:a', *enc, '-pass', '2', '-af', 'loudnorm=I=-14.5:TP=-1.5,aresample=48000', '-ac', '2', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', OUT], check=True)
print('total', round(end, 2), [round(v, 2) for v in T])
