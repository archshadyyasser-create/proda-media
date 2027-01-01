"""Rebuild a b-roll clip pulled with window._tc (WebCodecs H.264 Annex-B, not gzipped) + tagged chunks window._kp(name,i).
usage: python3 flow_rebuild_tc.py out.mp4 <sha256 of the raw h264> <name> <n chunks> [fps=24]   (video only, no audio)"""
import sys, re, glob, base64, hashlib, os, time, subprocess, tempfile
out, sha, name, n = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]); fps = sys.argv[5] if len(sys.argv) > 5 else '24'
c = {}
for f in [f for f in glob.glob('/root/.claude/projects/*/*/tool-results/*.txt') if time.time() - os.path.getmtime(f) < 3600]:
    t = open(f, errors='ignore').read()
    if 'CHK' + name + '#' not in t: continue
    for i, b in re.findall(r'CHK' + re.escape(name) + r'#(\d+):([A-Za-z0-9+/=]*);', t): c[int(i)] = b
miss = [i for i in range(n) if i not in c]
if miss: print('MISSING', miss); sys.exit(1)
s = ''.join(c[i] for i in range(n)); d = base64.b64decode(s + '=' * (-len(s) % 4))
if hashlib.sha256(d).hexdigest() != sha: print('SHA BAD'); sys.exit(1)
h = tempfile.mktemp(suffix='.h264'); open(h, 'wb').write(d)
subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-r', fps, '-i', h, '-c', 'copy', '-movflags', '+faststart', out]); os.remove(h)
print(out, len(d), 'SHA OK')
