"""Prove the edit kept a take's lip sync (added 29 Dec 2026, RUNBOOK 0f 'keep improving').
usage: python3 synccarry.py final.mp4 take.mp4 t_final t_take dur
Compares the final reel with the source take at the same moment: audio lag by cross-correlation (voice only; music is
ducked under it) and picture lag by matching frames (-4..+4 frames at 30 fps). Both must be 0 +- 1 frame, so the sync
measured on the source take (phone_sync) carries over to the reel. Use it when phone_sync on a short reel segment is
inconclusive (mid-word start, small face)."""
import sys, subprocess, numpy as np
fin, take, tf, tt, d = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
def aud(f, t, dur):
    r = subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-t',str(dur),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'])
    return np.frombuffer(r, np.float32)
a, b = aud(fin, tf, d), aud(take, tt, d); n = min(len(a), len(b)); a, b = a[:n] - a[:n].mean(), b[:n] - b[:n].mean()
c = np.correlate(a, b, 'full'); lag = (np.argmax(c) - (n - 1)) / 16000
def frames(f, t, dur, W=180, H=320):
    r = subprocess.check_output(['ffmpeg','-v','error','-ss',str(t),'-t',str(dur),'-i',f,'-vf',f'fps=30,scale={W}:{H},format=gray','-f','rawvideo','-'])
    return np.frombuffer(r, np.uint8).reshape(-1, H, W).astype(np.float32)
A, B = frames(fin, tf, d), frames(take, tt - 4/30, d + 8/30)
best = min(range(-4, 5), key=lambda k: np.mean([np.mean((A[i] - B[i + 4 + k])**2) for i in range(2, min(len(A), len(B) - 9) - 2)]))
print(f'audio lag {lag*1000:+.0f} ms  picture lag {best:+d} frames (1 frame = 33 ms)  ->', 'CARRIED' if abs(lag) < 0.035 and abs(best) <= 1 else 'CHECK')
