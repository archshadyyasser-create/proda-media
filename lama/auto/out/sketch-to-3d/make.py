import json, subprocess, numpy as np, wave
M = '/tmp/mus.wav'   # tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3, first 30 s, +4.8 dB
K = lambda f, i, l, mode, ar, en, a, b: {'file': f, 'in': i, 'len': l, 'mode': mode, 'ar': ar, 'en': en, 'a': a, 'b': b, 'zoom': None}
shots = [
 K('shots/s1.mp4', 0.0, 114/30, 'sfx', None, None, 0, 0),
 K('shots/s2.mp4', 16/24, 69/30, 'sync', 'كل مشروع يبدأ برسمة', 'Every project starts with a sketch', 0.03, 1.62),
 K('shots/s3.mp4', 0/24, 120/30, 'sync', 'نحولها تصميم ثلاثي الأبعاد', 'We turn it into a 3D design', 0.04, 2.27),
 K('shots/s4.mp4', 12/24, 99/30, 'sync', 'واللي تشوفه في التصميم…', 'What you see in the design', 0.12, 1.37),
 K('shots/s5.mp4', 16/24, 69/30, 'sync', 'صمّم معنا… ونصنّعه لك', 'Design it with us, we build it for you', 0.02, 2.02),
]
extra = [
 [0, 'من الرسمة… للواقع', 'From sketch to reality', 0.30, 3.70],
 [2, 'تشوفه قبل التنفيذ', 'that you see before we build', 2.30, 3.78],
 [3, 'تلقاه في الواقع', 'is what you get in real life', 1.39, 2.95],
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
