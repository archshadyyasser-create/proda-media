"""Ramadan kiosk landing page for proda-sa.com (EN /ramadan-kiosk/ + AR /ar/ramadan-kiosk/), 23 Dec 2026.
Usage: python3 build_kiosk_page.py LIVE_DIR OUT_DIR KIOSK_SRC_DIR
Short links /kiosk and /kiosk-en (in _redirects) open these pages; the PDFs stay under /files/ as downloads."""
import json, os, sys, urllib.parse, shutil
LIVE, OUT, SRC = sys.argv[1], sys.argv[2], sys.argv[3]
BASE = 'https://proda-sa.com/'
SLUG = 'ramadan-kiosk'

def rd(p): return open(os.path.join(LIVE, p), encoding='utf-8').read()
def wr(p, s):
    f = os.path.join(OUT, p); os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write(s)

tpl = rd('exhibitions/leap/index.html')
STYLE = tpl[tpl.find('<style>') + 7:tpl.find('</style>')]
LOGO = tpl[tpl.find('<svg'):tpl.find('</svg>') + 6]
CSS = STYLE + '''
.kg{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(12px,1.6vw,22px);margin-top:clamp(26px,3vw,44px)}.kg figure{background:#171512;border:1px solid #2e2a25;border-radius:14px;padding:clamp(16px,2vw,28px) clamp(12px,1.4vw,20px)}.kg img{width:100%;aspect-ratio:1/1;object-fit:contain;display:block}.kg figcaption{margin-top:12px}.kg b{display:block;font-size:clamp(17px,1.4vw,21px);font-weight:600}.kg span{display:block;color:var(--gold);font-size:15px;margin-top:4px}
.kn{font-size:14.5px;color:var(--soft);margin-top:12px}
.st4{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(14px,2vw,28px);margin-top:26px}.st4 div{border-top:1px solid var(--gold);padding-top:14px}.st4 b{display:block;font-size:18px}.st4 span{display:block;color:var(--soft);font-size:16px;margin-top:8px;line-height:1.65}
.x2{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:30px}.x2 div{background:#fff;border-radius:12px;padding:20px 22px}.x2 b{display:block;font-size:18px}.x2 span{display:block;color:#6d675d;font-size:16px;margin-top:6px;line-height:1.6}
.qf{display:grid;grid-template-columns:repeat(2,1fr);gap:14px 18px;margin-top:26px;max-width:760px}.qf label{display:flex;flex-direction:column;gap:8px;font-size:15px;color:var(--soft)}.qf select,.qf input{font:inherit;font-size:17px;color:var(--cream);background:#171512;border:1px solid #3a3530;border-radius:10px;min-height:50px;padding:10px 14px}.qf select:focus,.qf input:focus{outline:2px solid var(--gold);outline-offset:1px}.qf .ro{grid-column:1/-1;margin-top:6px;display:flex;flex-wrap:wrap;gap:14px}

.sa .st4 b{color:var(--ink)}.sa .st4 span{color:#6d675d}
@media(max-width:900px){.kg{grid-template-columns:1fr 1fr}.st4{grid-template-columns:1fr 1fr}.x2{grid-template-columns:1fr}}
@media(max-width:620px){.kg,.st4,.qf{grid-template-columns:1fr}}'''

C = {
 'en': dict(
  title='Ramadan kiosk for mall brands in Riyadh, built in our factory | PRODA',
  desc='Booked a mall space for Ramadan? PRODA designs your kiosk, builds it in our Riyadh factory, installs it at night and stores it after Eid. Book by 20 January.',
  ey='Ramadan kiosk · Riyadh · 2027', h1='Booked a mall space for Ramadan? We build your kiosk.',
  lead='We design your kiosk around your brand and the size of your space, build it in our 3,500 m² factory in Riyadh, install it at night after the mall closes, and after Eid take it down and store it for next season.',
  caps=[('Ramadan cart', 'from 1.2 × 2.4 m'), ('Square kiosk', '3 × 3 m'), ('Tasting corner and majlis', '3 × 4 m')],
  note='Illustrations of the idea. The final design follows your brand, your space and the mall’s rules.',
  who_h='Who is it for?', who='Perfume, oud, dates, sweets, abaya and coffee brands, and online stores that want a real place in Ramadan.',
  steps_h='From design to the last night of Eid',
  steps=[('Design and drawings', 'Your identity, your space, and the drawings the mall needs for approval.'),
         ('Built in our factory', 'Wood, steel, fibreglass and lighting, with Ramadan sculptures if you want them.'),
         ('Installed at night', 'After the mall closes, ready before the first day of Ramadan.'),
         ('After Eid', 'We take it down, store it in our factory and refresh the graphics next season.')],
  ex=[('The Eid kit', 'In one night at the end of Ramadan we change the graphics and a few pieces, ready for Eid.'),
      ('Furniture from our stock', 'Chairs, seating and tables from PRODA’s stock of about 4,000 pieces.')],
  cta_h='Book by 20 January', cta_p='Ramadan is expected to start on 8 February 2027. Tell us about your space and we open WhatsApp with your message ready to send.',
  f=[('Your brand', 'b', 'input', 'e.g. a perfume brand'), ('Mall', 'm', 'input', 'Mall name and city'),
     ('Format', 'k', ['Ramadan cart', 'Square kiosk 3 × 3 m', 'Tasting corner', 'Not sure yet']), ('Booking dates', 'd', 'input', 'e.g. all of Ramadan')],
  btn='Send on WhatsApp', pdf='Download the catalogue (PDF)', pdf_url='../files/PRODA-Ramadan-Kiosk-2027-EN.pdf',
  msg=['Hello PRODA, we would like a Ramadan kiosk.', 'Brand: ', 'Mall: ', 'Format: ', 'Dates: '],
  nav='<a href="../">Home</a><a href="../ar/ramadan-kiosk/">العربية</a>'),
 'ar': dict(
  title='كشك رمضان لبراندات المولات في الرياض من مصنعنا | برودا',
  desc='حجزت مساحة في المول لرمضان؟ برودا تصمم كشكك وتصنعه في مصنعها بالرياض وتركّبه بالليل وتخزّنه بعد العيد. احجز قبل ٢٠ يناير.',
  ey='كشك رمضان · الرياض · ٢٠٢٧', h1='حجزت مساحة في المول لرمضان؟ كشكك علينا.',
  lead='نصمّم كشك براندك على هويتك ومقاس مساحتك، ونصنعه في مصنعنا بالرياض بمساحة ٣٬٥٠٠ م²، ونركّبه بالليل بعد إغلاق المول، وبعد العيد نشيله ونخزّنه لك للموسم الجاي.',
  caps=[('عربة رمضان', 'من ١٫٢ × ٢٫٤ م'), ('كشك مربّع', '٣ × ٣ م'), ('ركن تذوّق ومجلس', '٣ × ٤ م')],
  note='رسومات توضيحية للفكرة. التصميم النهائي على هويتك ومقاس مساحتك وشروط إدارة المول.',
  who_h='لمين؟', who='براندات العطور والعود، التمور والحلويات، العبايات، القهوة، والمتاجر الإلكترونية اللي تبي مكان حقيقي في رمضان.',
  steps_h='من التصميم لآخر ليلة في العيد',
  steps=[('التصميم والرسومات', 'على هويتك ومقاس المساحة، مع الرسومات اللي تطلبها إدارة المول للموافقة.'),
         ('التصنيع في مصنعنا', 'خشب وحديد وفايبر جلاس وإضاءة، ومجسمات رمضانية لو تبي.'),
         ('التركيب بالليل', 'بعد إغلاق المول، والكشك جاهز قبل أول يوم في رمضان.'),
         ('بعد العيد', 'نشيله ونخزّنه في مصنعنا، ونجدد الجرافيك للموسم الجاي.')],
  ex=[('طقم العيد', 'في ليلة وحدة آخر رمضان نغيّر الجرافيك وبعض القطع، وكشكك يستقبل العيد.'),
      ('أثاث من مخزوننا', 'كراسي وجلسات وطاولات من مخزون برودا، حوالي ٤٬٠٠٠ قطعة.')],
  cta_h='احجز قبل ٢٠ يناير', cta_p='رمضان يبدأ تقريباً ٨ فبراير ٢٠٢٧. عطنا تفاصيل مساحتك، ونفتح لك واتساب ورسالتك جاهزة للإرسال.',
  f=[('براندك', 'b', 'input', 'مثلاً براند عطور'), ('المول', 'm', 'input', 'اسم المول والمدينة'),
     ('الشكل', 'k', ['عربة رمضان', 'كشك مربّع ٣×٣ م', 'ركن تذوّق', 'ما حددت للحين']), ('مدة الحجز', 'd', 'input', 'مثلاً رمضان كامل')],
  btn='أرسل على واتساب', pdf='حمّل الكتالوج (PDF)', pdf_url='../../files/PRODA-Ramadan-Kiosk-2027-AR.pdf',
  msg=['السلام عليكم برودا، نبي كشك رمضان.', 'البراند: ', 'المول: ', 'الشكل: ', 'مدة الحجز: '],
  nav='<a href="../">الرئيسية</a><a href="../../ramadan-kiosk/">English</a>'),
}

SCRIPT = '''<script>document.getElementById('qf').addEventListener('submit',function(e){e.preventDefault();var f=e.target,m=JSON.parse(f.dataset.m),v=function(n){return (f.elements[n].value||'').trim()||'-'};var t=m[0]+'\\n'+m[1]+v('b')+'\\n'+m[2]+v('m')+'\\n'+m[3]+v('k')+'\\n'+m[4]+v('d');window.open('https://wa.me/966594440909?text='+encodeURIComponent(t),'_blank','noopener')});</script>'''

def page(L):
    t = C[L]; ar = L == 'ar'
    url = BASE + ('ar/' if ar else '') + SLUG + '/'
    en_url, ar_url = BASE + SLUG + '/', BASE + 'ar/' + SLUG + '/'
    rel = '../../' if ar else '../'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": t['h1'], "serviceType": "Ramadan mall kiosk design, fabrication, installation and storage",
         "provider": {"@id": "https://proda-sa.com/#business"}, "areaServed": {"@type": "Country", "name": "Saudi Arabia"}, "url": url},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "PRODA", "item": BASE + ('ar/' if ar else '')},
                                                         {"@type": "ListItem", "position": 2, "name": t['h1'], "item": url}]}]}
    d = 'rtl' if ar else 'ltr'
    o = (f'<!DOCTYPE html>\n<html lang="{L}" dir="{d}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
         f'<title>{t["title"]}</title><meta name="description" content="{t["desc"]}"><link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{en_url}">'
         f'<link rel="alternate" hreflang="ar" href="{ar_url}"><link rel="alternate" hreflang="x-default" href="{en_url}"><meta name="theme-color" content="#0c0b0a">'
         f'<meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{t["desc"]}"><meta property="og:image" content="https://proda-sa.com/assets/kiosk/og.jpg">'
         f'<meta property="og:url" content="{url}"><link rel="icon" href="{rel}assets/icon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com">'
         f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700&display=swap"><link rel="stylesheet" href="{rel}assets/style.css">'
         f'<style>{CSS}</style><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>\n'
         f'<header class="wrap mh"><a class="lo" href="{rel}{"ar/" if ar else ""}" aria-label="PRODA">{LOGO}</a><nav>{t["nav"]}</nav></header>\n')
    figs = ''.join(f'<figure><img src="{rel}assets/kiosk/{i}" width="600" height="600" alt="{a}" loading="lazy"><figcaption><b>{a}</b><span>{b}</span></figcaption></figure>'
                   for i, (a, b) in zip(['k_cart.svg', 'k_kiosk.svg', 'k_corner.svg'], t['caps']))
    steps = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['steps'])
    ex = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['ex'])
    fields = ''
    for fd in t['f']:
        if fd[2] == 'input': fields += f'<label>{fd[0]}<input name="{fd[1]}" placeholder="{fd[3]}" autocomplete="off"></label>'
        else: fields += f'<label>{fd[0]}<select name="{fd[1]}">' + ''.join(f'<option>{x}</option>' for x in fd[2]) + '</select></label>'
    o += f'''<main><div class="wrap st"><p class="ey">{t["ey"]}</p><h1>{t["h1"]}</h1><p>{t["lead"]}</p>
<div class="kg">{figs}</div><p class="kn">{t["note"]}</p></div>
<section class="wrap sw"><h2>{t["who_h"]}</h2><p style="margin-top:14px;font-size:clamp(17px,1.4vw,21px);color:var(--soft);max-width:62ch">{t["who"]}</p></section>
<section class="sa"><div class="wrap"><h2>{t["steps_h"]}</h2><div class="st4">{steps}</div><div class="x2">{ex}</div></div></section>
<section class="wrap mc"><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p>
<form class="qf" id="qf" data-m='{json.dumps(t["msg"], ensure_ascii=False)}'>{fields}
<div class="ro"><button class="btn g" type="submit">{t["btn"]}</button><a class="btn o" href="{t["pdf_url"]}" download>{t["pdf"]}</a></div></form></section></main>{SCRIPT}</body></html>'''
    return o

wr(SLUG + '/index.html', page('en'))
wr('ar/' + SLUG + '/index.html', page('ar'))
os.makedirs(os.path.join(OUT, 'assets/kiosk'), exist_ok=True)
for n in ('k_cart.svg', 'k_kiosk.svg', 'k_corner.svg'):
    shutil.copy(os.path.join(SRC, 'img', n), os.path.join(OUT, 'assets/kiosk', n))
shutil.copy(os.path.join(SRC, '..', '..', 'shops2026', 'feed', 'PRODA_Ramadan_Kiosk_0108.jpg'), os.path.join(OUT, 'assets/kiosk/og.jpg'))
print('ok')
