"""Puts the presenter's voice on the finished reel and retimes its scenes to her pace.
The photos and fonts reel.py needs are not in this repo, so this works from the first finished reel:
  git show d4281c0:marketing/7-days-free-reel-2026-11/Mentorine-7-Days-Free-Reel.mp4 > first.mp4
  python3 revoice.py first.mp4 her-voice/ out.mp4      (python3 revoice.py --test checks the timing)"""
import os, subprocess, sys, tempfile
import numpy as np
W, H, FPS, COVER, PRE, POST = 1080, 1920, 30, .5, .3, .6
OLD = [4.6, 7.222, 5.656, 12.566, 6.211, 6.2]                      # scene lengths in the first reel
SAY = [['0'], ['1'], ['2'], ['3a', '3b', '3c', '3d'], ['4'], ['5']]
MIN = [2.9, 3.9, 3.0, 0, 3.9, 4.6]                                 # every word typed, then time to read it
CARDS = [.35, 2.7, 5.5, 8.4]                                       # when each list card lands in the first reel
GAP = .35
PAPER = np.array([250, 248, 244], np.float32); NAVY, GREEN, LEAF = (np.array(c, float) for c in ((48, 93, 133), (13, 140, 79), (121, 194, 76)))

def plan(D):
    """-> scenes [(new start, new length, old start, {new second: old second})], voice [(line, second)]"""
    scenes, voice, t, old = [], [], COVER, COVER
    for say, lo, ol in zip(SAY, MIN, OLD):
        at, u = [], PRE
        for k in say: at.append(u); voice.append((k, t + u)); u += D[k] + GAP
        L = min(ol, max(lo, u - GAP + POST))
        marks = {0: 0, L: L}
        if len(say) > 1: marks = {0: 0, **dict(zip(at, CARDS)), L: min(ol - .2, CARDS[-1] + L - at[-1])}
        scenes.append((t, L, old, marks)); t += L; old += ol
    return scenes, voice, t

def bar(p):
    row = np.tile(np.array([232, 229, 222], np.uint8), (W, 1)); n = int(W * p); u = np.arange(n)[:, None] / W
    row[:n] = np.where(u < .5, NAVY + (GREEN - NAVY) * u * 2, GREEN + (LEAF - GREEN) * (u - .5) * 2); return row

def main(src, vo, out):
    dur = lambda f: float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True, check=True).stdout)
    f = {k: next(p for e in ('.wav', '.mp3') if os.path.exists(p := os.path.join(vo, k + e))) for s in SAY for k in s}
    scenes, voice, total = plan({k: dur(p) for k, p in f.items()}); N = round(total * FPS); want = []
    for i in range(N):
        t = i / FPS; s = next((s for s in reversed(scenes) if t >= s[0]), None)
        if not s: want.append((i, 0)); continue
        u = t - s[0]; end = s is not scenes[-1] and max(0, 1 - (s[1] - u) / .14)
        want.append((round((s[2] + np.interp(u, list(s[3]), list(s[3].values()))) * FPS), end))
    tmp = tempfile.mkdtemp(); sil = os.path.join(tmp, 's.mp4'); mus = os.path.join(tmp, 'm.wav')
    raw = ['-f', 'rawvideo', '-pix_fmt', 'rgb24']
    rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, *raw, '-'], stdout=subprocess.PIPE)
    wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', *raw, '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', sil], stdin=subprocess.PIPE)
    at, im = -1, None
    for i, (k, fade) in enumerate(want):
        while at < k:
            b = rd.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            im = np.frombuffer(b, np.uint8).reshape(H, W, 3); at += 1
        o = im.copy()
        if fade: o = (o * (1 - fade) + PAPER * fade).astype(np.uint8)
        if i >= COVER * FPS: o[:12] = PAPER; o[:9] = bar((i / FPS - COVER) / (total - COVER))
        wr.stdin.write(o.tobytes())
    rd.kill(); wr.stdin.close(); assert wr.wait() == 0
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'remote-job-videos-2026-11', 'source'))
    from engine import music
    music(mus, total, [[45, 52, 57, 61], [42, 49, 54, 57], [47, 54, 59, 62], [44, 52, 56, 59]], .375)
    ins = sum((['-i', f[k]] for k, _ in voice), []); st = 'aformat=sample_rates=48000:channel_layouts=stereo'
    fc = ''.join(f'[{i+2}:a]{st},adelay={int(t*1000)}:all=1[v{i}];' for i, (k, t) in enumerate(voice)) + ''.join(f'[v{i}]' for i in range(len(voice)))
    fc += (f'amix=inputs={len(voice)}:normalize=0,apad=whole_dur={total},asplit[a][b];[1:a]{st},volume=.2[mu];[mu][b]sidechaincompress=threshold=.04:ratio=6:attack=20:release=450[md];'
           f'[md][a]amix=inputs=2:normalize=0,volume=5dB,alimiter=limit=.84:level=0,afade=t=out:st={total-1}:d=1,atrim=0:{total}[o]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', sil, '-i', mus, *ins, '-filter_complex', fc, '-map', '0:v', '-map', '[o]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True)
    print('total', round(total, 2), [(k, round(t, 2)) for k, t in voice], [round(s[0], 2) for s in scenes])

if __name__ == '__main__':
    if sys.argv[1:] == ['--test']:
        D = {k: 2. for s in SAY for k in s}; sc, vo, T = plan(D)
        for (k, a), (_, b) in zip(vo, vo[1:]): assert a + D[k] < b
        assert vo[-1][1] + 2 < T and all(np.all(np.diff(list(s[3].values())) > 0) and np.all(np.diff(list(s[3])) > 0) for s in sc); print('ok')
    else: main(*sys.argv[1:])
