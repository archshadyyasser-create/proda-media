"""Build a Lama reel (1080x1920) from a spec JSON.

usage: python3 build_reel.py spec.json out.mp4

spec = {
  "shots": [ {"file": "shots/s1.mp4", "in": 0.3, "len": 4.0, "mode": "sync"|"sfx",
              "ar": "سطر عربي", "en": "English line", "a": 0.2, "b": 3.8,
              "zoom": [z0, z1, cx, cy] | null}, ... ],
  "extra": [ [shot_index, "ar", "en", a, b], ... ],      # optional extra subtitle cues
  "dialog": "dialog_sts.wav",                             # Lama voice track, aligned to the cut
  "music": "../tools/lama/music/warm_corporate_01.mp3",
  "endcard": "endcard.mp4", "endcard_len": 4.4,
  "loud_shot": 2                                          # optional: index of an sfx shot where music rises
}
Subtitles: Arabic + English PNG cues (subimg.py asserts no overlap / out of bounds).
Audio: dialog + native sfx of 'sfx' shots + ducked music, loudnorm -14 LUFS.
"""
import subprocess, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from subimg import render

spec_path, out = sys.argv[1], sys.argv[2]
spec = json.load(open(spec_path))
os.chdir(os.path.dirname(os.path.abspath(spec_path)))
W, H = 1080, 1920
SEG = spec['shots']; EXTRA = spec.get('extra', [])
EC = spec.get('endcard', 'endcard.mp4'); EC_LEN = spec.get('endcard_len', 4.4); XF = 0.2
MUSIC = spec['music']; DIALOG = spec.get('dialog')

inputs, fc, labels, starts = [], [], [], []
t = 0.0
for i, s in enumerate(SEG):
    # every shot is cut to a whole number of 30 fps frames: ffmpeg rounds a 24 fps clip UP to the next frame, and the
    # picture then slides 30-100 ms behind the voice by the last shot (found 16 Dec). make.py must use the same lengths.
    NF = int(round(s['len'] * 30))
    assert abs(NF / 30 - s['len']) < 1e-3, f"shot {i}: len {s['len']} is not a multiple of 1/30 s (use {NF/30:.4f})"
    # 2 Jan 2027: a shot that runs past the end of its clip comes out short and every later shot slides earlier
    dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',s['file']]))
    assert s['in'] + s['len'] <= dur + 0.02, f"shot {i}: in {s['in']:.3f} + len {s['len']:.3f} > clip {dur:.3f} ({s['file']})"
    inputs += ['-ss', str(s['in']), '-t', f"{s['len'] + 0.25:.3f}", '-i', s['file']]
    pre = ''
    if s.get('zoom'):
        z0, z1, cx, cy = s['zoom']; N = int(round(s['len'] * 30))
        pre = (f"fps=30,scale=2160:3840:flags=lanczos,zoompan=z='{z0}+({z1}-{z0})*on/{N}':"
               f"x='max(0,min(iw-iw/zoom,iw*{cx}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{cy}-ih/zoom/2))':d=1:s=1080x1920:fps=30,")
    fc.append(f"[{i}:v]{pre}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,fps=30:start_time=0,tpad=stop_mode=clone:stop=8,trim=end_frame={NF},"
              f"eq=contrast=1.04:saturation=0.97,unsharp=5:5:0.45,format=yuv420p,settb=1/30[v{i}]")
    labels.append(f"[v{i}]"); starts.append(t); t += s['len']
body = t; n = len(SEG)
inputs += ['-i', EC]
fc.append(f"{''.join(labels)}concat=n={n}:v=1:a=0,settb=1/30[body]")
fc.append(f"[{n}:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p,settb=1/30[ec]")
fc.append(f"[body][ec]xfade=transition=fade:duration={XF}:offset={body-XF:.3f},noise=alls=5:allf=t,vignette=PI/5[vout]")
total = body - XF + EC_LEN

ai = n + 1; aud = []; amix = []; k = 0
if DIALOG:
    aud += ['-i', DIALOG]
    amix.append(f"[{ai}:a]aresample=48000,atrim=0:{body:.3f},asetpts=PTS-STARTPTS[va{k}]"); ai += 1; k += 1
for i, s in enumerate(SEG):
    if s['mode'] == 'sfx':
        d = int(starts[i] * 1000); L = s['len']
        amix.append(f"[{i}:a]aresample=48000,atrim=0:{L},asetpts=PTS-STARTPTS,afade=t=in:d=0.15,"
                    f"afade=t=out:st={L-0.2}:d=0.2,adelay={d}|{d},volume=0.7[va{k}]"); k += 1
aud += ['-i', MUSIC]; mi = ai
ls = spec.get('loud_shot')
if ls is not None:
    la, lb = starts[ls], starts[ls] + SEG[ls]['len']
    vol = f"if(between(t,{la:.2f},{lb:.2f}),0.32,if(gt(t,{body-0.4:.2f}),0.42,0.16))"
else:
    vol = f"if(gt(t,{body-0.4:.2f}),0.42,0.16)"
amix.append(''.join(f'[va{j}]' for j in range(k)) + f"amix=inputs={k}:normalize=0:duration=longest,apad=whole_dur={total:.3f}[vox]")
amix.append("[vox]asplit=2[vox1][vox2]")
amix.append(f"[{mi}:a]aresample=48000,atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume='{vol}':eval=frame,"
            f"afade=t=in:d=0.6,afade=t=out:st={total-1.6:.2f}:d=1.6[mus]")
amix.append("[mus][vox2]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=350[musd]")
amix.append("[vox1][musd]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,volume=1.8dB,alimiter=limit=0.84:level=false[aout]")

cues = sorted([(starts[i] + s['a'], starts[i] + s['b'], s['ar'], s['en']) for i, s in enumerate(SEG) if s.get('ar')] +
              [(starts[j] + a, starts[j] + b, ar, en) for j, ar, en, a, b in EXTRA])
os.makedirs('subs', exist_ok=True)
for ci, (a, b, ar, en) in enumerate(cues):
    render(ar, en, f'subs/c{ci:02d}.png')
aud += ['-loop', '1', '-i', os.path.join(HERE, 'subgrad.png')]; gi = mi + 1
for ci in range(len(cues)):
    aud += ['-loop', '1', '-t', f'{total:.3f}', '-i', f'subs/c{ci:02d}.png']
chain = [f"[{gi}:v]format=rgba[gr]", f"[vout][gr]overlay=0:1130:shortest=1:enable='lt(t,{body-XF:.2f})'[s0]"]; cur = 's0'
for ci, (a, b, ar, en) in enumerate(cues):
    idx = gi + 1 + ci
    chain.append(f"[{idx}:v]format=rgba,fade=t=in:st={a:.3f}:d=0.12:alpha=1,fade=t=out:st={b-0.12:.3f}:d=0.12:alpha=1[t{ci}]")
    nxt = f's{ci+1}' if ci < len(cues) - 1 else 'vfinal'
    chain.append(f"[{cur}][t{ci}]overlay=0:1340:enable='between(t,{a:.3f},{b:.3f})'{',format=yuv420p' if nxt == 'vfinal' else ''}[{nxt}]")
    cur = nxt
if not cues:
    chain.append("[s0]format=yuv420p[vfinal]")
fc_all = ';'.join(fc) + ';' + ';'.join(amix) + ';' + ';'.join(chain)
cmd = ['ffmpeg', '-v', 'error', '-y'] + inputs + aud + ['-filter_complex', fc_all, '-map', '[vfinal]', '-map', '[aout]',
       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '256k',
       '-ar', '48000', '-movflags', '+faststart', '-t', f'{total:.3f}', out]
r = subprocess.run(cmd, capture_output=True, text=True); print(r.stderr[-1500:]); r.check_returncode()
json.dump({'cues': cues, 'starts': starts, 'total': total, 'body': body}, open('timeline.json', 'w'), ensure_ascii=False, indent=1)
print('total', round(total, 2), [round(x, 2) for x in starts])
