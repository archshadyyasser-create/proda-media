# 28 Dec 2026 run B: founding-horse TV-ad cut (director_notes in queue.json, RUNBOOK 0b/0e/0f/0g, look C).
# hoof strikes sand (sfx, small action) -> hook wide, the living horse rears and freezes into the gold sculpture (sfx) ->
# J-cut: «al-khayl al-3arabiyya» as VO over the gold freeze, cut to Lama walking past the raw foam horse in the factory
# on the closed b of «3arabiyya» (f54) -> «min rumooz yoom at-ta'sees» on camera, out on an open smile after the hold ->
# line 2 VO: CNC carving the mane «ninhat-ha», maquette -> full-size horse with worker «bi ayy hajm», gold spray
# «wi-nshattib-ha fi masna3na» -> museum beat: Lama silent in the spotlight beside the gold horse (her own take, synced) ->
# line 3 VO: crane lowers it onto the plinth «wi-tseer», families «nugtat at-tasweer fi», phone photo «ihtifaalak» (phone source 0-1.2 s only: camera UI appears on its screen at 1.3 s) ->
# «al-hajz» VO over the phone, cut to Lama in the plaza on the closed m of «maftooh», hold closed -> bookend: the hook's
# locked camera at golden hour, father and son walk in (L-cut, music) -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_horse.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30          # length from 30 fps frame marks
cuts = [0, 24, 114, 193, 216, 252, 294, 324, 345, 382, 418, 506, 572]
src = [('shots/h_hoof_take1.mp4', 1/24, 'sfx'), ('shots/h_hook_take1.mp4', 22/24, 'sfx'),
       ('shots/h_L1_take1.mp4', 54/24, 'vo'), ('shots/h_cnc_take1.mp4', 7/24, 'vo'),
       ('shots/h_maq_take1.mp4', 19/24, 'vo'), ('shots/h_spray_take1.mp4', 15/24, 'vo'),
       ('shots/h_L2_take1.mp4', 93/24, 'vo'), ('shots/h_crane_take1.mp4', 29/24, 'vo'),
       ('shots/h_fam_take1.mp4', 22/24, 'vo'), ('shots/h_phone_take1.mp4', 0.0, 'vo'),
       ('shots/h_L4_take1.mp4', 38/24, 'vo'), ('shots/h_bookend_take1.mp4', 15/24, 'vo')]
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(2) - 54/24; off2 = T(6) - 93/24; off3 = 10.24; off4 = T(10) - 38/24
extra = [[0, 'الخيل العربية… مجسم بطول ٣ أمتار', 'The Arabian horse, a 3-metre sculpture', 0.20, 2.95],
         [0, 'الخيل العربية… من رموز يوم التأسيس', 'The Arabian horse, a Founding Day symbol', 3.05, 6.35],
         [0, 'ننحتها بأي حجم', 'Carved to any size', 6.45, 8.25],
         [0, 'ونشطّبها في مصنعنا', 'and finished in our factory', 8.30, 10.40],
         [0, 'وتصير نقطة التصوير في احتفالك', 'It becomes the photo spot of your celebration', 10.90, 13.35],
         [0, 'الحجز مفتوح لين ٣١ يناير', 'Bookings open until 31 January', 13.45, 16.80]]
# voice: (file, source in, duration, offset). Timeline start = offset + source in. Word times from the MMS aligner (phone_sync).
voice = [('shots/h_L1_take1.mp4', 1.45, 3.30, off1),   # al 1.61 khayl ... ta'sees 4.15-4.53
         ('shots/h_L2_take1.mp4', 0.45, 3.50, off2),   # ninhat-ha 0.56 ... masna3na 3.37-3.83
         ('shots/h_L3_take3.mp4', 0.65, 2.50, off3),   # wi-tseer 0.76 ... ihtifaalak 2.37-2.97 (takes 1-2 read +30/+14% pitch)
         ('shots/h_L4_take1.mp4', 1.10, 3.15, off4)]   # al-hajz 1.20 ... yanaayir 3.59-4.01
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
