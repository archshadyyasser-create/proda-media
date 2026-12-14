import json, subprocess, sys, numpy as np
S4 = sys.argv[1] if len(sys.argv) > 1 else 'shots/s4.mp4'
S4IN = float(sys.argv[2]) if len(sys.argv) > 2 else 0.58
S4CUT = float(sys.argv[3]) if len(sys.argv) > 3 else 2.05   # where the second subtitle starts (relative to shot)
S4LEN = float(sys.argv[4]) if len(sys.argv) > 4 else 4.2
shots = [
 dict(file='shots/s1.mp4', **{'in': 0.0}, len=4.0, mode='sfx', ar=None, en=None, a=0, b=0, zoom=None),
 dict(file='shots/s2b.mp4', **{'in': 0.58}, len=3.8, mode='sync', ar='هذا الفانوس بدأ ألواح معدن',
      en='This lantern started as metal sheets', a=0.05, b=1.98, zoom=None),
 dict(file='shots/s3.mp4', **{'in': 0.0}, len=4.0, mode='sync', ar='لحام، دهان ذهبي، وإضاءة… كل شي عندنا',
      en='Welding, gold finish and lighting…\nall in-house.', a=0.05, b=3.9, zoom=None),
 dict(file=S4, **{'in': S4IN}, len=S4LEN, mode='sync', ar='ونركّبه في مكانك قبل رمضان',
      en='And we install it at your venue\nbefore Ramadan.', a=0.05, b=S4CUT, zoom=None),
]
extra = [[1, 'نقصّها بالليزر في مصنعنا', 'that we laser-cut in our factory.', 1.98, 3.72], [3, 'احجز قبل ٢٠ يناير', 'Book before 20 January.', S4CUT, S4LEN - 0.05]]
# native dialog track (Flow voice trial), aligned to the cut
sr = 48000; t = 0; parts = []
total_body = sum(s['len'] for s in shots)
track = np.zeros(int(total_body * sr) + sr, np.float32)
for s in shots:
    if s['mode'] == 'sync':
        raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(s['in']), '-t', str(s['len']), '-i', s['file'],
                                       '-ac', '1', '-ar', str(sr), '-af', 'afade=t=in:d=0.03', '-f', 'f32le', '-'])
        a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(s['len'] * sr))
        fo = int(0.06 * sr); a[n - fo:n] *= np.linspace(1, 0, fo)
        i0 = int(t * sr); track[i0:i0 + n] += a[:n]
    t += s['len']
import wave
with wave.open('dialog_native.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((np.clip(track, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog_native.wav',
               music='/home/claude/proda-media/tools/lama/music/warm_corporate_01.mp3',
               endcard='endcard.mp4', endcard_len=4.4, loud_shot=0), open('spec.json', 'w'), ensure_ascii=False, indent=1)
print('body', total_body)
