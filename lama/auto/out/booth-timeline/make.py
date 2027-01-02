# 2 Jan 2027 run A: booth-timeline (slot 24 Jan, look E navy straight).
# chalk snap (sfx, opener) -> hook: taped plot -> booth assembles in time-lapse (sfx), L1 «نبدأ بالتصميم…» J-cut VO over its tail
# -> pen sketches the booth, the 3D render on the monitor (design step) -> handshake over the printed drawing = approval
# «وما ننفذ إلا بعد اعتمادك» -> CNC cuts the curved white panel «بعدها التصنيع» -> workers (black PRODA vests) lift the
# panel off the bed «في مصنعنا» -> Lama from behind walking down the aisle of wrapped parts «بالرياض» (constant viewer)
# -> cam-lock click at night (install step) -> L3 on camera, full body in the night hall, crew fixing panels behind her
# -> top-down lights-on of the finished booth, L4 «أسرع جناح سويناه:» as VO -> L4 the ONE closer shot, J-cut in on the
# closed b of «arba'a», numbers on camera, closed-lip hold -> bookend: opening morning, visitors walk in -> endcard.
# L1 and L2 are voice-over only (their lips failed phone_sync at full-body size / in profile); L3 and L4 passed on camera.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_bt.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30
#       0   1    2    3    4    5    6    7    8    9   10   11   12
cuts = [0, 27, 103, 133, 193, 223, 246, 291, 312, 408, 459, 573, 645]
src = [('shots/chalk.mp4', 10/24, 'sfx'),     # gloved hand snaps the chalk line (dust turns unreal after 1.5 s: cut at 1.32)
       ('shots/hook.mp4', 0/24, 'sfx'),       # taped plot at night -> crew raise the white curved booth, time-lapse
       ('shots/pen.mp4', 0/24, 'sfx'),        # hand sketches the booth, 3D render on the monitor (UI text unreadable)
       ('shots/handshake.mp4', 0/24, 'sfx'),  # client (thobe sleeve) and designer shake hands over the printed drawing, release
       ('shots/cnc.mp4', 6/24, 'sfx'),        # CNC bit cuts the curved white panel, chips fly
       ('shots/lift2.mp4', 0/24, 'sfx'),      # two workers, PRODA on the vest chest, lift the panel off the bed
       ('shots/L2a.mp4', 0/24, 'vo'),         # Lama from behind walking the aisle of wrapped parts (before she turns at 1.6 s)
       ('shots/camlock.mp4', 12/24, 'sfx'),   # hex key turns the cam lock, click
       ('shots/L3a.mp4', 14/24, 'vo'),        # L3 on camera: in f14 (after the 0.04-0.48 burst), out f90 closed lips, eyes open
       ('shots/lights.mp4', 5/24, 'sfx'),     # top-down: the finished booth's lights switch on
       ('shots/L4a.mp4', 50/24, 'vo'),        # L4 on camera: in f50 on the closed b of arba'a, out f141 closed-lip hold
       ('shots/bookend.mp4', 6/24, 'sfx')]    # bookend: opening morning, visitors walk in
assert len(src) == len(cuts) - 1
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = 3.10 - 1.48                 # L1 «n» at 3.10, over the hook tail
off2 = 6.55 - 2.57                 # L2 «b» at 6.55, over the CNC
off3 = T(8) - 14/24                # L3 locked to picture
off4 = T(10) - 50/24               # L4 locked to picture; «asra'» plays over the lights-on
extra = [[0, 'نبدأ بالتصميم…', 'We start with the design', off1 + 1.44, off1 + 2.46],
         [0, 'وما ننفّذ إلا بعد اعتمادك', 'and build nothing until you approve', off1 + 2.78, off1 + 4.74],
         [0, 'بعدها التصنيع في مصنعنا بالرياض', 'Then fabrication in our Riyadh factory', off2 + 2.52, off2 + 4.50],
         [0, 'والتركيب في موقعك على نفس المقاسات', 'And installation on site, to the same measurements', off3 + 0.62, off3 + 3.34],
         [0, 'أسرع جناح سوّيناه:', 'Our fastest booth:', off4 + 0.48, off4 + 1.74],
         [0, '٢٤ ساعة في المصنع', '24 hours in the factory', off4 + 2.03, off4 + 3.62],
         [0, 'و٩ ساعات في الموقع', '9 hours on site', off4 + 3.83, off4 + 5.22]]
voice = [('shots/L1a.mp4', 1.40, 3.32, off1),   # n 1.48 ... ends 4.70 (lead OK from 1.40)
         ('shots/L2a.mp4', 2.50, 1.97, off2),   # b 2.57 ... ends 4.45 (lead OK)
         ('shots/L3a.mp4', 14/24, 2.82, off3 - 0.04),  # voice 40 ms earlier: lips led by 100 ms on the 30 fps final (phone_sync); w 0.66 ... ends 3.30 (burst before 0.48 left out)
         ('shots/L4a.mp4', 0.46, 4.84, off4)]   # a 0.52 ... ends 5.18 (lead OK)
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
