# 29 Dec 2026 run A: ramadan-deadline TV-ad cut (director_notes in queue.json, RUNBOOK 0b/0e/0f/0g, look G).
# spray detail (sfx hiss, small hand action) -> factory wide (yesterday's dolly) -> Lama walks down the lantern aisle, line 1 on camera
# (full body, face crop checked) -> rack "filling up" with line 2 J-cut over its tail -> Lama at the dispatch door, line 2 on camera,
# hold -> truck doors close (date stays on screen) -> list line 3 as VO over the SAME locked doorway frame, one item per word, each with
# its own light switching on (IHG + Zain) -> burst then hold: installed mall entrance at night -> lit-face reaction (boy under the lantern)
# with line 4 J-cut -> Lama at the entrance, her one closer shot, line 4 on camera, closed hold -> bookend: the doorway at night,
# last crate rolls out, lights go off (L-cut, music) -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_deadline.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','34','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30
cuts = [0, 30, 90, 178, 219, 294, 330, 355, 384, 419, 450, 522, 552, 623, 699]
src = [('shots/r_spray_take1.mp4', 14/24, 'sfx'), ('shots/r_wide_take1.mp4', 12/24, 'vo'),
       ('shots/r_L1_take1.mp4', 15/24, 'vo'), ('shots/r_rack_take1.mp4', 14/24, 'vo'),
       ('shots/r_L2_take1.mp4', 18/24, 'vo'), ('shots/r_truck_take1.mp4', 18/24, 'sfx'),
       ('shots/r_lant_take1.mp4', 7/24, 'vo'), ('shots/r_cres_take1.mp4', 7/24, 'vo'),
       ('shots/r_tent_take1.mp4', 12/24, 'vo'), ('shots/r_fac_take1.mp4', 5/24, 'vo'),
       ('shots/r_inst_take1.mp4', 7/24, 'vo'), ('shots/r_face_take1.mp4', 29/24, 'vo'),
       ('shots/r_L4_take1.mp4', 39/24, 'vo'), ('shots/r_book_take1.mp4', 7/24, 'sfx')]
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(2) - 15/24; off2 = T(4) - 18/24; off3 = T(6) - 0.0; off4 = T(12) - 39/24
extra = [[0, 'جداول التصنيع لرمضان بدت تمتلي', 'Our Ramadan production schedule is filling up', T(2), T(3) + 0.12],
         [0, 'آخر موعد للحجز: ٢٠ يناير', 'Booking deadline: 20 January', off2 + 0.40, T(6) - 0.08],
         [0, 'الفوانيس، والأهلة، والخيام، والواجهات', 'Lanterns, crescents, tents and facades', T(6), T(10)],
         [0, 'كلمنا اليوم على الواتساب', 'Message us on WhatsApp today', off4 + 1.45, T(13) + 0.03],
         [0, 'الحجز لين ٢٠ يناير', 'Book by 20 January', T(13) + 0.13, T(14) - 0.2]]
# voice: (file, source in, duration, offset). Timeline start = offset + source in. Onsets from energy + MMS aligner (phone_sync).
voice = [('shots/r_L1_take1.mp4', 0.60, 3.00, off1),          # onset 0.70 ... timtali ends 3.45
         ('shots/r_L2_take1.mp4', 0.40, 2.75, off2),          # onset 0.48 (J-cut over the rack) ... yanaayir ends 2.62
         ('shots/r_L3b_take1_audio.wav', 0.0, 4.00, off3),     # fawaanees 0.04 ... waajhaat ends 3.94 (VO only)
         ('shots/r_L4_take1.mp4', 1.35, 1.60, off4)]          # onset 1.52 (J-cut over the boy) ... waatsaab ends 2.82
sr = 48000; body = cuts[-1] / 30; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, off in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.03','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.08 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round((off + i0) * sr)); track[k:k+n] += a[:n]
    print(f, 'starts at', round(off + i0, 3), 'ends', round(off + i0 + L, 3), 'offset', round(off, 4))
with wave.open('dialog.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=10),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3))
