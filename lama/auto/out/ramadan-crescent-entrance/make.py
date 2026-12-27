# 27 Dec 2026 run A: ramadan-crescent-entrance TV-ad cut (director_notes in queue.json, RUNBOOK 0b/0e).
# switch click (sfx) -> hook wide, crescent lights up (sfx) -> family close, J-cut line 1 VO -> Lama s1 on camera (pause before
# «awwal», out on «al-hi») -> crescent close against the dusk sky («al-hilaal») -> laser sparks («nisna3ah») -> big + small crescent
# («bi ayy magaas») -> Lama s2 on camera (in on closed lips before «wa tasmeem», out after a 0.36 s closed hold) -> mall («lilmoolaat»)
# -> hotel («walfanaadig») -> HQ («walmagarraat») -> Lama s4 on camera (in on closed lips after a blink, out on closed lips in the
# pause before «winfukkah») -> night bookend, same place as the hook (L-cut «winfukkah ba3d al3eed», hold) -> endcard.
# Cut frames measured with mediapipe (eye opening, lip gap): see LOG 27 Dec.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_cres.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30          # length from 30 fps frame marks
cuts = [0, 25, 97, 144, 211, 250, 269, 296, 348, 392, 430, 462, 511, 600]
# 27 Dec fix (Shady: the switch-hand opener and its click were not right): OPENER=fader|macro, same 25 frames, sound from open_sfx.py
OPEN = {'fader': ('shots/c_fader_open.mp4', 0.92), 'macro': ('shots/c_macro_open.mp4', 0.21)}[os.environ.get('OPENER', 'macro')]
src = [(OPEN[0], OPEN[1], 'sfx'), ('shots/c_hook_take1.mp4', 0.0, 'sfx'), ('shots/c_fam_take1.mp4', 1.25, 'vo'),
       ('shots/c_s1_take5.mp4', 2.125, 'vo'), ('shots/c_close_take1.mp4', 1.25, 'vo'), ('shots/c_laser_take1.mp4', 0.5, 'vo'),
       ('shots/c_two_take1.mp4', 0.5, 'vo'), ('shots/c_s2_take1.mp4', 74/24, 'vo'), ('shots/c_mall_take1.mp4', 7/24, 'vo'),
       ('shots/c_hotel_take1.mp4', 0.5, 'vo'), ('shots/c_hq_take1.mp4', 0.5, 'vo'), ('shots/c_s4_take2.mp4', 11/24, 'vo'),
       ('shots/c_night_take1.mp4', 0.5, 'vo')]
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(3) - 2.125 - 0.02;  # -20 ms: phone_sync of the 30 fps cut measured -100 ms vs -80 ms on the source excerpt
off2 = T(7) - 74/24; off3 = 11.70; off4 = T(11) - 11/24
extra = [[0, 'وش أول شي يشوفه زوارك؟', 'What do your visitors see first?', 0.25, 3.15],
         [0, 'زوارك في رمضان…', 'In Ramadan, your visitors…', 3.35, 4.95],
         [0, 'أول ما يدخلون، يشوفون الهلال', 'the moment they walk in, see the crescent', 5.05, 7.75],
         [0, 'نصنعه بأي مقاس وتصميم في مصنعنا', 'Any size and design, made in our factory', 8.40, 11.45],
         [0, 'للمولات، والفنادق، والمقرات', 'For malls, hotels and headquarters', 11.75, 15.25],
         [0, 'ونركّبه قبل رمضان، ونفكّه بعد العيد', 'Installed before Ramadan, removed after Eid', 15.40, 18.70]]
# voice: (file, source in, duration). Timeline start = offset + source in. Letter times from phone_sync (queue.json note, 26 Dec).
voice = [('shots/c_s1_take5.mp4', 0.60, 4.35, off1),   # zuwwaarak 0.72 ... alhilaal 4.37-4.77
         ('shots/c_s2_take1.mp4', 1.50, 3.25, off2),   # nisna3ah 1.67 ... masna3na 3.95-4.41
         ('shots/c_s3_take2.mp4', 0.00, 3.50, off3),   # lilmoolaat 0.10, walfanaadig 1.38, walmagarraat 2.65-3.37
         ('shots/c_s4_take2.mp4', 0.40, 3.10, off4)]   # winrakkibah 0.50 ... al3eed 2.95-3.23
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
