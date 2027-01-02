# 2 Jan 2027 run B: foam-vs-fiberglass (look C, low ponytail, slate-grey abaya).
# knock on raw white foam (dull tap) «فوم؟» -> match cut, same hand on glossy gold fiberglass (hard knock) «ولا فايبر؟»
# -> locked factory wide: the two crescents side by side, worker steps back (hook frame = bookend frame)
# -> L1 on camera, full body, one hand lifts the foam crescent «الفوم خفيف» (in on the closed lips after the pre-speech
#    mouth movement, out on the closed f of «خفيف») -> hot-wire cuts foam «وسريع» -> hotel ballroom, pearl crescent,
#    guests photograph it «للداخل والفعاليات القصيرة» -> resin brushed into fiberglass mat «الفايبر» -> palm slap on the
#    gold shell «أقوى» -> Lama from behind walking to the gold crescent on a sunny plaza «ويعيش برّا» -> locked plaza
#    time-lapse noon to evening, uplights on, families gather «تحت الشمس» -> worker lays fiberglass over the foam core
#    (L3 take, cropped so Lama's small background figure is out of frame) «وكثير نجمعهم: قلب فوم وطبقة فايبر»
#    -> L4 the ONE closer shot, J-cut in on the closed m of «allimna», closed-lip hold -> bookend: the same locked wide.
# L2 and L3 are voice-over only; L1 (phone_sync -80 ms on a face crop) and L4 (phone_sync -80 ms) are on camera.
# L3 voice: rubberband pitch 0.955 (formants kept) so neighbouring pitch medians stay within 12 % (262 -> 254 Hz; L2 230).
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/claude-0/-home-claude-proda-media/b4f68859-796c-5c34-801e-2cb983013937/scratchpad/mus_fvf.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30
#       0   1   2    3    4    5    6    7    8    9   10   11   12   13
cuts = [0, 27, 54, 108, 131, 156, 216, 243, 270, 300, 378, 486, 582, 624]
src = [('shots/knock_foam.mp4', 0/24, 'sfx', None),   # gloved knuckles knock twice on raw white foam (dull)
       ('shots/knock_gold.mp4', 0/24, 'sfx', None),   # same framing, gold fiberglass, hard knock
       ('shots/wide.mp4', 0/24, 'sfx', None),         # locked wide, the two crescents, worker steps back
       ('shots/L1a.mp4', 14/24, 'vo', None),          # L1 on camera: in f14 closed lips (after the 0.25-0.5 s pre-speech opening)
       ('shots/hotwire.mp4', 12/24, 'sfx', None),     # hot wire through foam, hiss
       ('shots/event.mp4', 0/24, 'sfx', None),        # hotel ballroom, pearl crescent, guests and a phone photo
       ('shots/resin.mp4', 0/24, 'sfx', None),        # brush spreads resin, mat darkens
       ('shots/slap.mp4', 10/24, 'vo', None),         # palm lands on the gold shell (native slap muted: it masked «أقوى» for turbo on the mix)
       ('shots/L2a.mp4', 0/24, 'vo', None),           # Lama from behind walking to the gold crescent (face never seen)
       ('shots/plaza.mp4', 30/24, 'sfx', None),       # locked plaza time-lapse, uplights switch on, families gather
       ('shots/L3a.mp4', 10/24, 'vo', [1.45, 1.45, 0.345, 0.5]),  # worker lays fiberglass over the foam core; crop hides Lama
       ('shots/L4a.mp4', 18/24, 'vo', None),          # L4 on camera: in f18 closed m, out f94.8 closed-lip hold
       ('shots/wide.mp4', 38/24, 'sfx', None)]        # bookend: the same locked wide
assert len(src) == len(cuts) - 1
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': z}
         for k, (f, i, m, z) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(3) - 14/24                # L1 locked to picture
off2 = 7.56                        # L2 «al-faaybar» at 7.60 over the resin
off3 = 11.69                       # L3 voice-only (Lama cropped out): «w-ktheer» at 12.40, J-cut over the plaza tail, ends 15.67 before L4 (in-point 10/24 + 3.6 s fits the 4.03 s take; 12/24 + 4.0 s ran past its end and shifted every later shot 6 frames early)
off4 = T(11) - 18/24               # L4 locked to picture; «'alli» plays over the end of L3 (J-cut)
extra = [[0, 'فوم؟', 'Foam?', 0.10, 0.88],
         [0, 'ولا فايبر؟', 'Or fiberglass?', 0.96, 1.78],
         [0, 'الفوم خفيف وسريع…', 'Foam is light and fast', off1 + 0.57, off1 + 1.96],
         [0, 'للداخل والفعاليات القصيرة', 'for indoor and short events', off1 + 2.27, off1 + 4.02],
         [0, 'الفايبر أقوى…', 'Fiberglass is stronger', off2 + 0.04, off2 + 0.98],
         [0, 'ويعيش برّا تحت الشمس', 'and lives outdoors in the sun', off2 + 1.00, off2 + 2.72],
         [0, 'وكثير نجمعهم:', 'Often we combine them:', off3 + 0.71, off3 + 1.62],
         [0, 'قلب فوم وطبقة فايبر', 'a foam core, a fiberglass shell', off3 + 1.64, off3 + 3.98],
         [0, 'علّمنا وين ومتى…', 'Tell us where and when', off4 + 0.51, off4 + 1.82],
         [0, 'ونختار لك الأنسب', 'and we pick the right one', off4 + 1.85, off4 + 3.56]]
voice = [('shots/L1a.mp4', 0.55, 3.55, off1),   # a 0.57 ... ends 4.07 (the 0.25-0.5 s mouth opening is silent and off screen)
         ('shots/L2a.mp4', 0.00, 2.75, off2),   # voice 0.04 ... 2.68
         ('qa/L3_pitch.wav', 0.66, 3.37, off3), # voice 0.71 ... 3.98, pitch 0.955
         ('shots/L4a.mp4', 0.44, 3.24, off4)]   # a 0.51 ... 3.55 (lead_check OK from 0.42)
sr = 48000; body = cuts[-1] / 30; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, off in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.01','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.08 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round((off + i0) * sr)); track[k:k+n] += a[:n]
    print(f, 'starts at', round(off + i0, 3), 'ends', round(off + i0 + L, 3), 'offset', round(off, 4))
with wave.open('dialog.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=2),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3))
for k in range(len(src)): print(k, src[k][0], round(T(k),3), '->', round(T(k+1),3))
