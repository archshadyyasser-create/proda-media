"""Letter-level lip-sync check (added 16 Dec 2026), for lines where check_speech.py has no word-initial ب/م
or its loudness correlation is ambiguous.

usage: python3 phone_sync.py clip.mp4 "wi yseer awwal shay yishoofah dheefak fi l istiqbaal"
       (the line romanized as it is SPOKEN: aa/ii/uu or oo for long vowels, b m w f as usual)

A CTC forced aligner (MMS, 20 ms steps) times every letter in the voice. Then:
  1. every b / m must show closed lips (gap < 0.35 x median) within +-100 ms of its time;
  2. the lips are compared with the letters (b m w closed, a open) at offsets -300..+300 ms;
     the best offset is the real audio/lip offset. PASS needs |best offset| <= 90 ms.
Needs: pip install transformers torch ; /tmp/face_landmarker.task (see check_speech.py).
"""
import sys, subprocess, numpy as np, torch, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_speech as C

def align(clip, text):
    from transformers import AutoModelForCTC, AutoTokenizer
    m = 'MahmoudAshraf/mms-300m-1130-forced-aligner'
    tok = AutoTokenizer.from_pretrained(m).get_vocab(); net = AutoModelForCTC.from_pretrained(m).eval()
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', clip, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'])
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    a = np.concatenate([np.zeros(8000, np.float32), a, np.zeros(8000, np.float32)])     # 0.5 s pad
    x = torch.tensor((a - a.mean()) / (a.std() + 1e-7))[None]
    with torch.no_grad(): lp = torch.log_softmax(net(x).logits[0], -1).numpy()
    chars = [c for c in text.lower() if c in tok and c != ' ']
    ids = [tok[c] for c in chars]; T = len(lp); S = 2 * len(ids) + 1
    lab = [0] * S; lab[1::2] = ids
    V = np.full((T, S), -1e9); B = np.zeros((T, S), int); V[0, 0] = lp[0, 0]; V[0, 1] = lp[0, lab[1]]
    for t in range(1, T):
        for s in range(S):
            c = [(V[t-1, s], s)]
            if s > 0: c.append((V[t-1, s-1], s-1))
            if s > 1 and lab[s] != 0 and lab[s] != lab[s-2]: c.append((V[t-1, s-2], s-2))
            v, b = max(c); V[t, s] = v + lp[t, lab[s]]; B[t, s] = b
    s = S - 1 if V[-1, S-1] > V[-1, S-2] else S - 2; path = [s]
    for t in range(T - 1, 0, -1): s = B[t, s]; path.append(s)
    path = np.array(path[::-1]); sec = len(a) / 16000 / T; out = []
    for i, c in enumerate(chars):
        f = np.where(path == 2 * i + 1)[0]
        out.append((c, f[0] * sec - 0.5, (f[-1] + 1) * sec - 0.5, float(np.exp(lp[f, ids[i]].mean()))))
    return out

if __name__ == '__main__':
    clip, text = sys.argv[1], sys.argv[2]
    L = align(clip, text); C.lipsync(clip); g = C.GAP['g']; fps = C.GAP['fps']
    t = np.arange(len(g)) / fps + 0.5 / fps; nn = ~np.isnan(g); print('frames without face', int((~nn).sum())); g = np.interp(t, t[nn], g[nn]); med = np.nanmedian(g[g > 0.01]); G = lambda x: np.interp(x, t, g)
    print(' '.join(f'{c}{a:.2f}' for c, a, b, p in L)); print('mean letter confidence', round(np.mean([p for *_, p in L]), 2))
    bad = []
    for i, (c, a, b, p) in enumerate(L):
        if c in 'bm' and a > 0.08:
            w = (t >= a - 0.10) & (t <= b + 0.10)
            if not w.any(): continue
            mn = np.nanmin(g[w]); tm = t[w][np.nanargmin(g[w])]; ok = mn < 0.35 * med
            print(f"  {c} at {a:.2f}s  min lip gap {mn:.3f} at {tm:.2f}s  {'closed' if ok else 'OPEN'}")
            if not ok: bad.append((c, round(a, 2)))
    cl = [(a + b) / 2 for c, a, b, p in L if c in 'bmw']; op = [(a + b) / 2 for c, a, b, p in L if c == 'a']
    sc = []
    for o in np.arange(-0.30, 0.301, 0.02):
        sc.append((np.mean([G(x + o) for x in op]) - np.mean([G(x + o) for x in cl]), o))
    best = max(sc); print('curve', ' '.join(f'{o*1000:+.0f}:{v:.3f}' for v, o in sc[::2])); zero = min(sc, key=lambda z: abs(z[1]))
    print(f'best lip offset {best[1]*1000:+.0f} ms (score {best[0]:.3f}; at 0 ms {zero[0]:.3f}); positive = lips later than voice')
    ok = not bad and abs(best[1]) <= 0.09
    print('PHONE-SYNC', 'PASS' if ok else 'FAIL', bad or ''); sys.exit(0 if ok else 1)
