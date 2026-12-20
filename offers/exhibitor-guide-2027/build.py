"""PRODA exhibitor guide 2027: one-page A4, Arabic and English. Dates from ideas/exhibitions-2027.md (checked 17 Dec 2026).
Recheck every show on its organiser's site before each use; if one moves, edit SHOWS and rebuild."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
AR_DIG = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
def ar(s): return s.translate(AR_DIG)

# name, AR place, EN place, AR dates, EN dates, AR approve-by, EN approve-by
SHOWS = [
 ('NRF Big Show Middle East', 'الرياض، مركز الرياض الدولي للمؤتمرات والمعارض', 'Riyadh, RICEC', '22-24 مارس', '22-24 Mar', '8 فبراير', '8 Feb'),
 ('Jeddah Construct', 'جدة، مركز جدة للمؤتمرات والمعارض', 'Jeddah, JIECC', '22-24 مارس', '22-24 Mar', '8 فبراير', '8 Feb'),
 ('Cityscape West KSA', 'جدة، سوبر دوم', 'Jeddah, Superdome', '29-31 مارس', '29-31 Mar', '15 فبراير', '15 Feb'),
 ('LEAP', 'الرياض، ملهم', 'Riyadh, Malham', '12-15 أبريل', '12-15 Apr', '1 مارس', '1 Mar'),
 ('CPHI Middle East', 'الرياض، ملهم', 'Riyadh, Malham', '26-28 أبريل', '26-28 Apr', '15 مارس', '15 Mar'),
 ('Big 5 Construct Saudi', 'الرياض، واجهة الرياض', 'Riyadh Front', '24-27 مايو', '24-27 May', '12 أبريل', '12 Apr'),
 ('Saudi Entertainment and Amusement Expo', 'الرياض، واجهة الرياض', 'Riyadh Front', '1-3 يونيو', '1-3 Jun', '20 أبريل', '20 Apr'),
 ('Beautyworld Riyadh', 'الرياض، واجهة الرياض', 'Riyadh Front', '21-23 يونيو', '21-23 Jun', '10 مايو', '10 May'),
]

T = {
 'ar': dict(dir='rtl', lang='ar', tag='دليل العارض ٢٠٢٧',
  h1='معرضك بعد العيد؟<br>ابدأ جناحك قبل رمضان.',
  sub='رمضان يبدأ ٨ فبراير ٢٠٢٧ تقريبًا، ومعارض مارس وأبريل تحتاج اعتماد التصميم قبله أو خلاله. هذا جدول ثمانية معارض، ومتى ننصح باعتماد تصميم جناحك لكل منها.',
  th=('المعرض', 'المكان', 'الموعد', 'اعتمد التصميم قبل'),
  note='التواريخ من مواقع الجهات المنظمة كما راجعناها في ١٧ ديسمبر ٢٠٢٦، وقد تتغير، فراجعها قبل الحجز. برودا جهة تصنيع مستقلة، وليست الجهة المنظمة لأي معرض.',
  steps_h='جناحك في خمس خطوات',
  steps=[('قبل ٨ أسابيع', 'أرسل لنا مخطط القاعة ورقم جناحك ومساحته وهويتك.'),
         ('قبل ٦ أسابيع', 'اعتماد التصميم ثلاثي الأبعاد والمواد.'),
         ('من ٦ أسابيع إلى أسبوع', 'التصنيع في مصنعنا بالرياض (٣٬٥٠٠ م²)، وزيارة للمعاينة.'),
         ('أسبوع المعرض', 'التركيب في مواعيد القاعة، والتسليم قبل الافتتاح.'),
         ('بعد المعرض', 'الفك في موعده، وتخزين القطع التي ستعود بها.')],
  cta1='ما الذي نحتاجه منك لنبدأ؟',
  cta2='مخطط القاعة ورقم الجناح، والمساحة، وشعارك، وما تريد عرضه، وتاريخ المعرض. ويسعدنا أن نرتّب لك زيارة لمصنعنا في الرياض.',
  wa='واتساب', addr='المصنع: حي السلي، الرياض'),
 'en': dict(dir='ltr', lang='en', tag='Exhibitor guide 2027',
  h1='Exhibiting after Eid?<br>Start your stand before Ramadan.',
  sub='Ramadan is expected to begin on 8 February 2027, and the March and April shows need stand designs approved before or during it. Here are eight shows and the date by which we advise approving your stand design for each.',
  th=('Show', 'Venue', 'Dates', 'Approve design by'),
  note='Dates are from the organisers\u2019 own sites as checked on 17 December 2026 and may change; please confirm before you book. PRODA is an independent fabricator, not the organiser of any show.',
  steps_h='Your stand in five steps',
  steps=[('8 weeks before', 'Send us the hall plan, stand number, size and your brand identity.'),
         ('6 weeks before', 'Approve the 3D design and materials.'),
         ('6 weeks to 1 week', 'Fabrication in our 3,500\u00a0m\u00b2 Riyadh factory, with a visit to check it.'),
         ('Show week', 'Installation in the hall\u2019s time slots, handover before opening.'),
         ('After the show', 'Dismantling on schedule, and storage for the pieces you will reuse.')],
  cta1='What do we need from you to start?',
  cta2='The hall plan and stand number, the area, your logo, what you want to show, and the show date. We would be glad to arrange a visit to our factory in Riyadh.',
  wa='WhatsApp', addr='Factory: Al Sulay, Riyadh'),
}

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
.tag{color:#C8A96F;font-size:10.5px;font-weight:500}
h1{font-size:28px;line-height:1.4;font-weight:700;margin-top:12mm}
[lang=en] h1{font-size:27px;line-height:1.3}
.sub{font-size:12px;line-height:1.85;color:#c9c3b7;margin-top:4mm;max-width:182mm}
table{width:100%;border-collapse:collapse;margin-top:9mm}
th{font-size:9.5px;font-weight:600;color:#C8A96F;text-align:start;padding:0 2.5mm 2mm;border-bottom:1px solid #C8A96F}
td{font-size:11px;line-height:1.45;padding:3.4mm 2.5mm;border-bottom:1px solid #35312b;vertical-align:top}
td.n{font-family:AlxL;font-weight:600;direction:ltr;unicode-bidi:isolate}
td.v{color:#c9c3b7;font-size:10.2px}
td.d{white-space:nowrap}
td.a{white-space:nowrap;color:#C8A96F;font-weight:600}
.note{font-size:8.5px;line-height:1.6;color:#9b958a;margin-top:2.5mm}
h2{font-size:15px;font-weight:700;margin-top:10mm}
.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:3.5mm;margin-top:3.5mm}
.steps div{border-top:1px solid #C8A96F;padding-top:2.5mm}
.steps b{display:block;font-size:11px;font-weight:600;margin-bottom:1.5mm}
.steps span{display:block;font-size:10px;line-height:1.7;color:#c9c3b7}
.cta{background:#F6F3ED;color:#0c0b0a;border-radius:8px;padding:5mm 6mm;margin-top:10mm}
.cta p{font-size:12px;line-height:1.7;font-weight:600}
.cta p+p{font-weight:400;font-size:11.5px;margin-top:1mm}
.foot{margin-top:auto;border-top:1px solid #35312b;padding-top:4mm;display:flex;justify-content:space-between;align-items:flex-end}
.foot .wa{color:#C8A96F;font-size:11.5px;font-weight:600}
.foot .wa bdi{color:#F6F3ED}
.foot .mail{font-size:11px;margin-top:1.5mm}
.foot .addr{font-size:9.5px;color:#9b958a}
"""

def page(L):
    t = T[L]
    rows = ''
    for n, pa, pe, da, de, aa, ae in SHOWS:
        if L == 'ar':
            rows += f'<tr><td class="n">{n}</td><td class="v">{pa}</td><td class="d">{ar(da)}</td><td class="a">{ar(aa)}</td></tr>'
        else:
            rows += f'<tr><td class="n">{n}</td><td class="v">{pe}</td><td class="d">{de}</td><td class="a">{ae}</td></tr>'
    th = ''.join(f'<th>{h}</th>' for h in t['th'])
    steps = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['steps'])
    return f"""<!doctype html><html lang="{t['lang']}" dir="{t['dir']}"><head><meta charset="utf-8">
<title>PRODA exhibitor guide 2027</title><style>{CSS}</style></head><body><div class="page">
<div class="top"><img src="img/logo.svg" alt="PRODA"><div class="tag">{t['tag']}</div></div>
<h1>{t['h1']}</h1><p class="sub">{t['sub']}</p>
<table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>
<p class="note">{t['note']}</p>
<h2>{t['steps_h']}</h2><div class="steps">{steps}</div>
<div class="cta"><p>{t['cta1']}</p><p>{t['cta2']}</p></div>
<div class="foot"><div><div class="wa">{t['wa']} <bdi dir="ltr">059 444 0909</bdi></div>
<div class="mail"><bdi dir="ltr">info@proda-sa.com · proda-sa.com</bdi></div></div><div class="addr">{t['addr']}</div></div>
</div></body></html>"""

for L in ('ar', 'en'):
    open(os.path.join(HERE, f'guide_{L}.html'), 'w', encoding='utf-8').write(page(L))
print('ok')
