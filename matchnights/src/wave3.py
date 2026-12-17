from ds import *
from PIL import ImageEnhance
O='/home/claude/w/out3/'; F='/home/claude/w/fz/'
def up(p): return Image.open(F+p+'.jpg').convert('RGB').resize((1080,1350),Image.LANCZOS)
def blur(p): return ImageEnhance.Brightness(up(p).filter(ImageFilter.GaussianBlur(26))).enhance(.42)
def tag(c): c.text('تصوّر توضيحي',1290,20,ARR,fill='#D9CFBF',x=c.W-60,anchor='rm',shadow=True)
def panel(c,bx,n,col='#2A2118',a=.86):
    c.reg(bx,n); m=Image.new('L',c.im.size,0); ImageDraw.Draw(m).rounded_rectangle(bx,28,fill=int(255*a)); c.im.paste(Image.new('RGB',c.im.size,col),(0,0),m)
def photo(p,out,h,e,pill=None,l1=None,l2=None,sz=78,top=.74):
    c=Card(up(p)); c.shade(top=(470,top),bot=(470,.88))
    y=120
    if pill: c.pill(pill,96,32); y=205
    c.text(h,y,sz); c.text(e,y+92,24,EN,fill=GOLD,track=3)
    if l1: c.text(l1,1098,44,ARB)
    if l2: c.text(l2,1168,34,ARR,fill=GOLD)
    c.logo(1262,200); tag(c); c.save(O+out)
def rows(p,out,h,e,it,foot):
    c=Card(blur(p)); c.text(h,150,76); c.text(e,246,24,EN,fill=GOLD,track=4)
    n=len(it); st=196 if n==4 else 226; y0=392 if n==4 else 430
    for j,(a,b) in enumerate(it):
        y=y0+j*st; panel(c,(80,y-80,1000,y+80),'p%d'%j); bb=c.b; c.b=[]; c.pill('١٢٣٤'[j],y,42,pad=(25,13),x=920); c.text(a,y-20,42,ARB,x=846,anchor='rm',shadow=False,maxw=730); c.text(b,y+42,24,ENM,fill=GOLD,x=846,anchor='rm',shadow=False,maxw=730); c.b=bb
    c.text(foot,1128,32,ARB); c.logo(1240,200); c.save(O+out)
def cta(p,out,h='أرسل لنا ٣ أشياء',e='SEND US THREE THINGS'):
    c=Card(blur(p)); c.text(h,140,78); c.text(e,238,24,EN,fill=GOLD,track=4)
    for j,(a,b) in enumerate((('صورة المكان','A photo of the place'),('المساحة التقريبية','The rough area'),('عدد الضيوف والتاريخ','How many guests, and the date'))):
        y=392+j*184; panel(c,(80,y-74,1000,y+74),'p%d'%j); bb=c.b; c.b=[]; c.pill('١٢٣'[j],y,42,pad=(25,13),x=920); c.text(a,y-18,42,ARB,x=846,anchor='rm',shadow=False); c.text(b,y+40,24,ENM,fill=GOLD,x=846,anchor='rm',shadow=False); c.b=bb
    c.text('ونرد عليك بتوزيع الجلسات وعرض السعر',916,36,ARB); c.pill('واتساب 0594440909',1012,44); c.text('نوصّل ونركّب ونفكّ، من أكثر من ٤٠٠٠ قطعة أثاث جاهزة',1112,29,ARR); c.text('ترخيص عرض المباريات للجمهور على صاحب المكان',1164,23,ARR,fill='#CDBFA8'); c.logo(1256,200); c.save(O+out)
# A 26 Dec cafes
photo('a0','A_cafes_1.jpg','تراس كافيهك اليوم','YOUR TERRACE TODAY',None,'اسحب وشوفه ليلة المباراة','SWIPE',top=.5) if 0 else None
c=Card(up('a0')); c.shade(top=(430,.45),bot=(560,.66)); c.text('تراس كافيهك اليوم',130,84); c.text('YOUR TERRACE TODAY',230,25,EN,fill=GOLD,track=4); c.pill('اسحب، وشوفه ليلة المباراة',1104,42); c.logo(1250,200); tag(c); c.save(O+'A_cafes_1.jpg')
photo('a1','A_cafes_2.jpg','ونفس التراس ليلة المباراة','THE SAME TERRACE ON MATCH NIGHT',None,'ليالي أوروبا تبدأ ١٩ يناير','للكافيهات والمطاعم والفنادق',84)
L=[('جلسات وكنب وطاولات','Sofas, seats and tables'),('شاشة كبيرة يشوفها الكل','A big screen everyone can see'),('إضاءة وأجواء للمكان','Lighting and atmosphere'),('مجسم كورة لصور ضيوفك','A giant ball for guest photos')]
rows('a1','A_cafes_3.jpg','وش نجهز لك؟','WHAT WE SET UP',L,'تصميم وتنفيذ من مصنعنا بالرياض')
cta('a1','A_cafes_4.jpg')
# B 2 Jan companies and compounds
photo('b4','B_teams_1.jpg','فريقك كله يشجّع سوا','ONE TEAM, ONE SCREEN','لمقرات الشركات','مدرج وشاشة في بهو مقرك','وركن قهوة ومجسم كورة للتصوير',84)
_u=up
def up(p):
    i=_u(p)
    if p=='a3':
        b=i.filter(ImageFilter.MedianFilter(31)).filter(ImageFilter.GaussianBlur(14)); m=Image.new('L',i.size,0); ImageDraw.Draw(m).rectangle((300,200,780,322),fill=255); i.paste(b,(0,0),m.filter(ImageFilter.GaussianBlur(22)))
    return i
photo('a3','B_teams_2.jpg','والجيران في الحديقة','NEIGHBOURS ON THE LAWN','للمجمعات السكنية','جلسات أرضية وشاشة وركن للأطفال','سهرة وحدة يتذكرها المجمع كله',84)
rows('b4','B_teams_3.jpg','كيف تمشي؟','HOW IT WORKS',[('ترسل لنا صورة المكان','You send a photo of the place'),('نرسم لك توزيع الجلسات','We draw the seating layout'),('نركّب قبل ليلة المباراة','We install before match night'),('ونفكّ وننظف بعدها','And clear everything after')],'تصميم وتنفيذ من مصنعنا بالرياض')
cta('a3','B_teams_4.jpg')
# R Ramadan, 6 Jan
_s=140; _p=up('rm'); _t=_p.crop((0,0,1080,60)).resize((1080,_s+90)).filter(ImageFilter.GaussianBlur(30)); _n=Image.new('RGB',(1080,1350)); _n.paste(_t,(0,0)); _m=Image.new('L',(1080,1350-_s),255); [_m.paste(int(255*y/90),(0,y,1080,y+1)) for y in range(90)]; _n.paste(_p.crop((0,0,1080,1350-_s)),(0,_s),_m); c=Card(_n); c.shade(top=(340,1.0),bot=(430,1.0),col=(8,9,18)); c.shade(top=(230,.9),bot=(330,.95),col=(8,9,18)); c.text('سهرة رمضان.. ومعها مباراة',112,84); c.text('RAMADAN NIGHT, MATCH NIGHT',202,25,EN,fill=GOLD,track=3); c.text('خيمة وجلسات وشاشة في مكانك',1120,46,ARB); c.text('احجز قبل ٢٠ يناير',1186,36,ARB,fill=GOLD); c.logo(1262,200); tag(c); c.save(O+'R_ramadan_1.jpg')
rows('rm','R_ramadan_2.jpg','وش نجهز لسهرتك؟','WHAT WE SET UP',[('خيمة أو جلسة داخلية','A tent or an indoor setup'),('كنب وطاولات للغبقة والسحور','Sofas and tables for ghabga and suhoor'),('فوانيس وأهلّة وإضاءة','Lanterns, crescents and lighting'),('شاشة كبيرة يشوفها الكل','A big screen everyone can see')],'ليالي رمضان: ١٦ و١٧ و٢٣ و٢٤ فبراير')
cta('rm','R_ramadan_3.jpg')
# C 17 Jan
photo('a2','C_start_1.jpg','ليالي أوروبا تبدأ الثلاثاء','EUROPE NIGHTS START ON TUESDAY',None,'وقدامك موسم كامل','لين نهائي ٥ يونيو',78,.45)
rows('a2','C_start_2.jpg','سجّلها عندك','SAVE THE DATES',[('١٩ و٢٠ و٢٧ يناير','19, 20 and 27 January, 11 pm'),('٢ و٣ و٦ فبراير','2, 3 and 6 February, 10 pm'),('رمضان: ١٦ و١٧ و٢٣ و٢٤ فبراير','Ramadan: 16, 17, 23 and 24 February'),('٩ مايو و٥ يونيو','9 May and the final on 5 June')],'المواعيد بتوقيت الرياض وقد تتغير')
cta('a2','C_start_3.jpg')

# D LinkedIn malls document, 1 Jan
G='/tmp/w/cat/gen/'
def land(p): 
    i=Image.open(G+p+'.jpg').convert('RGB'); return i.resize((1920,1080),Image.LANCZOS)
def page(p,out,h,e,l):
    c=Card(land(p),1920,1080,safe=(70,44)); c.shade(top=(0,0) if 0 else 0,bot=(520,.94),col=(8,22,16)); c.text(h,800,74,x=1840,anchor='rm'); c.text(e,892,28,EN,fill=GOLD,x=1840,anchor='rm'); c.text(l,956,34,ARR,x=1840,anchor='rm'); c.logo(960,220,x=80); c.text('تصوّر توضيحي',1014,20,ARR,fill='#D9CFBF',x=80,anchor='lm'); c.save(O+out)
page('fz_cover','D_malls_1.jpg','أين يشاهد زوار مولكم ليالي أوروبا؟','Where will your visitors watch Europe\'s big nights?','مناطق المشجعين للمولات، لليالي أوروبا من ١٩ يناير')
page('fz_tunnel','D_malls_2.jpg','ممر اللاعبين عند المدخل','The players\' tunnel at the entrance','أول صورة يلتقطها الزائر، وبداية الطريق إلى الساحة')
page('fz_games','D_malls_3.jpg','ألعاب تسديد للأطفال والعائلات','Shooting games for children and families','نشاط يملأ الساعات بين المباريات ويطيل زيارة العائلة')
page('fz_majlis','D_malls_4.jpg','مجلس الديوانية','The majlis lounge','جلسة سعودية لكبار الضيوف ورعاة الفعالية')
page('fz_ball','D_malls_5.jpg','مجسم الكرة العملاقة','The giant football sculpture','نقطة تصوير في قلب المول، من فوم وفايبر مصنّع لدينا')
page('fz_outdoor','D_malls_6.jpg','الساحة الخارجية','The outdoor plaza','شاشة وجلسات مرنة لليالي أوروبا، ويمكن أن تكمل معكم في رمضان')
i=land('fz_cover').filter(ImageFilter.GaussianBlur(30)); c=Card(ImageEnhance.Brightness(i).enhance(.35),1920,1080,safe=(70,44))
c.text('كل العناصر من مصنع واحد في الرياض',210,74); c.text('EVERY ELEMENT FROM ONE FACTORY IN RIYADH',305,27,EN,fill=GOLD,track=4)
for j,(a,b) in enumerate((('تصميم على مخطط المول','Designed on your floor plan'),('تصنيع في مصنعنا','Made in our factory'),('تركيب وفك خارج أوقات الدوام','Installed and removed after hours'))):
    x=1560-j*600; panel(c,(x-280,410,x+280,610),'q%d'%j); bb=c.b; c.b=[]; c.text(a,480,40,ARB,x=x,shadow=False,maxw=510); c.text(b,548,25,ENM,fill=GOLD,x=x,shadow=False,maxw=510); c.b=bb
c.text('كتالوج الفان زون كامل: proda-sa.com/ar/malls',705,36,ARB); c.pill('واتساب 0594440909',808,44); c.text('ترخيص عرض المباريات للجمهور على الجهة المستضيفة',900,24,ARR,fill='#CDBFA8'); c.logo(990,220); c.save(O+'D_malls_7.jpg')
# stories
def story(a,out,pill='منشور جديد'):
    i=Image.open(O+a).convert('RGB'); bg=ImageEnhance.Brightness(i.resize((1536,1920)).crop((228,0,1308,1920)).filter(ImageFilter.GaussianBlur(40))).enhance(.45); c=Card(bg,1080,1920,safe=(60,240))
    w,h=880,1100; x,y=100,400; m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),44,fill=255); c.im.paste(i.resize((w,h),Image.LANCZOS),(x,y),m); c.reg((x,y,x+w,y+h),'card')
    c.pill(pill,312,40); c.text('شوف المنشور كامل على حسابنا',1580,40,ARB); c.save(O+out)
for a,o in (('A_cafes_2.jpg','A_story.jpg'),('B_teams_1.jpg','B_story.jpg'),('C_start_1.jpg','C_story.jpg'),('R_ramadan_1.jpg','R_story.jpg')): story(a,o)
