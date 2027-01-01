"""Rebuild a Flow clip pulled with window._k (tagged chunks 'CHK<name>#<i>:<b64>;', any order, duplicates ok).
usage: python3 flow_rebuild2.py out.mp4 <sha256> <name> <n chunks>
In the page: window._k=(n,i)=>'CHK'+n+'#'+i+':'+window._b64.slice(i*250000,(i+1)*250000)+';'
Pull 3 chunks per browser_batch and make the last batch 3 chunks too (repeat earlier ones):
a small result comes back inline instead of being saved to a file."""
import sys,re,glob,gzip,hashlib,base64
out,sha,name,n=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
c={}
import os,time
for f in [f for f in glob.glob('/root/.claude/projects/*/*/tool-results/*.txt')+glob.glob('/root/.claude/projects/*/*/tool-results/*.json') if time.time()-os.path.getmtime(f)<3600]:
    t=open(f,errors='ignore').read()
    if 'CHK'+name+'#' not in t: continue
    for i,b in re.findall(r'CHK'+re.escape(name)+r'#(\d+):([A-Za-z0-9+/=]*);',t): c[int(i)]=b
miss=[i for i in range(n) if i not in c]
if miss: print('MISSING',miss); sys.exit(1)
s=''.join(c[i] for i in range(n)); d=gzip.decompress(base64.b64decode(s+'='*(-len(s)%4)))
ok=hashlib.sha256(d).hexdigest()==sha
if ok: open(out,'wb').write(d)
print(out,len(d),'SHA OK' if ok else 'SHA BAD'); sys.exit(0 if ok else 1)
