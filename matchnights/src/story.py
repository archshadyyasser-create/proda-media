import sys; sys.path.insert(0,'/home/claude/w'); from ds import *
def ext(img,y0=285,top=None):
    """1080x1350 art centred on 1080x1920, edges continued by stretching the art's own first and last rows"""
    a=Image.open(img).convert('RGB'); c=Image.new('RGB',(1080,1920)); t=a.crop((0,0,1080,60)).filter(ImageFilter.GaussianBlur(20)).crop((0,0,1080,2)).resize((1080,y0+2)); b=a.crop((0,1290,1080,1350)).filter(ImageFilter.GaussianBlur(20)).crop((0,58,1080,60)).resize((1080,1920-y0-1350+2)); c.paste(t,(0,0)); c.paste(b,(0,y0+1348)); c.paste(a,(0,y0)); 
    for yy in (y0,y0+1350):
        s=c.crop((0,yy-14,1080,yy+14)).filter(ImageFilter.GaussianBlur(8)); c.paste(s.crop((0,6,1080,22)),(0,yy-8))
    return c
D='/home/claude/w/out/final/'
c=Card(ext(D+'hero.png'),1080,1920,safe=(60,250)); c.shade(top=(700,.5),bot=(760,.7)); c.text('ليالي المباريات قرّبت',340,86); c.text('MATCH NIGHTS ARE CLOSE',446,28,EN,fill=GOLD,track=5)
c.pill('فان زون جاهز في مكانك',1420,40); c.text('واتساب 0594440909',1518,40,ARB); c.logo(1616,220); c.save('/home/claude/w/out/PRODA_MatchNights_Story.jpg')
