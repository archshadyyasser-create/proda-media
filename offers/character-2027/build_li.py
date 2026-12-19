"""LinkedIn document (6 pages, 1080x1350) for the character offer. Writes li/li_N.html; render with render_li.js."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'li'); os.makedirs(OUT, exist_ok=True)

CSS = """
@font-face{font-family:Alx;font-weight:400;src:url(../alexandria-arabic-400-normal.woff2)}
@font-face{font-family:Alx;font-weight:500;src:url(../alexandria-arabic-500-normal.woff2)}
@font-face{font-family:Alx;font-weight:600;src:url(../alexandria-arabic-600-normal.woff2)}
@font-face{font-family:Alx;font-weight:700;src:url(../alexandria-arabic-700-normal.woff2)}
@font-face{font-family:AlxL;font-weight:400;src:url(../alexandria-latin-400-normal.woff2)}
@font-face{font-family:AlxL;font-weight:500;src:url(../alexandria-latin-500-normal.woff2)}
@font-face{font-family:AlxL;font-weight:600;src:url(../alexandria-latin-600-normal.woff2)}
@font-face{font-family:AlxL;font-weight:700;src:url(../alexandria-latin-700-normal.woff2)}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;background:#0c0b0a;overflow:hidden}
body{font-family:Alx,AlxL,sans-serif;color:#F6F3ED}
.p{position:relative;width:1080px;height:1350px;padding:70px 76px 64px;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;direction:ltr}
.top img{height:34px;display:block}
.top .n{font-family:AlxL;font-size:22px;color:#C8A96F;font-weight:500;letter-spacing:.06em}
.kick{color:#C8A96F;font-size:28px;font-weight:600;margin-top:58px}
h1{font-size:64px;line-height:1.35;font-weight:700;margin-top:18px}
.en{font-family:AlxL;direction:ltr;text-align:left;color:#c9c3b7;font-size:26px;line-height:1.45;font-weight:400;margin-top:18px}
.body{font-size:30px;line-height:1.75;color:#F6F3ED;margin-top:26px}
.hero{margin-top:auto;border-radius:18px;overflow:hidden}
.hero img{display:block;width:100%;object-fit:cover}
.swipe{font-size:24px;color:#C8A96F;margin-top:26px}
.grid4{display:grid;grid-template-columns:repeat(2,400px);justify-content:center;column-gap:26px;row-gap:22px;margin-top:auto}
.grid4 img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:14px;display:block}
.grid4 figcaption{font-size:26px;margin-top:12px}
.steps{margin-top:auto;margin-bottom:auto;display:flex;flex-direction:column;gap:34px}
.steps div{display:flex;gap:26px;border-top:2px solid #C8A96F;padding-top:30px}
.steps .k{font-family:AlxL;color:#C8A96F;font-size:44px;font-weight:600;line-height:1.1;width:80px;flex-shrink:0}
.steps b{display:block;font-size:40px;font-weight:600}
.steps span{display:block;font-size:29px;line-height:1.6;color:#c9c3b7;margin-top:10px}
.list{margin-top:auto;margin-bottom:auto;display:grid;grid-template-columns:1fr 1fr;gap:22px}
.list div{background:#1a1815;border:2px solid #35312b;border-radius:16px;padding:40px 36px;min-height:330px}
.list b{display:block;font-size:42px;font-weight:600;color:#F6F3ED}
.list span{display:block;font-size:30px;line-height:1.65;color:#c9c3b7;margin-top:18px}
.row4{margin-top:90px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.row4 img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:12px;display:block}
.cta{margin-top:34px;background:#F6F3ED;color:#0c0b0a;border-radius:18px;padding:44px 46px}
.cta .a{font-size:36px;font-weight:700;line-height:1.5}
.cta .b{font-size:30px;line-height:1.6;margin-top:16px}
.cta .c{font-family:AlxL;direction:ltr;text-align:right;font-size:30px;font-weight:600;margin-top:26px}
.end{margin-top:auto;display:flex;justify-content:center}
.end img{height:44px}
"""

TOP = '<div class="top"><img src="../img/logo.svg" alt="PRODA"><div class="n">{n} / 6</div></div>'

PAGES = [
 # 1 cover
 """<div class="kick">لكل مكانٍ شخصية</div>
<h1>هل يعرف زوّاركم<br>شخصية مكانكم؟</h1>
<p class="en">A character for your mall, brand or organisation.</p>
<div class="hero" style="height:687px"><img src="../img/cover_gold.jpg" style="height:687px"></div>
<p class="swipe">تصفّح ←</p>""",
 # 2 we started with ourselves
 """<div class="kick">بدأنا بأنفسنا</div>
<h1>خرج «دال» من حرف D<br>في شعار برودا</h1>
<p class="body">فصارت له حلقات قصيرة، ورقصة على لحن عود من بصمة برودا الصوتية، ويُصنع مجسّمه الحقيقي الآن في مصنعنا بالرياض، ووجهه شاشة تعرض تعابيره مع الصوت.</p>
<p class="en">Dal stepped out of the D in our logo. His real sculpture is being built in our factory now.</p>
<div class="hero" style="height:560px"><img src="../img/escape.jpg" style="height:560px"></div>""",
 # 3 seasons
 """<div class="kick">شخصية واحدة</div>
<h1>ولكل موسم زيّه</h1>
<p class="en">One character, an outfit for every season.</p>
<div class="grid4">
<figure><img src="../img/o1_gold.jpg"><figcaption>الشكل الأساسي</figcaption></figure>
<figure><img src="../img/o2_najdi.jpg"><figcaption>يوم التأسيس: طين نجدي</figcaption></figure>
<figure><img src="../img/o3_lantern.jpg"><figcaption>رمضان: فانوس</figcaption></figure>
<figure><img src="../img/o4_led.jpg"><figcaption>المعارض: شاشة LED</figcaption></figure>
</div>""",
 # 4 steps
 """<div class="kick">من الفكرة إلى المجسّم</div>
<h1>في مكان واحد</h1>
<p class="en">From idea to sculpture, under one roof.</p>
<div class="steps">
<div><span class="k">01</span><p><b>تصميم الشخصية</b><span>من هوية المكان وألوانه: الشكل والتعابير، ونموذج ثلاثي الأبعاد.</span></p></div>
<div><span class="k">02</span><p><b>أنيميشن ومحتوى</b><span>حلقات قصيرة ومقاطع لحساباتكم في وسائل التواصل.</span></p></div>
<div><span class="k">03</span><p><b>المجسّم الحقيقي</b><span>فوم وفايبر جلاس وحديد بأي مقاس، ووجهٌ من شاشة يتفاعل.</span></p></div>
<div><span class="k">04</span><p><b>نسخة لكل موسم</b><span>لرمضان ويوم التأسيس والعيد، بالشخصية نفسها.</span></p></div>
</div>""",
 # 5 for whom
 """<div class="kick">لمن هذه الخدمة؟</div>
<h1>لكل جهة شخصيتها</h1>
<p class="en">A character for every kind of venue.</p>
<div class="list">
<div><b>المولات</b><span>مجسّم في البهو يلتقط الزوار الصور معه.</span></div>
<div><b>العلامات التجارية</b><span>شخصية تقود المحتوى وتقف عند مدخل المتجر.</span></div>
<div><b>الجهات الحكومية</b><span>شخصية للمبادرات والمناسبات الوطنية.</span></div>
<div><b>مراكز الترفيه</b><span>شخصية للأطفال والعائلات، في المدخل ومناطق اللعب.</span></div>
</div>""",
 # 6 CTA
 """<div class="kick">لنبدأ</div>
<h1>أرسلوا لنا هوية مكانكم</h1>
<p class="en">Send us your brand identity and we will arrange a factory visit.</p>
<div class="row4"><img src="../img/o1_gold.jpg"><img src="../img/o2_najdi.jpg"><img src="../img/o3_lantern.jpg"><img src="../img/o4_led.jpg"></div>
<div class="cta"><p class="a">ونرتّب لكم زيارة لمصنعنا في الرياض.</p>
<p class="b">٣٬٥٠٠ م² للتصميم والتصنيع، في مكان واحد.</p>
<p class="c">0594440909 · proda-sa.com</p></div>
<div class="end"><img src="../img/logo.svg" alt="PRODA"></div>""",
]

for i, body in enumerate(PAGES, 1):
    html = f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="p">{TOP.format(n=i)}{body}</div></body></html>'
    open(os.path.join(OUT, f'li_{i}.html'), 'w', encoding='utf-8').write(html)
print('ok', len(PAGES))
