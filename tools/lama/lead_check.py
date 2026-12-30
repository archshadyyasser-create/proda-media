"""Extra sound before the first word? (added 30 Dec 2026, RUNBOOK 0f 'keep improving').
On 30 Dec the L2 take started with a short «m» hum 0.05-0.15 s before «al-khalfiyya»; turbo wrote it as «من» and say_check
put "min al-khalfiyya" 4.6 above the scripted line. Cutting the voice in 3/24 s later removed it (say_check: scripted line wins).

usage: python3 lead_check.py clip.mp4 <first letter time from phone_sync> [voice in-point used in the edit]
Prints every voiced burst (frames of 10 ms above -38 dBFS, merged when less than 40 ms apart) that starts before the first
letter. FAIL if a burst of 30 ms or more lies between the in-point and 0.04 s before the first letter: move the in-point
past it, then run say_check again on the trimmed take."""
import sys, subprocess, numpy as np
clip, first = sys.argv[1], float(sys.argv[2]); cut = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
a = np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',clip,'-ac','1','-ar','16000','-f','s16le','-']), np.int16).astype(np.float32) / 32768
hop = 160; db = np.array([20*np.log10(np.sqrt(np.mean(a[i:i+hop]**2)) + 1e-9) for i in range(0, len(a) - hop, hop)])
on = db > -38; bursts = []; i = 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and (on[j] or (j + 4 < len(on) and on[j:j+4].any())): j += 1
        bursts.append((i * 0.01, j * 0.01)); i = j
    else: i += 1
bad = False
for s, e in bursts:
    if s >= first - 0.04: break
    inside = max(s, cut) < min(e, first - 0.04) and min(e, first - 0.04) - max(s, cut) >= 0.03
    bad |= inside
    print(f'burst {s:.2f}-{e:.2f} s ({(e-s)*1000:.0f} ms)', 'INSIDE the used voice' if inside else '(cut away)')
print('LEAD FAIL: move the voice in-point past the burst' if bad else 'LEAD OK')
sys.exit(1 if bad else 0)
