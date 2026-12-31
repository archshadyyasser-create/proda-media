# 31 Dec 2026 run B: opening-giant (slot 23 Jan, look D emerald).
# hook: cloth pulled off a giant teal wingback chair in front of a new shop (locked, sfx) + J-cut L1 «افتتاحك يحتاج شي يوقف الناس» as VO
# -> selfie with the chair (people beat)
# -> factory, King Salman Park "same object at stages" in ONE framing: foam slab cut -> carved foam sanded «مجسم عملاق»
#    -> teal + gold paint «بهوية محلك» (primer stage dropped: its worker wore a t-shirt, not the black vest)
# -> Lama full body in a mall atrium looking up at the 7-m chair (silent beat, cut before she speaks)
# -> L3 «سوّينا كرسي بطول سبعة أمتار لافتتاح مول» as VO over the 7-m chair in the mall, then the selfie's second half
# -> Lama's ONE closer shot on camera «خلّ افتتاحك يتصوّر… ويتشارك», closed-lip hold
# -> bookend: the hook's own tail on the locked camera (sfx) -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_og.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','32','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30
#       0   1    2    3    4    5    6    7    8    9   10
cuts = [0, 99, 162, 192, 230, 288, 321, 408, 447, 549, 594]
src = [('shots/hook_take2.mp4', 6/24, 'sfx'),    # cloth slides off the giant teal wingback chair, crowd turns (locked; workers in black PRODA vests over grey shirts)
       ('shots/selfie.mp4', 7/24, 'vo'),         # woman takes a selfie with the chair (people beat) «...yiwaggif an-naas»
       ('shots/og_cnc.mp4', 36/24, 'vo'),        # factory: hot wire cuts the foam slab, the offcut falls (worker in black PRODA vest)
       ('shots/foam2.mp4', 12/24, 'vo'),         # stage 1: carved white foam chair, worker (vest) sands «mujassam imlaag»
       ('shots/paint2.mp4', 12/24, 'vo'),        # stage 2: same framing, teal + gold leaf, spray gun «bhawiyyat mahallak»
       ('shots/L3_take1.mp4', 0/24, 'vo'),       # Lama full body in the mall, looks up at the 7-m chair (silent, cut before she turns to speak)
       ('shots/og_mall.mp4', 2/24, 'vo'),        # the 7-m chair in the mall atrium, slow move «sawwayna kursi bTool sab'a amtaar»
       ('shots/selfie.mp4', 39/24, 'vo'),        # selfie second half: she looks up at the chair «liftitaah mool»
       ('shots/L4_take1.mp4', 13/24, 'vo'),      # Lama closer on camera, in 0.542 (held open smile, blink over at 0.50) before the k of «khall» (0.72), closed-lip hold
       ('shots/hook_take2.mp4', 60/24, 'sfx')]   # bookend: the hook's own tail (same locked camera), chair revealed, crowd and phones
assert len(src) == len(cuts) - 1
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = 2.30 - 1.50           # L1: voice onset 1.50 (i 1.57) at 2.30, VO over hook tail / selfie / crowd
off2 = 6.40 - 1.04           # L2: m of «mujassam» (1.04) on the cut to the foam stage
off3 = T(5) - 0/24           # L3: the same take as the silent mall beat; voice (1.42) starts 0.32 s after the cut away
off4 = T(8) - 13/24         # L4: voice and picture locked together
extra = [[0, 'افتتاحك يحتاج شي', 'Your opening needs something', 2.30, 4.22],
         [0, 'يوقّف الناس', 'that stops people', 4.27, 5.35],
         [0, 'مجسم عملاق', 'A giant sculpture', 6.40, 7.62],
         [0, 'بهوية محلك', 'in your brand', 7.67, 9.10],
         [0, 'سوّينا كرسي بطول ٧ أمتار', 'We made a 7-metre chair', 11.02, 13.25],
         [0, 'لافتتاح مول', 'for a mall opening', 13.30, 14.35],
         [0, 'خلّ افتتاحك يتصوّر… ويتشارك', 'Make your opening the one people film and share', 15.05, 18.10]]
# voice: (file, source in, duration, offset). Letter times from the MMS aligner (LOG 31 Dec).
voice = [('shots/L1_take1.mp4', 1.45, 3.05, off1),   # i 1.57 ... s 4.37, voice ends 4.40
         ('shots/L2_take1.mp4', 0.98, 2.55, off2),   # m 1.04 ... k 3.41, ends 3.45
         ('shots/L3_take1.mp4', 1.38, 3.25, off3),   # s 1.42 ... l 4.51, ends 4.55
         ('shots/L4_take1.mp4', 0.66, 2.95, off4)]   # k 0.72 ... k 3.47, ends 3.50
sr = 48000; body = cuts[-1] / 30; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, off in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.01','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.08 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round((off + i0) * sr)); track[k:k+n] += a[:n]
    print(f, 'starts at', round(off + i0, 3), 'ends', round(off + i0 + L, 3), 'offset', round(off, 4))
with wave.open('dialog.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=0),
          open('spec.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3))
for k in range(len(src)): print(k, src[k][0], round(T(k),3), '->', round(T(k+1),3))
