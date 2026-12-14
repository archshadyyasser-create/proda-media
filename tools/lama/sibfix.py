"""Restore sibilants (س/ش/ص) that the voice changer softened: where the native take has
strong high-frequency hiss and the converted take doesn't, mix in the native hiss (high-passed)."""
import sys, subprocess, numpy as np
name, raw_src, sts_src, out = sys.argv[1:5]
SR = 48000
def load(f, hp=None):
    af = ['-af', f'highpass=f={hp},highpass=f={hp}'] if hp else []
    b = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f] + af + ['-ac', '1', '-ar', str(SR), '-f', 's16le', '-'])
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768
v = load(sts_src); rh = load(raw_src, 3800); vh = load(sts_src, 3800); rf = load(raw_src)
n = min(len(v), len(rh), len(vh), len(rf)); v, rh, vh, rf = v[:n], rh[:n], vh[:n], rf[:n]
h = int(SR * 0.01)
def env(x): return np.array([np.sqrt(np.mean(x[i*h:(i+1)*h]**2)) + 1e-9 for i in range(len(x)//h)])
er, ev, efull = env(rh), env(vh), env(rf)
# sibilant frames: native hiss is strong relative to its own level and the converted take lacks it
sib = (er / (efull + 1e-9) > 0.35) & (er > 0.01) & (ev < er * 0.5)
# close small gaps, drop isolated frames
for _ in range(2):
    sib = sib | (np.roll(sib, 1) & np.roll(sib, -1))
mask = np.repeat(sib.astype(np.float32), h)
mask = np.convolve(mask, np.hanning(int(SR*0.012)) / np.hanning(int(SR*0.012)).sum(), mode='same')
mask = np.pad(mask, (0, n - len(mask)))[:n]
gain = 1.6
y = v + rh * mask * gain
y = np.clip(y, -1, 1)
segs = np.flatnonzero(np.diff(np.r_[0, sib.astype(int), 0]))
print(name, 'sibilant windows (s):', [(round(a*0.01, 2), round(b*0.01, 2)) for a, b in zip(segs[::2], segs[1::2])])
p = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', out],
                   input=(y * 32767).astype(np.int16).tobytes(), check=True)
