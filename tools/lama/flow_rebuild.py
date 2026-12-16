"""Rebuild a Flow clip pulled with flow_helper.js (gzip + base64 chunks).
usage: python3 flow_rebuild.py out.mp4 <sha256 printed by _dl()> [tool-results dir]
Reads the newest saved tool results that hold CHUNK data, joins them in time order and only writes when the SHA-256 matches."""
import sys,json,base64,re,glob,gzip,hashlib
R=(sys.argv[3].rstrip('/')+'/') if len(sys.argv)>3 else max(glob.glob('/root/.claude/projects/*/*/tool-results/'),key=lambda d:__import__('os').path.getmtime(d))
out,sha=sys.argv[1],sys.argv[2]
import os
fs=[f for f in glob.glob(R+'*') if os.path.isfile(f) and f.endswith('.txt')]
fs.sort(key=os.path.getmtime)
fs=[f for f in fs if 'CHUNK ' in open(f,errors='ignore').read(600)]
def txt(f): return ''.join(re.findall(r'CHUNK ([A-Za-z0-9+/=]*)',open(f,errors='ignore').read()))
T={f:txt(f) for f in fs[-30:]}
L=list(T)
for a in range(len(L)-1,-1,-1):
    for b in range(a+1,min(len(L),a+9)+1):
        s=''.join(T[f] for f in L[a:b])
        if not s.startswith('H4sI'): continue
        try: d=gzip.decompress(base64.b64decode(s+'='*(-len(s)%4)))
        except Exception: continue
        if hashlib.sha256(d).hexdigest()==sha:
            open(out,'wb').write(d); print(out,len(d),'SHA OK'); sys.exit()
print('NOT FOUND'); sys.exit(1)
