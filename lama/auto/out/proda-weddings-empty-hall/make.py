# 1 Jan 2027 run B: proda-weddings-empty-hall (slot 21 Jan, look B camel bun).
# crystal click macro (sfx) -> Lama walks into the EMPTY hall (closed-lip smile, no line) -> hook: empty hall -> finished
# wedding night in one locked shot (light sweep), L1 «نستلم القاعة فاضية…» as VO over the empty part -> factory: workers
# (black PRODA vests) lift a carved kosha panel, L2 starts as J-cut VO -> L2 on camera, cut in on the closed m of «min»
# -> moving-head beam + fader = the rehearsal itself, L3 «ونسوّي بروفة للزفّة» VO -> Lama from behind watching (constant
# viewer) «والضيوف لسّا ما وصلوا» -> fog + cold sparks -> crane up to the kosha -> L4 on camera «ونسلّمك ليلة العمر»
# (bookends L1), closed-lip hold -> bookend: hook tail (finished hall) -> endcard.
import json, subprocess, numpy as np, wave, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
M = '/tmp/mus_wh.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','32','-af','volume=4.8dB',M])
F = lambda a, b: (b - a) / 30
#       0   1   2    3    4    5    6    7    8    9   10   11   12
cuts = [0, 36, 77, 179, 215, 323, 353, 383, 428, 470, 512, 599, 632]
src = [('shots/crystal.mp4', 0/24, 'sfx'),     # macro: gloved hand clicks the last crystal strand onto the kosha (hand morph after 1.3 s: cut before)
       ('shots/L1_take1.mp4', 63/24, 'sfx'),   # Lama full body walking into the empty hall, after her line: closed / neutral smile, footsteps
       ('shots/hook_take1.mp4', 0/24, 'sfx'),  # locked 24 mm: empty hall -> finished wedding night, light sweep
       ('shots/lift.mp4', 2/24, 'vo'),         # factory: two workers in black PRODA vests lift the carved kosha panel
       ('shots/L2_take1.mp4', 23/24, 'vo'),    # Lama in the factory, on camera from the closed m of «min» (f23), out f109 closed, before the blink
       ('shots/beam.mp4', 24/24, 'vo'),        # moving head fires a beam through haze «winsawwi..»
       ('shots/fader.mp4', 34/24, 'vo'),       # fader up, meters light «brofa lizzaffa»
       ('shots/L3_take1.mp4', 0/24, 'vo'),     # Lama from behind watching the rehearsal (cut before she turns to profile at ~1.5 s)
       ('shots/fog.mp4', 36/24, 'vo'),         # fog + cold sparks fire beside the kosha
       ('shots/crane.mp4', 24/24, 'vo'),       # crane up over candles and roses to the kosha and chandeliers
       ('shots/L4_take2.mp4', 15/24, 'vo'),    # Lama closer (the ONE face shot), in f15 closed lips/eyes open after the blink, closed-lip hold
       ('shots/hook_take1.mp4', 70/24, 'sfx')] # bookend: the hook's own tail, finished hall
assert len(src) == len(cuts) - 1
shots = [{'file': f, 'in': i, 'len': F(cuts[k], cuts[k+1]), 'mode': m, 'ar': None, 'en': None, 'a': 0, 'b': 0, 'zoom': None}
         for k, (f, i, m) in enumerate(src)]
T = lambda k: cuts[k] / 30
off1 = T(2) + 0.15 - 0.40          # L1 voice (0.40-2.32 in the take) over the empty part of the hook
off2 = T(4) - 23/24                # L2: voice and picture locked; «al-koosha» starts as VO over the lift
off3 = 10.90 - 0.94                # L3 voice over beam, fader, Lama from behind, fog
off4 = T(10) - 15/24               # L4 locked to picture
extra = [[0, 'نستلم القاعة فاضية…', 'We take the hall empty', off1 + 0.40, off1 + 2.32],
         [0, 'الكوشة من مصنعنا', 'The kosha from our factory', off2 + 0.02, off2 + 1.60],
         [0, 'والإضاءة والصوت من معدّاتنا', 'light and sound from our own kit', off2 + 1.64, off2 + 4.42],
         [0, 'ونسوّي بروفة للزفّة', 'We rehearse the zaffa', off3 + 0.94, off3 + 2.86],
         [0, 'والضيوف لسّا ما وصلوا', 'before the guests arrive', off3 + 2.90, off3 + 4.56],
         [0, 'ونسلّمك ليلة العمر', 'and hand you the night of your life', off4 + 0.72, off4 + 2.60]]
voice = [('shots/L1_take1.mp4', 0.36, 2.00, off1),   # n 0.40 ... voice ends 2.32
         ('shots/L2_take1.mp4', 0.00, 4.48, off2),   # a 0.02 ... ends 4.42
         ('shots/L3_take1.mp4', 0.90, 3.72, off3),   # w 0.94 ... ends 4.56
         ('shots/L4_take2.mp4', 0.66, 1.92, off4)]   # w 0.76 (lead OK from 0.66) ... r 2.35, ends 2.49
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
