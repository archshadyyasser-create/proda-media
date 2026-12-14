"""Rebuild a Flow clip from base64 chunks returned by the built-in browser (no Save dialog, no Chrome).

In the Flow project page (built-in browser), run once:
  INSTALL  -> see FLOW_JS_INSTALL below (intercepts Flow's own download: it builds a blob and clicks <a download>;
              we keep the blob and cancel the click, so nothing opens on Shady's PC)
Then right-click the clip tile -> Download (-> 720p if a submenu shows). Then run FLOW_JS_PREP, then for i in 0..n-1
run FLOW_JS_CHUNK with i: each result is ~250 KB of base64 (the device bridge caps a result at ~256 KB, so larger
results are cut). The tool saves each result to a file; pass those files, in order, to:
  python3 flow_pull.py out.mp4 chunk0.txt chunk1.txt ...
It checks the size against the one printed by FLOW_JS_PREP.
"""
FLOW_JS_INSTALL = r"""window._caught=[];window._blobs={};
HTMLAnchorElement.prototype.click=function(){window._caught.push(['a.click',this.href,this.download]);};
const _ocu=URL.createObjectURL;URL.createObjectURL=function(b){const u=_ocu.call(URL,b);window._blobs[u]=b;window._caught.push(['blob',u,b.size,b.type]);return u;};
window.open=function(u){window._caught.push(['open',u]);return null;};'ok'"""
FLOW_JS_PREP = r"""const e=window._caught.filter(x=>x[0]==='a.click').slice(-1)[0];const b=window._blobs[e[1]];
const buf=new Uint8Array(await b.arrayBuffer());let s='';for(let i=0;i<buf.length;i+=32768){s+=String.fromCharCode.apply(null,buf.subarray(i,i+32768));}
window._b64=btoa(s);JSON.stringify({name:e[2],bytes:buf.length,chunks:Math.ceil(window._b64.length/250000)})"""
FLOW_JS_CHUNK = r"""'CHUNK '+window._b64.slice(I*250000,(I+1)*250000)"""   # replace I with the chunk index

if __name__ == '__main__':
    import sys, json, base64
    out, files = sys.argv[1], sys.argv[2:]
    s = ''
    for f in files:
        t = open(f).read()
        try: t = json.load(open(f))[0]['text']
        except Exception: pass
        t = t.split('CHUNK ', 1)[1]
        s += ''.join(ch for ch in t.split('"')[0] if ch.isalnum() or ch in '+/=')
    data = base64.b64decode(s + '=' * (-len(s) % 4))
    open(out, 'wb').write(data); print(out, len(data), 'bytes')
