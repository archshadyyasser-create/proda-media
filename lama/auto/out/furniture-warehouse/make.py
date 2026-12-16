import json, subprocess, numpy as np, wave
M = '/tmp/mus.wav'   # tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3, first 30 s, +4.8 dB
K = lambda f, i, l, mode, ar, en, a, b: {'file': f, 'in': i, 'len': l, 'mode': mode, 'ar': ar, 'en': en, 'a': a, 'b': b, 'zoom': None}
shots = [
 K('shots/s1.mp4', 0.0, 114/30, 'sfx', None, None, 0, 0),
 K('shots/s2.mp4', 0.7083, 107/30, 'sync', 'هنا عندنا أكثر من ٤٠٠٠ قطعة أثاث جاهزة', 'We have over 4,000 furniture pieces ready', 0.04, 3.19),
 K('shots/s3.mp4', 1.0416, 116/30, 'sync', 'مجالس، كنب، طاولات، وجلسات خارجية', 'Majlis sets, sofas, tables and outdoor seating', 0.04, 3.56),
 K('shots/s4.mp4', 0.25, 107/30, 'sync', 'لمعرضك أو مؤتمرك', 'For your exhibition or conference', 0.04, 2.0),
 K('shots/s5.mp4', 0.0, 84/30, 'sync', 'كلمنا ونجهز لك المكان كامل', 'Call us and we set up the whole space', 0.04, 2.45),
]
extra = [
 [0, 'أثاث فعاليتك… جاهز عندنا', 'Your event furniture, ready to go', 0.30, 3.70],
 [3, 'نوصّل ونركّب', 'delivered and set up', 2.0, 3.45],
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
