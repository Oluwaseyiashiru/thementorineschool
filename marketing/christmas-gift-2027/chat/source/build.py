"""python3 build.py <work folder> <out.mp4> [sound]      "sound" keeps the filmed frames and only redoes the audio
Opens on the cover (made by cover.js) for C seconds, films chat.html, then adds the two voices (voice/0.mp3 to 15.mp3: he asks on even numbers, she answers on odd), message sounds and an original marimba beat."""
import json, os, subprocess, sys, wave
import numpy as np
W, OUT = sys.argv[1:3]; SOUND = sys.argv[3:] == ['sound']; H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(W, exist_ok=True); sr = 48000
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', 'loudnorm=I=-16:TP=-2', '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
V = [pcm(f'{H}/voice/{i}.mp3') for i in range(16)]; json.dump([len(v) / sr for v in V], open(f'{W}/d.json', 'w'))
if not SOUND:
    ps = [subprocess.Popen(['node', f'{H}/shoot.js', f'{W}/d.json', f'{W}/seq', str(k), '4'], stdout=subprocess.PIPE, text=True) for k in range(4)]
    log = [p.communicate()[0] for p in ps]; assert not any(p.returncode for p in ps), log
    open(f'{W}/i.json', 'w').write(log[0])
I = json.load(open(f'{W}/i.json')); T, end = I['T'], I['END']; assert len(os.listdir(f'{W}/seq')) == I['N'], 'missing frames'
C = 1; T = [v + C for v in T]; end += C; COVER = f'{H}/../christmas-gift-chat-cover.jpg'  # the cover is the first second, so every app shows it as the thumbnail
n = int(sr * end); say, mus, fx = np.zeros(n), np.zeros(n), np.zeros(n); rng = np.random.default_rng(3); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def put(b, at, s):
    a = int(at * sr); s = s[:max(0, n - a)]; b[a:a + len(s)] += s
for a, v in zip(T, V): put(say, a, v)
t = np.arange(sr) / sr; mar = lambda m: np.exp(-t * 7) * np.sin(2 * np.pi * hz(m) * t) + .25 * np.exp(-t * 18) * np.sin(8 * np.pi * hz(m) * t)
kick = np.exp(-t * 13) * np.sin(2 * np.pi * (48 * t + 5 * (1 - np.exp(-t * 28)))); shk = np.exp(-t * 60) * np.diff(rng.standard_normal(sr + 1)); step = 60 / 106 / 4
ROOT = [53, 58, 60, 53]; PAT = {0: 12, 3: 16, 6: 19, 8: 24, 11: 19, 14: 16}
for k in range(int(end / step)):
    b, s = k // 16, k % 16; r = ROOT[b % 4]
    if s in PAT: put(mus, k * step, mar(r + PAT[s]) * .5)
    if s in (0, 6, 10): put(mus, k * step, np.exp(-t * 5) * np.sin(2 * np.pi * hz(r - 12) * t) * .55)
    if s in (0, 8): put(mus, k * step, kick * .8)
    put(mus, k * step, shk * (.09 if s % 4 == 2 else .035))
mus *= np.clip((end - np.arange(n) / sr) / 1.8, 0, 1)
for at, c in I['items']: put(fx, C + max(0, at), (np.exp(-t * 32) * np.sin(2 * np.pi * np.where(t < .05, 740 if c == 'q' else 560, 1110 if c == 'q' else 840) * t)) * .3)
put(fx, C + I['CUT'], kick * 1.1)
env = np.convolve(np.abs(say), np.ones(9600) / 9600, 'same'); duck = 1 - .62 * np.clip(env / .03, 0, 1)
x = say + .19 * mus / abs(mus).max() * duck + .45 * fx; x = x / abs(x).max() * .9
with wave.open(f'{W}/a.wav', 'wb') as w: w.setparams((1, 2, sr, 0, 'NONE', '')); w.writeframes((x * 32767).astype('<i2').tobytes())
ff = ['ffmpeg', '-v', 'error', '-y']; vid = ['-loop', '1', '-framerate', '30', '-t', str(C), '-i', COVER, '-framerate', '30', '-i', f'{W}/seq/%05d.jpg']; join = ['-filter_complex', '[0:v][1:v]concat=n=2:v=1[v]', '-map', '[v]']
enc = ['-c:v', 'libx264', '-preset', 'medium', '-b:v', str(min(3000, int(6.6 * 8000 / end - 135))) + 'k', '-pix_fmt', 'yuv420p', '-passlogfile', f'{W}/p']  # stays under 7 MB for WhatsApp and Drive
subprocess.run([*ff, *vid, *join, *enc, '-pass', '1', '-an', '-f', 'null', '-'], check=True)
subprocess.run([*ff, *vid, '-i', f'{W}/a.wav', *join, '-map', '2:a', *enc, '-pass', '2', '-af', 'loudnorm=I=-14.5:TP=-1.5,aresample=48000', '-ac', '2', '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', OUT], check=True)
print('total', round(end, 2), 'cut', round(I['CUT'], 2), [round(v, 2) for v in T])
