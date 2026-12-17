import sys,os; sys.path.insert(0,'/home/claude/w'); from ds import *; from PIL import ImageEnhance
SRC=sys.argv[1]; O='/home/claude/w/out/ex/'; os.makedirs(O,exist_ok=True)
S=[ # key, EN name, AR show, hook AR, hook EN, date AR, city, brief, approve, points
('nrf','NRF Big Show Middle East 2027','معرض قطاع التجزئة في الرياض','متجرك كله في جناح واحد','YOUR WHOLE STORE IN ONE STAND','٢٢ إلى ٢٤ مارس، الرياض','٢٥ يناير','٨ فبراير',[('منتج يتجرّب، مو بس ينعرض','A product people can try'),('رفوف مضيئة على مستوى العين','Lit shelves at eye level'),('ركن سريع للقاء الموردين','A quick corner for supplier talks')]),
('jcon','Jeddah Construct 2027','معرض البناء في جدة','جناح يتحمّل شغلك الثقيل','A STAND BUILT FOR HEAVY SAMPLES','٢٢ إلى ٢٤ مارس، جدة','٢٥ يناير','٨ فبراير',[('عينة بالحجم الحقيقي توقف الزائر','A full-size sample that stops visitors'),('أرضية وطاولات محسوبة للأوزان','Floor and tables sized for the weight'),('ركن للمخططات وعروض الأسعار','A corner for drawings and quotes')]),
('city','Cityscape West KSA 2027','معرض العقار في جدة','مشروعك كامل على طاولة وحدة','YOUR WHOLE PROJECT ON ONE TABLE','٢٩ إلى ٣١ مارس، جدة','١ فبراير','١٥ فبراير',[('مجسم المخطط العام في قلب الجناح','The master plan model at the heart'),('جلسة بيع هادية بعيدة عن الممر','A calm sales lounge off the aisle'),('إضاءة تبرز الوحدات وقت الشرح','Lighting that follows the pitch')]),
('leap','LEAP 2027','معرض التقنية في الرياض','فكرتك تنفهم من أول الممر','YOUR IDEA, CLEAR FROM THE AISLE','١٢ إلى ١٥ أبريل، الرياض','١٥ فبراير','١ مارس',[('مدخل واحد قوي بدل عشر شاشات','One strong entrance, not ten screens'),('ركن ديمو معزول عن صوت القاعة','A demo corner shielded from hall noise'),('كهرباء وتهوية الشاشات من أول رسمة','Screen power and cooling from day one')]),
('cphi','CPHI Middle East 2027','معرض الصناعات الدوائية في الرياض','اجتماعك الأهم داخل جناحك','YOUR KEY MEETING, INSIDE YOUR STAND','٢٦ إلى ٢٨ أبريل، الرياض','١ مارس','١٥ مارس',[('غرفة اجتماعات مغلقة داخل الجناح','A closed meeting room in the stand'),('واجهة نظيفة تليق بالقطاع','A clean look that fits the sector'),('تخزين مخفي للعينات والكتيبات','Hidden storage for samples')]),
('big5','Big 5 Construct Saudi 2027','معرض البناء في الرياض','خلّ الزائر يلمس المنتج','LET VISITORS TOUCH THE PRODUCT','٢٤ إلى ٢٧ مايو، الرياض','٢٩ مارس','١٢ أبريل',[('جدار عينات يتلمس ويتقارن','A sample wall to touch and compare'),('واجهة بمقاسها الحقيقي','A facade at its real size'),('هيكل محسوب لوزن العينات','A structure sized for the samples')]),
('sea','SEA Expo 2027','معرض الترفيه والألعاب في الرياض','جناحك هو اللعبة','YOUR STAND IS THE RIDE','١ إلى ٣ يونيو، الرياض','٦ أبريل','٢٠ أبريل',[('تجربة تشتغل داخل الجناح','An experience running in the stand'),('مجسم ينشاف من آخر القاعة','A sculpture seen from across the hall'),('مسار يفصل اللعب عن الاجتماعات','A path between play and meetings')]),
('beau','Beautyworld Riyadh 2027','معرض التجميل والعطور في الرياض','جناح يتصوّر عنده الكل','A STAND EVERYONE PHOTOGRAPHS','٢١ إلى ٢٣ يونيو، الرياض','٢٦ أبريل','١٠ مايو',[('مرايا بإضاءة تبيّن اللون صح','Mirrors lit for true colour'),('مجسم منتج باسم براندك','A product sculpture with your name'),('محطات تجربة سهلة التنظيف','Tester stations that clean fast')]),
]
IND='برودا جهة تصنيع مستقلة، وليست الجهة المنظمة للمعرض'
def foot(c,ind=True):
    c.logo(1226 if ind else 1270,200)
    if ind: c.text(IND,1288,20,ARR,fill='#BFB3A0',shadow=False)
def blur(p): h=Image.open(p).convert('RGB').resize((1080,1350)).filter(ImageFilter.GaussianBlur(24)); return ImageEnhance.Brightness(h).enhance(.40)
def panel(c,bx,n,col='#33281B',a=.88):
    c.reg(bx,n); m=Image.new('L',c.im.size,0); ImageDraw.Draw(m).rounded_rectangle(bx,28,fill=int(255*a)); c.im.paste(Image.new('RGB',c.im.size,col),(0,0),m)
def show(i,d):
    k,en,ar,h,he,dt,br,ap,pts=d; p=f'{SRC}/{k}.png'
    c=Card(p)
    if k=='city':
        t=c.im.crop((0,0,1080,400)).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(30)); m=Image.new('L',(1080,400),255); [m.paste(int(255*(1-(y-310)/60)) if y<370 else 0,(0,y,1080,y+1)) for y in range(310,400)]; c.im.paste(t,(0,0),m)
    c.shade(top=(470,.7),bot=(420,.72)); c.pill(en,86,34,font=EN,pad=(30,18)); c.text(h,190,76); c.text(he,292,24,EN,fill=GOLD,track=4)
    c.text(ar,1062,34,ARB); c.text(dt,1126,34,ARR,fill=GOLD); foot(c); c.save(O+f'{i:02d}_{k}_1.jpg')
    c=Card(blur(p)); c.pill(en,96,30,font=EN,pad=(28,16)); c.text('وش يحتاج جناحك هناك؟',200,68); c.text('WHAT YOUR STAND NEEDS',296,24,EN,fill=GOLD,track=4)
    for j,(a,e) in enumerate(pts):
        y=440+j*212; panel(c,(80,y-86,1000,y+86),'p%d'%j); b=c.b; c.b=[]; c.pill('١٢٣'[j],y,44,pad=(26,14),x=920); c.text(a,y-20,44,ARB,x=846,anchor='rm',shadow=False,maxw=730); c.text(e,y+44,25,ENM,fill=GOLD,x=846,anchor='rm',shadow=False,maxw=730); c.b=b
    c.text('تصميم وتصنيع وتركيب وفك، من مصنع واحد بالرياض',1085,32,ARB); foot(c); c.save(O+f'{i:02d}_{k}_2.jpg')
    c=Card(blur(p)); c.pill(en,96,30,font=EN,pad=(28,16)); c.text('احسبها من يوم الافتتاح',200,68); c.text('COUNT BACK FROM OPENING DAY',296,24,EN,fill=GOLD,track=4)
    for j,(a,v,e) in enumerate((('أرسل لنا المساحة والفكرة',br,'8 weeks before: the brief'),('اعتمد التصميم',ap,'6 weeks before: design approved'),('أيام المعرض',dt.split('،')[0],'Show days'))):
        y=440+j*212; panel(c,(80,y-86,1000,y+86),'p%d'%j); b=c.b; c.b=[]; c.text(a,y-20,42,ARB,x=950,anchor='rm',shadow=False,maxw=500); c.text(e,y+44,23,ENM,fill='#CDBFA8',x=950,anchor='rm',shadow=False,maxw=500); c.text(v,y,44,AR,fill=GOLD,x=120,anchor='lm',shadow=False,maxw=330); c.b=b
    c.pill('واتساب 0594440909',1082,40); foot(c); c.save(O+f'{i:02d}_{k}_3.jpg')
for i,d in enumerate(S,1): show(i,d)
# agencies
p=f'{SRC}/build.png'
c=Card(p); c.shade(top=(440,.7),bot=(420,.72)); c.pill('لشركات تنظيم المعارض والفعاليات',86,32); c.text('المشروع عندك، والمصنع عندنا',190,76); c.text('YOU HOLD THE PROJECT. WE HOLD THE FACTORY.',292,23,EN,fill=GOLD,track=3); c.text('تصنيع وتركيب وفك لمشاريعك في المعارض الجاية',1084,36,ARB); foot(c,False); c.save(O+'A_agency_1.jpg')
c=Card(blur(p)); c.text('وش نشيل عنك؟',150,78); c.text('WHAT WE TAKE OFF YOUR PLATE',250,24,EN,fill=GOLD,track=4)
for j,(a,e) in enumerate((('نصنّع على مخططاتك بالضبط','Built exactly to your drawings'),('نركّب ونفكّ في مواعيد القاعة','Installed and dismantled on hall hours'),('أثاث جاهز من أكثر من ٤٠٠٠ قطعة','Furniture from 4,000+ ready pieces'),('مجسمات فوم وفايبر جلاس بأي مقاس','Foam and fiberglass sculptures, any size'))):
    y=390+j*190; panel(c,(80,y-78,1000,y+78),'p%d'%j); b=c.b; c.b=[]; c.pill('١٢٣٤'[j],y,42,pad=(25,13),x=920); c.text(a,y-18,42,ARB,x=846,anchor='rm',shadow=False,maxw=730); c.text(e,y+42,24,ENM,fill=GOLD,x=846,anchor='rm',shadow=False,maxw=730); c.b=b
c.text('نشتغل باسمك',1120,40,ARB); foot(c,False); c.save(O+'A_agency_2.jpg')
c=Card(blur(p)); c.text('احجز خط الإنتاج بدري',140,74); c.text('LAST DATES TO APPROVE THE DESIGN',240,24,EN,fill=GOLD,track=4)
for j,d in enumerate(S):
    y=330+j*104; panel(c,(80,y-42,1000,y+42),'r%d'%j); b=c.b; c.b=[]; c.text(d[1],y,28,EN,x=116,anchor='lm',shadow=False,maxw=480); c.text(d[7],y,34,AR,fill=GOLD,x=960,anchor='rm',shadow=False); c.b=b
c.text('قبل الافتتاح بستة أسابيع، وكل ما بدينا أبدر كان أريح',1148,28,ARR); foot(c,False); c.save(O+'A_agency_3.jpg')
c=Card(p); c.shade(top=(560,.86),bot=(520,.84)); c.text('أرسل لنا المخطط',130,82); c.text('SEND US THE DRAWING',236,26,EN,fill=GOLD,track=5); c.text('والمقاسات وتاريخ التسليم، ونرد عليك بعرض السعر',310,34,ARB); c.pill('واتساب 0594440909',1090,44); c.text('info@proda-sa.com',1170,30,ENM); foot(c,False); c.save(O+'A_agency_4.jpg')
