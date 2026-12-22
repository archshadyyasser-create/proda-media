import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus.wav'   # tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3, first 30 s, +4.8 dB
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
K = lambda f, i, l, mode, ar, en, a, b, z=None: {'file': f, 'in': i, 'len': l, 'mode': mode, 'ar': ar, 'en': en, 'a': a, 'b': b, 'zoom': z}
shots = [
 K('shots/s1.mp4', 8/24, 96/30, 'sfx', None, None, 0, 0, [1.0, 1.10, 0.5, 0.5]),
 K('shots/s2r.mp4', 0.0, 99/30, 'sync', 'خيمة رمضان داخل مقر شركتك', 'A Ramadan tent inside your headquarters', 0.45, 3.20),
 K('shots/s3.mp4', 0.0, 132/30, 'sync', 'جلسات، فوانيس، سجاد، وضيافة', 'Seating, lanterns, carpets and hospitality', 0.30, 3.90),   # s3.mp4 = take 5e (22 Dec) with silent mouth-opening frames 8-16 removed; voice 0.38-3.80 s, lips closed from 3.88 s, blink at 4.50 s -> cut at 4.40 s
 K('shots/s4r.mp4', 0.0, 111/30, 'sync', 'للإفطار، السحور، أو الغبقة', 'For iftar, suhoor or ghabga', 0.45, 3.60),
 K('shots/s5.mp4', 3/24, 135/30, 'sync', 'جاهزة على يومك…', 'Ready on your day,', 0.25, 1.80),
]
extra = [[0, 'وش ناقص شركتك في رمضان؟', 'What is your company missing this Ramadan?', 0.20, 3.10],
         [4, 'من مصنعنا ومخزوننا', 'from our factory and stock', 1.85, 4.30]]
if not os.path.exists('shots/s3.mp4'):
    print('PLACEHOLDER s3 take 2 (voice failed): test cut only, never publish'); shots[2]['file'] = 'shots/s3_take2_REJECTED_voice.mp4'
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
