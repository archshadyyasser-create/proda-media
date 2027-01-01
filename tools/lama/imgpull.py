"""Extract frames returned by window._grab ('IMG<key>:<b64>;') from recent saved tool results (last 15 min) into a folder.
usage: python3 tools/lama/imgpull.py outdir [key ...]"""
import sys, re, glob, base64, os, time
out = sys.argv[1]; want = set(sys.argv[2:]); os.makedirs(out, exist_ok=True)
got = {}
files = [f for f in glob.glob('/root/.claude/projects/*/*/tool-results/*') if time.time() - os.path.getmtime(f) < 900]
for f in sorted(files, key=os.path.getmtime):
    s = open(f, errors='ignore').read()
    if 'IMG' not in s: continue
    for k, b in re.findall(r'IMG([A-Za-z0-9_]+):([A-Za-z0-9+/=]+);', s):
        if not want or k in want: got[k] = b
for k, b in got.items():
    open(f'{out}/{k}.jpg', 'wb').write(base64.b64decode(b)); print(k)
