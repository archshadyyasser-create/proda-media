# overlay titles on the rendered frames, append the series' own ending
import sys,os,subprocess; sys.path.insert(0,'/home/claude/w'); from ds import *
T=[(1,50,'وين نشوف المباراة؟','WHERE DO WE WATCH THE MATCH?'),(62,100,'جلسات مريحة','COMFY SEATING'),(108,144,'شاشة كبيرة','A BIG SCREEN'),(152,187,'إضاءة وأجواء','LIGHTS AND ATMOSPHERE'),(193,243,'فان زون جاهز لضيوفك','A FAN ZONE FOR YOUR GUESTS')]
W,H=1080,1920
def title(ar,en):
    L=Image.new('RGBA',(W,H),(0,0,0,0)); f=ImageFont.truetype(AR,92); 
    while f.getlength(ar,direction='rtl')>900: f=ImageFont.truetype(AR,f.size-2)
    a=Image.new('L',(W,H),0); d=ImageDraw.Draw(a); d.text((W//2,345),ar,font=f,fill=255,anchor='mm',direction='rtl',language='ar'); b1=a.getbbox()
    e=Image.new('L',(W,H),0); d=ImageDraw.Draw(e); g=ImageFont.truetype(EN,33); tr=4; w=sum(g.getlength(c)+tr for c in en)-tr
    while w>900: g=ImageFont.truetype(EN,g.size-1); w=sum(g.getlength(c)+tr for c in en)-tr
    x=W/2-w/2
    for c in en: d.text((x,458),c,font=g,fill=255,anchor='lm'); x+=g.getlength(c)+tr
    b2=e.getbbox(); assert b2[1]-b1[3]>=16,(ar,b1,b2); assert b1[1]>=270 and b1[0]>=60 and b1[2]<=1020
    from PIL import ImageChops
    sh=ImageChops.lighter(a,e).filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*.8)); L.paste((20,12,4,255),(0,5),sh)
    for m,c in((a,CREAM),(e,GOLD)): L=Image.alpha_composite(L,Image.merge('RGBA',(*[Image.new('L',(W,H),v) for v in Image.new('RGB',(1,1),c).getpixel((0,0))],m)))
    return L
TL=[(a,b,title(x,y)) for a,b,x,y in T]
def frame(f):
    im=Image.open(f'/home/claude/w/out/film/{f:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6,60,2))
    for a,b,L in TL:
        if a<=f<=b:
            k=min(1,(f-a+1)/5) if a>1 else 1; o=min(1,(b-f+1)/5); al=k*o; dy=int(22*(1-k)**2)
            M=L if not dy else Image.new('RGBA',(W,H)); 
            if dy: M.paste(L,(0,dy))
            M=M.copy(); M.putalpha(M.getchannel('A').point(lambda v:int(v*al))); im.paste(M,(0,0),M)
    return im
if __name__=='__main__':
    END=255
    if len(sys.argv)>1:
        for f in map(int,sys.argv[1].split(',')): frame(f).save(f'/home/claude/w/out/chk_{f}.jpg')
        sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-ss','10.22','-i','/home/claude/proda-media/dal/dal_ep6_furniture_9x16.mp4','-i','/home/claude/w/out/dal_audio.wav','-filter_complex','[0:v]format=yuv420p,setsar=1[a];[1:v]fps=24,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]','-map','[v]','-map','2:a','-c:v','libx264','-preset','slow','-crf','17','-maxrate','14M','-bufsize','20M','-profile:v','high','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','-shortest','/home/claude/w/out/PRODA_Dal_FanZone.mp4'],stdin=subprocess.PIPE)
    for f in range(1,END+1): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); print(p.wait())
