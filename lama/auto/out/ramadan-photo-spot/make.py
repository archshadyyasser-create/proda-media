# 26 Dec 2026 reshoot: every insert is now a real Flow clip (m_*.mp4, 3 s Omni Flash from the old still as start frame).
# 25 Dec 2026 run B: ramadan-photo-spot TV-ad cut (director_notes in queue.json, RUNBOOK 0b).
# shutter detail (still) -> hook wide (s1_takeB) -> family close (new clip, J-cut line 1) -> phone photo detail (still, cut on «i3laan»)
# -> Lama walking b-roll (new clip, line 2 VO) -> lantern close (still, cut on «bihawiyyat») -> atrium wide / restaurant / shop crescent
# (stills, line 3 cut on each word) -> Lama on camera (s5_take3, cut out on the closed lips of the b of «winrakkibah»)
# -> arch lights switch on at night (new clip, replaces the crew shot: vest logos came out garbled) -> hook bookend -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
# stills -> slow push-in clips (zoom from z0 to z1 toward cx, cy)
STILLS = {'shut0':(1.00,1.07,0.45,0.55),'photo0':(1.00,1.08,0.50,0.45),'lant0':(1.00,1.07,0.50,0.40),
          'atr0':(1.06,1.14,0.48,0.62),'rest1':(1.00,1.06,0.40,0.50),'cres1':(1.00,1.06,0.55,0.50)}
for k,(z0,z1,cx,cy) in {}.items():  # 26 Dec reshoot (RUNBOOK 0e): stills replaced by 3 s Omni Flash clips m_*.mp4
    mp4 = f'shots/i_{k}.mp4'
    if not os.path.exists(mp4):
        N = 90
        subprocess.check_call(['ffmpeg','-v','error','-y','-loop','1','-i',f'shots/f_{k}.jpg','-t','3','-vf',
            f"scale=2160:3840:flags=lanczos,zoompan=z='{z0}+({z1}-{z0})*on/{N}':x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))':d=1:s=1080x1920:fps=30,format=yuv420p",
            '-c:v','libx264','-crf','14','-preset','slow',mp4])
F = lambda a, b: (b - a) / 30          # length from 30 fps frame marks
cuts = [0, 24, 96, 130, 180, 238, 282, 323, 354, 382, 426, 477, 552]
src = [('shots/m_shut0.mp4',0.45,'vo'), ('shots/s1_takeB.mp4',0.0,'sfx'), ('shots/fam_take1.mp4',0.0,'vo'),
       ('shots/m_photo0.mp4',0.0,'vo'), ('shots/walk_take1.mp4',0.0,'vo'), ('shots/m_lant0.mp4',0.8,'vo'),
       ('shots/m_atr0.mp4',0.5,'vo'), ('shots/m_rest1.mp4',0.0,'vo'), ('shots/m_cres1.mp4',0.9,'vo'),
       ('shots/s5_take3.mp4',0.0,'vo'), ('shots/arch_take1.mp4',1.5,'vo'), ('shots/s1_takeB.mp4',0.6,'sfx')]
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
extra = [[0, 'ليش الكل يتصوّر هنا؟', 'Why is everyone taking photos here?', 0.25, 2.95],
         [0, 'كل صورة هنا… إعلان مجاني لمكانك', 'Every photo here is free advertising for you', 3.00, 6.00],
         [0, 'ركن تصوير رمضاني بهوية مكانك', 'A Ramadan photo spot in your own identity', 6.45, 9.25],
         [0, 'للمول، المطعم، أو المحل', 'For malls, restaurants or shops', 9.55, 12.60],
         [0, 'نصممه ونركّبه قبل رمضان', 'Designed and installed before Ramadan', 12.75, 15.85]]
# voice: (file, source in, duration, timeline start). Onsets from phone_sync letter times (LOG 25 Dec).
voice = [('shots/s2r.mp4', 0.30, 3.25, 2.88),        # kull 0.42 -> 3.00, i3laan 1.75 -> 4.33 (cut 130)
         ('shots/s3_take1.mp4', 0.80, 2.95, 6.36),   # rukn 0.94 -> 6.50, bihawiyyat 2.37 -> 7.93 (cut 238)
         ('shots/s4_take2.mp4', 0.40, 3.20, 9.48),   # lil 0.52 -> 9.60, al-mat3am 1.69 -> 10.77 (cut 323), aw 2.73 -> 11.81 (cut 354)
         ('shots/s5_take3.mp4', 0.00, 3.30, cuts[9]/30)]  # on camera from 12.733; b closure frame 34 = last face frame
sr = 48000; body = cuts[-1] / 30; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, t0 in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.03','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.08 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round(t0 * sr)); track[k:k+n] += a[:n]
with wave.open('dialog.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=None),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3))
