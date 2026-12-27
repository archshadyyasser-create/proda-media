# 27 Dec 2026 run B: founding-souq-office TV-ad cut (director_notes in queue.json, RUNBOOK 0b/0e).
# doors swing open (sfx) -> hook wide, lobby turns into the souq (sfx) -> Lama line 1 on camera (in on the closed m of «yoom»,
# J-cut 0.1 s, out on closed lips after a 0.35 s hold) -> lantern beat -> line 2 as VO: elevator «nhawwil al-magarr», high angle
# «li-sooq shaabi», gahwa «lil-muwazzafeen wad-duyoof» -> line 3: dukkan «dakaakeen», basta «wa bastaat», sadu «wa tafaaseel
# turaathiyyah», Lama factory track on camera «min masnaana» (in on closed lips in the pause) -> bookend = hook tail, same locked
# camera, «al-hajz» as VO -> Lama line 4 on camera from the closed m of «maftooh», 0.5 s closed hold -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_souq.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30          # length from 30 fps frame marks
cuts = [0, 30, 114, 228, 246, 273, 309, 356, 376, 401, 442, 491, 512, 597]
src = [('shots/i_doors_take1.mp4', 1.6, 'sfx'), ('shots/q_hook_take1.mp4', 0.3, 'sfx'),
       ('shots/q_a_take1.mp4', 13/24, 'vo'), ('shots/i_lantern_take1.mp4', 0.5, 'vo'),
       ('shots/i_elev_take1.mp4', 0.5, 'vo'), ('shots/i_high_take1.mp4', 0.4, 'vo'), ('shots/i_gahwa_take1.mp4', 0.6, 'vo'),
       ('shots/i_dukkan_take1.mp4', 0.8, 'vo'), ('shots/i_basta_take1.mp4', 0.3, 'vo'), ('shots/i_sadu_take1.mp4', 0.6, 'vo'),
       ('shots/q_c_take1.mp4', 79/24, 'vo'), ('shots/q_hook_take1.mp4', 3.0, 'vo'), ('shots/q_d_take3.mp4', 27/24, 'vo')]
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(2) - 13/24; off2 = 7.72; off3 = T(10) - 79/24; off4 = T(12) - 27/24
extra = [[0, 'مقرّك… صار سوق شعبي', 'Your HQ, now a heritage souq', 0.25, 3.55],
         [0, 'يوم التأسيس هالسنة', 'Founding Day this year', 3.70, 5.40],
         [0, 'يوافق ١٥ رمضان', 'falls on 15 Ramadan', 5.45, 7.35],
         [0, 'نحوّل المقر لسوق شعبي', 'We turn your HQ into a heritage souq', 8.20, 10.15],
         [0, 'للموظفين والضيوف', 'for your staff and guests', 10.25, 11.75],
         [0, 'دكاكين وبسطات وتفاصيل تراثية', 'Stalls, market tables, heritage details', 11.85, 14.65],
         [0, 'من مصنعنا', 'from our factory', 14.75, 16.30],
         [0, 'الحجز مفتوح لين ٣١ يناير', 'Bookings open until 31 January', 16.50, 19.80]]
# voice: (file, source in, duration, offset). Timeline start = offset + source in. Letter times from phone_sync (queue.json note).
voice = [('shots/q_a_take1.mp4', 0.40, 3.70, off1),   # yoom 0.48 ... ramadaan 3.35-3.91
         ('shots/q_b_take2.mp4', 0.44, 3.56, off2),   # n 0.50 ... duyoof 3.69-3.93 (take 3 rejected: prothetic a, انحول)
         ('shots/q_c_take1.mp4', 0.40, 4.00, off3),   # dakaakeen 0.48 ... masnaana 3.71-4.15
         ('shots/q_d_take3.mp4', 0.50, 3.20, off4)]   # al-hajz 0.60 ... yanaayir 3.03-3.46
sr = 48000; body = cuts[-1] / 30; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, off in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.03','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.08 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round((off + i0) * sr)); track[k:k+n] += a[:n]
    print(f, 'starts at', round(off + i0, 3), 'offset', round(off, 4))
with wave.open('dialog.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=1),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3))
