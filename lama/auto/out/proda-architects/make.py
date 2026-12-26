# 26 Dec 2026 reshoot: every insert is now a real Flow clip (m_*.mp4, 3 s Omni Flash from the old still as start frame).
# 26 Dec 13:30 (Shady): first shot = gloved hand mounting a modern smart-home glass panel that lights up (m_smart.mp4), not the old toggle switch.
# 25 Dec 2026: proda-architects TV-ad cut (director_notes, RUNBOOK 0b). Look B.
# switch click (detail still) -> room transforms bare -> finished (hook clip, line 1 VO) -> handle close (cut on «ta»)
# -> CNC panel (cut on «di») -> walnut sanding (cut on «wa») -> Lama factory track (cut in on the closed lips of the b of «bianfusna»)
# -> office in use (line 3, «lil») -> showroom with visitors («al-ma») -> shop counter («wal») -> finished room bookend (brand name VO)
# -> Lama in the showroom, cut in during the pause with closed lips, «nafs aljawdah» + hold -> endcard.
# Line 1 take (a_s2) is voice over only: her face was too small for lip sync during the dolly.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
STILLS = {'switch':(1.00,1.07,0.45,0.45),'handle':(1.00,1.06,0.50,0.45),'cnc':(1.00,1.07,0.55,0.55),'sand':(1.00,1.06,0.50,0.40),
          'office':(1.00,1.07,0.40,0.60),'showroom':(1.00,1.06,0.50,0.55),'shop':(1.00,1.05,0.50,0.60)}
for k,(z0,z1,cx,cy) in {}.items():  # 26 Dec reshoot (RUNBOOK 0e): stills replaced by 3 s Omni Flash clips m_*.mp4
    mp4 = f'shots/i_{k}.mp4'
    if not os.path.exists(mp4):
        subprocess.check_call(['ffmpeg','-v','error','-y','-loop','1','-i',f'shots/f_{k}.jpg','-t','3','-vf',
            f"scale=2160:3840:flags=lanczos,zoompan=z='{z0}+({z1}-{z0})*on/90':x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))':d=1:s=1080x1920:fps=30,format=yuv420p",
            '-c:v','libx264','-crf','14','-preset','slow',mp4])
F = lambda a, b: (b - a) / 30
cuts = [0, 24, 120, 157, 180, 213, 254, 292, 342, 375, 422, 494]
src = [('shots/m_smart.mp4',30/24,'vo'), ('shots/a_s1_hook_take1.mp4',0.3,'sfx'), ('shots/m_handle.mp4',0.5,'vo'),
       ('shots/m_cnc.mp4',1.2,'vo'), ('shots/m_sand.mp4',0.0,'vo'), ('shots/a_s3_take1.mp4',78/24,'vo'),
       ('shots/m_office.mp4',0.8,'vo'), ('shots/m_showroom.mp4',0.6,'vo'), ('shots/m_shop.mp4',0.0,'vo'),
       ('shots/a_s1_hook_take1.mp4',2.43,'vo'), ('shots/a_s5_take1.mp4',48/24,'vo')]
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
extra = [[0, 'من التمديدات… لآخر لمسة', 'From rough-in to the final touch', 1.00, 3.85],
         [0, 'تشطيبات، ديكور، وأثاث نصنعه بأنفسنا', 'Finishing, decor and furniture we make ourselves', 4.30, 8.30],
         [0, 'للمكاتب، المعارض الدائمة، والمحلات', 'For offices, showrooms and shops', 8.70, 12.30],
         [0, 'برودا آركيتكتس… نفس الجودة', 'PRODA Architects, the same quality', 12.80, 16.30]]
# (file, source in, duration, timeline start); onsets from phone_sync letter times (LOG 25 Dec)
voice = [('shots/a_s2_take1.mp4', 0.40, 3.00, 0.88),            # min 0.52 -> 1.00, liaakhir 2.21 -> 2.69
         ('shots/a_s3_take1.mp4', 0.35, 4.25, 3.85 + 0.35),     # t 0.46 -> 4.31, di 1.40 -> 5.25, wa 2.17 -> 6.02, b closure 3.25 -> 7.10 (face)
         ('shots/a_s4_vo_take1.mp4', 0.25, 3.70, 8.34 + 0.25),  # lil 0.36 -> 8.70, al-ma 1.38 -> 9.72, wal 3.05 -> 11.39
         ('shots/a_s5_take1.mp4', 0.62, 3.10, 12.067 + 0.62)]   # b 0.74 -> 12.81, face at 2.00 -> 14.067, end 3.5 -> 15.57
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
