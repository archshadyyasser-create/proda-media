import json, subprocess, numpy as np, wave
M = '/home/claude/proda-media/tools/lama/music/warm_corporate_01.mp3'
shots = [
 dict(file='shots/s1.mp4', **{'in': 0.0}, len=3.8, mode='sfx', ar=None, en=None, a=0, b=0, zoom=None),
 dict(file='shots/s2.mp4', **{'in': 0.40}, len=4.2, mode='sync', ar='أول غلطة:', en='Mistake one:', a=0.05, b=1.70, zoom=None),
 dict(file='shots/s3.mp4', **{'in': 0.0}, len=3.6, mode='sync', ar='الثانية:', en='Two:', a=0.05, b=1.10, zoom=None),
 dict(file='shots/s4.mp4', **{'in': 1.05}, len=3.5, mode='sync', ar='والثالثة:', en='Three:', a=0.05, b=1.25, zoom=None),
 dict(file='shots/s5.mp4', **{'in': 0.85}, len=106/30, mode='sync', ar='خلّ بوثك علينا…', en='Leave your booth to us,', a=0.05, b=1.25, zoom=None),
]
extra = [
 [0, '٣ أخطاء تخرب بوثك في المعرض', '3 mistakes that ruin your exhibition booth', 0.30, 3.70],
 [1, 'بوث ما يوضح وش تسوي من بعيد', 'nobody can tell what you do from afar', 1.70, 4.15],
 [2, 'ما فيه مكان يوقف فيه الزائر', 'no space for a visitor to stop', 1.10, 3.55],
 [3, 'إضاءة ضعيفة تخلي كل شي باهت', 'weak lighting that makes everything dull', 1.25, 3.45],
 [4, 'من الفكرة للافتتاح', 'from idea to opening', 1.25, 3.50],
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
