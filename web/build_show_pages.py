import json, os, re, sys, urllib.parse
SITE=sys.argv[1]
mall=open(f'{SITE}/malls/index.html').read()
LOGO=mall[mall.find('<svg'):mall.find('</svg>')+6]
AR_MON={1:'يناير',2:'فبراير',3:'مارس',4:'أبريل',5:'مايو',6:'يونيو'}
EN_MON={1:'January',2:'February',3:'March',4:'April',5:'May',6:'June'}
def ad(n): return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
SHOWS=[
 dict(slug='nrf-big-show-middle-east',name='NRF Retail’s Big Show Middle East',short='NRF Big Show Middle East',d=(3,22,24),city=('Riyadh','الرياض'),venue=('Riyadh International Convention and Exhibition Center','مركز الرياض الدولي للمؤتمرات والمعارض'),brief=(1,25),appr=(2,8),src='https://nrfbigshowmiddleeast.nrf.com/home1',sector=('Retail','التجزئة'),
  en='Visitors here sell for a living, so let them try your product instead of reading about it. We suggest a product they can try from the aisle, lit shelves at eye level and a short corner for supplier meetings.',
  ar='زائرك هناك يبيع مثلك، فخلّه يجرّب المنتج بدل ما يشوفه في بروشور: منتج يتجرّب من الممر، ورفوف مضيئة على مستوى النظر، وركن قصير لمقابلات الموردين.'),
 dict(slug='jeddah-construct',name='Jeddah Construct',short='Jeddah Construct',d=(3,22,24),city=('Jeddah','جدة'),venue=('Jeddah International Exhibition and Convention Center','مركز جدة الدولي للمعارض والمؤتمرات'),brief=(1,25),appr=(2,8),src='https://www.jeddahconstruct.com/about-us/',sector=('Construction','البناء'),
  en='Building samples are heavy, and many stands are not built to carry them. We start from the weight of your products, then design the floor, tables and structure, build them in our Riyadh factory and install them in Jeddah.',
  ar='عيناتك ثقيلة وجناحك خفيف؟ نصمم الأرضية والطاولات والهيكل على أوزان منتجك، ونصنعها في مصنعنا بالرياض ونركّبها في جدة.'),
 dict(slug='cityscape-west-ksa',name='Cityscape West KSA',short='Cityscape West KSA',d=(3,29,31),city=('Jeddah','جدة'),venue=('Jeddah Superdome','جدة سوبردوم'),brief=(2,1),appr=(2,15),src='https://www.zawya.com/en/press-release/events-conferences/cityscape-expands-into-western-saudi-arabia-with-launch-of-cityscape-west-ksa-413772',srcnote=True,sector=('Real estate','العقار'),
  en='Buyers want to see the whole project before they ask the price. We put the master-plan model at the heart of the stand and keep the sales lounge away from the aisle.',
  ar='المشتري يبي يشوف المشروع كامل قبل ما يسأل عن السعر: مجسم المخطط في قلب الجناح، وجلسة بيع هادية بعيدة عن زحمة الممر.'),
 dict(slug='leap',name='LEAP',short='LEAP',d=(4,12,15),city=('Riyadh','الرياض'),venue=('Riyadh Exhibition and Convention Center, Malham','مركز الرياض للمعارض والمؤتمرات، ملهم'),brief=(2,15),appr=(3,1),src='https://onegiantleap.com/news/press-and-media?page=2',sector=('Technology','التقنية'),
  en='When every stand has a big screen, one clear idea is what stops a visitor. We suggest one strong entrance, a demo corner shielded from the noise of the hall, and power and ventilation planned from the first drawing.',
  ar='في LEAP الكل عنده شاشة، واللي يوقّف الزائر فكرة وحدة تنفهم من بعيد. نصمم المدخل، ونعزل ركن الديمو عن صوت القاعة، ونحسب الكهرباء والتهوية من أول رسمة.'),
 dict(slug='cphi-middle-east',name='CPHI Middle East',short='CPHI Middle East',d=(4,26,28),city=('Riyadh','الرياض'),venue=('Riyadh Exhibition and Convention Center, Malham','مركز الرياض للمعارض والمؤتمرات، ملهم'),brief=(3,1),appr=(3,15),src='https://www.cphi.com/middle-east/en/home.html',sector=('Pharma','الأدوية'),
  en='At a pharma show the value is in the meetings. We design a closed meeting room inside the stand, a calm front and hidden storage for samples.',
  ar='أهم اجتماعاتك بتصير داخل الجناح، مو في الممر: غرفة اجتماعات مغلقة، وواجهة نظيفة، وتخزين مخفي للعينات.'),
 dict(slug='big-5-construct-saudi',name='Big 5 Construct Saudi',short='Big 5 Construct Saudi',d=(5,24,27),city=('Riyadh','الرياض'),venue=('Riyadh Front Exhibition and Conference Center','مركز واجهة الرياض للمعارض والمؤتمرات'),brief=(3,29),appr=(4,12),src='https://www.big5constructsaudi.com/exhibit-may-2027/',sector=('Construction','البناء'),
  en='Visitors are engineers and contractors who touch before they ask. We suggest a sample wall, a full-size facade mock-up and a structure designed for the weight.',
  ar='الزائر هناك مهندس أو مقاول، وبيلمس قبل ما يسأل: جدار عينات، وواجهة بمقاسها الحقيقي، وهيكل محسوب للوزن.'),
 dict(slug='saudi-entertainment-amusement-expo',name='Saudi Entertainment and Amusement Expo',short='SEA Expo',d=(6,1,3),city=('Riyadh','الرياض'),venue=('Riyadh Front Exhibition and Conference Center','مركز واجهة الرياض للمعارض والمؤتمرات'),brief=(4,6),appr=(4,20),src='https://www.saudientertainmentexpo.com/event-info/',sector=('Entertainment','الترفيه'),
  en='Selling entertainment? Make the stand the experience: a game that works, a sculpture people can see from across the hall, and a quiet place to sign.',
  ar='تبيع ترفيه؟ خلّ جناحك هو التجربة: لعبة تشتغل، ومجسم ينشاف من آخر القاعة، ومكان هادي توقّع فيه.'),
 dict(slug='beautyworld-riyadh',name='Beautyworld Riyadh',short='Beautyworld Riyadh',d=(6,21,23),city=('Riyadh','الرياض'),venue=('Riyadh Front Exhibition and Conference Center','مركز واجهة الرياض للمعارض والمؤتمرات'),brief=(4,26),appr=(5,10),src='https://beautyworld-riyadh.ksa.messefrankfurt.com/ksa/en/press/press-releases/2026/19052026.html',sector=('Beauty','التجميل'),
  en='A shade that looks wrong in the mirror does not sell. We suggest mirrors with tuned lighting, a sculpture of your product with your brand on it, and test stations that are quick to clean.',
  ar='اللون اللي يطلع غلط في المراية ما ينباع: مرايا بإضاءة مضبوطة، ومجسم لمنتجك باسم براندك، ومحطات تجربة تنظف بسرعة.'),
]
PHOTOS=[('assets/p/almoallam-1.webp',1800,1201),('assets/p/qnc-1.webp',1800,1172),('assets/p/mag-1.webp',1700,1133)]
CSS='''header.mh{position:static!important;height:auto!important;transform:none!important;background:none!important}.mh{display:flex;justify-content:space-between;align-items:center;gap:16px;padding-block:26px}.mh .lo svg{height:34px;width:auto}.mh nav{display:flex;gap:22px;font-size:16px;white-space:nowrap}.mh nav a:hover{color:var(--gold)}
.st{padding-block:clamp(30px,5vw,80px) clamp(24px,3vw,44px)}.st .ey{color:var(--gold);font-size:15px;letter-spacing:.06em}.st h1{font-size:clamp(32px,4.6vw,68px);max-width:20ch;margin-top:12px}.st p{font-size:clamp(17px,1.4vw,21px);color:var(--soft);max-width:60ch;margin-top:18px}
.sf{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,1.6vw,24px)}.sf div{border-top:1px solid var(--gold);padding-top:14px}.sf b{display:block;font-size:14px;color:var(--soft);font-weight:400}.sf span{display:block;font-size:clamp(18px,1.5vw,23px);margin-top:6px}.sn{font-size:15px;color:var(--soft);margin-top:18px}.sn a{text-decoration:underline;text-underline-offset:4px}
.sa{background:var(--cream);color:var(--ink);margin-top:clamp(40px,6vw,90px);padding-block:clamp(44px,6vw,90px)}.sa h2{font-size:clamp(26px,3vw,44px);max-width:24ch}.sa p{font-size:clamp(17px,1.35vw,20px);max-width:62ch;margin-top:16px;line-height:1.65}
.tl{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:30px}.tl div{background:#fff;border-radius:10px;padding:18px 20px}.tl b{display:block;font-size:14px;color:#6d675d;font-weight:400}.tl span{display:block;font-size:clamp(19px,1.6vw,24px);margin-top:6px}.tlx{font-size:14.5px;color:#6d675d;margin-top:14px}
.sw{padding-block:clamp(50px,7vw,110px)}.sw h2{font-size:clamp(26px,3vw,44px)}.sw ul{list-style:none;display:grid;grid-template-columns:repeat(2,1fr);gap:12px 40px;margin-top:24px}.sw li{font-size:18px;color:var(--soft);padding-inline-start:18px;position:relative}.sw li:before{content:"";position:absolute;inset-inline-start:0;top:.7em;width:7px;height:7px;background:var(--gold);border-radius:50%}
.xp{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:34px}.xp img{width:100%;aspect-ratio:3/2;object-fit:cover;border-radius:8px}.xp figcaption{font-size:14.5px;color:var(--soft);margin-top:8px}
.mc{padding-block:clamp(50px,7vw,110px)}.mc h2{font-size:clamp(28px,3.4vw,52px);max-width:22ch}.mc p{color:var(--soft);font-size:19px;max-width:56ch;margin:16px 0 28px}.mc .ro{display:flex;flex-wrap:wrap;gap:14px}
.xo{padding-block:0 clamp(50px,6vw,90px)}.xo h2{font-size:22px}.xo div{display:flex;flex-wrap:wrap;gap:10px 22px;margin-top:14px}.xo a{font-size:16px;text-decoration:underline;text-underline-offset:5px;color:var(--soft);min-height:44px;display:inline-flex;align-items:center}.xo a:hover{color:var(--gold)}
.hg{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}.hg a{display:block;border:1px solid #2e2b27;border-radius:12px;padding:22px 24px;transition:border-color .3s}.hg a:hover{border-color:var(--gold)}.hg h2{font-size:clamp(21px,1.8vw,27px)}.hg p{color:var(--soft);font-size:16px;margin-top:8px}.hg small{display:block;color:var(--gold);font-size:14.5px;margin-top:10px}
.ag{background:var(--cream);color:var(--ink);margin-top:clamp(40px,6vw,90px);padding-block:clamp(44px,6vw,90px)}.ag h2{font-size:clamp(26px,3vw,44px);max-width:24ch}.ag p{font-size:18px;max-width:60ch;margin-top:14px}.ag .btn{margin-top:24px}
h1 bdi,h2 bdi{display:inline-block}
@media(max-width:900px){.sf,.tl{grid-template-columns:1fr}.xp{grid-template-columns:1fr 1fr}.xp figure:last-child{display:none}.hg{grid-template-columns:1fr}.sw ul{grid-template-columns:1fr}}
@media(max-width:620px){.mh .lo svg{height:27px}.mh nav{gap:14px;font-size:15px}.xp{grid-template-columns:1fr}.xp figure:last-child{display:block}}'''
def head(lang,title,desc,canon,alt_en,alt_ar,rel,ld):
    d='rtl' if lang=='ar' else 'ltr'
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{d}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="ar" href="{alt_ar}"><link rel="alternate" hreflang="x-default" href="{alt_en}"><meta name="theme-color" content="#0c0b0a"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://proda-sa.com/assets/p/almoallam-1.webp"><meta property="og:url" content="{canon}"><link rel="icon" href="{rel}assets/icon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700&display=swap"><link rel="stylesheet" href="{rel}assets/style.css"><style>{CSS}</style><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>
'''
def header(rel,home,nav):
    return f'<header class="wrap mh"><a class="lo" href="{home}" aria-label="PRODA">{LOGO}</a><nav>{nav}</nav></header>\n'
def wa(text): return 'https://wa.me/966594440909?text='+urllib.parse.quote(text)
BASE='https://proda-sa.com/'
TWO={'jeddah-construct': {'en': '<section class="wrap sw two"><h2>One stand, two shows</h2><p style="margin-top:16px;max-width:780px">Also exhibiting at Big 5 Construct Saudi in Riyadh, 24 to 27 May 2027? After Jeddah Construct we store your stand in our factory, refresh the graphics and install it again in Riyadh.</p></section>\n', 'ar': '<section class="wrap sw two"><h2>جناح واحد لمعرضين</h2><p style="margin-top:16px;max-width:780px">مشارك كمان في <bdi style="white-space:nowrap">Big 5 Construct Saudi</bdi> بالرياض من ٢٤ إلى ٢٧ مايو ٢٠٢٧؟ بعد <bdi style="white-space:nowrap">Jeddah Construct</bdi> نخزّن جناحك في مصنعنا، ونغيّر الجرافيك ونركّبه لك من جديد في الرياض.</p></section>\n'}, 'big-5-construct-saudi': {'en': '<section class="wrap sw two"><h2>One stand, two shows</h2><p style="margin-top:16px;max-width:780px">Also exhibiting at Jeddah Construct, 22 to 24 March 2027? We can build your stand once for both shows: Jeddah in March, then stored in our factory, refreshed and installed again in Riyadh in May.</p></section>\n', 'ar': '<section class="wrap sw two"><h2>جناح واحد لمعرضين</h2><p style="margin-top:16px;max-width:780px">مشارك كمان في <bdi style="white-space:nowrap">Jeddah Construct</bdi> بجدة من ٢٢ إلى ٢٤ مارس ٢٠٢٧؟ نبني جناحك مرة وحدة للمعرضين: جدة في مارس، وبعدها نخزّنه في مصنعنا ونغيّر الجرافيك ونركّبه في الرياض في مايو.</p></section>\n'}}
def two(s,lang): return TWO.get(s['slug'],{}).get(lang,'')
def page_en(s):
    m,a,b=s['d']; dates=f'{a} to {b} {EN_MON[m]} 2027'
    url=f'{BASE}exhibitions/{s["slug"]}/'; aurl=f'{BASE}ar/exhibitions/{s["slug"]}/'
    title=f'Your stand at {s["short"]} 2027, built in Riyadh | PRODA'
    desc=f'Design, build and installation of your stand at {s["name"]}, {dates}, {s["city"][0]}. Made in PRODA’s 3,500 m² factory in Riyadh.'
    ld={"@context":"https://schema.org","@graph":[{"@type":"Service","name":f"Exhibition stand design and build for {s['name']} 2027","serviceType":"Exhibition stand design, fabrication and installation","provider":{"@id":"https://proda-sa.com/#business"},"areaServed":{"@type":"Country","name":"Saudi Arabia"},"url":url},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"PRODA","item":BASE},{"@type":"ListItem","position":2,"name":"Exhibitions 2027","item":BASE+'exhibitions/'},{"@type":"ListItem","position":3,"name":s['short'],"item":url}]}]}
    rel='../../'
    srcl='organiser’s press release' if s.get('srcnote') else 'organiser’s website'
    o=head('en',title,desc,url,url,aurl,rel,ld)+header(rel,rel,f'<a href="../">All 2027 shows</a><a href="{rel}ar/exhibitions/{s["slug"]}/">العربية</a>')
    o+=f'''<main><div class="wrap st"><p class="ey">{s["sector"][0]} · {s["city"][0]} · 2027</p><h1>Your stand at {s["name"]} 2027, built in our Riyadh factory</h1><p>We design it, build it in our 3,500 m² factory in Riyadh and install it in the hall, then take it down when the show ends.</p></div>
<div class="wrap"><div class="sf"><div><b>Dates</b><span>{dates}</span></div><div><b>Venue</b><span>{s["venue"][0]}</span></div><div><b>City</b><span>{s["city"][0]}</span></div></div><p class="sn">Dates from the <a href="{s["src"]}" rel="nofollow noopener" target="_blank">{srcl}</a>, checked 17 December 2026. PRODA is an independent manufacturer, not the organiser of the show.</p></div>
<section class="sa"><div class="wrap"><h2>What works at {s["short"]}</h2><p>{s["en"]}</p><div class="tl"><div><b>Send us your brief by</b><span>{s["brief"][1]} {EN_MON[s["brief"][0]]} 2027</span></div><div><b>Approve the design by</b><span>{s["appr"][1]} {EN_MON[s["appr"][0]]} 2027</span></div><div><b>Show opens</b><span>{a} {EN_MON[m]} 2027</span></div></div><p class="tlx">Our suggested lead times, eight and six weeks before the show. Ramadan is expected to start on 8 February 2027.</p></div></section>
<section class="wrap sw"><h2>What we do for your stand</h2><ul><li>Concept and 3D design to your stand size</li><li>Fabrication in our own factory in Riyadh</li><li>Installation in the hall and removal after the show</li><li>Sculptures and product models in foam and fiberglass</li><li>Furniture from our warehouse of about 4,000 pieces</li><li>Graphics, lighting and screens</li></ul>
<div class="xp">{"".join(f'<figure><img src="{rel}{p}" width="{w}" height="{h}" alt="Exhibition stand built by PRODA" loading="lazy"><figcaption>A stand we built</figcaption></figure>' for p,w,h in PHOTOS)}</div></section>
{two(s,"en")}<section class="wrap mc"><h2>Send us your stand size and we will start</h2><p>On WhatsApp or by email: the stand size, its position in the hall plan, and what you want to show.</p><div class="ro"><a class="btn g" href="{wa(f"Hello PRODA, we are exhibiting at {s['name']} 2027. Our stand size is: ")}">WhatsApp us <span dir="ltr">059 444 0909</span></a><a class="btn o" href="mailto:info@proda-sa.com?subject={urllib.parse.quote('Stand at '+s['short']+' 2027')}" dir="ltr">info@proda-sa.com</a></div></section>
<section class="wrap xo"><h2>Other shows in 2027</h2><div>{"".join(f'<a href="../{x["slug"]}/">{x["short"]}</a>' for x in SHOWS if x is not s)}</div></section></main></body></html>'''
    return o
def page_ar(s):
    m,a,b=s['d']; dates=f'من {ad(a)} إلى {ad(b)} {AR_MON[m]} {ad(2027)}'
    url=f'{BASE}ar/exhibitions/{s["slug"]}/'; eurl=f'{BASE}exhibitions/{s["slug"]}/'
    title=f'جناحك في {s["short"]} ٢٠٢٧، من مصنعنا بالرياض | برودا'
    desc=f'تصميم وتصنيع وتركيب جناحك في {s["short"]}، {dates} في {s["city"][1]}، من مصنع برودا في الرياض.'
    ld={"@context":"https://schema.org","@graph":[{"@type":"Service","name":f"تصميم وتنفيذ جناح في {s['short']} 2027","serviceType":"تصميم وتصنيع وتركيب أجنحة المعارض","provider":{"@id":"https://proda-sa.com/#business"},"areaServed":{"@type":"Country","name":"Saudi Arabia"},"url":url,"inLanguage":"ar"},
        {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"برودا","item":BASE+'ar/'},{"@type":"ListItem","position":2,"name":"معارض ٢٠٢٧","item":BASE+'ar/exhibitions/'},{"@type":"ListItem","position":3,"name":s['short'],"item":url}]}]}
    rel='../../../'
    srcl='البيان الصحفي للجهة المنظمة' if s.get('srcnote') else 'موقع الجهة المنظمة'
    o=head('ar',title,desc,url,eurl,url,rel,ld)+header(rel,rel+'ar/',f'<a href="../">كل معارض ٢٠٢٧</a><a href="{rel}exhibitions/{s["slug"]}/">English</a>')
    o+=f'''<main><div class="wrap st"><p class="ey">{s["sector"][1]} · {s["city"][1]} · ٢٠٢٧</p><h1>جناحك في <bdi>{s["short"]}</bdi> ٢٠٢٧، من مصنعنا بالرياض</h1><p>نصمّمه، ونصنعه في مصنعنا بالرياض بمساحة ٣٬٥٠٠ م²، ونركّبه في القاعة، ونفكّه بعد ما يخلص المعرض.</p></div>
<div class="wrap"><div class="sf"><div><b>التاريخ</b><span>{dates}</span></div><div><b>المكان</b><span>{s["venue"][1]}</span></div><div><b>المدينة</b><span>{s["city"][1]}</span></div></div><p class="sn">التواريخ من <a href="{s["src"]}" rel="nofollow noopener" target="_blank">{srcl}</a>، راجعناها في ١٧ ديسمبر ٢٠٢٦. برودا جهة تصنيع مستقلة، وليست الجهة المنظمة للمعرض.</p></div>
<section class="sa"><div class="wrap"><h2>وش ينفع في <bdi>{s["short"]}</bdi></h2><p>{s["ar"]}</p><div class="tl"><div><b>أرسل لنا فكرتك قبل</b><span>{ad(s["brief"][1])} {AR_MON[s["brief"][0]]} {ad(2027)}</span></div><div><b>اعتمد التصميم قبل</b><span>{ad(s["appr"][1])} {AR_MON[s["appr"][0]]} {ad(2027)}</span></div><div><b>افتتاح المعرض</b><span>{ad(a)} {AR_MON[m]} {ad(2027)}</span></div></div><p class="tlx">هذي المدد اللي ننصح فيها: ثمان أسابيع وست أسابيع قبل المعرض. ورمضان متوقّع يبدأ ٨ فبراير ٢٠٢٧.</p></div></section>
<section class="wrap sw"><h2>وش نسوي لجناحك</h2><ul><li>الفكرة والتصميم ثلاثي الأبعاد على مقاس جناحك</li><li>التصنيع في مصنعنا بالرياض</li><li>التركيب في القاعة والفك بعد المعرض</li><li>مجسمات ونماذج لمنتجك من الفوم والفايبرجلاس</li><li>أثاث من مستودعنا اللي فيه حوالي ٤٬٠٠٠ قطعة</li><li>الطباعة والإضاءة والشاشات</li></ul>
<div class="xp">{"".join(f'<figure><img src="{rel}{p}" width="{w}" height="{h}" alt="جناح معرض نفّذته برودا" loading="lazy"><figcaption>جناح نفّذناه</figcaption></figure>' for p,w,h in PHOTOS)}</div></section>
{two(s,"ar")}<section class="wrap mc"><h2>أرسل لنا مساحة جناحك ونبدأ</h2><p>على الواتساب أو الإيميل: مساحة الجناح، ومكانه في مخطط القاعة، ووش تبي تعرض.</p><div class="ro"><a class="btn g" href="{wa(f"السلام عليكم برودا، مشاركين في {s['short']} 2027، ومساحة جناحنا: ")}">كلّمنا واتساب <span dir="ltr">059 444 0909</span></a><a class="btn o" href="mailto:info@proda-sa.com?subject={urllib.parse.quote('جناح في '+s['short']+' 2027')}" dir="ltr">info@proda-sa.com</a></div></section>
<section class="wrap xo"><h2>معارض ثانية في ٢٠٢٧</h2><div>{"".join(f'<a href="../{x["slug"]}/"><bdi>{x["short"]}</bdi></a>' for x in SHOWS if x is not s)}</div></section></main></body></html>'''
    return o
def hub(lang):
    ar=lang=='ar'
    url=BASE+('ar/' if ar else '')+'exhibitions/'
    rel='../../' if ar else '../'
    title='معارض ٢٠٢٧ في السعودية: جناحك من مصنعنا بالرياض | برودا' if ar else 'Saudi exhibitions 2027: your stand from our Riyadh factory | PRODA'
    desc=('ثمان معارض في الرياض وجدة في ٢٠٢٧، ومتى لازم تعتمد تصميم جناحك. تصميم وتصنيع وتركيب من مصنع برودا.' if ar else 'Eight Saudi shows in Riyadh and Jeddah in 2027, and when to approve your stand design. Design, build and installation from PRODA’s factory in Riyadh.')
    ld={"@context":"https://schema.org","@type":"CollectionPage","name":title,"url":url,"about":"Exhibition stands in Saudi Arabia 2027","publisher":{"@id":"https://proda-sa.com/#business"}}
    o=head(lang,title,desc,url,BASE+'exhibitions/',BASE+'ar/exhibitions/',rel,ld)
    o+=header(rel,rel+('ar/' if ar else ''),(f'<a href="{rel}ar/">الموقع الرئيسي</a><a href="{rel}exhibitions/">English</a>' if ar else f'<a href="{rel}">Main site</a><a href="{rel}ar/exhibitions/">العربية</a>'))
    cards=''
    for s in SHOWS:
        m,a,b=s['d']
        if ar: cards+=f'<a href="{s["slug"]}/"><h2><bdi>{s["short"]}</bdi></h2><p>من {ad(a)} إلى {ad(b)} {AR_MON[m]}، {s["city"][1]}</p><small>اعتمد التصميم قبل {ad(s["appr"][1])} {AR_MON[s["appr"][0]]}</small></a>'
        else: cards+=f'<a href="{s["slug"]}/"><h2>{s["short"]}</h2><p>{a} to {b} {EN_MON[m]}, {s["city"][0]}</p><small>Approve the design by {s["appr"][1]} {EN_MON[s["appr"][0]]}</small></a>'
    if ar:
        o+=f'''<main><div class="wrap st"><p class="ey">معارض ٢٠٢٧</p><h1>مشارك في معرض في ٢٠٢٧؟ جناحك من مصنعنا بالرياض</h1><p>ثمان معارض في الرياض وجدة بعد العيد، ولكل معرض صفحة فيها التاريخ والمكان، ومتى لازم تعتمد التصميم عشان يجهز في وقته.</p></div><div class="wrap hg">{cards}</div><div class="wrap"><p class="sn">التواريخ من مواقع الجهات المنظمة وبياناتها الصحفية، راجعناها في ١٧ ديسمبر ٢٠٢٦. برودا جهة تصنيع مستقلة، وليست الجهة المنظمة لأي معرض.</p></div>
<section class="ag"><div class="wrap"><h2>شركات تنظيم المعارض والفعاليات</h2><p>عندك مشروع جناح وتدور مين يصنّعه؟ أرسل لنا المخطط، ونصنّعه في مصنعنا بالرياض ونركّبه ونفكّه في مواعيد القاعة. نشتغل باسمك.</p><a class="btn k" href="{wa('السلام عليكم برودا، عندنا مشروع جناح ونبي مصنع ينفذه: ')}">كلّمنا واتساب <span dir="ltr">059 444 0909</span></a></div></section></main></body></html>'''
    else:
        o+=f'''<main><div class="wrap st"><p class="ey">Exhibitions 2027</p><h1>Exhibiting in Saudi Arabia in 2027? Your stand, from our factory in Riyadh</h1><p>Eight shows in Riyadh and Jeddah after Eid. Each page has the dates, the venue and the date to approve your design so the stand is ready on time.</p></div><div class="wrap hg">{cards}</div><div class="wrap"><p class="sn">Dates from the organisers’ websites and press releases, checked 17 December 2026. PRODA is an independent manufacturer, not the organiser of any of these shows.</p></div>
<section class="ag"><div class="wrap"><h2>Event and exhibition agencies</h2><p>Have a stand project and need someone to build it? Send us the drawings. We build it in our factory in Riyadh, install it and take it down within the hall’s hours. We work under your name.</p><a class="btn k" href="{wa('Hello PRODA, we have a stand project and need a factory to build it: ')}">WhatsApp us <span dir="ltr">059 444 0909</span></a></div></section></main></body></html>'''
    return o
os.makedirs(f'{SITE}/exhibitions',exist_ok=True); os.makedirs(f'{SITE}/ar/exhibitions',exist_ok=True)
open(f'{SITE}/exhibitions/index.html','w').write(hub('en')); open(f'{SITE}/ar/exhibitions/index.html','w').write(hub('ar'))
for s in SHOWS:
    for d,f in ((f'{SITE}/exhibitions/{s["slug"]}',page_en),(f'{SITE}/ar/exhibitions/{s["slug"]}',page_ar)):
        os.makedirs(d,exist_ok=True); open(d+'/index.html','w').write(f(s))
# sitemap
sm=open(f'{SITE}/sitemap.xml').read()
if '/exhibitions/' not in sm:
    add=''
    for p in ['']+[s['slug']+'/' for s in SHOWS]:
        e=f'{BASE}exhibitions/{p}'; a=f'{BASE}ar/exhibitions/{p}'
        alt=f'<xhtml:link rel="alternate" hreflang="en" href="{e}"/><xhtml:link rel="alternate" hreflang="ar" href="{a}"/><xhtml:link rel="alternate" hreflang="x-default" href="{e}"/>'
        add+=f'  <url><loc>{e}</loc><lastmod>2026-12-18</lastmod>{alt}</url>\n  <url><loc>{a}</loc><lastmod>2026-12-18</lastmod>{alt}</url>\n'
    sm=sm.replace('</urlset>',add+'</urlset>'); open(f'{SITE}/sitemap.xml','w').write(sm)
ll=open(f'{SITE}/llms.txt').read()
if 'exhibitions/' not in ll:
    ll=ll.replace('- [PRODA Architects]','- [Saudi exhibitions 2027: stand pages per show](https://proda-sa.com/exhibitions/)\n- [PRODA Architects]'); open(f'{SITE}/llms.txt','w').write(ll)
# home links
for f,old,new in [(f'{SITE}/index.html','See and download the mall catalogues</a></div>','See and download the mall catalogues</a><a class="btn k" href="exhibitions/" style="margin-inline-start:12px">Exhibiting in 2027? Stand pages per show</a></div>'),
                  (f'{SITE}/ar/index.html',None,None)]:
    pass
print('built', len(SHOWS)*2+2, 'pages')
