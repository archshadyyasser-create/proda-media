import cv2, numpy as np, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; FPS=30
PW,PH=960,720; CY=1000
S=0.24; K=1/S
P='/tmp/site/assets/p/'
names=['g20-2','fii-2','misk-1','parkville-1','arsal-1','fmf-2','dtale-1','hrsd-1','gea-1','ff-2','trees-1','horse-1']
F='/home/claude/proda-media/tools/lama/fonts/'
def cover(img,w,h):
    ih,iw=img.shape[:2]; r=max(w/iw,h/ih); nw,nh=int(math.ceil(iw*r)),int(math.ceil(ih*r))
    im=cv2.resize(img,(nw,nh),interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_CUBIC)
    x=(nw-w)//2; y=(nh-h)//2; return im[y:y+h,x:x+w]
def framed(img):  # print with white border, at 2x res for zoom headroom
    sc=2; w,h=PW*sc,PH*sc; b=10*sc
    c=np.full((h,w,3),245,np.uint8); c[b:h-b,b:w-b]=cover(img,w-2*b,h-2*b); return c
prints=[]
for n in names:
    im=np.array(Image.open(P+n+'.webp').convert('RGB'))[:,:,::-1]
    prints.append(framed(im))
# end card print
def far(s): return ImageFont.truetype(F+'IBMPlexSansArabic-Medium.ttf',s)
def fen(s): return ImageFont.truetype(F+'Inter-Medium.otf',s)
card=Image.new('RGB',(PW*2,PH*2),(18,18,20)); d=ImageDraw.Draw(card)
d.rectangle((0,0,PW*2-1,PH*2-1),outline=(245,245,245),width=20)
lg=Image.open('/home/claude/proda-media/tools/lama/logo.png').convert('RGBA'); lw=760; lg=lg.resize((lw,int(lg.height*lw/lg.width)),Image.LANCZOS)
card.paste(lg,((PW*2-lw)//2,150),lg)
t='وش نبني لك في ٢٠٢٧؟'; f=far(110); bb=d.textbbox((0,0),t,font=f,direction='rtl',language='ar')
d.text(((PW*2-(bb[2]-bb[0]))//2-bb[0],1060-bb[1]),t,font=f,fill=(214,182,118),direction='rtl',language='ar')
t2='WhatsApp  +966 59 444 0909'; f2=fen(64); bb2=d.textbbox((0,0),t2,font=f2)
d.text(((PW*2-(bb2[2]-bb2[0]))//2-bb2[0],1240-bb2[1]),t2,font=f2,fill=(235,235,235))
prints.append(np.array(card)[:,:,::-1].copy())
N=len(prints)  # 13, loops back to 0
def place(canvas,pr,scale,dark=0.0):
    w=PW*scale; h=PH*scale; x0=W/2-w/2; y0=CY-h/2
    # visible part
    vx0=max(0,x0); vy0=max(0,y0); vx1=min(W,x0+w); vy1=min(H,y0+h)
    if vx1<=vx0 or vy1<=vy0 or w<2: return
    sh,sw=pr.shape[:2]; fx=sw/w; fy=sh/h
    sx0=(vx0-x0)*fx; sy0=(vy0-y0)*fy; sx1=(vx1-x0)*fx; sy1=(vy1-y0)*fy
    M=np.array([[1/fx,0,-sx0/fx],[0,1/fy,-sy0/fy]],np.float32)
    ow,oh=int(round(vx1-vx0)),int(round(vy1-vy0))
    if ow<1 or oh<1: return
    patch=cv2.warpAffine(pr,M,(ow,oh),flags=cv2.INTER_AREA if fx>1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if dark>0.01:
        small=cv2.resize(patch,(max(1,ow//6),max(1,oh//6)),interpolation=cv2.INTER_AREA)
        small=cv2.GaussianBlur(small,(0,0),3)
        patch=cv2.resize(small,(ow,oh),interpolation=cv2.INTER_LINEAR)
        soft=(patch*0.42).astype(np.uint8)
        patch=cv2.addWeighted(soft,dark,cv2.resize(cv2.warpAffine(pr,M,(ow,oh),flags=cv2.INTER_AREA if fx>1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),(ow,oh)),1-dark,0) if dark<0.99 else soft
    canvas[int(round(vy0)):int(round(vy0))+oh,int(round(vx0)):int(round(vx0))+ow]=patch
# timeline: segment i zooms from print i (scale1) into print i+1
seg=[0.8]*12+[1.0]   # 13 segments; last zooms card -> photo0 (loop)
hold=[0.5]+[0]*11+[0.9]  # hold before zoom
os.makedirs('fr',exist_ok=True)
AR='٠١٢٣٤٥٦٧٨٩'
def ad(n): return ''.join(AR[int(c)] for c in str(n))
def mk_ov(count):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    t='١٢ مشروع.. في ١٢ ثانية'; f=far(80); bb=d.textbbox((0,0),t,font=f,direction='rtl',language='ar')
    x=(W-(bb[2]-bb[0]))//2-bb[0]; y=400-bb[1]; d.text((x,y),t,font=f,fill=(255,255,255,255),direction='rtl',language='ar'); A=(x+bb[0],400,x+bb[2],400+bb[3]-bb[1])
    e='12 projects in 12 seconds'; fe=fen(36); be=d.textbbox((0,0),e,font=fe); x2=(W-(be[2]-be[0]))//2-be[0]; y2=A[3]+18
    d.text((x2,y2-be[1]),e,font=fe,fill=(214,182,118,255)); B=(x2+be[0],y2,x2+be[2],y2+be[3]-be[1])
    assert A[3]+8<=B[1] and B[3]<=640-30, (A,B)
    bg=Image.new('RGBA',(W,H),(0,0,0,0)); bd=ImageDraw.Draw(bg)
    bd.rounded_rectangle((min(A[0],B[0])-40,A[1]-28,max(A[2],B[2])+40,B[3]+30),28,fill=(10,10,12,170))
    if count:
        bd.rounded_rectangle((W//2-110,1405,W//2+110,1480),24,fill=(10,10,12,170))
    im=Image.alpha_composite(bg,im); d=ImageDraw.Draw(im)
    if count:
        c=ad(count)+' / '+ad(12); fc=far(48); bc=d.textbbox((0,0),c,font=fc,direction='rtl',language='ar')
        d.text(((W-(bc[2]-bc[0]))//2-bc[0],1420-bc[1]),c,font=fc,fill=(255,255,255,230),direction='rtl',language='ar')
    a=np.array(im); return a[:,:,:3][:,:,::-1].astype(np.float32), (a[:,:,3:4].astype(np.float32)/255)
OVS={c:mk_ov(c) for c in range(0,13)}
def comp(cv,c):
    rgb,al=OVS[c]; return (cv*(1-al)+rgb*al).astype(np.uint8)
fi=0; marks=[]
def ease(u): return u*u*(3-2*u)
for i in range(N):
    nh=int(round(hold[i]*FPS)); nz=int(round(seg[i]*FPS))
    for k in range(nh+nz):
        u=0 if k<nh else ease((k-nh+1)/nz)
        z=K**u
        cv=np.zeros((H,W,3),np.uint8); cv[:]=(14,14,16)
        prev=prints[(i-1)%N]
        place(cv,prev,K*z,dark=1.0)
        place(cv,prints[i],z,dark=min(1.0,math.log(z)/math.log(K)))
        place(cv,prints[(i+1)%N],z/K)
        place(cv,prints[(i+2)%N],z/K/K)
        late=(k>=nh and (k-nh)/nz>0.5)
        cur=(i+1)%N; cnt=(cur+1) if late else (i+1)
        if cnt>12: cnt=0
        if i==12: cnt=1 if late else 0
        cv=comp(cv,cnt)
        cv2.imwrite(f'fr/{fi:05d}.jpg',cv,[cv2.IMWRITE_JPEG_QUALITY,93]); fi+=1
    marks.append(fi)
print('frames',fi,fi/FPS,'s', marks)
