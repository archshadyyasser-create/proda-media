# 24 Dec 2026 run A: TV-ad cut (RUNBOOK 0b). hook (lights switch on, wide) -> Lama walks (medium, J-cut voice) ->
# 3 detail inserts cut on each word of line 2 (voice over) -> suhoor seating wide in use (line 3 voice over) ->
# Lama close (J-cut, cut in on the closed lips of the m) -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
K = lambda f, i, l, mode, ar, en, a, b, z=None: {'file': f, 'in': i, 'len': l, 'mode': mode, 'ar': ar, 'en': en, 'a': a, 'b': b, 'zoom': z}
shots = [
 K('shots/s1_hook_takeB.mp4', 15/24, 87/30, 'sfx', None, None, 0, 0, [1.0, 1.06, 0.5, 0.5]),
 K('shots/s2_walk_take1.mp4', 25/24, 88/30, 'vo', 'الزبون يقرر من الواجهة… قبل لا يدخل', 'Guests decide at the facade, before they walk in', 0.00, 2.55, [1.10, 1.10, 0.45, 0.5]),
 K('shots/i1_arch.mp4', 6/24, 47/30, 'vo', None, None, 0, 0),
 K('shots/i2_lantern.mp4', 12/24, 33/30, 'vo', None, None, 0, 0),
 K('shots/i3_warm.mp4', 0.0, 38/30, 'vo', None, None, 0, 0),
 K('shots/s4_suhoor.mp4', 0.0, 75/30, 'vo', 'وجلسة سحور برّا تشد الناس', 'And an outdoor suhoor corner that draws people in', 0.05, 2.35),
 K('shots/s5_close_take2.mp4', 24/24, 84/30, 'vo', 'خلّ مطعمك جاهز قبل ٢٠ يناير', 'Get your restaurant ready before 20 January', 0.00, 2.65),
]
st = np.cumsum([0] + [s['len'] for s in shots]).tolist()
extra = [[0, 'ليش الناس وقفت هنا؟', 'Why did people stop here?', 0.20, 2.70],
         [2, 'أقواس ذهبية، فوانيس، وإضاءة دافية', 'Golden arches, lanterns and warm light', 0.05, 3.78]]
S2_PRE = 5/24; S5_PRE = 6/24
# voice placements: (source, source in, length, timeline start)
voice = [('shots/s2_walk_take1.mp4', 25/24 - S2_PRE, shots[1]['len'] + S2_PRE, st[1] - S2_PRE),
         ('shots/s3_voice_take1.wav', 0.47, st[5] - st[2], st[2]),   # aqwaas 0.52 / fawaanees 2.03 / wa 3.13 -> cuts at +1.567 +2.667
         ('shots/s4_voice_take1.wav', 0.45, shots[5]['len'] - S5_PRE, st[5]),
         ('shots/s5_close_take2.mp4', 24/24 - S5_PRE, shots[6]['len'] + S5_PRE, st[6] - S5_PRE)]
sr = 48000; body = st[-1]; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, t0 in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.03','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.06 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round(t0 * sr)); track[k:k+n] += a[:n]
with wave.open('dialog_v1.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog_v1.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=0),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3), 'starts', [round(x,3) for x in st])
