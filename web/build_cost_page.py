"""Booth cost page for proda-sa.com (EN + AR), 23 Dec 2026.
Usage: python3 build_cost_page.py LIVE_DIR OUT_DIR
LIVE_DIR holds the live files fetched from proda-sa.com (same paths as the site).
Writes the two new pages, the 18 exhibitions pages with a link to it, sitemap.xml and llms.txt into OUT_DIR,
plus new.json (changed files and their SHA1)."""
import hashlib, json, os, re, sys, urllib.parse
LIVE, OUT = sys.argv[1], sys.argv[2]
BASE = 'https://proda-sa.com/'
SLUG = 'exhibition-stand-cost'
PRICE_EN, PRICE_AR = 'SAR 7,800', '٧٬٨٠٠ ريال'
SHOWS = ['nrf-big-show-middle-east', 'jeddah-construct', 'cityscape-west-ksa', 'leap', 'cphi-middle-east',
         'big-5-construct-saudi', 'saudi-entertainment-amusement-expo', 'beautyworld-riyadh']
SHORT = {'nrf-big-show-middle-east': 'NRF Big Show Middle East', 'jeddah-construct': 'Jeddah Construct',
         'cityscape-west-ksa': 'Cityscape West KSA', 'leap': 'LEAP', 'cphi-middle-east': 'CPHI Middle East',
         'big-5-construct-saudi': 'Big 5 Construct Saudi', 'saudi-entertainment-amusement-expo': 'SEA Expo',
         'beautyworld-riyadh': 'Beautyworld Riyadh'}

def rd(p): return open(os.path.join(LIVE, p), encoding='utf-8').read()
def wr(p, s):
    f = os.path.join(OUT, p); os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf-8').write(s)

tpl = rd('exhibitions/leap/index.html')
STYLE = tpl[tpl.find('<style>') + 7:tpl.find('</style>')]
LOGO = tpl[tpl.find('<svg'):tpl.find('</svg>') + 6]
CSS = STYLE + '''
.cp{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(20px,3vw,48px);align-items:end}
.pf{border:1px solid var(--gold);border-radius:14px;padding:clamp(20px,2.4vw,34px)}.pf b{display:block;color:var(--gold);font-size:15px;font-weight:500}.pf strong{display:block;font-size:clamp(40px,5vw,72px);line-height:1.15;margin-top:6px;font-weight:700}.pf span{display:block;color:var(--soft);font-size:16px;margin-top:10px;line-height:1.6}
.c2{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,4vw,64px)}.c2 ul{grid-template-columns:1fr}
.fq{padding-block:0 clamp(50px,7vw,100px)}.fq h2{font-size:clamp(24px,2.6vw,38px)}.fq details{border-top:1px solid #2e2b27;padding:16px 0}.fq details:last-of-type{border-bottom:1px solid #2e2b27}.fq summary{cursor:pointer;font-size:18px;list-style:none;min-height:44px;display:flex;align-items:center}.fq summary::-webkit-details-marker{display:none}.fq details p{color:var(--soft);font-size:17px;margin-top:8px;max-width:70ch;line-height:1.7}
.qf{display:grid;grid-template-columns:repeat(2,1fr);gap:14px 18px;margin-top:26px;max-width:760px}.qf label{display:flex;flex-direction:column;gap:8px;font-size:15px;color:var(--soft)}.qf select,.qf input{font:inherit;font-size:17px;color:var(--cream);background:#171512;border:1px solid #3a3530;border-radius:10px;min-height:50px;padding:10px 14px}.qf select:focus,.qf input:focus{outline:2px solid var(--gold);outline-offset:1px}.qf .full{grid-column:1/-1}.qf .ro{grid-column:1/-1;margin-top:6px}
@media(max-width:900px){.cp,.c2{grid-template-columns:1fr}}
@media(max-width:620px){.qf{grid-template-columns:1fr}}'''

def head(lang, title, desc, canon, alt_en, alt_ar, rel, ld):
    d = 'rtl' if lang == 'ar' else 'ltr'
    return (f'<!DOCTYPE html>\n<html lang="{lang}" dir="{d}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en" href="{alt_en}">'
            f'<link rel="alternate" hreflang="ar" href="{alt_ar}"><link rel="alternate" hreflang="x-default" href="{alt_en}"><meta name="theme-color" content="#0c0b0a">'
            f'<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="https://proda-sa.com/assets/p/almoallam-1.webp">'
            f'<meta property="og:url" content="{canon}"><link rel="icon" href="{rel}assets/icon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com">'
            f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700&display=swap"><link rel="stylesheet" href="{rel}assets/style.css">'
            f'<style>{CSS}</style><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>\n')

def header(rel, nav):
    return f'<header class="wrap mh"><a class="lo" href="{rel}" aria-label="PRODA">{LOGO}</a><nav>{nav}</nav></header>\n'

def wa(text): return 'https://wa.me/966594440909?text=' + urllib.parse.quote(text)

C = {
 'en': dict(
  title='How much does an exhibition stand cost in Saudi Arabia? From SAR 7,800 | PRODA',
  desc='A 3 × 3 m exhibition stand from PRODA starts from SAR 7,800: design, fabrication in our Riyadh factory, installation and removal. Contact us to price your stand.',
  ey='Exhibition stands · Riyadh · 2027', h1='How much does an exhibition stand cost?',
  lead='Every stand is priced on its own design. A 3 × 3 m stand starts from SAR 7,800, with design, fabrication in our Riyadh factory, installation in the hall and removal after the show.',
  pf_b='Starts from', pf_s='A 3 × 3 m stand: design, build, installation and removal. Your size and design set the final price.',
  moves_h='What changes the price',
  moves=['The stand size, and how many sides are open to the aisles', 'Height, and whether there is a second deck',
         'Finishes and materials: wood, steel, fabric, acrylic', 'Screens, lighting and interactive pieces',
         'Sculptures and product models in foam and fibreglass', 'The city and how close the show is when you book'],
  out_h='Not in the stand price',
  out=['Floor space and fees paid to the show organiser', 'The venue’s power and water connections',
       'Staff at the stand during the show', 'Furniture is available from our stock of about 4,000 pieces'],
  save_h='Exhibiting more than once this year?',
  save_p='We can build your stand once, store it in our factory after the show, refresh the graphics and install it again at your next show.',
  when_h='When to start', when_p='Send us your brief about eight weeks before the show and approve the design about six weeks before. Ramadan is expected to start on 8 February 2027, so plan the March and April shows early.',
  cta_h='Contact us to price your stand', cta_p='Pick your stand size and show, and we will open WhatsApp with your message ready to send.',
  f_size='Stand size', sizes=['3 × 3 m (9 m²)', '3 × 6 m (18 m²)', '6 × 6 m (36 m²)', '10 × 10 m (100 m²)', 'Larger', 'Not sure yet'],
  f_show='Show name', f_show_ph='e.g. LEAP 2027', f_city='City', cities=['Riyadh', 'Jeddah', 'Dammam', 'Another city'],
  f_date='Show date', f_date_ph='e.g. April 2027', f_btn='Send on WhatsApp', mail='info@proda-sa.com',
  msg=['Hello PRODA, we would like a price for our stand.', 'Size: ', 'Show: ', 'City: ', 'Date: '],
  wa_btn='WhatsApp us', shows_h='Your stand at a 2027 show',
  faq=[('How much does a 3 × 3 m exhibition stand cost?', 'A 3 × 3 m stand from PRODA starts from SAR 7,800. That covers the design, fabrication in our Riyadh factory, installation in the hall and removal after the show. The final price depends on your design.'),
       ('What makes a stand cost more?', 'Size, open sides, height or a second deck, finishes, screens and lighting, sculptures, the city and how close the show is.'),
       ('Is the floor space included?', 'No. Floor space and the organiser’s fees are paid to the organiser. The venue’s power and water connections are also separate.'),
       ('How early should I book?', 'Send us your brief about eight weeks before the show and approve the design about six weeks before.')],
  faq_h='Questions', nav='<a href="../exhibitions/">2027 shows</a><a href="../ar/exhibition-stand-cost/">العربية</a>',
  note='Prices in Saudi riyals. The starting price is for a simple 3 × 3 m stand and is updated by PRODA from time to time.'),
 'ar': dict(
  title='كم تكلفة جناح المعرض في السعودية؟ يبدأ من ٧٬٨٠٠ ريال | برودا',
  desc='جناح معرض ٣×٣ م من برودا يبدأ من ٧٬٨٠٠ ريال: تصميم، وتصنيع في مصنعنا بالرياض، وتركيب وفك. تواصل معنا لتسعير جناحك.',
  ey='أجنحة المعارض · الرياض · ٢٠٢٧', h1='كم تكلفة جناح المعرض؟',
  lead='كل جناح يتسعّر على تصميمه. جناح ٣×٣ م يبدأ من ٧٬٨٠٠ ريال، ويشمل التصميم، والتصنيع في مصنعنا بالرياض، والتركيب في القاعة، والفك بعد المعرض.',
  pf_b='يبدأ من', pf_s='جناح ٣×٣ م: تصميم وتصنيع وتركيب وفك. مقاس جناحك وتصميمه يحددون السعر النهائي.',
  moves_h='وش اللي يغيّر السعر؟',
  moves=['مقاس الجناح، وكم جهة منه مفتوحة على الممرات', 'الارتفاع، وهل فيه دور ثاني',
         'التشطيبات والخامات: خشب، حديد، قماش، أكريليك', 'الشاشات والإضاءة والقطع التفاعلية',
         'المجسمات ونماذج المنتجات من الفوم والفايبر جلاس', 'المدينة، وكم باقي على المعرض وقت ما تحجز'],
  out_h='وش اللي ما يدخل في سعر الجناح؟',
  out=['المساحة والرسوم اللي تدفعها للجهة المنظمة', 'توصيلات الكهرباء والماء من القاعة',
       'الموظفين في الجناح وقت المعرض', 'الأثاث متوفر من مخزوننا، حوالي ٤٬٠٠٠ قطعة'],
  save_h='مشارك في أكثر من معرض هالسنة؟',
  save_p='نبني جناحك مرة وحدة، ونخزّنه في مصنعنا بعد المعرض، ونجدد الجرافيك ونركّبه لك من جديد في معرضك الجاي.',
  when_h='متى تبدأ؟', when_p='أرسل لنا طلبك قبل المعرض بحوالي ثمان أسابيع، واعتمد التصميم قبله بحوالي ست أسابيع. ورمضان يبدأ تقريباً ٨ فبراير ٢٠٢٧، فخطط لمعارض مارس وأبريل من بدري.',
  cta_h='تواصل معنا لتسعير جناحك', cta_p='اختر مقاس جناحك واسم المعرض، ونفتح لك واتساب ورسالتك جاهزة للإرسال.',
  f_size='مقاس الجناح', sizes=['٣×٣ م (٩ م²)', '٣×٦ م (١٨ م²)', '٦×٦ م (٣٦ م²)', '١٠×١٠ م (١٠٠ م²)', 'أكبر', 'ما حددت للحين'],
  f_show='اسم المعرض', f_show_ph='مثلاً LEAP 2027', f_city='المدينة', cities=['الرياض', 'جدة', 'الدمام', 'مدينة ثانية'],
  f_date='تاريخ المعرض', f_date_ph='مثلاً أبريل ٢٠٢٧', f_btn='أرسل على واتساب', mail='info@proda-sa.com',
  msg=['السلام عليكم برودا، نبي تسعير لجناحنا.', 'المقاس: ', 'المعرض: ', 'المدينة: ', 'التاريخ: '],
  wa_btn='كلّمنا واتساب', shows_h='جناحك في معارض ٢٠٢٧',
  faq=[('كم تكلفة جناح معرض ٣×٣ م؟', 'جناح ٣×٣ م من برودا يبدأ من ٧٬٨٠٠ ريال، ويشمل التصميم، والتصنيع في مصنعنا بالرياض، والتركيب في القاعة، والفك بعد المعرض. والسعر النهائي على حسب تصميمك.'),
       ('وش اللي يرفع تكلفة الجناح؟', 'المقاس، والجهات المفتوحة، والارتفاع أو الدور الثاني، والتشطيبات، والشاشات والإضاءة، والمجسمات، والمدينة، وكم باقي على المعرض.'),
       ('هل سعر المساحة داخل؟', 'لا. المساحة ورسوم الجهة المنظمة تدفعها للجهة المنظمة، وتوصيلات الكهرباء والماء من القاعة منفصلة.'),
       ('متى لازم أحجز؟', 'أرسل لنا طلبك قبل المعرض بحوالي ثمان أسابيع، واعتمد التصميم قبله بحوالي ست أسابيع.')],
  faq_h='أسئلة', nav='<a href="../exhibitions/">معارض ٢٠٢٧</a><a href="../../exhibition-stand-cost/">English</a>',
  note='الأسعار بالريال السعودي. سعر البداية لجناح ٣×٣ م بسيط، وتحدّثه برودا من وقت لوقت.'),
}

SCRIPT = '''<script>document.getElementById('qf').addEventListener('submit',function(e){e.preventDefault();var f=e.target,m=JSON.parse(f.dataset.m),v=function(n){return (f.elements[n].value||'').trim()};var t=m[0]+'\\n'+m[1]+v('s')+'\\n'+m[2]+(v('w')||'-')+'\\n'+m[3]+v('c')+'\\n'+m[4]+(v('d')||'-');window.open('https://wa.me/966594440909?text='+encodeURIComponent(t),'_blank','noopener')});</script>'''

def page(L):
    t = C[L]; ar = L == 'ar'
    url = BASE + ('ar/' if ar else '') + SLUG + '/'
    en_url, ar_url = BASE + SLUG + '/', BASE + 'ar/' + SLUG + '/'
    rel = '../../' if ar else '../'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": t['h1'], "serviceType": "Exhibition stand design, fabrication and installation",
         "provider": {"@id": "https://proda-sa.com/#business"}, "areaServed": {"@type": "Country", "name": "Saudi Arabia"}, "url": url,
         "offers": {"@type": "Offer", "priceCurrency": "SAR", "priceSpecification": {"@type": "PriceSpecification", "minPrice": 7800, "priceCurrency": "SAR"},
                    "description": t['pf_s']}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t['faq']]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "PRODA", "item": BASE + ('ar/' if ar else '')},
                                                         {"@type": "ListItem", "position": 2, "name": t['h1'], "item": url}]}]}
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    opts = lambda xs: ''.join(f'<option>{x}</option>' for x in xs)
    price = PRICE_AR if ar else PRICE_EN
    shows = ''.join(f'<a href="{rel}{"ar/" if ar else ""}exhibitions/{s}/"><bdi>{SHORT[s]}</bdi></a>' for s in SHOWS)
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    o = head(L, t['title'], t['desc'], url, en_url, ar_url, rel, ld) + header(rel + ('ar/' if ar else ''), t['nav'])
    o += f'''<main><div class="wrap st cp"><div><p class="ey">{t["ey"]}</p><h1>{t["h1"]}</h1><p>{t["lead"]}</p></div>
<div class="pf"><b>{t["pf_b"]}</b><strong>{price}</strong><span>{t["pf_s"]}</span></div></div>
<section class="wrap sw c2"><div><h2>{t["moves_h"]}</h2><ul>{li(t["moves"])}</ul></div><div><h2>{t["out_h"]}</h2><ul>{li(t["out"])}</ul></div></section>
<section class="sa"><div class="wrap"><h2>{t["save_h"]}</h2><p>{t["save_p"]}</p><h2 style="margin-top:34px">{t["when_h"]}</h2><p>{t["when_p"]}</p></div></section>
<section class="wrap mc" id="price"><h2>{t["cta_h"]}</h2><p>{t["cta_p"]}</p>
<form class="qf" id="qf" data-m='{json.dumps(t["msg"], ensure_ascii=False)}'>
<label>{t["f_size"]}<select name="s">{opts(t["sizes"])}</select></label>
<label>{t["f_city"]}<select name="c">{opts(t["cities"])}</select></label>
<label>{t["f_show"]}<input name="w" placeholder="{t["f_show_ph"]}" autocomplete="off"></label>
<label>{t["f_date"]}<input name="d" placeholder="{t["f_date_ph"]}" autocomplete="off"></label>
<div class="ro"><button class="btn g" type="submit">{t["f_btn"]}</button> <a class="btn o" href="mailto:info@proda-sa.com?subject={urllib.parse.quote("Stand price" if not ar else "تسعير جناح")}" dir="ltr">info@proda-sa.com</a></div></form>
<p class="sn">{t["note"]}</p></section>
<section class="wrap fq"><h2>{t["faq_h"]}</h2>{faq}</section>
<section class="wrap xo"><h2>{t["shows_h"]}</h2><div>{shows}</div></section></main>{SCRIPT}</body></html>'''
    return o

wr(SLUG + '/index.html', page('en'))
wr('ar/' + SLUG + '/index.html', page('ar'))
changed = [SLUG + '/index.html', 'ar/' + SLUG + '/index.html']

# link block on the 2 index pages and 16 show pages
LINK = {'en': '<section class="wrap xo"><h2>How much does a stand cost?</h2><div><a href="{r}exhibition-stand-cost/">A 3 × 3 m stand starts from SAR 7,800. Contact us to price yours</a></div></section>\n',
        'ar': '<section class="wrap xo"><h2>كم تكلفة الجناح؟</h2><div><a href="{r}ar/exhibition-stand-cost/">جناح ٣×٣ م يبدأ من ٧٬٨٠٠ ريال. تواصل معنا لتسعير جناحك</a></div></section>\n'}
for L in ('en', 'ar'):
    pre = 'ar/' if L == 'ar' else ''
    p = pre + 'exhibitions/index.html'; s = rd(p)
    assert 'exhibition-stand-cost' not in s
    r = '../../' if L == 'ar' else '../'
    s = s.replace('<section class="ag">', LINK[L].format(r=r) + '<section class="ag">', 1)
    wr(p, s); changed.append(p)
    for sl in SHOWS:
        p = f'{pre}exhibitions/{sl}/index.html'; s = rd(p)
        assert s.count('<section class="wrap xo">') == 1 and 'exhibition-stand-cost' not in s
        r = '../../../' if L == 'ar' else '../../'
        s = s.replace('<section class="wrap xo">', LINK[L].format(r=r) + '<section class="wrap xo">', 1)
        wr(p, s); changed.append(p)

sm = rd('sitemap.xml')
add = ''
for loc in (BASE + SLUG + '/', BASE + 'ar/' + SLUG + '/'):
    add += (f'  <url><loc>{loc}</loc><lastmod>2026-12-23</lastmod><xhtml:link rel="alternate" hreflang="en" href="{BASE}{SLUG}/"/>'
            f'<xhtml:link rel="alternate" hreflang="ar" href="{BASE}ar/{SLUG}/"/><xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{SLUG}/"/></url>\n')
sm = sm.replace('</urlset>', add + '</urlset>'); wr('sitemap.xml', sm); changed.append('sitemap.xml')
ll = rd('llms.txt').rstrip('\n') + f'\n- [Exhibition stand cost](https://proda-sa.com/{SLUG}/): a 3 x 3 m stand starts from SAR 7,800 (design, fabrication, installation and removal)\n'
wr('llms.txt', ll); changed.append('llms.txt')

new = {'/' + p: hashlib.sha1(open(os.path.join(OUT, p), 'rb').read()).hexdigest() for p in changed}
json.dump(new, open(os.path.join(OUT, 'new.json'), 'w'), indent=1)
print(len(new), 'files')
