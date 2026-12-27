# 27 Dec fix: opener sound for the crescent reel (Shady: switch click sounded bad). No clicks: every element fades in >= 60 ms.
# fader: soft fader slide (band-passed noise sweeping up) then a warm power hum + air swell as the console and plaza light up.
# macro: warm power hum + air swell + soft shimmer from the frame the crescent lights (0.29 s after the in-point).
import numpy as np, wave, sys, subprocess
sr = 48000; L = 1.2
def env(t, a, att, rel_end=None):
    e = np.clip((t - a) / att, 0, 1); return e * e * (3 - 2 * e)
def bandnoise(n, lo, hi, seed):
    x = np.random.default_rng(seed).standard_normal(n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / sr)
    X[(f < lo) | (f > hi)] = 0; y = np.fft.irfft(X, n); return y / np.abs(y).max()
def bed(on, slide=None):
    t = np.arange(int(L * sr)) / sr; y = np.zeros_like(t)
    if slide is not None:                      # fader slide: friction noise, centre sweeping 300 -> 1400 Hz over 0.28 s
        a, d = slide; n = len(t); out = np.zeros(n)
        for k, c in enumerate(np.linspace(300, 1400, 8)):
            seg = bandnoise(n, c * 0.7, c * 1.3, 10 + k)
            w = np.clip(1 - np.abs(t - (a + d * k / 7)) / (d / 5), 0, 1); out += seg * w
        y += 0.10 * out * env(t, a, 0.06) * (1 - env(t, a + d, 0.08))
    hum = sum(g * np.sin(2 * np.pi * f * t + p) for f, g, p in [(98, 1, 0), (196, .55, 1), (294, .25, 2), (392, .12, .5)])
    y += 0.16 * hum * env(t, on, 0.12) * (0.75 + 0.25 * env(t, on + 0.1, 0.6))
    y += 0.10 * bandnoise(len(t), 150, 900, 3) * env(t, on, 0.35)                 # warm air swell
    sh = sum(np.sin(2 * np.pi * f * t) for f in (1175, 1568, 2350)) / 3          # soft shimmer, slow attack
    y += 0.035 * sh * env(t, on + 0.05, 0.4)
    return (y / np.abs(y).max() * 0.5).astype(np.float32)
for name, src, on, slide in [('fader', 'shots/c_fader_take1.mp4', 0.92 + 0.27, (0.92 + 0.02, 0.28)),
                             ('macro', 'shots/c_macro_take1.mp4', 0.21 + 0.27, None)]:
    full = np.zeros(int(3.2 * sr), np.float32)
    t0 = (slide[0] if slide else on) - 0.3; b = bed(on - t0, None if slide is None else (slide[0] - t0, slide[1]))
    k = int(t0 * sr); full[k:k + len(b)] = b[:len(full) - k]
    with wave.open(f'/tmp/sfx_{name}.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((full * 32767).astype(np.int16).tobytes())
    subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', src, '-i', f'/tmp/sfx_{name}.wav', '-map', '0:v', '-map', '1:a',
                           '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', f'shots/c_{name}_open.mp4'])
    print(name, 'sound on at', round(on, 3), 'file', f'shots/c_{name}_open.mp4')
