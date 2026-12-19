"""PRODA character offer 2027: one-page A4, Arabic and English. Writes offer_ar.html / offer_en.html."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

T = {
 'ar': dict(
  dir='rtl', lang='ar',
  tag='عرض الشخصيات ٢٠٢٧',
  h1='خلّ لمكانك شخصية يعرفها الناس،<br>ويتصوّرون معها.',
  sub='نصمّم شخصية خاصة لمولك أو براندك أو جهتك، ونحرّكها في المحتوى،<br>ونصنعها مجسّم حقيقي في مصنعنا بالرياض، بمساحة ٣٬٥٠٠ م².',
  caps=['دال بشكله الأساسي', 'يوم التأسيس: طين نجدي', 'رمضان: فانوس', 'المعارض: شاشة LED'],
  note='دال، شخصية برودا. لقطات من أنيميشن «رقصة دال».',
  case_tag='جرّبناها على نفسنا أول',
  case=['دال طلع من حرف D في شعارنا، وصار له مسلسل «وين دال؟» ورقصة على لحن عود من بصمة برودا الصوتية.',
        'ومجسّمه الحقيقي يتصنّع الحين في مصنعنا، ووجهه شاشة تعرض تعابيره مع الصوت.'],
  steps_h='من الفكرة للمجسّم، في مكان واحد',
  steps=[('تصميم الشخصية', 'من هوية مكانك وألوانه: الشكل والتعابير، وموديل ثلاثي الأبعاد.'),
         ('أنيميشن ومحتوى', 'حلقات قصيرة وريلز لحساباتك في السوشال ميديا.'),
         ('المجسّم الحقيقي', 'فوم وفايبر جلاس وحديد بأي مقاس، ووجهه شاشة تتفاعل.'),
         ('لبس لكل موسم', 'نسخة لرمضان ويوم التأسيس والعيد، بنفس الشخصية.')],
  cta1='للمولات والبراندات والجهات الحكومية ومراكز الترفيه.',
  cta2='أرسل لنا هوية مكانك، ونرتّب لك زيارة لمصنعنا في الرياض.',
  wa='واتساب', addr='المصنع: حي السلي، الرياض'),
 'en': dict(
  dir='ltr', lang='en',
  tag='Character offer 2027',
  h1='Give your venue a character people remember, and want a photo with.',
  sub='PRODA designs a character for your mall, brand or organisation, animates it for your channels, and builds it as a real sculpture in our 3,500 m² factory in Riyadh.',
  caps=['Dal, the original', 'Founding Day: Najdi clay', 'Ramadan: lantern', 'Exhibitions: LED screen'],
  note='Dal is PRODA\u2019s own character. Stills from the Dal dance animation.',
  case_tag='We tried it on ourselves first',
  case=['Dal stepped out of the D in our logo. He now has his own animated series and a dance set to an oud tune from PRODA\u2019s sound signature.',
        'His real sculpture is being built in our factory now. His face is a screen that plays his reactions, with sound.'],
  steps_h='From idea to sculpture, under one roof',
  steps=[('Character design', 'Built from your identity and colours: shape, expressions and a 3D model.'),
         ('Animation and content', 'Short episodes and reels for your social media channels.'),
         ('The real sculpture', 'Foam, fibreglass and steel in any size, with a screen face if you want it to react.'),
         ('An outfit for every season', 'Ramadan, Founding Day and Eid versions of one character.')],
  cta1='For malls, brands, government entities and entertainment centres.',
  cta2='Send us your brand identity, and we will arrange a visit to our factory in Riyadh.',
  wa='WhatsApp', addr='Factory: Al Sulay, Riyadh'),
}

IMGS = ['o1_gold.jpg', 'o2_najdi.jpg', 'o3_lantern.jpg', 'o4_led.jpg']

CSS = """
@font-face{font-family:Alx;font-weight:400;src:url(alexandria-arabic-400-normal.woff2)}
@font-face{font-family:Alx;font-weight:500;src:url(alexandria-arabic-500-normal.woff2)}
@font-face{font-family:Alx;font-weight:600;src:url(alexandria-arabic-600-normal.woff2)}
@font-face{font-family:Alx;font-weight:700;src:url(alexandria-arabic-700-normal.woff2)}
@font-face{font-family:AlxL;font-weight:400;src:url(alexandria-latin-400-normal.woff2)}
@font-face{font-family:AlxL;font-weight:500;src:url(alexandria-latin-500-normal.woff2)}
@font-face{font-family:AlxL;font-weight:600;src:url(alexandria-latin-600-normal.woff2)}
@font-face{font-family:AlxL;font-weight:700;src:url(alexandria-latin-700-normal.woff2)}
@page{size:210mm 297mm;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:210mm;height:297mm;background:#0c0b0a}
body{font-family:AlxL,Alx,sans-serif;color:#F6F3ED;-webkit-print-color-adjust:exact;print-color-adjust:exact}
[lang=ar] body{font-family:Alx,AlxL,sans-serif}
.page{position:relative;width:210mm;height:297mm;padding:13mm 14mm 11mm;overflow:hidden;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center}
.top img{height:22px;display:block}
.tag{color:#C8A96F;font-size:10.5px;font-weight:500;letter-spacing:.02em}
h1{font-size:27px;line-height:1.4;font-weight:700;margin-top:12mm;max-width:176mm}
[lang=en] h1{font-size:26px;line-height:1.3}
.sub{font-size:12px;line-height:1.8;color:#c9c3b7;margin-top:4mm;max-width:182mm}
.row{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;margin-top:8mm}
.row figure img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:6px;display:block}
.row figcaption{font-size:10.5px;line-height:1.4;margin-top:2mm;color:#F6F3ED}
.note{font-size:8.5px;color:#9b958a;margin-top:2.2mm}
.case{display:grid;grid-template-columns:70mm 1fr;gap:6mm;align-items:center;background:#1a1815;border:1px solid #35312b;border-radius:8px;padding:5mm;margin-top:9mm}
.case img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:5px;display:block}
.case .t{color:#C8A96F;font-size:10.5px;font-weight:600;margin-bottom:2.5mm}
.case p{font-size:11.5px;line-height:1.8}
.case p+p{margin-top:1.5mm}
h2{font-size:15px;font-weight:700;margin-top:10mm}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm;margin-top:4mm}
.steps div{border-top:1px solid #C8A96F;padding-top:2.6mm}
.steps b{display:block;font-size:11.5px;font-weight:600;margin-bottom:1.6mm}
.steps span{display:block;font-size:10.2px;line-height:1.7;color:#c9c3b7}
.cta{background:#F6F3ED;color:#0c0b0a;border-radius:8px;padding:5mm 6mm;margin-top:10mm}
.cta p{font-size:12px;line-height:1.7;font-weight:600}
.cta p+p{font-weight:400;margin-top:1mm}
.foot{margin-top:auto;border-top:1px solid #35312b;padding-top:4mm;display:flex;justify-content:space-between;align-items:flex-end}
.foot .wa{color:#C8A96F;font-size:11.5px;font-weight:600}
.foot .wa bdi{color:#F6F3ED}
.foot .mail{font-size:11px;margin-top:1.5mm}
.foot .addr{font-size:9.5px;color:#9b958a}
"""

def page(L):
    t = T[L]
    figs = ''.join(f'<figure><img src="img/{i}"><figcaption>{c}</figcaption></figure>' for i, c in zip(IMGS, t['caps']))
    steps = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['steps'])
    case = ''.join(f'<p>{p}</p>' for p in t['case'])
    return f"""<!doctype html><html lang="{t['lang']}" dir="{t['dir']}"><head><meta charset="utf-8">
<title>PRODA character offer 2027</title><style>{CSS}</style></head><body><div class="page">
<div class="top"><img src="img/logo.svg" alt="PRODA"><div class="tag">{t['tag']}</div></div>
<h1>{t['h1']}</h1>
<p class="sub">{t['sub']}</p>
<div class="row">{figs}</div>
<p class="note">{t['note']}</p>
<div class="case"><img src="img/escape.jpg"><div><div class="t">{t['case_tag']}</div>{case}</div></div>
<h2>{t['steps_h']}</h2>
<div class="steps">{steps}</div>
<div class="cta"><p>{t['cta1']}</p><p>{t['cta2']}</p></div>
<div class="foot"><div><div class="wa">{t['wa']} <bdi dir="ltr">059 444 0909</bdi></div>
<div class="mail"><bdi dir="ltr">info@proda-sa.com · proda-sa.com</bdi></div></div><div class="addr">{t['addr']}</div></div>
</div></body></html>"""

for L in ('ar', 'en'):
    open(os.path.join(HERE, f'offer_{L}.html'), 'w', encoding='utf-8').write(page(L))
print('ok')
