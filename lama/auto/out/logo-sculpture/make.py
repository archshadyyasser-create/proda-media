import json, subprocess, numpy as np, wave
M = '/tmp/mus.wav'   # tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3, first 30 s, +4.8 dB
K = lambda f, i, l, mode, ar, en, a, b: {'file': f, 'in': i, 'len': l, 'mode': mode, 'ar': ar, 'en': en, 'a': a, 'b': b, 'zoom': None}
shots = [
 K('shots/s1.mp4', 0.0, 3.8, 'sfx', None, None, 0, 0),
 K('shots/s2.mp4', 0.4166, 3.5, 'sync', 'نصمّم مجسمك ثلاثي الأبعاد', 'We design your sculpture in 3D', 0.04, 2.02),
 K('shots/s3.mp4', 0.0, 115/30, 'sync', 'نقصّه بالمقاس', 'Cut to size', 0.04, 1.58),
 K('shots/s4b.mp4', 0.5416, 3.0, 'sync', 'ويصير أول شي يشوفه ضيفك', 'The first thing your guests see', 0.04, 2.0),
 K('shots/s5b.mp4', 0.7083, 98/30, 'sync', 'للمقرات، الفنادق، والمولات', 'For HQs, hotels and malls', 0.04, 3.2),
]
extra = [
 [0, 'مجسم يغيّر الاستقبال كله', 'One sculpture that changes the whole reception', 0.30, 3.70],
 [1, 'على مقاس مكانك', 'to fit your space', 2.02, 3.45],
 [2, 'ونكسيه فايبر ودهان', 'coated in fiberglass and paint', 1.58, 3.80],
 [3, 'في الاستقبال', 'at reception', 2.0, 2.95],
]
sr = 48000; t = 0
body = sum(s['len'] for s in shots); track = np.zeros(int(body * sr) + sr, np.float32)
for s in shots:
    if s['mode'] == 'sync':
        raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(s['in']), '-t', str(s['len']), '-i', s['file'],
                                       '-ac', '1', '-ar', str(sr), '-af', 'afade=t=in:d=0.03', '-f', 'f32le', '-'])
        a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(s['len'] * sr))
        fo = int(0.06 * sr); a[n - fo:n] *= np.linspace(1, 0, fo)
        i0 = int(round(t * sr)); track[i0:i0 + n] += a[:n]
    t += s['len']
with wave.open('dialog_native.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(track, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog_native.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=0),
          open('spec.json', 'w'), ensure_ascii=False, indent=1)
print('body', body)
