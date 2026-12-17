import sys; sys.path.insert(0,'/home/claude/w'); from ds import *
from PIL import ImageEnhance
O='/home/claude/w/out/car/'; import os; os.makedirs(O,exist_ok=True)
D='/home/claude/w/out/final/'
def lab(c): c.text('تصوّر ثلاثي الأبعاد',1284,20,ARR,fill='#CDBFA8',x=1020,anchor='rm',shadow=False); c.logo(1284,170)
def slide(n,img,ar,en,pill,sub=None):
    c=Card(D+img); c.shade(top=(300,.55),bot=(330,.75)); c.text(ar,106,82); c.text(en,212,27,EN,fill=GOLD,track=5)
    c.pill(pill,1128 if sub else 1150,36)
    if sub: c.text(sub,1212,32,ARB)
    lab(c); c.save(O+f'PRODA_MatchNights_{n:02d}.jpg')
slide(1,'hero.png','ليالي المباريات قرّبت','MATCH NIGHTS ARE CLOSE','فان زون جاهز في مكانك','جلسات، وشاشة كبيرة، وإضاءة')
slide(2,'cafe.png','للكافيه والمطعم','FOR CAFES AND RESTAURANTS','شاشة على تراسك','وطاولات وكراسي تكفي الزحمة')
slide(3,'majlis.png','لمقر شركتك','FOR YOUR COMPANY HQ','مجلس أرضي وشاشة','والفريق كله يتابع سوا')
slide(4,'lawn.png','للمجمعات السكنية','FOR RESIDENTIAL COMPOUNDS','جلسات خارجية مريحة','وشاشة تحت السماء')
h=Image.open(D+'hero.png').convert('RGB').filter(ImageFilter.GaussianBlur(26)); h=ImageEnhance.Brightness(h).enhance(.42)
c=Card(h); c.text('أرسل لنا ٣ أشياء',140,86); c.text('SEND US THREE THINGS',244,27,EN,fill=GOLD,track=5)
for i,(a,e) in enumerate((('صورة المكان','A PHOTO OF THE PLACE'),('المساحة التقريبية','THE ROUGH AREA'),('عدد الضيوف','HOW MANY GUESTS'))):
    y=400+i*190; bx=(90,y-72,990,y+72); c.reg(bx,'card%d'%i); m=Image.new('L',c.im.size,0); ImageDraw.Draw(m).rounded_rectangle(bx,30,fill=255); c.im.paste(Image.new('RGB',c.im.size,'#3A2A17'),(0,0),m.point(lambda v:int(v*.9))); b=c.b; c.b=[]
    c.pill('١٢٣'[i],y,46,pad=(26,14),x=910); c.text(a,y-18,48,ARB,x=830,anchor='rm',shadow=False); c.text(e,y+38,21,ENM,fill=GOLD,x=830,anchor='rm',track=2,shadow=False); c.b=b
c.text('ونرد عليك بتوزيع الجلسات وعرض السعر',930,42,ARB); c.pill('واتساب 0594440909',1030,42); c.text('نوصّل ونركّب من أكثر من ٤٠٠٠ قطعة أثاث جاهزة',1125,32,ARR)
c.text('ترخيص عرض المباريات للجمهور على صاحب المكان',1185,23,ARR,fill='#CDBFA8'); c.logo(1270,210); c.save(O+'PRODA_MatchNights_05.jpg')
