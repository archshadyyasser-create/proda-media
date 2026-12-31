# 31 Dec 2026 run A: match-nights (slot 18 Jan, look E). SHOW SHADY BEFORE SCHEDULING (queue note).
# breaker switch (grey, sfx) -> hook: empty cafe hall, pendants on row by row, screen lights up with a plain pitch (grey, sfx)
#   + J-cut: line 1 «ليالي المباريات قرّبت…» as VO over the hook tail
# -> Lama walking full body in the empty hall, on camera for «ومكانك جاهز؟» (cut in at the ellipsis pause, last grey shot)
# -> FULL COLOUR from here. Line 2 as VO, one insert per item: sit test «نجهّز لك», sofa carry «الجلسات», screen bolt «والشاشة»,
#    pendants dim «والإضاءة» -> checklist tick
# -> line 3 as VO over three matched places: cafe «للمقاهي», restaurant «والمطاعم», compound clubhouse «والمجمعات السكنية»
# -> people beats: coffee pour, lit faces -> Lama line 4 on camera (closer), closed-lip hold -> sofa arm pull-out
# -> bookend: the full hall, pendants dim one step as the match starts -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_mn.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','32','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30
#       0   1    2    3    4    5    6    7    8    9   10   11   12   13   14   15   16
cuts = [0, 27, 128, 186, 210, 240, 268, 298, 319, 352, 383, 422, 449, 476, 560, 590, 670]
src = [('shots/g_mn_switch.mp4', 15/24, 'sfx'),   # gloved hand flips the breakers, the panel light comes on (grey)
       ('shots/g_mn_t5.mp4', 15/24, 'sfx'),       # empty hall: pendants on row by row, screen lights up (locked, grey)
       ('shots/g_L1_take1.mp4', 48/24, 'vo'),     # Lama walking, in on the closed lips of «w-m» (f48, eyes open after the f46-47 blink) (grey)
       ('shots/mn_sit.mp4', 46/24, 'vo'),         # sit test, worker stands and the cushion springs back «nijahhiz lak»
       ('shots/mn_carry.mp4', 19/24, 'vo'),       # two workers set the sofa in the arc «al-jalsaat»
       ('shots/mn_bolt.mp4', 7/24, 'vo'),         # last bolt of the screen frame «wash-shaasha»
       ('shots/mn_pend.mp4', 29/24, 'vo'),        # pendants dim over the seating «wal-idaa'a»
       ('shots/mn_check.mp4', 14/24, 'vo'),       # checklist, last box ticked
       ('shots/mn_t1.mp4', 12/24, 'vo'),          # matched 1: cafe «lil-maqaahi»
       ('shots/mn_t3.mp4', 24/24, 'vo'),          # matched 2: restaurant, waiter «wal-mataa'im»
       ('shots/mn_comp3.mp4', 14/24, 'vo'),       # matched 3: compound clubhouse «wal-mujamma'aat as-sakaniyya»
       ('shots/mn_coffee.mp4', 7/24, 'vo'),       # dallah pour (people beat)
       ('shots/mn_faces.mp4', 34/24, 'vo'),       # lit faces, smiles (reaction before Lama's closer)
       ('shots/L4_take1.mp4', 19/24, 'vo'),       # Lama line 4 on camera from the closed m of «kallimna» (f19; J-cut), closed-lip hold
       ('shots/mn_arm.mp4', 24/24, 'vo'),         # sofa arm, pull-out
       ('shots/mn_book2.mp4', 7/24, 'vo')]        # bookend: full hall, pendants dim one step
assert len(src) == len(cuts) - 1
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(2) - 48/24          # L1 voice and picture stay locked together
off2 = 6.30 - 0.50           # n of «nijahhiz» at 6.30
off3 = 10.72 - 0.14          # l of «lil-maqaahi» at 10.72
off4 = T(13) - 19/24         # L4 voice and picture stay locked together
extra = [[0, 'ليالي المباريات قرّبت…', 'Match nights are close...', 2.40, 4.22],
         [0, 'ومكانك جاهز؟', 'Is your place ready?', 4.30, 6.10],
         [0, 'نجهّز لك الجلسات', 'We set up the seating', 6.28, 7.97],
         [0, 'والشاشة', 'the screen', 8.03, 8.90],
         [0, 'والإضاءة', 'and the lighting', 8.97, 10.00],
         [0, 'للمقاهي', 'For cafes', 10.72, 11.70],
         [0, 'والمطاعم', 'restaurants', 11.76, 12.67],
         [0, 'والمجمعات السكنية', 'and residential compounds', 12.73, 14.13],
         [0, 'تجهيز وتركيب برودا', 'Set up by PRODA', 14.25, 15.60],
         [0, 'كلّمنا اليوم على الواتساب', 'Message us today on WhatsApp', 15.68, 18.60]]
# voice: (file, source in, duration, offset). Letter times from the MMS aligner (LOG 31 Dec).
voice = [('shots/L1_take1.mp4', 0.08, 3.22, off1),   # l 0.12 ... jaahiz z 3.01; lips locked to the picture of shot 2
         ('shots/L2_take1.mp4', 0.44, 3.42, off2),   # n 0.50 ... idaa'a a 3.65
         ('shots/L3_take2.mp4', 0.11, 3.49, off3),   # cut past the lead vowel 0.04-0.11 (Whisper heard «أم»); l 0.14 ... a 3.47
         ('shots/L4_take1.mp4', 0.58, 2.28, off4)]   # k 0.64 ... waatsaab b 2.43, voice ends ~2.6
sr = 48000; body = cuts[-1] / 30; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, off in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.01','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.08 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round((off + i0) * sr)); track[k:k+n] += a[:n]
    print(f, 'starts at', round(off + i0, 3), 'ends', round(off + i0 + L, 3), 'offset', round(off, 4))
with wave.open('dialog.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=1),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3))
for k in range(len(src)): print(k, src[k][0], round(T(k),3), '->', round(T(k+1),3))
