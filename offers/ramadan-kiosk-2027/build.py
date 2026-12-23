"""PRODA Ramadan kiosk offer 2027: one-page A4, Arabic and English. Writes offer_ar.html / offer_en.html.
Illustrations come from iso.py (flat, opaque SVG)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = open(os.path.join(HERE, 'base_css.txt'), encoding='utf-8').read()

T = {
 'ar': dict(
  dir='rtl', lang='ar',
  tag='كشك رمضان ٢٠٢٧',
  h1='حجزت مساحة في المول لرمضان؟<br>كشكك علينا، من المصنع لين العيد.',
  sub='نصمّم كشك براندك على هويتك ومقاس مساحتك، ونصنعه في مصنعنا بالرياض بمساحة ٣٬٥٠٠ م²، ونركّبه بالليل بعد إغلاق المول، وبعد العيد نشيله ونخزّنه لك للموسم الجاي.',
  caps=[('عربة رمضان', 'من ١٫٢ × ٢٫٤ م'), ('كشك مربّع', '٣ × ٣ م'), ('ركن تذوّق ومجلس', '٣ × ٤ م')],
  note='رسومات توضيحية للفكرة. التصميم النهائي على هويتك ومقاس مساحتك وشروط إدارة المول.',
  who_h='لمين؟',
  who='براندات العطور والعود، التمور والحلويات، العبايات، القهوة، والمتاجر الإلكترونية اللي تبي مكان حقيقي في رمضان.',
  steps_h='من التصميم لآخر ليلة في العيد',
  steps=[('التصميم والرسومات', 'على هويتك ومقاس المساحة، مع الرسومات اللي تطلبها إدارة المول للموافقة.'),
         ('التصنيع في مصنعنا', 'خشب وحديد وفايبر جلاس وإضاءة، ومجسمات رمضانية لو تبي.'),
         ('التركيب بالليل', 'بعد إغلاق المول، والكشك جاهز قبل أول يوم في رمضان.'),
         ('بعد العيد', 'نشيله ونخزّنه في مصنعنا، ونجدد الجرافيك للموسم الجاي.')],
  extras=[('طقم العيد', 'في ليلة وحدة آخر رمضان نغيّر الجرافيك وبعض القطع، وكشكك يستقبل العيد.'),
          ('أثاث من مخزوننا', 'كراسي وجلسات وطاولات من مخزون برودا، حوالي ٤٬٠٠٠ قطعة.')],
  cta1='آخر موعد للحجز ٢٠ يناير، ورمضان يبدأ ٨ فبراير تقريباً.',
  cta2='أرسل لنا اسم المول، ومقاس المساحة، وتاريخ حجزك، ونرجع لك بالفكرة وعرض السعر.',
  wa='واتساب', addr='المصنع: حي السلي، الرياض'),
 'en': dict(
  dir='ltr', lang='en',
  tag='Ramadan kiosk 2027',
  h1='Booked a mall space for Ramadan?<br>We build your kiosk, from our factory to Eid.',
  sub='PRODA designs your kiosk around your brand and the size of your space, builds it in our 3,500 m² factory in Riyadh, installs it at night after the mall closes, and after Eid takes it down and stores it for next season.',
  caps=[('Ramadan cart', 'from 1.2 × 2.4 m'), ('Square kiosk', '3 × 3 m'), ('Tasting corner and majlis', '3 × 4 m')],
  note='Illustrations of the idea. The final design follows your brand, your space and the mall\u2019s rules.',
  who_h='Who is it for?',
  who='Perfume, oud, dates, sweets, abaya and coffee brands, and online stores.',
  steps_h='From design to the last night of Eid',
  steps=[('Design and drawings', 'Your identity, your space, and the drawings the mall needs for approval.'),
         ('Built in our factory', 'Wood, steel, fibreglass and lighting, with Ramadan sculptures if you want them.'),
         ('Installed at night', 'After the mall closes, ready before the first day of Ramadan.'),
         ('After Eid', 'We take it down, store it in our factory and refresh the graphics next season.')],
  extras=[('The Eid kit', 'In one night at the end of Ramadan we change the graphics and a few pieces, ready for Eid.'),
          ('Furniture from our stock', 'Chairs, seating and tables from PRODA\u2019s stock of about 4,000 pieces.')],
  cta1='Book by 20 January. Ramadan is expected to start on 8 February.',
  cta2='Send us the mall, your space size and your dates. We come back with an idea and a quote.',
  wa='WhatsApp', addr='Factory: Al Sulay, Riyadh'),
}

IMGS = ['k_cart.svg', 'k_kiosk.svg', 'k_corner.svg']

CSS = BASE + """
h1{margin-top:11mm}
.row{grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:8mm}
.row figure{background:#171512;border:1px solid #2e2a25;border-radius:8px;padding:4mm 4mm 3.5mm}
.row figure img{aspect-ratio:1/1;object-fit:contain;border-radius:0}
.row figcaption{margin-top:3mm}
.row figcaption b{display:block;font-size:11.5px;font-weight:600}
.row figcaption span{display:block;font-size:10px;color:#C8A96F;margin-top:.8mm}
.who{display:grid;grid-template-columns:auto 1fr;gap:4mm;align-items:baseline;margin-top:7mm;border-top:1px solid #35312b;border-bottom:1px solid #35312b;padding:3.5mm 0}
.who b{color:#C8A96F;font-size:11px;font-weight:600;white-space:nowrap}
.who p{font-size:11.5px;line-height:1.7}
h2{margin-top:8mm}
.ex{display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:6mm}
.ex div{background:#1a1815;border:1px solid #35312b;border-radius:8px;padding:3.5mm 4.5mm}
.ex b{display:block;color:#C8A96F;font-size:11px;font-weight:600;margin-bottom:1.2mm}
.ex span{display:block;font-size:10.5px;line-height:1.7;color:#d9d3c7}
.cta{margin-top:7mm}
"""

def page(L):
    t = T[L]
    figs = ''.join(f'<figure><img src="img/{i}"><figcaption><b>{a}</b><span>{b}</span></figcaption></figure>' for i, (a, b) in zip(IMGS, t['caps']))
    steps = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['steps'])
    ex = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['extras'])
    return f"""<!doctype html><html lang="{t['lang']}" dir="{t['dir']}"><head><meta charset="utf-8">
<title>PRODA Ramadan kiosk 2027</title><style>{CSS}</style></head><body><div class="page">
<div class="top"><img src="img/logo.svg" alt="PRODA"><div class="tag">{t['tag']}</div></div>
<h1>{t['h1']}</h1>
<p class="sub">{t['sub']}</p>
<div class="row">{figs}</div>
<p class="note">{t['note']}</p>
<div class="who"><b>{t['who_h']}</b><p>{t['who']}</p></div>
<h2>{t['steps_h']}</h2>
<div class="steps">{steps}</div>
<div class="ex">{ex}</div>
<div class="cta"><p>{t['cta1']}</p><p>{t['cta2']}</p></div>
<div class="foot"><div><div class="wa">{t['wa']} <bdi dir="ltr">059 444 0909</bdi></div>
<div class="mail"><bdi dir="ltr">info@proda-sa.com · proda-sa.com</bdi></div></div><div class="addr">{t['addr']}</div></div>
</div></body></html>"""

for L in ('ar', 'en'):
    open(os.path.join(HERE, f'offer_{L}.html'), 'w', encoding='utf-8').write(page(L))
print('ok')
