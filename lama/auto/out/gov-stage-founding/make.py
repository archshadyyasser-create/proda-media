# 30 Dec 2026 run B: gov-stage-founding (slot 20 Jan, look F).
# fader opener (sfx, small hand action) -> hook: dark ceremony hall, stage lights and the Najdi LED wall come on (locked, sfx)
# -> Lama line 1 on camera, full body walking down the aisle (in on the closed m of «manassat», out on closed lips)
# -> line 2 as VO, one insert per item: CNC carving the Najdi panel + gold spray «al-khalfiyya at-turaathiyya»,
#    moving heads switching on «wal-idaa'a», sound desk faders «was-sawt» -> install crew fits the carved panel (people beat)
# -> line 3 VO: guests take their seats «bhawiyyat yawm», lit-face reaction «at-ta'sees ar-rasmiyya» + «al-hajz» J-cut
# -> Lama line 4 on camera from the closed m of «maftooh», closed hold -> bookend: the hook's locked camera, hall full -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_gsf.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30
cuts = [0, 24, 117, 204, 224, 257, 287, 315, 357, 388, 442, 529, 604]
src = [('shots/i_fader.mp4', 0.60, 'sfx'),     # gloved hand pushes the faders up
       ('shots/hook.mp4', 0.85, 'sfx'),        # dark hall -> stage lights + LED wall (locked)
       ('shots/L1_take1.mp4', 0.50, 'vo'),     # Lama line 1 on camera, f12 closed lips
       ('shots/i_cnc.mp4', 0.40, 'vo'),        # «al-khalfiyya»
       ('shots/i_gold.mp4', 0.40, 'vo'),       # «at-turaathiyya»
       ('shots/i_light.mp4', 0.50, 'vo'),      # «wal-idaa'a», moving heads switch on
       ('shots/i_sound.mp4', 0.60, 'vo'),      # «was-sawt», faders up
       ('shots/i_install.mp4', 0.60, 'vo'),    # crew fits the carved panel (people beat)
       ('shots/i_guest.mp4', 0.50, 'vo'),      # «bhawiyyat yawm»
       ('shots/i_face.mp4', 0.30, 'vo'),       # «at-ta'sees ar-rasmiyya» + «al-hajz» J-cut
       ('shots/L4_take1.mp4', 1.00, 'vo'),     # Lama line 4 on camera from the closed m (f24)
       ('shots/i_book.mp4', 0.30, 'vo')]       # bookend: hook camera, hall full, lights dim one step
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(2) - 0.50
off2 = 6.85 - 0.12
off3 = 12.00 - 0.56
off4 = T(10) - 1.00
extra = [[0, 'منصة احتفال ليوم التأسيس', 'A Founding Day celebration stage', 0.25, 3.75],
         [0, 'منصة احتفال تليق بجهتك', 'A celebration stage worthy of your entity', 3.95, 6.70],
         [0, 'الخلفية التراثية', 'A heritage backdrop', 6.85, 8.50],
         [0, 'والإضاءة', 'lighting', 8.58, 9.50],
         [0, 'والصوت', 'and sound', 9.56, 10.45],
         [0, 'تصنيع وتركيب برودا', 'Made and installed by PRODA', 10.60, 11.85],
         [0, 'بهوية يوم التأسيس الرسمية', 'In the official Founding Day identity', 11.95, 14.25],
         [0, 'الحجز مفتوح لين ٣١ يناير', 'Bookings open until 31 January', 14.40, 17.55]]
# voice: (file, source in, duration, offset). Letter times from the MMS aligner (LOG 30 Dec).
voice = [('shots/L1_take1.mp4', 0.45, 2.60, off1),   # m 0.64 ... jihatak k 2.73, voice ends 2.92
         ('shots/L2_take1.mp4', 0.125, 3.32, off2),  # cut past the extra «m» sound at 0.05; al 0.12 ... sawt t 3.31
         ('shots/L3_take1.mp4', 0.45, 2.40, off3),   # b 0.56 ... rasmiyya a 2.63
         ('shots/L4_take1.mp4', 0.62, 2.70, off4)]   # a 0.70 ... yanaayir r 3.15, voice ends 3.25
sr = 48000; body = cuts[-1] / 30; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, off in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.03','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.08 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round((off + i0) * sr)); track[k:k+n] += a[:n]
    print(f, 'starts at', round(off + i0, 3), 'ends', round(off + i0 + L, 3), 'offset', round(off, 4))
with wave.open('dialog.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=1),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3))
