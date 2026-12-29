# 29 Dec 2026 run B: najdi-majlis (slot 14 Jan, look B).
# hook: carved Najdi doors open in the HQ lobby on the majlis (sfx) -> Lama line 1 on camera, full body welcome gesture
# (in on the closed m of «majlis», out after a closed-lip hold) -> line 2 as VO, one insert per item: sadu «jalsaat as-sadu»,
# dallah pour «wad-dilaal», lanterns switching on one by one «wal-idaa'a ad-daafya» -> Lama walking full body (silent beat,
# closed smile) -> factory CNC carving the door pattern (music beat) -> line 3 VO: guests walk in «li-dyoofak fi», finjan
# offered «yawm at-ta'sees» + «al-hajz» J-cut -> Lama line 4 on camera from the closed m of «maftooh», closed hold ->
# bookend = hook tail (doors open, majlis glowing) -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_majlis.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30          # length from 30 fps frame marks
cuts = [0, 90, 194, 242, 275, 326, 356, 392, 427, 476, 561, 600]
src = [('shots/hook_take1.mp4', 0.4, 'sfx'),   # doors open
       ('shots/L1_take1.mp4', 1.5, 'vo'),       # Lama line 1 on camera (f36 closed lips)
       ('shots/i_sad_take1.mp4', 0.3, 'vo'),    # «jalsaat as-sadu»
       ('shots/i_dal_take1.mp4', 0.2, 'vo'),    # «wad-dilaal»
       ('shots/i_lit_take1.mp4', 0.3, 'vo'),    # «wal-idaa'a ad-daafya», lanterns switch on
       ('shots/L2_take1.mp4', 4.0, 'vo'),       # Lama walking, closed smile (after her line ended at 3.85)
       ('shots/i_fac_take1.mp4', 0.5, 'vo'),    # factory CNC
       ('shots/i_gst_take1.mp4', 0.4, 'vo'),    # «li-dyoofak fi»
       ('shots/i_fin_take1.mp4', 0.3, 'vo'),    # «yawm at-ta'sees» + «al-hajz» (J-cut)
       ('shots/L4_take1.mp4', 1.75, 'vo'),      # Lama line 4 on camera from the closed m (f42)
       ('shots/hook_take1.mp4', 2.7, 'vo')]     # bookend
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(1) - 1.5; off2 = 6.37; off3 = 11.75; off4 = T(9) - 1.75
extra = [[0, 'مجلس نجدي… داخل مقرّك', 'A Najdi majlis, inside your HQ', 0.25, 2.85],
         [0, 'مجلس نجدي كامل، داخل المقر', 'A full Najdi majlis, right inside the HQ', 3.05, 5.70],
         [0, 'جلسات السدو', 'Sadu seating', 6.50, 8.00],
         [0, 'والدلال', 'dallahs', 8.07, 9.10],
         [0, 'والإضاءة الدافية', 'and warm light', 9.17, 10.60],
         [0, 'من مصنعنا بالرياض', 'Made in our Riyadh factory', 11.90, 13.00],
         [0, 'لضيوفك في يوم التأسيس', 'For your guests on Founding Day', 13.15, 15.25],
         [0, 'الحجز مفتوح لين ٣١ يناير', 'Bookings open until 31 January', 15.40, 18.60]]
# voice: (file, source in, duration, offset). Timeline start = offset + source in. Letter times from the MMS aligner (LOG 29 Dec).
voice = [('shots/L1_take1.mp4', 1.50, 2.75, off1),   # m 1.59 ... magarr end 4.09
         ('shots/L2_take1.mp4', 0.12, 3.83, off2),   # j 0.18 ... daafya end 3.85
         ('shots/L3_take2.mp4', 1.44, 2.00, off3),   # l 1.50 ... tasees end 3.33
         ('shots/L4_take1.mp4', 1.28, 2.87, off4)]   # a 1.34 ... yanaayir end 4.01
sr = 48000; body = cuts[-1] / 30; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, off in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.03','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.08 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round((off + i0) * sr)); track[k:k+n] += a[:n]
    print(f, 'starts at', round(off + i0, 3), 'offset', round(off, 4))
with wave.open('dialog.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=0),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3))
