# plan_v2 cut (23 Dec 2026): TV-ad style. Shots: hook wide -> Lama walks in (medium, moving) -> 4 detail inserts cut on each word of the s3 voice
# -> wide iftar crane (s4r voice over) -> Lama close (s5) -> stock warehouse insert (s5 voice continues, L-cut) -> endcard.
import json, subprocess, numpy as np, wave, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
S2 = sys.argv[1] if len(sys.argv) > 1 else 'shots/v2/s2_walkC.mp4'
S2_IN = eval(sys.argv[2]) if len(sys.argv) > 2 else 0.0
S2_LEN = eval(sys.argv[3]) if len(sys.argv) > 3 else 90/30
S2_A, S2_B = (float(sys.argv[4]), float(sys.argv[5])) if len(sys.argv) > 5 else (0.05, 2.30)
S2_PRE = eval(sys.argv[6]) if len(sys.argv) > 6 else 0.0   # J-cut: her voice starts this many seconds before the cut to her (over the hook)
K = lambda f, i, l, mode, ar, en, a, b, z=None: {'file': f, 'in': i, 'len': l, 'mode': mode, 'ar': ar, 'en': en, 'a': a, 'b': b, 'zoom': z}
shots = [
 K('shots/s1.mp4', 8/24, 96/30, 'sfx', None, None, 0, 0, [1.0, 1.10, 0.5, 0.5]),
 K(S2, S2_IN, S2_LEN, 'vo', 'خيمة رمضان داخل مقرّكم', 'A Ramadan tent inside your headquarters', S2_A, S2_B),
 K('shots/v2/i1_majlis.mp4', 12/24, 30/30, 'vo', None, None, 0, 0),
 K('shots/v2/i2_lantern.mp4', 0.0, 30/30, 'vo', None, None, 0, 0),
 K('shots/v2/i3_carpet.mp4', 12/24, 27/30, 'vo', None, None, 0, 0),
 K('shots/v2/i4_coffee.mp4', 12/24, 33/30, 'vo', None, None, 0, 0),
 K('shots/v2/s4_wide.mp4', 0.0, 96/30, 'vo', 'للإفطار، السحور، أو الغبقة', 'For iftar, suhoor or ghabga', 0.20, 3.00),
 K('shots/s5.mp4', 5/24, 50/30, 'vo', 'جاهزة على يومك…', 'Ready on your day,', 0.25, 1.60),
 K('shots/v2/i5_stock.mp4', 0.0, 62/30, 'vo', 'من مصنعنا ومخزوننا', 'from our factory and stock', 0.15, 1.85),
]
extra = [[0, 'وش ناقص شركتك في رمضان؟', 'What is your company missing this Ramadan?', 0.20, 3.10],
         [2, 'جلسات، فوانيس، سجاد، وضيافة', 'Seating, lanterns, carpets and hospitality', 0.05, 3.70]]
st = np.cumsum([0] + [s['len'] for s in shots]).tolist()
# voice placements: (source, source in, length, timeline start)
voice = [(S2, S2_IN - S2_PRE, S2_LEN + S2_PRE, st[1] - S2_PRE),
         ('shots/s3.mp4', 0.30, sum(s['len'] for s in shots[2:6]), st[2]),   # jalsaat 0.40 / fawaanees 1.34 / sijjaad 2.32 / wadhiyaafa 3.21 -> cuts at +1.00 +2.00 +2.90
         ('shots/s4r.mp4', 0.30, shots[6]['len'], st[6]),
         ('shots/s5.mp4', 5/24, shots[7]['len'] + shots[8]['len'], st[7])]
sr = 48000; body = st[-1]; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, t0 in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.03','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.06 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round(t0 * sr)); track[k:k+n] += a[:n]
with wave.open('dialog_v2.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog_v2.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=0),
          open('spec_v2.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3), 'starts', [round(x,3) for x in st])
