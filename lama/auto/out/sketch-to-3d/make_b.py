# 24 Dec 2026 run B: look-B TV-ad cut of sketch-to-3d (RUNBOOK 0b, plan_v2 in queue.json).
# hook (sketch -> 3D model, detail) -> Lama at the drafting table (medium close, J-cut) ->
# 2 inserts cut on the word, line 2 as voice over (screen with the 3D booth / render close, from stills) ->
# real booth wide with visitors (same object as the render; line 3a starts over it as a J-cut) ->
# Lama inside the booth (medium, cut in on the closed lips of the m of tasmeem) -> endcard.
# Inserts are slow push-ins made here from the Flow stills K_B_ins1 / K_B_render1 (shots/i1_screen.jpg, shots/i2_render.jpg).
import json, subprocess, numpy as np, wave, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S5 = sys.argv[1] if len(sys.argv) > 1 else 'shots/b_s5_take3.mp4'
S5_IN = float(sys.argv[2]) if len(sys.argv) > 2 else 41/24      # first frame of Lama on camera (lips closed, eyes open)
S5_VOICE = float(sys.argv[3]) if len(sys.argv) > 3 else 0.52    # first syllable of "willi" in the s5 take
M = '/tmp/mus.wav'
if not os.path.exists(M):
    subprocess.check_call(['ffmpeg','-v','error','-y','-i','../../../../tools/lama/music/PRODA_Andalus_03_Calm_VO_Full.mp3','-t','30','-af','volume=4.8dB',M])
for jpg, mp4, sec, z in (('shots/i1_screen.jpg','shots/i1_screen.mp4',2.6,(1.00,1.08)), ('shots/i2_render.jpg','shots/i2_render.mp4',2.2,(1.00,1.06))):
    if not os.path.exists(mp4):
        N = int(sec*30)
        subprocess.check_call(['ffmpeg','-v','error','-y','-loop','1','-i',jpg,'-t',str(sec),'-vf',
            f"scale=2160:3840:flags=lanczos,zoompan=z='{z[0]}+({z[1]}-{z[0]})*on/{N}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,format=yuv420p",
            '-c:v','libx264','-crf','14','-preset','slow',mp4])
K = lambda f, i, l, mode, ar, en, a, b, z=None: {'file': f, 'in': i, 'len': l, 'mode': mode, 'ar': ar, 'en': en, 'a': a, 'b': b, 'zoom': z}
S3_IN = 0.30                     # s3 voice: n at 0.40, tshoofah at 2.28, voice ends 3.80
WIDE_LEN = 72/30
shots = [
 K('shots/s1.mp4', 0.30, 102/30, 'sfx', None, None, 0, 0),
 K('shots/b_s2_take1.mp4', 24/24, 84/30, 'vo', 'كل مشروع يبدأ برسمة', 'Every project starts with a sketch', 0.00, 1.55),
 K('shots/i1_screen.mp4', 0.0, 59/30, 'vo', 'نحولها تصميم ثلاثي الأبعاد', 'We turn it into a 3D design', 0.10, 1.93),
 K('shots/i2_render.mp4', 0.0, 57/30, 'vo', 'تشوفه قبل التنفيذ', 'that you see before we build', 0.00, 1.80),
 K('shots/b_s4_wide_take1.mp4', 0.30, WIDE_LEN, 'vo', 'واللي تشوفه في التصميم', 'What you see in the design', 0.0, 0.0),
 K(S5, S5_IN, 129/30, 'vo', 'تلقاه في الواقع', 'is what you get in real life', 0.30, 1.35),
]
st = np.cumsum([0] + [s['len'] for s in shots]).tolist()
# line 3a is heard over the wide: subtitle from its first syllable to the cut
v_on = WIDE_LEN - (S5_IN - S5_VOICE)
shots[4]['a'] = round(v_on, 3); shots[4]['b'] = round(WIDE_LEN - 0.02, 3)
extra = [[0, 'من الرسمة… للواقع', 'From sketch to reality', 0.25, 3.30],
         [5, 'صمّم معنا… ونصنّعه لك', 'Design it with us, we build it for you', 1.72, 3.60]]   # s5 take 3: tilgaah 2.07, sammim 3.49, lak ends 5.15, lips closed 5.375
S2_PRE = 4/24
voice = [('shots/b_s2_take1.mp4', 24/24 - S2_PRE, shots[1]['len'] + S2_PRE, st[1] - S2_PRE),
         ('shots/b_s3_voice_take1.mp4', S3_IN, 3.75 - S3_IN, st[2]),
         (S5, S5_VOICE - 0.05, (S5_IN - S5_VOICE + 0.05) + shots[5]['len'], st[5] - (S5_IN - S5_VOICE + 0.05))]
sr = 48000; body = st[-1]; track = np.zeros(int(body * sr) + sr, np.float32)
for f, i0, L, t0 in voice:
    raw = subprocess.check_output(['ffmpeg','-v','error','-ss',str(i0),'-t',str(L),'-i',f,'-ac','1','-ar',str(sr),'-af','afade=t=in:d=0.03','-f','f32le','-'])
    a = np.frombuffer(raw, np.float32).copy(); n = min(len(a), int(L * sr)); fo = int(0.06 * sr); a[n-fo:n] *= np.linspace(1, 0, fo)
    k = int(round(t0 * sr)); track[k:k+n] += a[:n]
with wave.open('dialog_b.wav','wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(track,-1,1)*32767).astype(np.int16).tobytes())
json.dump(dict(shots=shots, extra=extra, dialog='dialog_b.wav', music=M, endcard='endcard.mp4', endcard_len=4.4, loud_shot=0),
          open('spec_b.json','w'), ensure_ascii=False, indent=1)
print('body', round(body,3), 'starts', [round(x,3) for x in st], 'voice over wide from', round(v_on,3))
