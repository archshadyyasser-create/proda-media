"""Turn Type 3 text into plain vector paths so every viewer (Acrobat included) draws it."""
import pikepdf,sys,os
from pikepdf import Name,Operator,parse_content_stream,unparse_content_stream
def mul(a,b):
    return [a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3],a[4]*b[0]+a[5]*b[2]+b[4],a[4]*b[1]+a[5]*b[3]+b[5]]
class Font:
    def __init__(s,f):
        s.t3=f.get('/Subtype')==Name.Type3
        if not s.t3: return
        s.fm=[float(x) for x in f.FontMatrix]; s.first=int(f.FirstChar); s.w=[float(x) for x in f.Widths]; s.enc={}; c=0
        for x in f.Encoding.Differences:
            if isinstance(x,pikepdf.Name): s.enc[c]=str(x); c+=1
            else: c=int(x)
        s.cp=f.CharProcs; s.res=f.get('/Resources'); s.cache={}
    def glyph(s,code):
        n=s.enc.get(code)
        if n is None or n not in s.cp: return []
        if n not in s.cache:
            out=[]
            for ins in parse_content_stream(s.cp[n]):
                op=str(ins.operator)
                if op in('d0','d1'): continue
                assert op not in('Do','BT','gs'),op
                out.append((list(ins.operands),ins.operator))
            s.cache[n]=out
        return s.cache[n]
    def width(s,code):
        i=code-s.first; return (s.w[i] if 0<=i<len(s.w) else 0)*s.fm[0]
num=lambda v:pikepdf.Object.parse(('%.5f'%v).rstrip('0').rstrip('.').encode() or b'0')
def stream(obj,res,seen,stat):
    fonts={k:Font(v) for k,v in (res.get('/Font') or {}).items()}
    xo=res.get('/XObject') or {}
    for k,x in xo.items():
        if x.get('/Subtype')==Name.Form and x.objgen not in seen:
            seen.add(x.objgen); r=x.get('/Resources') or res; d=stream(x,r,seen,stat)
            if d is not None: x.write(d)
    if not any(f.t3 for f in fonts.values()): return None
    out=[];cur=None;st=dict(f=None,size=1,Tc=0,Tw=0,Tz=1,Tl=0,Ts=0);stack=[];tm=tlm=[1,0,0,1,0,0];inbt=False;buf=[]
    for ins in parse_content_stream(obj):
        op=str(ins.operator);a=list(ins.operands)
        if op=='q': stack.append(dict(st))
        elif op=='Q' and stack: st=stack.pop()
        if op=='BT': tm=tlm=[1,0,0,1,0,0];inbt=True;out.append((a,ins.operator));continue
        if op=='ET':
            inbt=False;out.append((a,ins.operator));out+=buf;buf=[];continue
        if op=='Tf': st['f']=fonts.get(str(a[0]));st['size']=float(a[1]);(out.append((a,ins.operator)) if not(st['f'] and st['f'].t3) else None);continue
        if op in('Tc','Tw','TL','Ts'): st[{'Tc':'Tc','Tw':'Tw','TL':'Tl','Ts':'Ts'}[op]]=float(a[0])
        if op=='Tz': st['Tz']=float(a[0])/100
        if op=='Tm': tm=tlm=[float(x) for x in a]
        if op in('Td','TD'):
            if op=='TD': st['Tl']=-float(a[1])
            tlm=mul([1,0,0,1,float(a[0]),float(a[1])],tlm);tm=tlm
        if op=='T*': tlm=mul([1,0,0,1,0,-st['Tl']],tlm);tm=tlm
        if op in('Tj','TJ',"'",'"'):
            f=st['f']
            if not(f and f.t3): out.append((a,ins.operator));assert op in('Tj','TJ');cur='mixed';continue
            assert op in('Tj','TJ')
            for it in (a[0] if op=='TJ' else [a[0]]):
                if not isinstance(it,pikepdf.String): tm=mul([1,0,0,1,-float(it)/1000*st['size']*st['Tz'],0],tm);continue
                for code in bytes(it):
                    g=f.glyph(code)
                    if g:
                        m=mul(mul(f.fm,[st['size']*st['Tz'],0,0,st['size'],0,st['Ts']]),tm)
                        buf.append(([],Operator('q')));buf.append(([num(m[0]) if abs(m[0])>1 else pikepdf.Object.parse(('%.8f'%m[0]).encode()),*[pikepdf.Object.parse(('%.8f'%v).encode()) for v in m[1:4]],num(m[4]),num(m[5])],Operator('cm')));buf+=g;buf.append(([],Operator('Q')));stat[0]+=1
                    tm=mul([1,0,0,1,(f.width(code)*st['size']+st['Tc']+(st['Tw'] if code==32 else 0))*st['Tz'],0],tm)
            continue
        if inbt and op in('rg','g','k','sc','scn','cs','gs','RG','G'): # colour changes inside text: keep order
            buf.append((a,ins.operator))
        out.append((a,ins.operator))
    for k,f in fonts.items():
        if f.t3: del res['/Font'][k]
    return unparse_content_stream(out)
def run(src,dst):
    pdf=pikepdf.open(src);seen=set();stat=[0]
    for p in pdf.pages:
        r=p.obj.get('/Resources')
        # private copy: pages may share one font dictionary
        if '/Font' in r: r['/Font']=pikepdf.Dictionary({k:v for k,v in r['/Font'].items()})
        p.contents_coalesce(); d=stream(p,r,seen,stat)
        if d is not None: p.obj['/Contents']=pdf.make_stream(d)
    pdf.remove_unreferenced_resources(); pdf.save(dst,compress_streams=True,object_stream_mode=pikepdf.ObjectStreamMode.generate,recompress_flate=True); return stat[0]
if __name__=='__main__':
    for s,d in zip(sys.argv[1::2],sys.argv[2::2]): print(os.path.basename(d),run(s,d),round(os.path.getsize(s)/1e6,2),'->',round(os.path.getsize(d)/1e6,2))
