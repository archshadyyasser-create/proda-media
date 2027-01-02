"""proda-sa.com patch, approved by Shady on 2 Jan 2027 (ideas run: "نفذ").

1. Measurement: adds Metricool's website tracking code (no cookies) before </head> on every
   HTML page under public/, except public/proposals/ (client links stay untouched).
   Optional: --gsc TOKEN adds Google Search Console's verification meta tag to the two home pages.
2. Season swap: Ramadan, Founding Day and Eid first on /malls/ and /ar/malls/ (Winter moved last);
   Winter tile taken off the mall-catalogue grid of both home pages (4 tiles, Ramadan first);
   new /malls/ meta and og descriptions without "Winter"; og:image Ramadan; JSON-LD Service on /malls/.
3. Speed promise (Shady, 2 Jan 2027: "48 ساعة لاي حاجة"): the call-to-action line of the home, malls,
   sculptures, character, Ramadan kiosk, stand-cost and every show page says PRODA replies with a first
   design or a quote within 48 hours (exact-string edits, EN and AR).

Run inside a clone of archshadyyasser-create/proda-site (the only approved way to publish, see
web/PUBLISHING.md):  python3 patch_measure_season.py public [--gsc TOKEN]
Idempotent: running it twice changes nothing the second time. Prints every file it changed.
"""
import json, pathlib, re, sys

HASH = "9440db76f5cd6c3f403237cc1864b6a0"  # Metricool brand proda.ksa (8132934); confirm in Metricool > Connections > Website
TRACKER = ('<script>function loadScript(a){var b=document.getElementsByTagName("head")[0],c=document.createElement("script");'
           'c.type="text/javascript",c.src="https://tracker.metricool.com/resources/be.js",c.onreadystatechange=a,c.onload=a,'
           'b.appendChild(c)}loadScript(function(){beTracker.t({hash:"%s"})});</script>' % HASH)

MALLS_DESC = {
    'en': "Ramadan, Founding Day and Eid decor for malls: lanterns, crescents, Najdi gateways and photo spots, made in PRODA's factory in Riyadh and installed at night.",
    'ar': "ديكورات رمضان ويوم التأسيس والعيد للمولات: فوانيس وأهلّة وبوابات نجدية وأركان تصوير، نصنعها في مصنع برودا بالرياض ونركّبها بالليل.",
}
HOME_GRID_TEXT = {
    'en': ("Five occasions, with suggested designs and elements we have built", "Ramadan, Founding Day, Eid and match nights, with suggested designs and elements we have built"),
    'ar': ("خمس مناسبات بتصاميم مقترحة وصور لعناصر نفّذناها", "رمضان ويوم التأسيس والعيد وليالي المباريات، بتصاميم مقترحة وصور لعناصر نفّذناها"),
}
GRID4_CSS = ('<style>.mlg.m4{grid-template-columns:repeat(4,minmax(0,1fr))}'
             '@media(max-width:900px){.mlg.m4{grid-template-columns:1fr 1fr}.mlg.m4 a:first-child{grid-column:auto}}</style>')
W48_EN = ' We reply within 48 hours with a first design or a quote.'
W48_AR = ' ونرد عليك خلال ٤٨ ساعة بأول تصميم أو عرض سعر.'
PROMISE = [
    ('and we will come back with the next step.', 'and within 48 hours we come back with a first design or a quote.'),
    ('ونرجع لك بالخطوة الجاية.', 'ونرجع لك خلال 48 ساعة بأول تصميم أو عرض سعر.'),
    ('Send a photo and the size of the atrium on WhatsApp, or visit our factory in Al Sulay, Riyadh.',
     'Send a photo and the size of the atrium on WhatsApp, or visit our factory in Al Sulay, Riyadh.' + W48_EN),
    ('أرسلوا صورة الساحة ومقاسها على الواتساب، أو زورونا في المصنع بحي السلي في الرياض.',
     'أرسلوا صورة الساحة ومقاسها على الواتساب، أو زورونا في المصنع بحي السلي في الرياض. ونرد عليكم خلال ٤٨ ساعة بأول تصميم أو عرض سعر.'),
    ('Send a photo of the space, a rough size and your idea on WhatsApp, or visit our factory in Al Sulay, Riyadh.',
     'Send a photo of the space, a rough size and your idea on WhatsApp, or visit our factory in Al Sulay, Riyadh.' + W48_EN),
    ('أرسل صورة المكان والمقاس التقريبي والفكرة على الواتساب، أو زورنا في المصنع بحي السلي في الرياض.',
     'أرسل صورة المكان والمقاس التقريبي والفكرة على الواتساب، أو زورنا في المصنع بحي السلي في الرياض.' + W48_AR),
    ('Message us on WhatsApp and we send a concept and an offer.', 'Message us on WhatsApp and we send a concept and an offer within 48 hours.'),
    ('كلّمنا على الواتساب ونرسل لك تصور وعرض.', 'كلّمنا على الواتساب ونرسل لك تصور وعرض خلال ٤٨ ساعة.'),
    ('Tell us about your space and we open WhatsApp with your message ready to send.',
     'Tell us about your space and we open WhatsApp with your message ready to send.' + W48_EN),
    ('عطنا تفاصيل مساحتك، ونفتح لك واتساب ورسالتك جاهزة للإرسال.', 'عطنا تفاصيل مساحتك، ونفتح لك واتساب ورسالتك جاهزة للإرسال.' + W48_AR),
    ('Pick your stand size and show, and we will open WhatsApp with your message ready to send.',
     'Pick your stand size and show, and we will open WhatsApp with your message ready to send.' + W48_EN),
    ('اختر مقاس جناحك واسم المعرض، ونفتح لك واتساب ورسالتك جاهزة للإرسال.', 'اختر مقاس جناحك واسم المعرض، ونفتح لك واتساب ورسالتك جاهزة للإرسال.' + W48_AR),
    ('On WhatsApp or by email: the stand size, its position in the hall plan, and what you want to show.',
     'On WhatsApp or by email: the stand size, its position in the hall plan, and what you want to show.' + W48_EN),
    ('على الواتساب أو الإيميل: مساحة الجناح، ومكانه في مخطط القاعة، ووش تبي تعرض.',
     'على الواتساب أو الإيميل: مساحة الجناح، ومكانه في مخطط القاعة، ووش تبي تعرض.' + W48_AR),
]


def add_promise(t):
    for old, new in PROMISE:
        if new not in t:
            t = t.replace(old, new)
    return t


ORDER = ['ramadan', 'founding', 'eid', 'fanzone', 'winter']


def add_tracker(t):
    if 'tracker.metricool.com/resources/be.js' in t or '</head>' not in t:
        return t
    return t.replace('</head>', TRACKER + '</head>', 1)


def key_of(block):
    m = re.search(r'assets/m/(winter|fanzone|ramadan|founding|eid)-', block)
    return m.group(1) if m else None


def swap_malls(t, lang):
    # reorder the five catalogue articles
    m = re.search(r'(<div class="wrap mg">)(.*?)(</div><div class="wrap"><p class="mn">)', t, re.S)
    if m:
        arts = re.findall(r'<article>.*?</article>', m.group(2), re.S)
        if len(arts) == 5 and all(key_of(a) for a in arts):
            arts.sort(key=lambda a: ORDER.index(key_of(a)))
            t = t[:m.start(2)] + ''.join(arts) + t[m.end(2):]
    d = MALLS_DESC[lang]
    t = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda x: x.group(1) + d + x.group(2), t, count=1)
    t = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda x: x.group(1) + d + x.group(2), t, count=1)
    t = t.replace('assets/m/fanzone-%s.webp"><meta property="og:url"' % lang, 'assets/m/ramadan-%s.webp"><meta property="og:url"' % lang)
    if 'application/ld+json' not in t:
        url = 'https://proda-sa.com/malls/' if lang == 'en' else 'https://proda-sa.com/ar/malls/'
        title = re.search(r'<title>([^<]*)</title>', t).group(1)
        ld = {"@context": "https://schema.org", "@type": "Service", "name": title, "description": d, "url": url,
              "areaServed": "SA", "inLanguage": lang,
              "provider": {"@type": "LocalBusiness", "@id": "https://proda-sa.com/#business", "name": "PRODA", "url": "https://proda-sa.com/",
                           "telephone": "+966594440909",
                           "address": {"@type": "PostalAddress", "streetAddress": "2732 Ahmad Ibn Basaam St, Al Sulay",
                                       "addressLocality": "Riyadh", "postalCode": "14273", "addressCountry": "SA"}}}
        t = t.replace('</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script></head>', 1)
    return t


def swap_home(t, lang):
    m = re.search(r'<div class="mlg">(.*?)</div>', t, re.S)
    if m:
        tiles = re.findall(r'<a href="[^"]*malls/">.*?</a>', m.group(1), re.S)
        if len(tiles) == 5 and all(key_of(a) for a in tiles):
            tiles = sorted([a for a in tiles if key_of(a) != 'winter'], key=lambda a: ORDER.index(key_of(a)))
            t = t[:m.start()] + '<div class="mlg m4">' + ''.join(tiles) + '</div>' + t[m.end():]
    old, new = HOME_GRID_TEXT[lang]
    t = t.replace('<p>%s</p>' % old, '<p>%s</p>' % new, 1)
    if '.mlg.m4{' not in t:
        t = t.replace('</head>', GRID4_CSS + '</head>', 1)
    return t


def main():
    pub = pathlib.Path(sys.argv[1])
    gsc = sys.argv[sys.argv.index('--gsc') + 1] if '--gsc' in sys.argv else None
    for f in sorted(pub.rglob('*.html')):
        rel = f.relative_to(pub).as_posix()
        if rel.startswith('proposals/'):
            continue
        t0 = t = f.read_text(encoding='utf-8')
        if rel == 'malls/index.html':
            t = swap_malls(t, 'en')
        elif rel == 'ar/malls/index.html':
            t = swap_malls(t, 'ar')
        elif rel in ('index.html', 'ar/index.html'):
            t = swap_home(t, 'en' if rel == 'index.html' else 'ar')
            if gsc and 'google-site-verification' not in t:
                t = t.replace('<head>', '<head><meta name="google-site-verification" content="%s">' % gsc, 1)
        t = add_promise(t)
        t = add_tracker(t)
        if t != t0:
            f.write_text(t, encoding='utf-8')
            print('changed', rel)


if __name__ == '__main__':
    main()
