from PIL import Image,ImageDraw,ImageFont,ImageFilter; import glob
F='/home/claude/w/fonts/'
def fp(n): return [x for x in glob.glob(F+'**/*.ttf',recursive=True) if n in x][0]
AR,ARB,ARR=fp('Almarai_800'),fp('Almarai_700'),fp('Almarai_400'); EN,ENM=fp('Montserrat_700'),fp('Montserrat_500')
CREAM,GOLD,INK='#F6F3ED','#E3B862','#17110A'
class Card:
    def __init__(s,img,w=1080,h=1350,safe=(48,44)):
        s.im=(Image.open(img) if isinstance(img,str) else img).convert('RGB').resize((w,h),Image.LANCZOS); s.W,s.H=w,h; s.b=[]; s.safe=safe
    def shade(s,top=0,bot=0,col=(14,9,4)):
        g=Image.new('L',(1,s.H),0)
        for y in range(s.H):
            a=0
            if top and y<top[0]: a=top[1]*(1-y/top[0])**1.1
            if bot and y>s.H-bot[0]: a=max(a,bot[1]*((y-(s.H-bot[0]))/bot[0])**.9)
            g.putpixel((0,y),int(a*255))
        s.im.paste(Image.new('RGB',s.im.size,col),(0,0),g.resize(s.im.size))
    def reg(s,box,n,gap=14):
        x0,y0,x1,y1=box
        assert x0>=s.safe[0] and x1<=s.W-s.safe[0] and y0>=s.safe[1] and y1<=s.H-s.safe[1],('OFF',n,box)
        for b,m in s.b: assert x1+gap<=b[0] or x0>=b[2]+gap or y1+gap<=b[1] or y0>=b[3]+gap,('OVERLAP',n,m,box,b)
        s.b.append((box,n))
    def text(s,t,y,size,font=AR,fill=CREAM,x=None,anchor='mm',track=0,shadow=True,minw=None,maxw=None):
        ar=any('\u0600'<=c<='\u06ff' for c in t); x=s.W//2 if x is None else x; maxw=maxw or s.W-2*s.safe[0]-10
        while True:
            f=ImageFont.truetype(font,size); d=ImageDraw.Draw(s.im)
            if track: w=sum(f.getlength(c)+track for c in t)-track
            else: w=f.getlength(t,direction='rtl' if ar else 'ltr')
            if w<=maxw: break
            size-=2
        L=Image.new('L',s.im.size,0); dl=ImageDraw.Draw(L)
        if track:
            cx=x-w/2 if anchor[0]=='m' else (x if anchor[0]=='l' else x-w)
            for c in t: dl.text((cx,y),c,font=f,fill=255,anchor='lm'); cx+=f.getlength(c)+track
        else: dl.text((x,y),t,font=f,fill=255,anchor=anchor,direction='rtl' if ar else 'ltr',language='ar' if ar else 'en')
        bb=L.getbbox(); s.reg(bb,t)
        if shadow: s.im.paste((10,6,2),(0,4),L.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.75)))
        s.im.paste(Image.new('RGB',s.im.size,fill),(0,0),L); return bb
    def pill(s,t,y,size=34,fill=GOLD,ink=INK,pad=(34,20),font=ARB,x=None):
        x=s.W//2 if x is None else x; ar=any('\u0600'<=c<='\u06ff' for c in t); f=ImageFont.truetype(font,size); d=ImageDraw.Draw(s.im); kw=dict(direction='rtl' if ar else 'ltr')
        bb=d.textbbox((0,0),t,font=f,anchor='ls',**kw); w,h=bb[2]-bb[0],bb[3]-bb[1]; hh=max(h,size*.9)
        box=(int(x-w/2-pad[0]),int(y-hh/2-pad[1]),int(x+w/2+pad[0]),int(y+hh/2+pad[1])); s.reg(box,t)
        m=Image.new('L',(s.W*2,s.H*2),0); ImageDraw.Draw(m).rounded_rectangle([v*2 for v in box],radius=int((box[3]-box[1])),fill=255); m=m.resize(s.im.size,Image.LANCZOS); s.im.paste(Image.new('RGB',s.im.size,fill),(0,0),m)
        ImageDraw.Draw(s.im).text((x-w/2-bb[0],y-h/2-bb[1]),t,font=f,fill=ink,anchor='ls',**kw); return box
    def logo(s,y,w=210,x=None):
        l=Image.open('/home/claude/proda-media/tools/lama/logo.png').convert('RGBA'); l=l.crop(l.getbbox()); h=int(l.height*w/l.width); l=l.resize((w,h),Image.LANCZOS); x=(s.W-w)//2 if x is None else x
        s.reg((x,y-h//2,x+w,y-h//2+h),'logo'); s.im.paste(l,(x,y-h//2),l)
    def save(s,p): s.im.save(p,quality=94,subsampling=0); return p
